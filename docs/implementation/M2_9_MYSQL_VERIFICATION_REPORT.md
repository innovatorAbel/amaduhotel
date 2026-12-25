# M2.9 — MySQL Integration & Database Verification Report

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-IMP-M29-001` |
| **Date** | `2026-12-25` |
| **Project** | Amadu Hotel Digital Platform V1 |
| **Phase 2 Closure Verdict** | **`CLOSED — VERIFIED ON MYSQL 8.4.13 (INNODB / UTF8MB4)`** |

---

## 1. Environment & Connection Verification

| Check | Result | Evidence |
| :--- | :---: | :--- |
| **`backend/.env`** | **PASS** | Exists and confirmed **git-ignored** (`.gitignore:5:.env`). Zero secrets printed. |
| **Database Vendor** | **PASS** | `connection.vendor == 'mysql'` (no SQLite fallback) |
| **MySQL Server Version** | **PASS** | `8.4.13` (`MySQL84` on `127.0.0.1:3307`) |
| **Database Selected** | **PASS** | `amadu_hotel_dev` |
| **Engine / Charset / Collation** | **PASS** | `InnoDB` / `utf8mb4` / `utf8mb4_unicode_ci` |
| **Isolated Test Database** | **PASS** | `test_amadu_hotel_dev` (created & destroyed cleanly; `amadu_hotel_dev` untouched) |

---

## 2. Migration Verification

- **`makemigrations --check --dry-run`:** `No changes detected`.
- **`manage.py migrate --noinput`:** **All 26 migrations applied cleanly** (zero fake migrations, zero errors).
- **Domain app migrations confirmed `[X]`:**
  - `accounts.0001_initial`
  - `hotels.0001_initial`
  - `rooms.0001_initial`
  - `guests.0001_initial`
  - `reservations.0001_initial`
  - `menus.0001_initial`
  - `content.0001_initial`
  - `audit.0001_initial`

---

## 3. Actual MySQL `information_schema` Verification

- **Domain & Auth Tables:** **`21` tables** — **100% `InnoDB` / `utf8mb4_unicode_ci`** (`audit_logs`, `gallery_images`, `guest_documents`, `guests`, `hotel_settings`, `hotels`, `menu_categories`, `menu_items`, `menus`, `page_contents`, `reservation_guests`, `reservation_history`, `reservations`, `room_assignments`, `room_categories`, `room_category_images`, `rooms`, `staff_users`, `staff_users_groups`, `staff_users_user_permissions`, `testimonials`).
- **Constraints Verified (`54` total):**
  - **Foreign Keys:** **`25`**
  - **`CHECK` Constraints:** **`15`** (including `chk_res_checkout_after_checkin`, `chk_res_guests_gte_1`, `chk_res_price_gte_0`, `chk_ra_end_after_start`, `chk_rc_base_cap_pos`, `chk_rc_max_gte_base`, `chk_rc_base_price_gte_0`, `chk_mi_price_gte_0`, `chk_hs_max_stay_pos`, `chk_hs_lead_days_pos`)
  - **`UNIQUE` Constraints:** **`14`** (including `staff_users.email`, `staff_users.username`, `room_categories.name/slug`, `rooms.room_number`, `reservations.reference_code`, `uq_resguest_res_guest`, `uq_menucat_menu_name`, `uq_pagecontent_page_section`, `menus.menu_type`, `hotels.slug`, `hotel_settings.hotel_id`)

---

## 4. Quality & Test Suite Results

| Check | Result | Details |
| :--- | :---: | :--- |
| **`ruff check .`** | **PASS** | `All checks passed!` |
| **`manage.py check`** | **PASS** | `System check identified no issues (0 silenced).` |
| **Full Django Test Suite (`manage.py test tests`)** | **PASS** | **`22 / 22` passed in `1.459s` (`OK`)** |

### Real MySQL Integration & Multi-Threaded Concurrency Tests (`8 / 8 PASS`)
- `test_shared_phone_and_no_auto_merge_by_name` — **OK**
- `test_db_check_constraint_rejects_invalid_dates` — **OK**
- `test_historical_fk_protect_blocks_delete` — **OK**
- `test_price_snapshot_remains_stable_after_rate_change` — **OK**
- `test_adjacent_stays_both_approve_for_single_room` — **OK**
- `test_concurrent_approvals_prevent_overbooking` — **OK** *(2 threads, `Barrier(2)`, separate DB connections: exactly 1 `APPROVED`, 1 `INSUFFICIENT_INVENTORY`)*
- `test_concurrent_room_assignments_prevent_double_assign` — **OK** *(2 threads, `Barrier(2)`, separate DB connections: exactly 1 `ASSIGNED`, 1 `ROOM_CONFLICT`)*
- `test_deadlock_and_lock_timeout_bounded_retry` — **OK** *(verifies bounded 3-attempt retry on MySQL `1213` / `1205`)*

---

## 5. Remaining Risks & Open Decisions (Non-Blocking for M2 Closure)

- **Code changes required in M2.9:** None (0 defects discovered during live MySQL verification).
- **Pending client business decisions (`ODD-02`, `ODD-05`–`ODD-11`):** Check-in/out times, max stay/lead days, post-checkout room status, price snapshot timing, document retention, official timezone & currency.
- **Pre-production hosting check:** Confirm target cPanel host runs MySQL ≥ 8.0.11 (or MariaDB ≥ 10.6) with InnoDB and compatible Python MySQL driver (`mysqlclient` wheel or `PyMySQL`).

---

## 6. Final Verdict

# **`PHASE 2 (M2) — CLOSED & VERIFIED`**

**STOPPED.** No M3 / REST APIs / frontend features started. Awaiting authorization for Phase 3.
