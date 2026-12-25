"""Immutable operational audit trail.

Never store passwords, auth tokens, or identity-document numbers in metadata.
"""

from django.conf import settings
from django.db import models


class AuditLog(models.Model):
    """Append-only audit event record."""

    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_logs",
    )
    actor_role = models.CharField(max_length=32, blank=True, default="")
    action = models.CharField(max_length=64)
    target_model = models.CharField(max_length=64)
    target_id = models.CharField(max_length=64)
    metadata = models.JSONField(default=dict, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "audit_logs"
        verbose_name = "Audit Log"
        verbose_name_plural = "Audit Logs"
        ordering = ("-created_at",)
        indexes = [
            models.Index(
                fields=["target_model", "target_id", "created_at"],
                name="idx_audit_target_created",
            ),
            models.Index(fields=["actor", "created_at"], name="idx_audit_actor_created"),
        ]

    def __str__(self) -> str:
        return f"{self.action} ({self.target_model}:{self.target_id})"
