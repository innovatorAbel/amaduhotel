"""Single-property hotel configuration and operational policy settings."""

from django.db import models
from django.db.models import Q


class Hotel(models.Model):
    """Logical hotel property configuration (single-property in V1)."""

    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=160, unique=True)
    email = models.EmailField(blank=True, default="")
    phone = models.CharField(max_length=40, blank=True, default="")
    address = models.TextField(blank=True, default="")
    timezone = models.CharField(
        max_length=64,
        default="Africa/Addis_Ababa",
        help_text="Authoritative hotel-local timezone (pending client confirmation).",
    )
    currency = models.CharField(
        max_length=3,
        default="USD",
        help_text="Default ISO 4217 currency code (pending client confirmation).",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "hotels"
        verbose_name = "Hotel"
        verbose_name_plural = "Hotels"

    def __str__(self) -> str:
        return self.name


class HotelSettings(models.Model):
    """Structured runtime operational policy settings (BR-013 through BR-018)."""

    class PostCheckoutStatus(models.TextChoices):
        CLEANING = "CLEANING", "Cleaning"
        AVAILABLE = "AVAILABLE", "Available"

    class PriceSnapshotPolicy(models.TextChoices):
        ON_SUBMIT = "ON_SUBMIT", "On Request Submission"
        ON_APPROVAL = "ON_APPROVAL", "On Reception Approval"

    hotel = models.OneToOneField(
        Hotel,
        on_delete=models.CASCADE,
        related_name="settings",
    )
    check_in_time = models.TimeField(null=True, blank=True)
    check_out_time = models.TimeField(null=True, blank=True)
    max_stay_nights = models.PositiveIntegerField(default=30)
    max_booking_lead_days = models.PositiveIntegerField(default=365)
    allow_same_day_booking = models.BooleanField(default=True)
    same_day_cutoff_time = models.TimeField(null=True, blank=True)
    post_checkout_room_status = models.CharField(
        max_length=32,
        choices=PostCheckoutStatus.choices,
        default=PostCheckoutStatus.CLEANING,
    )
    enforce_physical_room_cap = models.BooleanField(
        default=True,
        help_text="Cap sellable category inventory at active operational rooms (BR-013).",
    )
    price_snapshot_policy = models.CharField(
        max_length=32,
        choices=PriceSnapshotPolicy.choices,
        default=PriceSnapshotPolicy.ON_SUBMIT,
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "hotel_settings"
        verbose_name = "Hotel Settings"
        verbose_name_plural = "Hotel Settings"
        constraints = [
            models.CheckConstraint(
                condition=Q(max_stay_nights__gte=1),
                name="chk_hs_max_stay_pos",
            ),
            models.CheckConstraint(
                condition=Q(max_booking_lead_days__gte=1),
                name="chk_hs_lead_days_pos",
            ),
        ]

    def __str__(self) -> str:
        return f"Settings — {self.hotel.name}"
