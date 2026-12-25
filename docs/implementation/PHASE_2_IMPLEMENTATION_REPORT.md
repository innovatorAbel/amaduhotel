# Phase 2 Implementation Report — Database Architecture & Domain Foundation (`M2`)

| Field | Value |
| :--- | :--- |
| **Phase** | `M2` — Database Architecture & Domain Foundation |
| **Date** | `2026-12-25` |
| **Status** | **`MODELS & MIGRATIONS READY — LIVE MYSQL EXECUTION BLOCKED ON LOCAL .ENV`** |
| **Authoritative Design Docs** | [ERD.md](../database/ERD.md), [DATA_DICTIONARY.md](../database/DATA_DICTIONARY.md), [DOMAIN_MODEL_SPECIFICATION.md](../database/DOMAIN_MODEL_SPECIFICATION.md), [INDEX_AND_CONSTRAINT_PLAN.md](../database/INDEX_AND_CONSTRAINT_PLAN.md), [OPEN_DATABASE_DECISIONS.md](../database/OPEN_DATABASE_DECISIONS.md) |

---

## 1. Architecture Summary

The V1 domain model has been designed and implemented across **8 cohesive Django domain apps** (zero monolithic `core` app, zero circular imports, zero REST API feature endpoints, zero frontend screens):

| Django App | Models | Key DB Table(s) | Initial Migration |
| :--- | :--- | :--- | :--- |
| `apps.accounts` *(Phase 1)* | `User` | `staff_users` | `0001_initial.py` *(unchanged)* |
| `apps.hotels` | `Hotel`, `HotelSettings` | `hotels`, `hotel_settings` | `0001_initial.py` |
| `apps.rooms` | `RoomCategory`, `RoomCategoryImage`, `Room` | `room_categories`, `room_category_images`, `rooms` | `0001_initial.py` |
| `apps.guests` | `Guest`, `GuestDocument` | `guests`, `guest_documents` | `0001_initial.py` |
| `apps.reservations` | `Reservation`, `ReservationGuest`, `RoomAssignment`, `ReservationHistory` | `reservations`, `reservation_guests`, `room_assignments`, `reservation_history` | `0001_initial.py` |
| `apps.menus` | `Menu`, `MenuCategory`, `MenuItem` | `menus`, `menu_categories`, `menu_items` | `0001_initial.py` |
| `apps.content` | `PageContent`, `GalleryImage`, `Testimonial` | `page_contents`, `gallery_images`, `testimonials` | `0001_initial.py` |
| `apps.audit` | `AuditLog` | `audit_logs` | `0001_initial.py` |

Total: **17 domain tables** using `InnoDB`, `utf8mb4_unicode_ci`, `DECIMAL(10,2)` for money, `DATE` for half-open stay intervals `[check_in_date, check_out_date)`, timezone-aware `DATETIME(6)` timestamps, and `PROTECT`/`SET_NULL` historical referential integrity.

---

## 2. Verification Results

| Check | Result | Notes |
| :--- | :---: | :--- |
| **Phase 2 ERD & Data Dictionary** | **PASS** | Created 5 design docs under `docs/database/` before coding models |
| **`ruff check .`** | **PASS** | 0 errors across all apps, services, and tests |
| **`manage.py check`** | **PASS** | `System check identified no issues (0 silenced)` |
| **Migration Generation** | **PASS** | `0001_initial.py` generated for all 7 new apps; `accounts/0001_initial.py` untouched |
| **Unit Tests (`manage.py test tests`)** | **PASS** | **14 / 14 passed** (custom user, MySQL config, phone normalization, non-unique phone, half-open intervals, sweep-line occupancy, testimonial/gallery gates, `DECIMAL`, `PROTECT` FKs, approved enums) |
| **Live MySQL Connectivity** | **BLOCKED** | `MySQL84` (`8.4.13`) is running on port **`3307`**, but **`backend/.env` is missing** (`OperationalError 2002` against default `127.0.0.1:3306`). **No SQLite fallback used.** |
| **Migrations Applied to MySQL** | **NOT RUN (BLOCKED)** | Intentionally gated until `backend/.env` + `amadu_hotel_dev` DB exist |
| **MySQL Concurrency Tests** | **NOT RUN (BLOCKED)** | Requires live MySQL InnoDB database; transactional service (`approve_reservation`, `assign_room_to_reservation`, `run_with_deadlock_retry`) is implemented and ready to test once DB connects |
| **Dev Seed Data** | **NOT RUN (BLOCKED)** | Deferred per Section 10 ("only after the schema is stable" and applied on MySQL) |

---

## 3. Acceptance Criteria Status

- [ ] MySQL connectivity verified *(blocked: `backend/.env` missing; `MySQL84` runs on port `3307`)*
- [x] ERD completed (`docs/database/ERD.md`)
- [x] Data dictionary completed (`docs/database/DATA_DICTIONARY.md`)
- [x] Domain specification completed (`docs/database/DOMAIN_MODEL_SPECIFICATION.md`)
- [x] Open decisions documented (`docs/database/OPEN_DATABASE_DECISIONS.md`)
- [x] Django models implemented (8 domain apps, 17 models)
- [x] Migrations reviewed (`0001_initial.py` across all new apps; zero destructive ops)
- [ ] Migrations applied successfully *(blocked on local MySQL `.env`)*
- [ ] Foreign keys & constraints verified live in MySQL *(defined in models/migrations; pending live apply)*
- [x] Indexes reviewed (19 composite/lookup indexes per `INDEX_AND_CONSTRAINT_PLAN.md`)
- [x] Automated unit tests pass (`14/14`)
- [ ] MySQL-specific integration & concurrency tests executed *(pending live MySQL)*
- [x] Historical data behavior reviewed (`PROTECT` FKs, `SET_NULL` staff attribution, append-only `reservation_history` & `audit_logs`)
- [x] No destructive changes introduced
- [x] Phase 2 report completed

---

## 4. Unresolved Business Decisions & Risks

See [OPEN_DATABASE_DECISIONS.md](../database/OPEN_DATABASE_DECISIONS.md) (`ODD-01`–`ODD-11`), including:
- `ODD-02`: Confirm derived physical-room inventory vs. optional manual category override (`BR-013`).
- `ODD-05`: Confirm legal/hotel requirements and retention for `GuestDocument`.
- `ODD-06`–`ODD-08`: Confirm check-in/out times, max stay/lead days, same-day cutoff, post-checkout status (`CLEANING`), and price snapshot timing (`ON_SUBMIT`).
- `ODD-10`: Confirm official hotel timezone (`Africa/Addis_Ababa` default) and currency (`USD` placeholder).

**Technical Risks:** MySQL concurrency (`SELECT ... FOR UPDATE` + `1213` retry) and `CHECK` constraints remain **unverified against live MySQL** until `backend/.env` is configured and `migrate` + real MySQL integration tests run.

---

## 5. Immediate Next Step (Unblock Phase 2 Closure)

1. Run [scripts/setup_mysql.sql](../../scripts/setup_mysql.sql) on local `MySQL84` (port **`3307`**).
2. Create `backend/.env` from `backend/.env.example` with `DATABASE_PORT=3307`, credentials, and `DJANGO_SECRET_KEY`.
3. Run:
   ```powershell
   cd backend
   .\.venv\Scripts\python.exe manage.py migrate
   ```
4. Re-verify `/api/v1/health/` returns `{"database":"ok"}` and execute live MySQL constraint & concurrency tests before authorizing Phase 3.

**STOPPED at Phase 2 boundary.** No REST feature APIs, frontend screens, or Phase 3 work have been started.
