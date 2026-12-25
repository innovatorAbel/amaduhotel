"""Real MySQL InnoDB integration & multi-threaded concurrency tests (M2.9).

Run once local MySQL 8.4 (port 3307) and backend/.env are configured:
    python manage.py test tests.test_mysql_integration --verbosity=2

These tests use TransactionTestCase with separate DB connections and MUST run on
MySQL InnoDB — never SQLite.
"""

from datetime import date
from decimal import Decimal
from threading import Barrier, Thread
from unittest.mock import patch

from django.db import IntegrityError, OperationalError, close_old_connections, connection
from django.db.models import ProtectedError
from django.test import TransactionTestCase

from apps.guests.models import Guest
from apps.reservations.models import Reservation, RoomAssignment
from apps.reservations.services import (
    ReservationConflictError,
    approve_reservation,
    assign_room_to_reservation,
    generate_reference_code,
    run_with_deadlock_retry,
)
from apps.rooms.models import Room, RoomCategory


class MySQLIntegrityAndConcurrencyTests(TransactionTestCase):
    def setUp(self) -> None:
        self.assertEqual(
            connection.vendor,
            "mysql",
            "Integration & concurrency tests require real MySQL InnoDB.",
        )
        self.category = RoomCategory.objects.create(
            name="Deluxe Test Suite",
            slug="deluxe-test-suite",
            base_capacity=1,
            max_occupancy=2,
            base_price=Decimal("100.00"),
            currency="USD",
        )
        self.room = Room.objects.create(
            room_category=self.category,
            room_number="T101",
            operational_status=Room.OperationalStatus.AVAILABLE,
        )

    def _make_guest(self, name: str, phone: str = "+251 91 000-0001") -> Guest:
        return Guest.objects.create(full_name=name, phone_raw=phone)

    def _make_reservation(
        self,
        guest: Guest,
        check_in: date,
        check_out: date,
        status: str = Reservation.Status.PENDING,
    ) -> Reservation:
        return Reservation.objects.create(
            reference_code=generate_reference_code(2026),
            guest=guest,
            room_category=self.category,
            check_in_date=check_in,
            check_out_date=check_out,
            number_of_guests=1,
            status=status,
            price_snapshot=self.category.base_price,
            currency_snapshot=self.category.currency,
        )

    def test_shared_phone_and_no_auto_merge_by_name(self) -> None:
        g1 = self._make_guest("Same Name", "+251 91 555-1111")
        g2 = self._make_guest("Same Name", "00251 (91) 555.1111")
        self.assertNotEqual(g1.pk, g2.pk)
        self.assertEqual(g1.phone_normalized, g2.phone_normalized)
        self.assertEqual(Guest.objects.filter(phone_normalized=g1.phone_normalized).count(), 2)

    def test_db_check_constraint_rejects_invalid_dates(self) -> None:
        g = self._make_guest("Date Test")
        with self.assertRaises(IntegrityError):
            self._make_reservation(g, date(2026, 6, 5), date(2026, 6, 5))

    def test_historical_fk_protect_blocks_delete(self) -> None:
        g = self._make_guest("Protected Guest")
        self._make_reservation(g, date(2026, 6, 1), date(2026, 6, 3))
        with self.assertRaises(ProtectedError):
            g.delete()

    def test_price_snapshot_remains_stable_after_rate_change(self) -> None:
        g = self._make_guest("Price Snapshot")
        res = self._make_reservation(g, date(2026, 6, 1), date(2026, 6, 3))
        self.category.base_price = Decimal("250.00")
        self.category.save(update_fields=["base_price"])
        res.refresh_from_db()
        self.assertEqual(res.price_snapshot, Decimal("100.00"))

    def test_adjacent_stays_both_approve_for_single_room(self) -> None:
        g1 = self._make_guest("Guest One", "+251911000001")
        g2 = self._make_guest("Guest Two", "+251911000002")
        r1 = self._make_reservation(g1, date(2026, 7, 1), date(2026, 7, 3))
        r2 = self._make_reservation(g2, date(2026, 7, 3), date(2026, 7, 5))
        approve_reservation(r1.pk)
        approve_reservation(r2.pk)
        self.assertEqual(Reservation.objects.filter(status=Reservation.Status.APPROVED).count(), 2)

    def test_concurrent_approvals_prevent_overbooking(self) -> None:
        g1 = self._make_guest("Concurrent A", "+251911100001")
        g2 = self._make_guest("Concurrent B", "+251911100002")
        r1 = self._make_reservation(g1, date(2026, 8, 1), date(2026, 8, 4))
        r2 = self._make_reservation(g2, date(2026, 8, 2), date(2026, 8, 5))

        barrier = Barrier(2)
        results: list[str] = []

        def worker(res_id: int) -> None:
            close_old_connections()
            try:
                barrier.wait(timeout=5)
                approve_reservation(res_id)
                results.append("APPROVED")
            except ReservationConflictError as exc:
                results.append(exc.code)
            finally:
                close_old_connections()

        t1 = Thread(target=worker, args=(r1.pk,))
        t2 = Thread(target=worker, args=(r2.pk,))
        t1.start()
        t2.start()
        t1.join(timeout=15)
        t2.join(timeout=15)

        self.assertCountEqual(results, ["APPROVED", "INSUFFICIENT_INVENTORY"])
        self.assertEqual(Reservation.objects.filter(status=Reservation.Status.APPROVED).count(), 1)

    def test_concurrent_room_assignments_prevent_double_assign(self) -> None:
        # Add a second room so both reservations can be APPROVED, then race for room T101.
        Room.objects.create(
            room_category=self.category,
            room_number="T102",
            operational_status=Room.OperationalStatus.AVAILABLE,
        )
        g1 = self._make_guest("Assign A", "+251911200001")
        g2 = self._make_guest("Assign B", "+251911200002")
        r1 = self._make_reservation(
            g1, date(2026, 9, 1), date(2026, 9, 4), status=Reservation.Status.APPROVED
        )
        r2 = self._make_reservation(
            g2, date(2026, 9, 2), date(2026, 9, 5), status=Reservation.Status.APPROVED
        )

        barrier = Barrier(2)
        results: list[str] = []

        def worker(res_id: int) -> None:
            close_old_connections()
            try:
                barrier.wait(timeout=5)
                assign_room_to_reservation(res_id, self.room.pk)
                results.append("ASSIGNED")
            except ReservationConflictError as exc:
                results.append(exc.code)
            finally:
                close_old_connections()

        t1 = Thread(target=worker, args=(r1.pk,))
        t2 = Thread(target=worker, args=(r2.pk,))
        t1.start()
        t2.start()
        t1.join(timeout=15)
        t2.join(timeout=15)

        self.assertCountEqual(results, ["ASSIGNED", "ROOM_CONFLICT"])
        self.assertEqual(
            RoomAssignment.objects.filter(
                room=self.room, status=RoomAssignment.AssignmentStatus.ACTIVE
            ).count(),
            1,
        )

    def test_deadlock_and_lock_timeout_bounded_retry(self) -> None:
        attempts = 0

        def flaky_deadlock() -> str:
            nonlocal attempts
            attempts += 1
            if attempts < 3:
                raise OperationalError(1213, "Deadlock found")
            return "RECOVERED"

        with patch("apps.reservations.services.time.sleep"):
            self.assertEqual(run_with_deadlock_retry(flaky_deadlock, max_attempts=3), "RECOVERED")
        self.assertEqual(attempts, 3)

        always_timeout = 0

        def failing_timeout() -> None:
            nonlocal always_timeout
            always_timeout += 1
            raise OperationalError(1205, "Lock wait timeout exceeded")

        with patch("apps.reservations.services.time.sleep"), self.assertRaises(OperationalError):
            run_with_deadlock_retry(failing_timeout, max_attempts=3)
        self.assertEqual(always_timeout, 3)
