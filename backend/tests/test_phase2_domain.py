"""Phase 2 domain logic and schema-integrity unit tests (no SQLite substitution)."""

from datetime import date
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import models
from django.test import SimpleTestCase

from apps.content.models import GalleryImage, Testimonial
from apps.guests.models import Guest, GuestDocument
from apps.guests.utils import normalize_phone_number
from apps.menus.models import Menu, MenuItem
from apps.reservations.models import Reservation, RoomAssignment
from apps.reservations.services import (
    compute_peak_occupancy,
    intervals_overlap,
)
from apps.rooms.models import Room, RoomCategory


class PhoneNormalizationTests(SimpleTestCase):
    def test_international_formats_normalize_consistently(self) -> None:
        self.assertEqual(normalize_phone_number("+251 91 123-4567"), "+251911234567")
        self.assertEqual(normalize_phone_number("00251 (91) 123.4567"), "+251911234567")
        self.assertEqual(normalize_phone_number("0911-234-567"), "0911234567")

    def test_phone_normalized_is_non_unique_for_shared_family_phones(self) -> None:
        field = Guest._meta.get_field("phone_normalized")
        self.assertFalse(field.unique)
        self.assertTrue(field.db_index)


class ReservationIntervalAndSweepLineTests(SimpleTestCase):
    def test_adjacent_stays_do_not_overlap(self) -> None:
        self.assertFalse(
            intervals_overlap(
                date(2026, 5, 1), date(2026, 5, 3), date(2026, 5, 3), date(2026, 5, 5)
            )
        )

    def test_overlapping_stays_detected(self) -> None:
        self.assertTrue(
            intervals_overlap(
                date(2026, 5, 1), date(2026, 5, 4), date(2026, 5, 3), date(2026, 5, 5)
            )
        )

    def test_sweep_line_counts_concurrent_nights_not_raw_rows(self) -> None:
        # Two back-to-back stays inside [May 1, May 5) only occupy peak=1 room at once.
        stays = [
            (date(2026, 5, 1), date(2026, 5, 3)),
            (date(2026, 5, 3), date(2026, 5, 5)),
        ]
        self.assertEqual(compute_peak_occupancy(stays, date(2026, 5, 1), date(2026, 5, 5)), 1)

    def test_sweep_line_detects_overlapping_peak(self) -> None:
        stays = [
            (date(2026, 5, 1), date(2026, 5, 4)),
            (date(2026, 5, 2), date(2026, 5, 5)),
            (date(2026, 5, 3), date(2026, 5, 4)),
        ]
        self.assertEqual(compute_peak_occupancy(stays, date(2026, 5, 1), date(2026, 5, 5)), 3)


class ContentPermissionGateTests(SimpleTestCase):
    def test_testimonial_requires_both_verified_and_permission(self) -> None:
        t = Testimonial(
            guest_name="A",
            quote="Q",
            is_published=True,
            is_verified=True,
            permission_granted=False,
        )
        with self.assertRaises(ValidationError):
            t.clean()
        t2 = Testimonial(
            guest_name="A",
            quote="Q",
            is_published=True,
            is_verified=False,
            permission_granted=True,
        )
        with self.assertRaises(ValidationError):
            t2.clean()
        t3 = Testimonial(
            guest_name="A",
            quote="Q",
            is_published=True,
            is_verified=True,
            permission_granted=True,
        )
        t3.clean()  # No error

    def test_gallery_image_requires_permission_to_publish(self) -> None:
        g = GalleryImage(image="gallery/a.jpg", is_published=True, permission_granted=False)
        with self.assertRaises(ValidationError):
            g.clean()
        g2 = GalleryImage(image="gallery/a.jpg", is_published=True, permission_granted=True)
        g2.clean()  # No error


class SchemaIntegrityTests(SimpleTestCase):
    def test_monetary_fields_use_decimal_not_float(self) -> None:
        self.assertIsInstance(RoomCategory._meta.get_field("base_price"), models.DecimalField)
        self.assertIsInstance(Reservation._meta.get_field("price_snapshot"), models.DecimalField)
        self.assertIsInstance(MenuItem._meta.get_field("price"), models.DecimalField)
        self.assertEqual(RoomCategory._meta.get_field("base_price").decimal_places, 2)
        self.assertEqual(Decimal("100.00").as_tuple().exponent, -2)

    def test_historical_fks_use_protect(self) -> None:
        self.assertEqual(
            Reservation._meta.get_field("guest").remote_field.on_delete, models.PROTECT
        )
        self.assertEqual(
            Reservation._meta.get_field("room_category").remote_field.on_delete, models.PROTECT
        )
        self.assertEqual(
            Room._meta.get_field("room_category").remote_field.on_delete, models.PROTECT
        )
        self.assertEqual(
            RoomAssignment._meta.get_field("room").remote_field.on_delete, models.PROTECT
        )
        self.assertEqual(
            GuestDocument._meta.get_field("guest").remote_field.on_delete, models.PROTECT
        )

    def test_approved_status_and_menu_type_enums(self) -> None:
        self.assertEqual(
            {c[0] for c in Reservation.Status.choices},
            {"PENDING", "APPROVED", "REJECTED", "CANCELLED", "CHECKED_IN", "CHECKED_OUT"},
        )
        self.assertEqual(
            {c[0] for c in Menu.MenuType.choices},
            {"RESTAURANT", "ROOM_SERVICE"},
        )
