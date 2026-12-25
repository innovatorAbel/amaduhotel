"""Reservation, multi-guest link, room assignment, and immutable history models."""

from decimal import Decimal

from django.conf import settings
from django.db import models
from django.db.models import F, Q

from apps.guests.models import Guest
from apps.rooms.models import Room, RoomCategory


class Reservation(models.Model):
    """Category-level reservation request and lifecycle record."""

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"
        CANCELLED = "CANCELLED", "Cancelled"
        CHECKED_IN = "CHECKED_IN", "Checked In"
        CHECKED_OUT = "CHECKED_OUT", "Checked Out"

    class SourceChannel(models.TextChoices):
        WEBSITE = "WEBSITE", "Website"
        WALK_IN = "WALK_IN", "Walk-In"
        PHONE = "PHONE", "Phone"
        EMAIL = "EMAIL", "Email"
        OTHER = "OTHER", "Other"

    reference_code = models.CharField(max_length=32, unique=True)
    guest = models.ForeignKey(
        Guest,
        on_delete=models.PROTECT,
        related_name="reservations",
    )
    room_category = models.ForeignKey(
        RoomCategory,
        on_delete=models.PROTECT,
        related_name="reservations",
    )
    check_in_date = models.DateField(db_index=True)
    check_out_date = models.DateField()
    number_of_guests = models.PositiveIntegerField(default=1)
    status = models.CharField(
        max_length=32,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )
    price_snapshot = models.DecimalField(max_digits=10, decimal_places=2)
    currency_snapshot = models.CharField(max_length=3)
    special_requests = models.TextField(blank=True, default="")
    source_channel = models.CharField(
        max_length=32,
        choices=SourceChannel.choices,
        default=SourceChannel.WEBSITE,
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_reservations",
    )
    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="approved_reservations",
    )
    approved_at = models.DateTimeField(null=True, blank=True)
    rejected_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="rejected_reservations",
    )
    cancelled_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="cancelled_reservations",
    )
    cancelled_at = models.DateTimeField(null=True, blank=True)
    cancellation_reason = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "reservations"
        verbose_name = "Reservation"
        verbose_name_plural = "Reservations"
        ordering = ("-created_at",)
        indexes = [
            models.Index(
                fields=["room_category", "status", "check_in_date", "check_out_date"],
                name="idx_res_cat_status_dates",
            ),
            models.Index(fields=["status", "check_in_date"], name="idx_res_status_checkin"),
            models.Index(fields=["status", "check_out_date"], name="idx_res_status_checkout"),
            models.Index(fields=["guest", "created_at"], name="idx_res_guest_created"),
        ]
        constraints = [
            models.CheckConstraint(
                condition=Q(check_out_date__gt=F("check_in_date")),
                name="chk_res_checkout_after_checkin",
            ),
            models.CheckConstraint(
                condition=Q(number_of_guests__gte=1),
                name="chk_res_guests_gte_1",
            ),
            models.CheckConstraint(
                condition=Q(price_snapshot__gte=Decimal("0.00")),
                name="chk_res_price_gte_0",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.reference_code} ({self.status})"


class ReservationGuest(models.Model):
    """Associates one or more guests with a reservation."""

    reservation = models.ForeignKey(
        Reservation,
        on_delete=models.PROTECT,
        related_name="reservation_guests",
    )
    guest = models.ForeignKey(
        Guest,
        on_delete=models.PROTECT,
        related_name="reservation_links",
    )
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "reservation_guests"
        verbose_name = "Reservation Guest"
        verbose_name_plural = "Reservation Guests"
        constraints = [
            models.UniqueConstraint(
                fields=["reservation", "guest"],
                name="uq_resguest_res_guest",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.reservation.reference_code} — {self.guest.full_name}"


class RoomAssignment(models.Model):
    """Physical room assignment for a reservation (history preserved)."""

    class AssignmentStatus(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        RELEASED = "RELEASED", "Released"
        COMPLETED = "COMPLETED", "Completed"

    reservation = models.ForeignKey(
        Reservation,
        on_delete=models.PROTECT,
        related_name="room_assignments",
    )
    room = models.ForeignKey(
        Room,
        on_delete=models.PROTECT,
        related_name="assignments",
    )
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(
        max_length=32,
        choices=AssignmentStatus.choices,
        default=AssignmentStatus.ACTIVE,
        db_index=True,
    )
    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_rooms",
    )
    assigned_at = models.DateTimeField(auto_now_add=True)
    released_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "room_assignments"
        verbose_name = "Room Assignment"
        verbose_name_plural = "Room Assignments"
        indexes = [
            models.Index(
                fields=["room", "status", "start_date", "end_date"],
                name="idx_assign_room_status_dates",
            ),
            models.Index(fields=["reservation", "status"], name="idx_assign_res_status"),
        ]
        constraints = [
            models.CheckConstraint(
                condition=Q(end_date__gt=F("start_date")),
                name="chk_ra_end_after_start",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.reservation.reference_code} -> Room {self.room.room_number} ({self.status})"


class ReservationHistory(models.Model):
    """Append-only chronological history of reservation transitions."""

    reservation = models.ForeignKey(
        Reservation,
        on_delete=models.PROTECT,
        related_name="history",
    )
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reservation_history_entries",
    )
    from_status = models.CharField(max_length=32, blank=True, default="")
    to_status = models.CharField(max_length=32)
    reason = models.TextField(blank=True, default="")
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "reservation_history"
        verbose_name = "Reservation History Entry"
        verbose_name_plural = "Reservation History"
        ordering = ("created_at", "id")
        indexes = [
            models.Index(
                fields=["reservation", "created_at"],
                name="idx_reshist_res_created",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.reservation.reference_code}: {self.from_status or 'NEW'} -> {self.to_status}"
