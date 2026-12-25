"""M3.3 Shared API Infrastructure & Validation tests (real MySQL)."""

import logging
from datetime import date
from decimal import Decimal
from unittest.mock import patch

from django.db import DatabaseError, transaction
from django.test import TestCase
from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from rest_framework.request import Request
from rest_framework.test import APIRequestFactory

from apps.guests.models import Guest
from config.api.exceptions import ConflictAPIException, api_exception_handler
from config.api.filters import AllowlistedOrderingFilter
from config.api.observability import RequestIdFilter
from config.api.pagination import StandardPagination
from config.api.transactions import run_after_commit
from config.api.validators import (
    validate_currency_code,
    validate_half_open_date_range,
    validate_non_negative_decimal,
    validate_phone_number,
    validate_trimmed_non_empty,
)


class M33SharedApiInfrastructureTests(TestCase):
    def test_request_id_generated_propagated_and_sanitized(self) -> None:
        r = self.client.get("/api/v1/health/live/")
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r["X-Request-ID"].startswith("req_"))

        # Valid incoming request ID preserved
        valid = self.client.get("/api/v1/health/live/", HTTP_X_REQUEST_ID="trace_12345678")
        self.assertEqual(valid["X-Request-ID"], "trace_12345678")

        # Unsafe incoming request ID replaced
        unsafe = self.client.get("/api/v1/health/live/", HTTP_X_REQUEST_ID="bad id!! <script>")
        self.assertTrue(unsafe["X-Request-ID"].startswith("req_"))

        # Error envelope reuses same request ID
        err = self.client.get("/api/v1/auth/me/", HTTP_X_REQUEST_ID="trace_err_1234")
        self.assertEqual(err.status_code, 401)
        self.assertEqual(err["X-Request-ID"], "trace_err_1234")
        self.assertEqual(err.json()["error"]["request_id"], "trace_err_1234")

    def test_health_liveness_and_readiness_failure_safe(self) -> None:
        live = self.client.get("/api/v1/health/live/")
        self.assertEqual(live.status_code, 200)
        self.assertEqual(live.json()["status"], "ok")

        ready = self.client.get("/api/v1/health/")
        self.assertEqual(ready.status_code, 200)
        self.assertEqual(ready.json()["database"], "ok")

        with patch("config.views.connection.cursor", side_effect=DatabaseError("secret-db-err")):
            degraded = self.client.get("/api/v1/health/")
        self.assertEqual(degraded.status_code, 503)
        self.assertEqual(degraded.json()["database"], "unavailable")
        self.assertNotIn("secret-db-err", str(degraded.json()))

    def test_exception_handler_wraps_conflict_and_unexpected_500(self) -> None:
        factory = APIRequestFactory()
        req = factory.get("/")
        req.request_id = "req_conflict_01"

        res_409 = api_exception_handler(
            ConflictAPIException("Room conflict.", code="ROOM_CONFLICT"),
            {"request": req},
        )
        self.assertEqual(res_409.status_code, 409)
        self.assertEqual(res_409.data["error"]["code"], "ROOM_CONFLICT")
        self.assertEqual(res_409.data["error"]["request_id"], "req_conflict_01")

        res_500 = api_exception_handler(
            RuntimeError("SECRET_INTERNAL_SQL_TRACE"),
            {"request": req},
        )
        self.assertEqual(res_500.status_code, 500)
        self.assertEqual(res_500.data["error"]["code"], "INTERNAL_ERROR")
        self.assertNotIn("SECRET_INTERNAL_SQL_TRACE", str(res_500.data))

    def test_pagination_defaults_bounds_and_invalid_params(self) -> None:
        factory = APIRequestFactory()
        paginator = StandardPagination()

        self.assertEqual(paginator.get_page_size(Request(factory.get("/"))), 25)
        self.assertEqual(paginator.get_page_size(Request(factory.get("/?page_size=100"))), 100)

        for bad in ("0", "-5", "abc", "101"):
            with self.assertRaises(ValidationError):
                paginator.get_page_size(Request(factory.get(f"/?page_size={bad}")))

    def test_allowlisted_ordering_filter_rejects_disallowed_fields(self) -> None:
        class DummyView:
            ordering_fields = ["full_name", "created_at"]
            ordering = ["-created_at"]

        factory = APIRequestFactory()
        f = AllowlistedOrderingFilter()
        qs = Guest.objects.all()

        ok = f.get_ordering(Request(factory.get("/?ordering=-full_name")), qs, DummyView())
        self.assertEqual(ok, ["-full_name"])

        with self.assertRaises(ValidationError):
            f.get_ordering(Request(factory.get("/?ordering=password")), qs, DummyView())

        with self.assertRaises(ValidationError):
            f.get_ordering(Request(factory.get("/?ordering=--full_name")), qs, DummyView())

    def test_shared_validators(self) -> None:
        self.assertEqual(
            validate_half_open_date_range(date(2026, 6, 1), date(2026, 6, 3), max_stay_nights=5),
            (date(2026, 6, 1), date(2026, 6, 3)),
        )
        with self.assertRaises(serializers.ValidationError):
            validate_half_open_date_range(date(2026, 6, 3), date(2026, 6, 3))
        with self.assertRaises(serializers.ValidationError):
            validate_half_open_date_range(date(2026, 6, 1), date(2026, 6, 10), max_stay_nights=5)

        self.assertEqual(validate_currency_code("usd"), "USD")
        with self.assertRaises(serializers.ValidationError):
            validate_currency_code("US$")

        self.assertEqual(validate_non_negative_decimal(Decimal("0.00")), Decimal("0.00"))
        with self.assertRaises(serializers.ValidationError):
            validate_non_negative_decimal(Decimal("-1.00"))

        self.assertEqual(validate_phone_number("+251 91 123-4567"), "+251911234567")
        with self.assertRaises(serializers.ValidationError):
            validate_phone_number("123")

        self.assertEqual(validate_trimmed_non_empty("  ok  "), "ok")
        with self.assertRaises(serializers.ValidationError):
            validate_trimmed_non_empty("   ")

    def test_log_filter_redacts_sensitive_strings(self) -> None:
        flt = RequestIdFilter()
        rec = logging.LogRecord(
            name="amadu.test",
            level=logging.INFO,
            pathname=__file__,
            lineno=1,
            msg='login password="%s" document_number=PASS9988 token=abc',
            args=("SuperSecret123",),
            exc_info=None,
        )
        self.assertTrue(flt.filter(rec))
        msg = rec.getMessage()
        self.assertNotIn("SuperSecret123", msg)
        self.assertNotIn("PASS9988", msg)
        self.assertIn("[REDACTED]", msg)

    def test_transaction_rollback_and_on_commit(self) -> None:
        fired: list[str] = []

        # Rolled-back transaction must NOT persist row or fire on_commit callback.
        try:
            with transaction.atomic():
                Guest.objects.create(full_name="Rollback Guest", phone_raw="+251911000111")
                run_after_commit(lambda: fired.append("should-not-run"))
                raise RuntimeError("abort")
        except RuntimeError:
            pass

        self.assertFalse(Guest.objects.filter(full_name="Rollback Guest").exists())
        self.assertEqual(fired, [])

        # Committed transaction fires on_commit callback.
        with self.captureOnCommitCallbacks(execute=True):
            run_after_commit(lambda: fired.append("committed"))
        self.assertEqual(fired, ["committed"])

    def test_openapi_schema_endpoint_and_content(self) -> None:
        from apps.accounts.models import User

        # In test mode (DEBUG=False), /schema/ MUST be restricted to active ADMIN only.
        unauth = self.client.get("/api/v1/schema/")
        self.assertEqual(unauth.status_code, 401)

        recep = User.objects.create_user(
            username="schema_recep",
            email="schema_recep@example.test",
            password="StrongRecepPassword!123",
            role=User.Role.RECEPTIONIST,
        )
        self.client.force_login(recep)
        self.assertEqual(self.client.get("/api/v1/schema/").status_code, 403)

        admin = User.objects.create_user(
            username="schema_admin",
            email="schema_admin@example.test",
            password="StrongAdminPassword!123",
            role=User.Role.ADMIN,
        )
        self.client.force_login(admin)
        res = self.client.get("/api/v1/schema/")
        self.assertEqual(res.status_code, 200)
        body = res.content.decode("utf-8")
        self.assertIn("Amadu Hotel Digital Platform API", body)
        self.assertIn("/api/v1/auth/login/", body)
        self.assertIn("/api/v1/health/", body)
