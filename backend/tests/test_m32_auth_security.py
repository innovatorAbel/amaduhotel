"""M3.2 Authentication & Staff Authorization integration tests (real MySQL)."""

import time
from unittest.mock import patch

from django.conf import settings
from django.core.cache import cache
from django.test import Client, RequestFactory, TestCase
from rest_framework.test import APIRequestFactory

from apps.accounts.models import User
from apps.audit.models import AuditLog
from apps.audit.services import sanitize_metadata
from config.api.permissions import (
    CanAccessFullGuestDocuments,
    IsActiveStaff,
    IsAdminRole,
    IsReceptionistOrAdmin,
)


class M32AuthAndSecurityTests(TestCase):
    def setUp(self) -> None:
        cache.clear()
        self.admin = User.objects.create_user(
            username="admin_test",
            email="admin@example.test",
            password="StrongAdminPassword!123",
            full_name="Test Admin",
            role=User.Role.ADMIN,
            is_active=True,
            is_staff=True,
        )
        self.reception = User.objects.create_user(
            username="recep_test",
            email="recep@example.test",
            password="StrongRecepPassword!123",
            full_name="Test Receptionist",
            role=User.Role.RECEPTIONIST,
            is_active=True,
            is_staff=False,
        )
        self.inactive = User.objects.create_user(
            username="inactive_test",
            email="inactive@example.test",
            password="StrongInactivePassword!123",
            full_name="Inactive Staff",
            role=User.Role.RECEPTIONIST,
            is_active=False,
        )
        self.blank_role_staff = User.objects.create_user(
            username="blank_role",
            email="blank@example.test",
            password="StrongBlankPassword!123",
            full_name="Blank Role User",
            role="",
            is_active=True,
            is_staff=True,
        )
        self.client = Client(enforce_csrf_checks=True)

    def _get_csrf(self) -> str:
        res = self.client.get("/api/v1/auth/csrf/")
        self.assertEqual(res.status_code, 200)
        self.assertIn("no-store", res["Cache-Control"])
        return res.json()["csrf_token"]

    def _login(self, identifier: str, password: str, extra: dict | None = None):
        csrf = self._get_csrf()
        payload = {"identifier": identifier, "password": password, **(extra or {})}
        return self.client.post(
            "/api/v1/auth/login/",
            data=payload,
            content_type="application/json",
            HTTP_X_CSRFTOKEN=csrf,
        )

    def test_01_successful_admin_login_and_me(self) -> None:
        res = self._login("admin@example.test", "StrongAdminPassword!123")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["role"], User.Role.ADMIN)
        self.assertNotIn("password", res.json())
        self.assertIn("no-store", res["Cache-Control"])

        me = self.client.get("/api/v1/auth/me/")
        self.assertEqual(me.status_code, 200)
        self.assertEqual(me.json()["email"], "admin@example.test")
        self.assertEqual(me.json()["role"], User.Role.ADMIN)

    def test_02_successful_reception_login(self) -> None:
        res = self._login("recep_test", "StrongRecepPassword!123")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["role"], User.Role.RECEPTIONIST)

    def test_03_invalid_credentials_do_not_reveal_existence(self) -> None:
        r_missing = self._login("nobody@example.test", "WrongPass!1")
        r_wrong = self._login("admin@example.test", "WrongPass!1")
        self.assertEqual(r_missing.status_code, 401)
        self.assertEqual(r_wrong.status_code, 401)
        self.assertEqual(r_missing.json()["error"]["message"], r_wrong.json()["error"]["message"])
        self.assertEqual(r_missing.json()["error"]["code"], "UNAUTHENTICATED")

    def test_04_inactive_account_rejected_generically(self) -> None:
        res = self._login("inactive@example.test", "StrongInactivePassword!123")
        self.assertEqual(res.status_code, 401)
        self.assertEqual(res.json()["error"]["message"], "Invalid credentials.")

    def test_05_logout_invalidates_session_and_rotates_on_login(self) -> None:
        pre_session = self.client.session
        pre_session["_pre_auth_marker"] = "1"
        pre_session.save()
        pre_key = pre_session.session_key
        self.assertIsNotNone(pre_key)

        login_res = self._login("admin_test", "StrongAdminPassword!123")
        self.assertEqual(login_res.status_code, 200)
        post_key = self.client.session.session_key
        self.assertIsNotNone(post_key)
        self.assertNotEqual(pre_key, post_key)

        csrf = self._get_csrf()
        no_csrf = self.client.post("/api/v1/auth/logout/")
        self.assertEqual(no_csrf.status_code, 403)

        logout_res = self.client.post("/api/v1/auth/logout/", HTTP_X_CSRFTOKEN=csrf)
        self.assertEqual(logout_res.status_code, 204)

        after = self.client.get("/api/v1/auth/me/")
        self.assertEqual(after.status_code, 401)

    def test_06_unauthenticated_protected_endpoint_returns_401(self) -> None:
        res = self.client.get("/api/v1/auth/me/")
        self.assertEqual(res.status_code, 401)
        self.assertEqual(res.json()["error"]["code"], "UNAUTHENTICATED")

    def test_07_csrf_missing_and_invalid_rejected_with_403(self) -> None:
        self._get_csrf()
        missing = self.client.post(
            "/api/v1/auth/login/",
            data={"identifier": "admin_test", "password": "StrongAdminPassword!123"},
            content_type="application/json",
        )
        self.assertEqual(missing.status_code, 403)

        bad = self.client.post(
            "/api/v1/auth/login/",
            data={"identifier": "admin_test", "password": "StrongAdminPassword!123"},
            content_type="application/json",
            HTTP_X_CSRFTOKEN="invalid-token",
        )
        self.assertEqual(bad.status_code, 403)

    def test_08_role_permissions_and_guest_document_isolation(self) -> None:
        factory = APIRequestFactory()
        req = factory.get("/")

        req.user = self.admin
        self.assertTrue(IsActiveStaff().has_permission(req, None))
        self.assertTrue(IsAdminRole().has_permission(req, None))
        self.assertTrue(IsReceptionistOrAdmin().has_permission(req, None))
        self.assertTrue(CanAccessFullGuestDocuments().has_permission(req, None))

        req.user = self.reception
        self.assertTrue(IsActiveStaff().has_permission(req, None))
        self.assertFalse(IsAdminRole().has_permission(req, None))
        self.assertTrue(IsReceptionistOrAdmin().has_permission(req, None))
        self.assertFalse(CanAccessFullGuestDocuments().has_permission(req, None))

        # Blank role fails closed even when is_staff=True!
        req.user = self.blank_role_staff
        self.assertFalse(IsActiveStaff().has_permission(req, None))
        self.assertFalse(IsAdminRole().has_permission(req, None))
        self.assertFalse(IsReceptionistOrAdmin().has_permission(req, None))
        self.assertFalse(CanAccessFullGuestDocuments().has_permission(req, None))

    def test_09_privilege_escalation_ignored_on_login(self) -> None:
        res = self._login(
            "recep_test",
            "StrongRecepPassword!123",
            extra={"role": "ADMIN", "is_superuser": True},
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["role"], User.Role.RECEPTIONIST)
        self.reception.refresh_from_db()
        self.assertEqual(self.reception.role, User.Role.RECEPTIONIST)
        self.assertFalse(self.reception.is_superuser)

    def test_10_session_inactivity_and_browser_close_expiry(self) -> None:
        self.assertTrue(settings.SESSION_EXPIRE_AT_BROWSER_CLOSE)
        self.assertEqual(settings.SESSION_INACTIVITY_TIMEOUT_SECONDS, 28800)

        self._login("admin_test", "StrongAdminPassword!123")
        session = self.client.session
        # Simulate 8h + 1s of inactivity
        session["_amadu_last_activity_ts"] = int(time.time()) - 28801
        session.save()

        expired = self.client.get("/api/v1/auth/me/")
        self.assertEqual(expired.status_code, 401)

    def test_11_session_absolute_timeout_prevents_indefinite_extension(self) -> None:
        self._login("admin_test", "StrongAdminPassword!123")
        session = self.client.session
        # Recently active, but session created > 12h ago
        now = int(time.time())
        session["_amadu_last_activity_ts"] = now - 60
        session["_amadu_session_created_ts"] = now - (settings.SESSION_ABSOLUTE_TIMEOUT_SECONDS + 1)
        session.save()

        expired = self.client.get("/api/v1/auth/me/")
        self.assertEqual(expired.status_code, 401)

    def test_12_login_throttling_returns_429(self) -> None:
        cache.clear()
        with patch("config.api.throttles.LoginRateThrottle.get_rate", return_value="2/min"):
            r1 = self._login("nobody@example.test", "Bad!1")
            r2 = self._login("nobody@example.test", "Bad!2")
            r3 = self._login("nobody@example.test", "Bad!3")
        self.assertEqual(r1.status_code, 401)
        self.assertEqual(r2.status_code, 401)
        self.assertEqual(r3.status_code, 429)
        self.assertEqual(r3.json()["error"]["code"], "RATE_LIMITED")

    def test_13_audit_log_redacts_sensitive_keys(self) -> None:
        cleaned = sanitize_metadata(
            {
                "password": "secret",
                "document_number": "A123456",
                "nested": [{"token": "tok123", "ok": 1}],
                "reason": "ok",
            }
        )
        self.assertEqual(cleaned["password"], "[REDACTED]")
        self.assertEqual(cleaned["document_number"], "[REDACTED]")
        self.assertEqual(cleaned["nested"][0]["token"], "[REDACTED]")
        self.assertEqual(cleaned["reason"], "ok")

        # Malformed oversized X-Forwarded-For must NOT raise 500 DataError.
        csrf = self._get_csrf()
        res = self.client.post(
            "/api/v1/auth/login/",
            data={"identifier": "blank_role", "password": "StrongBlankPassword!123"},
            content_type="application/json",
            HTTP_X_CSRFTOKEN=csrf,
            HTTP_X_FORWARDED_FOR="x" * 120,
        )
        self.assertEqual(res.status_code, 401)
        self.assertTrue(AuditLog.objects.filter(action="AUTH_LOGIN_DENIED_ROLE").exists())

    def test_14_django_admin_restricted_to_admin_role(self) -> None:
        from django.contrib import admin

        rf = RequestFactory()
        req = rf.get("/")

        req.user = self.admin
        self.assertTrue(admin.site.has_permission(req))

        req.user = self.reception
        self.assertFalse(admin.site.has_permission(req))

        req.user = self.blank_role_staff
        self.assertFalse(admin.site.has_permission(req))

    def test_15_production_rejects_default_admin_url(self) -> None:
        import os
        import subprocess
        import sys

        env = os.environ.copy()
        env.update(
            {
                "DJANGO_SETTINGS_MODULE": "config.settings.production",
                "DJANGO_SECRET_KEY": "x" * 60,
                "DJANGO_ALLOWED_HOSTS": "example.com",
                "DATABASE_NAME": "db_placeholder",
                "DATABASE_USER": "u",
                "DATABASE_PASSWORD": "p",
                "DATABASE_HOST": "127.0.0.1",
                "DJANGO_ADMIN_URL": "admin/",
            }
        )
        proc = subprocess.run(  # noqa: S603
            [sys.executable, "-c", "import django; django.setup()"],
            env=env,
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("ImproperlyConfigured", proc.stderr)
        self.assertIn("DJANGO_ADMIN_URL", proc.stderr)
