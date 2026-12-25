# Backend Architecture — Amadu Hotel Digital Platform (`M3.1`)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-ARC-M31-001` |
| **Version** | `1.0.0` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED — AWAITING M3.1 APPROVAL` |
| **Database Baseline** | M2 Closed & Verified (`MySQL 8.4.13`, `InnoDB`, `utf8mb4`, port `3307`) |

---

## 1. Modular Monolith Overview

The backend is a **single-property Django 5.2.20 + Django REST Framework 3.16.1 modular monolith** exposing `/api/v1/`. There is **no monolithic `core` app**, no microservices, no Celery/Redis, and no multi-property tenant layer in V1.

### Existing 8 Domain Apps & Verified Acyclic Dependency DAG

```mermaid
flowchart BT
    accounts["apps.accounts (User)"]
    hotels["apps.hotels (Hotel, HotelSettings)"]
    rooms["apps.rooms (RoomCategory, RoomCategoryImage, Room)"]
    guests["apps.guests (Guest, GuestDocument)"]
    menus["apps.menus (Menu, MenuCategory, MenuItem)"]

    content["apps.content (PageContent, GalleryImage, Testimonial)"]
    audit["apps.audit (AuditLog — Tier 1 Sink)"]
    reservations["apps.reservations (Reservation, ReservationGuest, RoomAssignment, ReservationHistory)"]

    content --> accounts
    audit --> accounts
    reservations --> accounts
    reservations --> guests
    reservations --> rooms
```

**Zero circular dependencies exist.** Future cross-app rules:
- `audit` MUST remain a **Tier 1 sink** (accepts primitive `target_model: str`, `target_id: str | int`, never imports domain models).
- `reservations/services.py` may import `hotels.HotelSettings` (policy checks) and `audit.services.record_audit_event` (lifecycle logging).
- Shared DRF infrastructure (custom exception handler, base pagination, role permission classes, image validators) should live in a lightweight non-model package **`config/api/`** — preserving the exact 8-app `INSTALLED_APPS` boundary.

---

## 2. Responsibilities & Layering Convention (Per App)

| File / Layer | Strict Responsibility | Prohibited Here |
| :--- | :--- | :--- |
| **`models.py`** | Schema, DB `CHECK`/`UNIQUE` constraints, indexes, minimal pure properties | Cross-app workflow orchestration, HTTP logic, implicit side-effect signals |
| **`selectors.py`** | Read-only ORM queries with explicit `select_related`/`prefetch_related` (public availability, phone lookup, published menus/content) | Any DB writes, request parsing |
| **`services.py`** | Transactional business workflows inside `transaction.atomic()`, row-level locking, bounded retry, `ReservationHistory`, `AuditLog` calls | Raw HTTP `Request`/`Response` objects |
| **`serializers.py`** | Structural validation, explicit **public vs. staff** read/write separation, `DECIMAL` string formatting | Exposing `Room`, `GuestDocument`, `internal_notes`, or unverified content publicly |
| **`permissions.py`** | Fail-closed DRF role permissions (`ADMIN` / `RECEPTIONIST`) | Checking `is_staff` instead of explicit `user.role` |
| **`views.py` / `urls.py`** | Thin HTTP adapters delegating to selectors/services, mapping `ReservationConflictError` → `409 Conflict` | Direct ORM mutations or inline locking logic |

---

## 3. Existing Code Defects & Gaps Logged (Not Modified in M3.1)

Documented by Teammate A inspection for targeted remediation in M3.2+:

| ID | Location | Finding | Target Milestone |
| :--- | :--- | :--- | :--- |
| **DEF-01** | `apps/reservations/services.py` | Missing services: `create_reservation_request`, `reject_reservation`, `cancel_reservation`, `check_in_reservation`, `check_out_reservation`, `edit_reservation`, `release_room_assignment`. | M3.4 |
| **DEF-02** | `apps/reservations/services.py` | Unlocked `room_category_id` pre-read before `select_for_update()` — once `edit_reservation` changes categories, re-verify `reservation.room_category_id == category.id` after locking `reservation` (retry if changed). | M3.4 |
| **DEF-03** | `apps/reservations/services.py` | `assign_room_to_reservation` lacks `ReservationHistory` & `AuditLog` entries, and room reassignment on `CHECKED_IN` should update old/new `Room.operational_status`. | M3.4 |
| **DEF-04** | `apps/reservations/models.py` | `Reservation` has `approved_by`/`approved_at` and `cancelled_by`/`cancelled_at`/`cancellation_reason`, but `rejected_by` lacks `rejected_at` and `rejection_reason` *(requires separate model/migration proposal)*. | M3.4 *(requires approval)* |
| **DEF-05** | `apps/reservations/services.py` | `approve_reservation` does not yet validate `number_of_guests <= category.max_occupancy`. | M3.4 |
| **DEF-06** | `apps/guests/models.py` | `phone_normalized` and `full_name` declare both `db_index=True` and `Meta.indexes` (duplicate indexes in MySQL). | Separate cleanup PR |
| **DEF-07** | `apps/content/models.py` | `GalleryImage.clean()` / `Testimonial.clean()` are bypassed by `save()`/`update()` — must also enforce gates in serializers/services/public selectors. | M3.5 |
| **DEF-08** | `apps/rooms/models.py` | `RoomCategory.operational_room_count` includes `MAINTENANCE` and `CLEANING` (excludes only `OUT_OF_SERVICE`) — confirm `ODD-02` / `BR-013`. | Client decision |
| **DEF-09** | `apps/accounts/models.py` | `User.role` defaults to `""` — permissions must fail closed (`user.role in allowed_roles`). | M3.2 |
| **DEF-10** | `apps/*/models.py` | Image fields are `CharField(max_length=255)` (no upload pipeline or `Pillow` dependency yet — ties to `ADR-009`). | M3.5 |
| **DEF-11** | `config/views.py` | `health_check` catches `DatabaseError` cleanly for HTTP, but should log exception server-side. | M3.2 |
| **DEF-12** | `config/settings/base.py` | `CONN_MAX_AGE = 60` should be env-configurable (e.g., `0` or low value on shared cPanel Passenger). | Pre-deploy |
| **DEF-13** | `apps/*/admin.py` | Only `accounts` has `admin.py`; remaining 7 apps have none. | M3.2–M3.5 |
| **DEF-14** | `requirements.txt` | Move `ruff==0.17.8` to `requirements-dev.txt` when adding prod dependencies (`Pillow` pending `ADR-009`). | M3.2 |
| **DEF-15** | `docs/database/INDEX_AND_CONSTRAINT_PLAN.md` | Missing `chk_hs_lead_days_pos` (already present in `apps/hotels/models.py`). | Doc sync |
| **DEF-16** | `docs/03-architecture/BACKEND_ARCHITECTURE.md` | Phase 0 doc referenced legacy `apps/core/`, `PhysicalRoom`, `Facility`, `HotelContent`, `inventory_count`. **This M3.1 document supersedes Phase 0 routing/app references.** | Superseded here |

---

## 4. Transaction Management, Locking & Query Optimization

- **Atomic writes:** Every multi-row mutation runs in `transaction.atomic()`. External/notification side effects run inside `transaction.on_commit()`.
- **Canonical lock order (deadlock prevention):**
  1. All involved `RoomCategory` rows ordered by ascending `id` (`ORDER BY id FOR UPDATE`)
  2. All involved `Room` rows ordered by ascending `id`
  3. All involved `Reservation` rows ordered by ascending `id`
- **Bounded retry:** `run_with_deadlock_retry()` retries up to 3 attempts with 20–80ms jitter on MySQL `1213` (deadlock) and `1205` (lock-wait timeout).
- **Query discipline:** Always use `select_related()` for FK lookups and `prefetch_related()` for images/categories/history; paginate all list views (`PAGE_SIZE = 25`, max `100`).

---

## 5. Audit Logging, Configuration & cPanel Deployment

- **Audit boundary:** `apps/audit/services.py` provides `record_audit_event(actor, action, target_model, target_id, metadata, ip_address)` with strict key redaction (never logs `password`, `token`, `csrf`, `session`, or `document_number`). `AuditLog` is append-only (no `PUT`/`PATCH`/`DELETE`).
- **Environment separation:** `config/settings/base.py` (shared), `development.py` (local dev only, browsable API enabled), `production.py` (`DEBUG = False`, fail-closed secrets, HTTPS/HSTS/proxy headers).
- **cPanel / Passenger considerations:**
  - Verify Python `3.11+`/`3.12+`, Passenger WSGI, MySQL `>= 8.0.11` (or MariaDB `>= 10.6`) InnoDB, SSH, `mysqlclient` wheel vs `PyMySQL` fallback, and AutoSSL.
  - Configure Apache/LiteSpeed `.htaccess` so `/api/v1/*` and `/admin/*` route to Passenger, `/media/*` serves static hardened uploads, and SPA fallback covers React routes only.
  - Make `CONN_MAX_AGE` env-configurable to protect shared-hosting `max_user_connections`.
  - Keep `.env` outside webroot; run `manage.py check --deploy` before launch.
