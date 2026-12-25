# Backend Implementation Roadmap (`M3.1` → `M3.7`)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-ARC-M31-002` |
| **Version** | `1.0.0` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED — DO NOT START M3.2 WITHOUT APPROVAL` |

---

## Dependency-Ordered Backend Milestones

```mermaid
flowchart LR
    M31["M3.1 Architecture & API Standards"] --> M32["M3.2 Auth, RBAC, Shared API Infra & Audit"]
    M32 --> M33["M3.3 Hotels, Settings, Rooms & Guests APIs"]
    M33 --> M34["M3.4 Reservations Engine & Reception Workflows"]
    M32 --> M35["M3.5 Menus, Content & Media Upload APIs"]
    M34 --> M36["M3.6 Dashboard, Reporting & Audit Read APIs"]
    M35 --> M36
    M36 --> M37["M3.7 Security, Concurrency & Deployment Verification"]
```

---

### M3.2 — Shared API Infrastructure, Auth, RBAC & Audit Service
- **Depends on:** M3.1 approval + `ADR-005` confirmation.
- **Scope:**
  - `config/api/` shared package: custom `EXCEPTION_HANDLER` (error envelope), `StandardPagination` (`max_page_size=100`), fail-closed `IsAdminRole` / `IsReceptionistOrAdmin` permissions, DRF throttle classes/rates, `Cache-Control: no-store` middleware/header helper.
  - `apps/accounts/`: `/auth/csrf/`, `/auth/login/`, `/auth/logout/`, `/auth/me/`, and Admin `/admin/staff/` CRUD (self-lockout / last-Admin protection).
  - `apps/audit/`: `record_audit_event()` helper with secret/ID redaction, append-only model guard, read-only Django Admin.
  - Basic `admin.py` registrations for remaining 7 apps; log exception inside `health_check`.
  - Align `frontend/src/services/apiClient.ts` (CSRF header, header-spread fix, `FormData` guard, `204`, typed `ApiError`).
- **Tests:** Auth rotation/logout, CSRF 403, RBAC 403, blank-role fail-closed, login throttling 429, audit redaction & immutability.

### M3.3 — Hotels, Settings, Room Categories, Physical Rooms & Guests APIs
- **Depends on:** M3.2.
- **Scope:**
  - `apps/hotels/`: `/public/hotel/`, `/admin/hotel/`, `/admin/hotel-settings/`.
  - `apps/rooms/`: `/public/room-categories/` (no physical rooms!), `/admin/room-categories/`, `/admin/room-categories/{id}/images/`, `/admin/rooms/`, `/reception/rooms/`, `/reception/rooms/{id}/status/`, `/reception/room-categories/{id}/availability/`.
  - `apps/guests/`: `/reception/guests/` (phone-normalized non-unique search, no auto-merge by name), restricted `/reception/guests/{id}/documents/` (omitted from bulk lists).
- **Tests:** Public exclusion of `Room` & `GuestDocument`, `RECEPTIONIST` 403 on Admin routes, shared phone handling, `DECIMAL` string serialization.

### M3.4 — Reservations Engine & Reception Workflow APIs
- **Depends on:** M3.3 + client confirmation on `ODD-02`, `ODD-06`–`ODD-08`.
- **Scope:**
  - Complete missing `apps/reservations/services.py` functions (`create_reservation_request`, `reject_reservation`, `cancel_reservation`, `check_in_reservation`, `check_out_reservation`, `edit_reservation`, `release_room_assignment`).
  - Fix logged `DEF-02` (re-check `room_category_id` after lock), `DEF-03` (history/audit on room assign + `CHECKED_IN` swap status update), `DEF-05` (`max_occupancy` validation).
  - Resolve `DEF-04` (`rejected_at`/`rejection_reason` — requires explicit migration approval).
  - Expose `POST /public/reservations/` (throttled, non-leaking response) and full `/reception/reservations/*` endpoints (`approve`, `reject`, `cancel`, `assign-room`, `check-in`, `check-out`, `guests`, `history`).
- **Tests:** Full lifecycle transitions, half-open overlap, real MySQL multi-threaded concurrency tests (approval, room assignment, AB-BA category swap deadlock retry), `HotelSettings` policy enforcement.

### M3.5 — Display-Only Digital Menus, Website Content & Media APIs
- **Depends on:** M3.2 + `ADR-009` confirmation.
- **Scope:**
  - `apps/menus/`: `/public/menus/` (`RESTAURANT` / `ROOM_SERVICE`, display-only), `/admin/menus/`, `/admin/menu-categories/`, `/admin/menu-items/`.
  - `apps/content/`: `/public/content/`, `/public/gallery/`, `/public/testimonials/`, `/admin/page-contents/`, `/admin/gallery/`, `/admin/testimonials/` (enforcing dual/single permission gates in serializers, services, and public selectors).
  - Hardened `Pillow` upload pipeline (`JPEG`/`PNG`/`WebP` only, no SVG, EXIF strip, UUID filenames) if `ADR-009` approved.
- **Tests:** Permission-gate enforcement, display-only verification, invalid/SVG/oversized upload rejection.

### M3.6 — Reception Dashboard, Basic Reporting & Audit Read APIs
- **Depends on:** M3.4, M3.5.
- **Scope:**
  - `/reception/dashboard/` (pending count, today's arrivals/departures in hotel-local timezone, occupancy rate).
  - `/admin/audit-logs/` (read-only paginated/filterable).
- **Tests:** Timezone-boundary accuracy, read-only enforcement on audit logs, pagination bounds.

### M3.7 — Backend Hardening, Concurrency Regression & cPanel Pre-Deploy Verification
- **Depends on:** M3.6.
- **Scope:**
  - Make `CONN_MAX_AGE` env-configurable (`ruff` split completed in M3.2).
  - Run `manage.py check --deploy`, full MySQL test suite, concurrency stress test, and security checklist.
  - Verify cPanel compatibility (Python version, Passenger, MySQL ≥ 8.0.11, `mysqlclient` vs `PyMySQL`, `.htaccess`, backups).
