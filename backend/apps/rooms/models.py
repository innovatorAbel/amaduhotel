"""Room category and physical room models.

RoomCategory is what guests request publicly.
Room is the physical accommodation assigned internally by reception.
Category sellable inventory is derived from active, non-OUT_OF_SERVICE physical rooms
(see docs/database/OPEN_DATABASE_DECISIONS.md ODD-02).
"""

from decimal import Decimal

from django.db import models
from django.db.models import F, Q


class RoomCategory(models.Model):
    """Guest-facing room category definition."""

    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)
    description = models.TextField(blank=True, default="")
    base_capacity = models.PositiveIntegerField(default=1)
    max_occupancy = models.PositiveIntegerField(default=2)
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3)
    featured_image = models.CharField(max_length=255, blank=True, default="")
    is_published = models.BooleanField(default=True, db_index=True)
    display_order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "room_categories"
        verbose_name = "Room Category"
        verbose_name_plural = "Room Categories"
        ordering = ("display_order", "name")
        constraints = [
            models.CheckConstraint(
                condition=Q(base_capacity__gte=1),
                name="chk_rc_base_cap_pos",
            ),
            models.CheckConstraint(
                condition=Q(max_occupancy__gte=F("base_capacity")),
                name="chk_rc_max_gte_base",
            ),
            models.CheckConstraint(
                condition=Q(base_price__gte=Decimal("0.00")),
                name="chk_rc_base_price_gte_0",
            ),
        ]

    def __str__(self) -> str:
        return self.name

    @property
    def operational_room_count(self) -> int:
        """Derived inventory: active physical rooms not OUT_OF_SERVICE."""
        return (
            self.rooms.filter(is_active=True)
            .exclude(operational_status=Room.OperationalStatus.OUT_OF_SERVICE)
            .count()
        )


class RoomCategoryImage(models.Model):
    """Ordered gallery image attached to a room category."""

    room_category = models.ForeignKey(
        RoomCategory,
        on_delete=models.CASCADE,
        related_name="images",
    )
    image = models.CharField(max_length=255)
    alt_text = models.CharField(max_length=200, blank=True, default="")
    is_primary = models.BooleanField(default=False)
    display_order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "room_category_images"
        verbose_name = "Room Category Image"
        verbose_name_plural = "Room Category Images"
        ordering = ("display_order", "id")

    def __str__(self) -> str:
        return f"{self.room_category.name} — Image {self.pk}"


class Room(models.Model):
    """Physical hotel room assigned internally by reception (never exposed publicly)."""

    class OperationalStatus(models.TextChoices):
        AVAILABLE = "AVAILABLE", "Available"
        OCCUPIED = "OCCUPIED", "Occupied"
        CLEANING = "CLEANING", "Cleaning"
        MAINTENANCE = "MAINTENANCE", "Maintenance"
        OUT_OF_SERVICE = "OUT_OF_SERVICE", "Out of Service"

    room_category = models.ForeignKey(
        RoomCategory,
        on_delete=models.PROTECT,
        related_name="rooms",
    )
    room_number = models.CharField(max_length=32, unique=True)
    floor_label = models.CharField(max_length=64, blank=True, default="")
    operational_status = models.CharField(
        max_length=32,
        choices=OperationalStatus.choices,
        default=OperationalStatus.AVAILABLE,
        db_index=True,
    )
    is_active = models.BooleanField(default=True, db_index=True)
    internal_notes = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "rooms"
        verbose_name = "Physical Room"
        verbose_name_plural = "Physical Rooms"
        ordering = ("room_number",)
        indexes = [
            models.Index(
                fields=["room_category", "is_active", "operational_status"],
                name="idx_room_cat_active_status",
            ),
        ]

    def __str__(self) -> str:
        return f"Room {self.room_number} ({self.room_category.name})"
