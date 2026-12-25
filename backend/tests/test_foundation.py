"""Phase 1 foundation tests (settings, custom user model, health endpoint)."""

from django.conf import settings
from django.contrib.auth import get_user_model
from django.test import SimpleTestCase
from django.urls import reverse

User = get_user_model()


class Phase1FoundationTests(SimpleTestCase):
    def test_custom_user_model_is_configured(self) -> None:
        self.assertEqual(settings.AUTH_USER_MODEL, "accounts.User")
        self.assertEqual(User._meta.db_table, "staff_users")
        self.assertTrue(User._meta.get_field("email").unique)
        self.assertEqual(User.Role.ADMIN.value, "ADMIN")
        self.assertEqual(User.Role.RECEPTIONIST.value, "RECEPTIONIST")

    def test_mysql_innodb_configured_without_sqlite_fallback(self) -> None:
        db = settings.DATABASES["default"]
        self.assertEqual(db["ENGINE"], "django.db.backends.mysql")
        self.assertEqual(db["OPTIONS"]["charset"], "utf8mb4")
        self.assertIn("INNODB", db["OPTIONS"]["init_command"])

    def test_api_v1_health_route_resolves(self) -> None:
        self.assertEqual(reverse("api-v1-health"), "/api/v1/health/")
