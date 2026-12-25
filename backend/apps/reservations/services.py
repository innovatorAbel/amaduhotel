"""Reservation domain services: availability sweep-line, locking order & deadlock retry.

Stays follow half-open intervals [check_in_date, check_out_date).
Adjacent stays (check_out_A <= check_in_B) do NOT overlap.
"""

from __future__ import annotations

import random
import secrets
import time
from collections import defaultdict
from collections.abc import Callable
from datetime import date

from django.db import OperationalError, transaction
from django.utils import timezone

from apps.reservations.models import Reservation, ReservationHistory, RoomAssignment
from apps.rooms.models import Room, RoomCategory

_REFERENCE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # Excludes ambiguous 0/O/1/I
_INVENTORY_CONSUMING_STATUSES = (
    Reservation.Status.APPROVED,
    Reservation.Status.CHECKED_IN,
)
_MYSQL_RETRYABLE_CODES = {1205, 1213}  # Lock wait timeout, deadlock


class ReservationConflictError(Exception):
    """Raised when an operation violates availability, status, or room conflict rules."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def generate_reference_code(year: int | None = None) -> str:
    """Generate a collision-safe random reference code AMD-YYYY-XXXXXX."""
    target_year = year or timezone.localdate().year
    for _ in range(10):
        suffix = "".join(secrets.choice(_REFERENCE_ALPHABET) for _ in range(6))
        candidate = f"AMD-{target_year}-{suffix}"
        if not Reservation.objects.filter(reference_code=candidate).exists():
            return candidate
    raise RuntimeError("Unable to generate a unique reservation reference code.")


def intervals_overlap(start_a: date, end_a: date, start_b: date, end_b: date) -> bool:
    """Return True iff half-open intervals [start_a, end_a) and [start_b, end_b) overlap."""
    return start_a < end_b and start_b < end_a


def compute_peak_occupancy(
    existing_stays: list[tuple[date, date]],
    target_start: date,
    target_end: date,
) -> int:
    """Compute maximum simultaneous rooms occupied on any night in [target_start, target_end)."""
    events: dict[date, int] = defaultdict(int)
    for stay_start, stay_end in existing_stays:
        if not intervals_overlap(stay_start, stay_end, target_start, target_end):
            continue
        clipped_start = max(stay_start, target_start)
        clipped_end = min(stay_end, target_end)
        events[clipped_start] += 1
        events[clipped_end] -= 1

    current = 0
    peak = 0
    for event_date in sorted(events):
        current += events[event_date]
        if current > peak:
            peak = current
    return peak


def run_with_deadlock_retry[T](operation: Callable[[], T], max_attempts: int = 3) -> T:
    """Execute a transactional operation with bounded retry on MySQL errors 1213/1205."""
    for attempt in range(1, max_attempts + 1):
        try:
            return operation()
        except OperationalError as exc:
            error_code = exc.args[0] if exc.args else None
            if error_code in _MYSQL_RETRYABLE_CODES and attempt < max_attempts:
                time.sleep(random.uniform(0.02, 0.08))  # noqa: S311
                continue
            raise
    raise RuntimeError("Unreachable deadlock retry state.")


def approve_reservation(reservation_id: int, actor=None, note: str = "") -> Reservation:
    """Atomically approve a PENDING reservation with ascending category row-locking."""

    def _op() -> Reservation:
        with transaction.atomic():
            # Determine category first, then lock in canonical order: category -> reservation.
            target = (
                Reservation.objects.select_related("room_category")
                .only("id", "room_category_id")
                .get(pk=reservation_id)
            )
            category = RoomCategory.objects.select_for_update().get(pk=target.room_category_id)
            reservation = Reservation.objects.select_for_update().get(pk=reservation_id)

            if reservation.status != Reservation.Status.PENDING:
                raise ReservationConflictError(
                    "INVALID_STATUS_TRANSITION",
                    f"Cannot approve reservation in status {reservation.status}.",
                )

            capacity = category.operational_room_count
            overlapping = list(
                Reservation.objects.filter(
                    room_category=category,
                    status__in=_INVENTORY_CONSUMING_STATUSES,
                    check_in_date__lt=reservation.check_out_date,
                    check_out_date__gt=reservation.check_in_date,
                )
                .exclude(pk=reservation.pk)
                .values_list("check_in_date", "check_out_date")
            )
            peak = compute_peak_occupancy(
                overlapping,
                reservation.check_in_date,
                reservation.check_out_date,
            )
            if peak >= capacity:
                raise ReservationConflictError(
                    "INSUFFICIENT_INVENTORY",
                    "No remaining inventory in this category for the selected dates.",
                )

            old_status = reservation.status
            reservation.status = Reservation.Status.APPROVED
            reservation.approved_by = actor
            reservation.approved_at = timezone.now()
            reservation.save(update_fields=["status", "approved_by", "approved_at", "updated_at"])

            ReservationHistory.objects.create(
                reservation=reservation,
                actor=actor,
                from_status=old_status,
                to_status=reservation.status,
                reason=note,
            )
            return reservation

    return run_with_deadlock_retry(_op)


def assign_room_to_reservation(
    reservation_id: int,
    room_id: int,
    actor=None,
) -> RoomAssignment:
    """Assign a conflict-free physical room using canonical lock order."""

    def _op() -> RoomAssignment:
        with transaction.atomic():
            meta = Reservation.objects.only("id", "room_category_id").get(pk=reservation_id)
            category = RoomCategory.objects.select_for_update().get(pk=meta.room_category_id)
            room = Room.objects.select_for_update().get(pk=room_id)
            reservation = Reservation.objects.select_for_update().get(pk=reservation_id)

            if reservation.status not in (
                Reservation.Status.APPROVED,
                Reservation.Status.CHECKED_IN,
            ):
                raise ReservationConflictError(
                    "INVALID_STATUS_TRANSITION",
                    "Rooms can only be assigned to APPROVED or CHECKED_IN reservations.",
                )
            if room.room_category_id != category.id:
                raise ReservationConflictError(
                    "CATEGORY_MISMATCH",
                    "Selected physical room does not belong to the reservation's category.",
                )
            if (
                not room.is_active
                or room.operational_status == Room.OperationalStatus.OUT_OF_SERVICE
            ):
                raise ReservationConflictError(
                    "ROOM_UNAVAILABLE",
                    "Selected physical room is inactive or out of service.",
                )

            conflict_exists = (
                RoomAssignment.objects.filter(
                    room=room,
                    status=RoomAssignment.AssignmentStatus.ACTIVE,
                    start_date__lt=reservation.check_out_date,
                    end_date__gt=reservation.check_in_date,
                )
                .exclude(reservation=reservation)
                .exists()
            )
            if conflict_exists:
                raise ReservationConflictError(
                    "ROOM_CONFLICT",
                    "Selected physical room has an overlapping active assignment.",
                )

            RoomAssignment.objects.filter(
                reservation=reservation,
                status=RoomAssignment.AssignmentStatus.ACTIVE,
            ).update(
                status=RoomAssignment.AssignmentStatus.RELEASED,
                released_at=timezone.now(),
            )

            return RoomAssignment.objects.create(
                reservation=reservation,
                room=room,
                start_date=reservation.check_in_date,
                end_date=reservation.check_out_date,
                status=RoomAssignment.AssignmentStatus.ACTIVE,
                assigned_by=actor,
            )

    return run_with_deadlock_retry(_op)
