"""Guest profile and restricted identity-document models.

Phone number is the primary guest lookup identifier (indexed, NON-UNIQUE to support
shared family phone numbers and changed contacts). Never auto-merge guests by name.
"""

from django.db import models

from apps.guests.utils import normalize_phone_number


class Guest(models.Model):
    """Internal guest record (guests do not have public accounts in V1)."""

    full_name = models.CharField(max_length=150, db_index=True)
    phone_raw = models.CharField(max_length=40)
    phone_normalized = models.CharField(
        max_length=32,
        db_index=True,
        help_text="Normalized primary lookup key (non-unique; allows shared phones).",
    )
    email = models.EmailField(blank=True, default="", db_index=True)
    nationality = models.CharField(max_length=100, blank=True, default="")
    address = models.TextField(blank=True, default="")
    notes = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "guests"
        verbose_name = "Guest"
        verbose_name_plural = "Guests"
        indexes = [
            models.Index(fields=["phone_normalized"], name="idx_guest_phone_norm"),
            models.Index(fields=["full_name"], name="idx_guest_full_name"),
        ]

    def save(self, *args, **kwargs) -> None:
        self.phone_normalized = normalize_phone_number(self.phone_raw)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.full_name} ({self.phone_normalized})"


class GuestDocument(models.Model):
    """Restricted guest identity document metadata (never exposed on public endpoints)."""

    class DocumentType(models.TextChoices):
        PASSPORT = "PASSPORT", "Passport"
        NATIONAL_ID = "NATIONAL_ID", "National ID"
        DRIVERS_LICENSE = "DRIVERS_LICENSE", "Driver's License"
        OTHER = "OTHER", "Other"

    guest = models.ForeignKey(
        Guest,
        on_delete=models.PROTECT,
        related_name="documents",
    )
    document_type = models.CharField(max_length=32, choices=DocumentType.choices)
    document_number = models.CharField(max_length=64, db_index=True)
    issuing_country = models.CharField(max_length=100, blank=True, default="")
    expiration_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "guest_documents"
        verbose_name = "Guest Document"
        verbose_name_plural = "Guest Documents"
        indexes = [
            models.Index(fields=["document_number"], name="idx_gdoc_number"),
        ]

    def __str__(self) -> str:
        return f"{self.document_type} — {self.guest.full_name}"
