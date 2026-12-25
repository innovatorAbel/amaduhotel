# Database Design — MySQL (InnoDB)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DB-001` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` (No Django models or migrations created yet) |
| **DBMS / Engine** | **MySQL 8.0.11+** (or **MariaDB 10.6+**, **InnoDB**, `utf8mb4` / `utf8mb4_unicode_ci`). *MySQL 5.7 unsupported by Django 5.2 LTS.* |

---

## 1. Design Principles

1. **ACID & Transactional Safety:** Every table uses **InnoDB**. MyISAM is strictly forbidden.
2. **Normalized Core Schema:** Eliminates redundancy across rooms, categories, guests, reservations, menus, and content while keeping read queries simple.
3. **Referential Integrity:** Foreign keys enforced at the database layer using `RESTRICT` / `PROTECT` on operational/historical parents so active reservations or room history cannot be accidentally cascaded away.
4. **Strict Separation of Concerns:**
   - `room_categories` stores category-level `inventory_count`.
   - `physical_rooms` stores individual room numbers and operational statuses.
   - `room_assignments` links an `APPROVED`/`CHECKED_IN` reservation to a physical room for a date range, preserving reassignment history.
5. **Auditability & Soft Archival:** Financial/reservation records, status transitions, and `audit_logs` are never hard-deleted via application workflows.

---

## 2. Table Inventory & Requirement Mapping

| # | Table Name | Domain App | Related FRs | Deletion / Archival Policy |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `roles` | `accounts` | `FR-042`–`FR-044` | Static seeded lookup (`ADMIN`, `RECEPTIONIST`); never deleted |
| 2 | `staff_users` | `accounts` | `FR-041`–`FR-044` | Soft deactivate (`is_active = FALSE`); never hard-deleted |
| 3 | `room_categories` | `rooms` | `FR-004`, `FR-009`–`FR-011` | Soft deactivate (`is_active = FALSE`); `PROTECT` FK |
| 4 | `room_category_images` | `rooms` | `FR-004`, `FR-012` | Hard delete image row + cleanup file on Admin removal |
| 5 | `physical_rooms` | `rooms` | `FR-013`–`FR-016` | Soft deactivate (`is_active = FALSE`); blocked if active assignment |
| 6 | `guests` | `reservations` | `FR-017`, `FR-022`, `FR-031` | Retain permanently (anonymize only upon verified legal request) |
| 7 | `reservations` | `reservations` | `FR-017`–`FR-030` | Never hard-deleted; transition to `CANCELLED` or `REJECTED` |
| 8 | `room_assignments` | `reservations` | `FR-025`–`FR-027` | Never hard-deleted; mark `RELEASED` or `COMPLETED` on change/checkout |
| 9 | `reservation_status_history` | `reservations` | `FR-028` | Append-only immutable log |
| 10 | `menu_categories` | `menus` | `FR-033`–`FR-035` | Soft deactivate (`is_active = FALSE`); `PROTECT` FK if items exist |
| 11 | `menu_items` | `menus` | `FR-033`–`FR-035` | Toggle `is_available` / `is_visible`; hard delete allowed if unused |
| 12 | `hotel_content` | `content` | `FR-001`, `FR-002`, `FR-007`, `FR-037` | Singleton display content row (`id = 1`); never deleted |
| 13 | `hotel_settings` | `content` | `FR-018`, `FR-021`, `FR-027`, `BR-013`–`BR-018` | Singleton operational settings row (`id = 1`); never deleted |
| 14 | `facilities` | `content` | `FR-003`, `FR-038` | Soft deactivate (`is_active = FALSE`) |
| 15 | `testimonials` | `content` | `FR-005`, `FR-039` | Soft deactivate (`is_active = FALSE`) |
| 16 | `gallery_images` | `content` | `FR-006`, `FR-040` | Soft deactivate or Admin delete with file cleanup |
| 17 | `audit_logs` | `audit` | `FR-045` | Append-only immutable log (`has_change/delete_permission = False`) |

---

## 3. Indexing Strategy

Indexes are tailored to the exact hot queries in Public, Reception, and Admin interfaces:

| Table | Index Columns | Type | Query Served |
| :--- | :--- | :--- | :--- |
| `reservations` | `(reference_code)` | `UNIQUE` | Exact lookup by reference (`AMD-YYYY-XXXXXX`) |
| `reservations` | `(room_category_id, status, check_in_date, check_out_date)` | Composite | **Critical availability check** during approval & search |
| `reservations` | `(status, check_in_date)` | Composite | Pending queue & Today's Arrivals dashboard |
| `reservations` | `(status, check_out_date)` | Composite | Today's Departures & current occupancy dashboard |
| `reservations` | `(guest_id, created_at)` | Composite | Guest reservation history |
| `room_assignments` | `(physical_room_id, assignment_status, check_in_date, check_out_date)` | Composite | **Critical conflict check** preventing double room assignment |
| `room_assignments` | `(reservation_id, assignment_status)` | Composite | Lookup current active assignment for a reservation |
| `physical_rooms` | `(room_number)` | `UNIQUE` | Unique room identifier |
| `physical_rooms` | `(room_category_id, is_active, operational_status)` | Composite | Available room dropdown & reconciliation |
| `room_categories` | `(slug)` | `UNIQUE` | Public room detail URL |
| `guests` | `(email)`, `(phone)` | Non-unique | Reception guest directory search |
| `menu_categories` | `(menu_type, is_active, display_order)` | Composite | Public Restaurant / Room-Service menu render |
| `menu_items` | `(menu_category_id, is_visible, is_available, display_order)` | Composite | Menu item rendering |
| `testimonials` | `(is_active, is_verified, permission_granted, display_order)` | Composite | Public verified testimonial query |
| `audit_logs` | `(entity_type, entity_id, created_at)` | Composite | Entity audit timeline |
| `audit_logs` | `(actor_id, created_at)` | Composite | Staff activity review |

---

## 4. Concurrency Control & Transaction Boundaries

MySQL InnoDB does **not** have PostgreSQL exclusion constraints (`EXCLUDE USING gist`). Therefore, concurrency safety is guaranteed using **strict transactional row-level locking**:

### 4.1 Approving a Reservation (or Creating Manual `APPROVED`)
```sql
-- Inside Django transaction.atomic() (READ COMMITTED / REPEATABLE READ)
SELECT id, inventory_count
FROM room_categories
WHERE id = %s
FOR UPDATE;

SELECT id, status, check_in_date, check_out_date
FROM reservations
WHERE id = %s
FOR UPDATE;

-- Evaluate peak occupancy across EVERY single night in [check_in_date, check_out_date)
-- by counting reservations WHERE room_category_id = %s
--   AND status IN ('APPROVED', 'CHECKED_IN')
--   AND check_in_date < :new_check_out
--   AND check_out_date > :new_check_in
-- Compute maximum simultaneous rooms occupied on any night in range (sweep-line / per-night count).
-- If max_occupied_on_any_night >= inventory_count (or operational cap per BR-013): ROLLBACK -> HTTP 409.
```
*Why sweep-line / per-night check matters:* Simply counting overlapping rows can over-count non-overlapping stays! For example, Stay A `[Mon, Tue)` and Stay B `[Tue, Wed)` do **not** overlap each other, yet both overlap `[Mon, Wed)`. The backend service MUST compute peak concurrent occupancy per night (e.g., checking each distinct boundary date in Python inside the lock).

### 4.2 Assigning / Reassigning a Physical Room
```sql
-- Acquire locks in canonical order: room_categories -> physical_rooms (asc id) -> reservations
SELECT id FROM room_categories WHERE id = %s FOR UPDATE;
SELECT id, room_category_id, is_active, operational_status FROM physical_rooms WHERE id = %s FOR UPDATE;
SELECT id, status, check_in_date, check_out_date FROM reservations WHERE id = %s FOR UPDATE;

-- Verify:
--   1. physical_room.room_category_id == reservation.room_category_id
--   2. physical_room.is_active == TRUE and operational_status != 'OUT_OF_SERVICE'
--   3. ZERO rows in room_assignments WHERE physical_room_id = %s
--        AND assignment_status = 'ACTIVE'
--        AND reservation_id != %s
--        AND check_in_date < :res_out
--        AND check_out_date > :res_in
-- If conflict exists: ROLLBACK -> HTTP 409 ROOM_CONFLICT.
-- Otherwise release any prior ACTIVE assignment for this reservation and insert new ACTIVE assignment.
```

### 4.3 Editing an `APPROVED` Reservation (Dates / Category) — `CRIT-01` & `CRIT-02`
```sql
-- Inside Django transaction.atomic(), wrapped in bounded retry (max 3 attempts on MySQL 1213/1205)
-- 1. Lock ALL involved room_categories in STRICT ASCENDING id order (prevents AB-BA deadlocks!)
SELECT id, inventory_count
FROM room_categories
WHERE id IN (:old_cat_id, :new_cat_id)
ORDER BY id
FOR UPDATE;

-- 2. Lock currently assigned physical_room (if any) in ascending id order
SELECT id, room_category_id, is_active, operational_status
FROM physical_rooms
WHERE id = :assigned_room_id
ORDER BY id
FOR UPDATE;

-- 3. Lock the reservation row
SELECT id, status, room_category_id, check_in_date, check_out_date
FROM reservations
WHERE id = %s
FOR UPDATE;

-- 4. Re-validate peak occupancy per night on target room_category_id for [new_check_in, new_check_out),
--    excluding this reservation's own current row.
-- 5a. If room_category_id CHANGED:
--       mark any ACTIVE room_assignment as RELEASED (released_at = NOW()),
--       optionally refresh unit_price_snapshot per BR-017 confirmation.
-- 5b. If room_category_id UNCHANGED and dates CHANGED and an ACTIVE room_assignment exists:
--       verify zero overlapping ACTIVE assignments for that physical_room (excluding this reservation),
--       then atomically UPDATE room_assignments SET check_in_date = :new_in, check_out_date = :new_out.
-- 6. Insert reservation_status_history + audit_logs; COMMIT.
```

### 4.4 Physical Room Status / Deactivation Lock Note (`BR-013`)
If `hotel_settings.enforce_physical_room_cap` is enabled (`BR-013`), Admin/Reception operations that deactivate a physical room, change its `room_category_id`, or transition `operational_status` into/out of `OUT_OF_SERVICE`/`MAINTENANCE` must acquire the parent `room_categories` row lock(s) in ascending `id` order first before modifying `physical_rooms`.

---

## 5. Unique Constraints & Integrity Notes

- `roles.code` — `UNIQUE` (`ADMIN`, `RECEPTIONIST`).
- `staff_users.username` and `staff_users.email` — `UNIQUE`.
- `room_categories.slug` and `room_categories.name` — `UNIQUE`.
- `physical_rooms.room_number` — `UNIQUE`.
- `reservations.reference_code` — `UNIQUE` (random uppercase alphanumeric `AMD-YYYY-XXXXXX`, excluding ambiguous `0/O/1/I`, generated with collision-retry loop).
- `menu_categories` — `UNIQUE (menu_type, name)`.
- `room_category_images` — Service-layer invariant enforcing **at most one `is_primary = TRUE`** per `room_category_id`.
- `CHECK (check_out_date > check_in_date)` on `reservations` and `room_assignments` (supported in MySQL 8.0.16+; also enforced in Django service layer for MariaDB compatibility).
- `CHECK (inventory_count >= 0)` on `room_categories`.
- `CHECK (base_price >= 0)` on `room_categories` and `CHECK (price >= 0)` on `menu_items`.
- `CHECK (adults >= 1 AND children >= 0)` on `reservations`.
- **Single Active Room Assignment Constraint:** Application-level transaction ensures at most one `ACTIVE` row per `reservation_id` (optionally supported via a generated nullable column `active_reservation_id` with a `UNIQUE` index in MySQL 8.0).
