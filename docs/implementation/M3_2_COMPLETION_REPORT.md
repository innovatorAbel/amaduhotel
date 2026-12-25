# M3.2 — Authentication & Staff Authorization Completion Report

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-IMP-M32-001` |
| **Date** | `2026-12-25` |
| **Project** | Amadu Hotel Digital Platform V1 |
| **Final Verdict** | **`PASS — READY FOR HUMAN APPROVAL (STOPPED BEFORE M3.3)`** |

---

## 1. What Was Implemented

- **Shared DRF Security Infrastructure (`backend/config/api/` — no monolithic `core` app):**
  - `authentication.py` — `StaffSessionAuthentication` returning HTTP **`401 Unauthorized`** on unauthenticated requests.
  - `exceptions.py` — consistent `{ "error": { "code", "message", "details", "request_id" } }` envelope.
  - `permissions.py` — fail-closed `IsActiveStaff`, `IsAdminRole`, `IsReceptionistOrAdmin`, and `CanAccessFullGuestDocuments` (`SEC-01`, Admin/superuser only; never relies on `is_staff` alone).
  - `middleware.py` — `StaffSessionTimeoutMiddleware` enforcing **`8h` inactivity timeout (`28800s`)**, **`12h` absolute cap (`43200s`)**, `SESSION_EXPIRE_AT_BROWSER_CLOSE = True`, and `Cache-Control: no-store, private` on `/api/v1/auth/*`, `/reception/*`, `/admin/*`.
  - `throttles.py` — `LoginRateThrottle` (`scope = "auth_login"`, default `10/min`).
- **Staff Auth API (`backend/apps/accounts/`):**
  - `GET /api/v1/auth/csrf/` (`@ensure_csrf_cookie`, `no-store`)
  - `POST /api/v1/auth/login/` (CSRF-protected, throttled, generic `401` on invalid/inactive/blank-role, username or email, session key rotation, ignores client-supplied `role`/`is_superuser`)
  - `POST /api/v1/auth/logout/` (CSRF-protected, flushes server-side session, `204`)
  - `GET /api/v1/auth/me/` (read-only profile, never exposes password hash)
- **Tier-1 Audit Helper (`backend/apps/audit/services.py`):**
  - `record_audit_event()` with recursive `dict`/`list` redaction (`password`, `token`, `csrf`, `session`, `document_number`) and `ipaddress.ip_address()` validation on `X-Forwarded-For` (prevents `DataError` / spoofing).
- **Django Admin Hardening (`SEC-03`):**
  - Configurable `DJANGO_ADMIN_URL`; `production.py` **fails closed** if unset or default `admin/` (case-insensitive).
  - `admin.site.has_permission` overridden to allow only active `ADMIN` or `is_superuser`.
- **Frontend API Client Alignment (`frontend/src/services/apiClient.ts`):**
  - Sends `credentials: 'include'`, attaches `X-CSRFToken` on unsafe methods, fixes header-spread bug, preserves `FormData` boundaries, handles `204`, parses standard `ApiError` envelope.
- **No model schema changes / zero new migrations created.**

## 2. What Was NOT Implemented (Out of Scope for M3.2)

- Room, Guest, `GuestDocument`, Reservation, Menu, Content, or Staff-CRUD APIs.
- Media uploads (`ADR-009`) or SMTP email sending (`ADR-008`).
- Frontend login/business UI pages.
- JWTs (strictly excluded per `ADR-005`).

## 3. Independent Review & Remediations (Teammate D)

- **Verdict:** **`PASS WITH MINOR NOTES`** (no auth/CSRF/escalation bypass or secret leak).
- **Remediated in-pass:**
  1. Validated `X-Forwarded-For` via `ipaddress.ip_address()` in `get_client_ip()` (prevents HTTP `500` on malformed >39-char header).
  2. Added recursive `list`/`tuple` redaction in `sanitize_metadata()`.
  3. Made `DJANGO_ADMIN_URL.lower() == "admin/"` check case-insensitive in `production.py`.
  4. Strengthened `test_05` (real persisted pre-auth session key rotation + logout CSRF check), removed redundant decorator in `test_12`, and added `blank_role_staff` login + malformed `X-Forwarded-For` assertions in `test_13`.
- **Minor follow-up notes for M3.3+/M3.7:** Configure `NUM_PROXIES` behind Apache/LiteSpeed, consider extending login throttle to authenticated callers, and note cPanel `ADR-005` staging verification.

## 4. Test & Quality Evidence

- **Backend:** `ruff check .` **PASS** | `manage.py check` **PASS** | `makemigrations --check --dry-run` **PASS** | **`37 / 37` tests PASS on real MySQL `8.4.13` InnoDB (`test_amadu_hotel_dev`)** — `15` M3.2 auth/security tests + `8` M2.9 MySQL integration/concurrency tests + `14` M1/M2 unit tests.
- **Frontend:** `npm run typecheck` **PASS** | `npm run lint` **PASS** | `npm run build` **PASS** (`1.83s`).
- **Dev DB intact:** `amadu_hotel_dev` verified (`28` tables). *(Note: during initial test drafting, `test_15` imported `config.settings.production` in-process and mutated `DATABASES`, causing Django teardown to drop empty `amadu_hotel_dev`; fixed by isolating `test_15` in a subprocess, recreated empty `amadu_hotel_dev`, re-applied all 26 migrations cleanly, and verified intact after re-run.)*

## 5. Remaining Deployment Work

- Verify same-origin `/api/v1/` + Apache/LiteSpeed proxy header overwriting (`X-Forwarded-Proto`, `X-Forwarded-Host`) on target cPanel host (`ADR-005`).
- Set strong non-default `DJANGO_ADMIN_URL`, `DJANGO_SECRET_KEY`, and `DJANGO_CSRF_TRUSTED_ORIGINS` in production `.env`.
- Decide `NUM_PROXIES` and optional Django Admin IP allowlisting (`SEC-03`).

**STOPPED after M3.2.** Awaiting project-owner approval before **M3.3**.
