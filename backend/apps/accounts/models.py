"""Custom Django User model created before initial migrations (Phase 1 foundation).

Supports unique email & username identity, active/inactive status, standard Django auth
fields, and a placeholder role field ready for future RBAC workflows (Phase M2).
Authentication topology decision: same-origin session cookie + CSRF (ADR-005, proposed).
"""

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom staff user model for Amadu Hotel."""

    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Administrator"
        RECEPTIONIST = "RECEPTIONIST", "Receptionist"

    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=150, blank=True, default="")
    role = models.CharField(
        max_length=32,
        choices=Role.choices,
        blank=True,
        default="",
        help_text="Assigned staff role (full RBAC workflows implemented in M2).",
    )

    class Meta:
        db_table = "staff_users"
        verbose_name = "Staff User"
        verbose_name_plural = "Staff Users"
        indexes = [
            models.Index(fields=["role", "is_active"], name="idx_staff_role_active"),
        ]

    def __str__(self) -> str:
        return self.full_name or self.username
