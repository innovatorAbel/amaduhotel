# Domain Model Specification — Amadu Hotel Digital Platform (Phase 2)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DB-P2-003` |
| **Version** | `2.0.0` |
| **Date** | `2026-12-25` |

---

## 1. Domain Boundaries (Django Apps)

| App | Responsibility | Key Models |
| :--- | :--- | :--- |
| `apps.accounts` | Staff authentication & identity (existing Phase 1) | `User` |
| `apps.hotels` | Single-property configuration & policy settings | `Hotel`, `HotelSettings` |
| `apps.rooms` | Guest-facing room categories & internal physical rooms | `RoomCategory`, `RoomCategoryImage`, `Room` |
| `apps.guests` | Internal guest profiles, phone normalization & restricted ID records | `Guest`, `GuestDocument` |
| `apps.reservations` | Reservation lifecycle, locking, assignments & status history | `Reservation`, `ReservationGuest`, `RoomAssignment`, `ReservationHistory` |
| `apps.menus` | Display-only Restaurant & Room-Service digital menus | `Menu`, `MenuCategory`, `MenuItem` |
| `apps.content` | Editable website copy, gallery & verified testimonials | `PageContent`, `GalleryImage`, `Testimonial` |
| `apps.audit` | Immutable operational audit trail | `AuditLog` |

*No circular imports: `hotels` ← `rooms` ← `reservations` → `guests`; `accounts` referenced via `settings.AUTH_USER_MODEL`; `audit` has zero dependencies on business apps.*

---

## 2. Critical Service-Layer Rules

### 2.1 Phone Normalization (`apps/guests/utils.py`)
- Strip spaces, dashes, dots, and parentheses; convert leading `00` to `+`; preserve leading `+` for international E.164 numbers.
- **Never** treat `phone_normalized` as a `UNIQUE` key (shared family phones allowed) and **never** auto-merge guest records by matching name.

### 2.2 Inventory Calculation & Sweep-Line Overlap (`apps/reservations/services.py`)
- Stays use half-open intervals `[check_in_date, check_out_date)`. Adjacent stays (`out_A <= in_B`) do **not** overlap.
- Only `APPROVED` and `CHECKED_IN` consume category inventory. `PENDING`, `REJECTED`, `CANCELLED`, and `CHECKED_OUT` consume zero future inventory.
- Effective sellable capacity = count of active, non-`OUT_OF_SERVICE` physical `Room` records in the category (derived dynamically — **no duplicated stale integer column**; see `ODD-02`).
- Peak simultaneous occupancy across every night in `[check_in, check_out)` is computed via sweep-line delta events (`+1` at `max(check_in, start)`, `-1` at `min(check_out, end)`).

### 2.3 Canonical Locking Order & Bounded Deadlock Retry
1. Lock all involved `RoomCategory` rows ordered by ascending `id` (`ORDER BY id FOR UPDATE`).
2. Lock all involved `Room` rows ordered by ascending `id`.
3. Lock all involved `Reservation` rows ordered by ascending `id`.
4. Retry up to 3 times with short jitter on MySQL `OperationalError` `1213` (deadlock) or `1205` (lock-wait timeout).

### 2.4 Physical Room Assignment Rules
- `room.room_category_id == reservation.room_category_id`
- `room.is_active == True` and `room.operational_status != 'OUT_OF_SERVICE'`
- Zero overlapping `ACTIVE` `RoomAssignment` rows for the same `room_id`.
- At **check-in**, `room.operational_status` MUST be `'AVAILABLE'` (else rejected).
- When an `APPROVED` reservation edits dates → re-validate & sync `ACTIVE` `RoomAssignment` dates atomically; when `room_category_id` changes → mark existing `ACTIVE` assignment `RELEASED`.

### 2.5 Testimonial & Gallery Publication Gates
- `Testimonial`: `is_published = True` requires **both** `is_verified = True` and `permission_granted = True`.
- `GalleryImage`: `is_published = True` requires `permission_granted = True`.
