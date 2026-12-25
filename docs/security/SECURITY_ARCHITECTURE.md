# Security Architecture — Amadu Hotel Digital Platform (`M3.1`)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-SEC-M31-001` |
| **Version** | `1.0.0` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED — AWAITING M3.1 & ADR APPROVAL` |

---

## 1. Current Security Posture Summary

### Verified Strengths
- **Fail-closed production settings** (`production.py`): `DEBUG = False`; requires `DJANGO_SECRET_KEY`, `ALLOWED_HOSTS`, and DB credentials (`NAME`, `USER`, `PASSWORD`, `HOST`).
- **HTTPS & cookies:** `SECURE_SSL_REDIRECT=True`, `SESSION_COOKIE_SECURE=True`, `CSRF_COOKIE_SECURE=True`, `SESSION_COOKIE_HTTPONLY=True`, `SameSite="Lax"`, `SECURE_CONTENT_TYPE_NOSNIFF=True`, `X_FRAME_OPTIONS="DENY"`, HSTS (`31536000s`).
- **DRF defaults:** `SessionAuthentication` only (no JWT in `localStorage`), `IsAuthenticated` deny-by-default, `JSONRenderer` only in production.
- **Database safety:** MySQL 8.4 InnoDB, `utf8mb4`, `STRICT_TRANS_TABLES`, no SQLite fallback.
- **Secret hygiene:** `.env`, `backend/media/`, `backend/*.log`, and `.agents/plugins/stitch/mcp_config.json` are git-ignored.

### Gaps Identified (To Remediate in M3.2+)
| Gap | Severity | Remediation Milestone |
| :--- | :---: | :--- |
| No DRF `DEFAULT_THROTTLE_CLASSES` / `RATES` (login, public reservation submit) | **High** | M3.2 |
| `User.role` allows `""`; no invariant tying `role` to `is_staff` (never use DRF `IsAdminUser`!) | **High** | M3.2 |
| No custom role permission classes (`IsAdminRole`, `IsReceptionistOrAdmin`) yet | **High** | M3.2 |
| No `SESSION_COOKIE_AGE` / browser-close expiry policy for shared reception terminals | **Medium** | M3.2 |
| `AuditLog` append-only not yet enforced in model/manager/Django Admin | **Medium** | M3.2 |
| `GalleryImage.clean()` / `Testimonial.clean()` bypassed by `save()`/`update()` | **Medium** | M3.5 |
| Default `/admin/` Django admin path unhardened / unthrottled | **Medium** | Pre-deploy |
| Console-only logging; no redaction filter or security-event log stream | **Medium** | M3.2 |
| `production.py` allows disabling secure flags via env; doesn't enforce non-empty `CSRF_TRUSTED_ORIGINS` | **Low–Med** | Pre-deploy |
| No `Pillow` / upload validation pipeline yet (`image` fields are `CharField`) | **Low** | M3.5 *(pending `ADR-009`)* |

---

## 2. Staff Authentication & Authorization Matrix

- **No public guest accounts in V1.** Only staff (`ADMIN`, `RECEPTIONIST`) authenticate.
- **Fail-closed RBAC rule:** Check `request.user.is_authenticated and request.user.is_active and request.user.role in allowed_roles`. **Never** check `is_staff` as a proxy for `ADMIN`.

| Resource | `ADMIN` | `RECEPTIONIST` | Public (`ANONYMOUS`) |
| :--- | :--- | :--- | :--- |
| `accounts.User` (staff) | Full CRUD (block self-lockout / last active Admin) | Self `/auth/me/` & password change only | None |
| `hotels.*` | Full read/write | Read guest-safe settings | Read guest-safe hotel info |
| `rooms.RoomCategory` | Full CRUD + publish | Read-only | Published only |
| `rooms.Room` | Full CRUD | Read + status transitions | **Never** |
| `guests.Guest` | Full read/search/update | Read/search/create/update | **Never** |
| `guests.GuestDocument` | Restricted (audit reads; masked list) | **Policy decision pending** (write + masked read vs. assigned stays only) | **Never** |
| `reservations.*` | Full access + override/audit | Lifecycle ops (approve/reject/assign/check-in/out/manual) | `POST /public/reservations/` only (throttled) |
| `menus.*` / `content.*` | Full CRUD + publish gates | Read-only / none | Published/visible only |
| `audit.AuditLog` | Read-only (no mutate/delete) | **None** | **None** |

---

## 3. Session, CSRF, CORS & cPanel Evaluation

- **Same-origin Django Session + CSRF (`ADR-005` — Recommended, awaiting final sign-off):**
  - SPA at `https://<domain>/`, API at `https://<domain>/api/v1/`.
  - Avoids CORS preflights, third-party cookie restrictions, and multi-domain SSL complexity.
  - `GET /api/v1/auth/csrf/` uses `@ensure_csrf_cookie` + `Cache-Control: no-store`.
  - Login rotates session key (`django.contrib.auth.login`); logout flushes session (`logout`).
  - Short staff session lifetime (recommended: `8–12h`, `SESSION_EXPIRE_AT_BROWSER_CLOSE = True` option for shared front-desk PCs).
  - Return `Cache-Control: no-store, private` on all `/auth/*`, `/reception/*`, and `/admin/*` responses so LiteSpeed Page Cache never caches authenticated data.
  - Apache/LiteSpeed must overwrite `X-Forwarded-Proto` and `X-Forwarded-Host` from server TLS state so clients cannot spoof proxy headers.
- **CORS:** `django-cors-headers` is intentionally **not installed** for same-origin deployment. Only add with strict explicit origin allowlist if architecture ever splits subdomains.

---

## 4. Sensitive Data, Secrets & Media Upload Security

- **Passwords:** Django default PBKDF2-SHA256 + full `AUTH_PASSWORD_VALIDATORS` *(Argon2 optional in future only if `argon2-cffi` is approved)*.
- **Login & Public Throttling:** Apply scoped DRF throttles (e.g., strict login brute-force limit + public reservation rate limit returning `429`).
- **Guest PII & `GuestDocument`:**
  - Never expose `Guest`, `phone_normalized`, or `GuestDocument` on public endpoints.
  - Never return `document_number` in bulk guest list responses or `AuditLog.metadata`.
  - Evaluate encryption-at-rest and retention period (`ODD-05`, `ODD-11`) before storing real IDs.
- **Production Secrets:** Stored solely in `backend/.env` outside webroot; never in Git, frontend `VITE_*` vars, logs, or error responses.
- **Media Upload Hardening (for M3.5 / `ADR-009`):**
  - Allowlist `JPEG`, `PNG`, `WebP` only — **disallow SVG** (stored XSS).
  - Verify magic bytes & re-encode with `Pillow` (strip EXIF/GPS, guard decompression bombs, cap size at 5 MB).
  - Generate UUIDv4 filenames inside domain subfolders; never trust client filenames.
  - Harden `/media/.htaccess` (`Options -ExecCGI -Indexes`, deny scripts/dotfiles, `X-Content-Type-Options: nosniff`).

---

## 5. Architecture & Security Decision Status

| ID | Decision Required | Status |
| :--- | :--- | :---: |
| **`ADR-005`** | Same-origin `/api/v1/` session + CSRF on cPanel (fallback: strict allowlisted subdomain) | **`CONDITIONALLY APPROVED`** *(Verify cPanel before impl.)* |
| **`ADR-008`** | Optional SMTP email notification hooks (`ENABLE_EMAIL_NOTIFICATIONS=False`; non-blocking) | **`APPROVED`** |
| **`ADR-009`** | Local cPanel `/media/` with upload validation, limits, resizing, access controls, backup/restore | **`CONDITIONALLY APPROVED`** *(Verify before prod.)* |
| **`SEC-01`** | Receptionist access scope for `GuestDocument` | `PENDING OWNER APPROVAL` |
| **`SEC-02`** | Staff session timeout duration & browser-close expiry on shared reception PC | `PENDING OWNER APPROVAL` |
| **`SEC-03`** | Whether to restrict/rename Django `/admin/` path in production | `PENDING OWNER APPROVAL` |

### Concise Review of Pending Security Decisions (`SEC-01` – `SEC-03`)

#### `SEC-01` — Receptionist Access Scope for `guests.GuestDocument`
- **Exact Issue (from codebase & M3.1 review):** `GuestDocument` holds sensitive `document_type`, `document_number`, `issuing_country`, and `expiration_date`. Currently there is no defined boundary for whether `RECEPTIONIST` can read full `document_number`, only masked last-4 digits, or only documents belonging to guests with assigned stays.
- **Proposed Resolution:** Omit `GuestDocument` from bulk guest list responses; restrict `RECEPTIONIST` to creating/updating documents and viewing **masked** `document_number` (e.g., `****1234`), with full unmask/detail reads restricted to `ADMIN` (or audited single-record access if Reception operationally requires full passport verification).
- **Implementation Implications:** Separate DRF list vs. detail serializer, explicit object-level permission check, and `AuditLog` entry on document reads without logging raw `document_number`.
- **Acceptance Criteria:** `GuestDocument` never appears publicly or in bulk lists; unauthorized roles receive `403`; raw `document_number` never enters `audit_logs.metadata`.
- **Owner Approval Required:** **Yes** (operational/legal hotel check-in workflow).

#### `SEC-02` — Staff Session Timeout & Shared Reception Terminal Expiry
- **Exact Issue (from M3.1 review):** `config/settings/base.py` currently leaves `SESSION_COOKIE_AGE` at Django's 2-week default with no `SESSION_EXPIRE_AT_BROWSER_CLOSE` or sliding renewal policy, creating hijack/walk-away risk on shared front-desk terminals.
- **Proposed Resolution:** Set `SESSION_COOKIE_AGE` to `8–12 hours` (e.g., `28800`–`43200s`), enable `SESSION_SAVE_EVERY_REQUEST` (or explicit idle timeout), and optionally set `SESSION_EXPIRE_AT_BROWSER_CLOSE = True` for reception desks.
- **Implementation Implications:** Env-configurable settings in `base.py` / `production.py`; clean `401` redirect to `/staff/login` on expiry in React `apiClient.ts`.
- **Acceptance Criteria:** Expired sessions return `401`; logout flushes session server-side; shared desk browser close ends session if enabled.
- **Owner Approval Required:** **Yes** (confirm shift duration vs. re-login convenience for Reception).

#### `SEC-03` — Django `/admin/` Path Restriction in Production
- **Exact Issue (from M3.1 review):** `config/urls.py` mounts Django's built-in admin interface unconditionally at the default predictable path `/admin/` with no separate rate limit or IP restriction.
- **Proposed Resolution:** Make the Django admin URL prefix configurable via env var (e.g., non-guessable path in production), restrict Django admin logins to active `is_superuser` / `ADMIN` staff, and apply throttling or IP allowlisting if the hotel has a static IP.
- **Implementation Implications:** Minor `config/urls.py` + `production.py` env var (`DJANGO_ADMIN_URL`); update `.htaccess` Passenger forwarding rule to match.
- **Acceptance Criteria:** Default `/admin/` returns `404` in production; configured path requires strong auth over HTTPS; non-admin roles cannot access it.
- **Owner Approval Required:** **Yes** (confirm operational preference vs. IP restriction feasibility).

---

## 6. M3.2+ Security Verification Checklist

- [ ] Unauthenticated calls to `/reception/*` & `/admin/*` return `401`/`403`.
- [ ] `RECEPTIONIST` calling `/admin/*` returns `403`; blank-role `is_staff=True` fails closed.
- [ ] CSRF missing/invalid on unsafe methods returns `403`.
- [ ] Login rotates session key; logout invalidates session; inactive user blocked.
- [ ] Brute-force login & public reservation spam hit `429`.
- [ ] `GuestDocument` absent from public & bulk list APIs; `Room` absent from public APIs.
- [ ] `AuditLog` rejects updates/deletes; metadata free of passwords/tokens/ID numbers.
- [ ] SVG/corrupt/oversized uploads rejected; valid images stripped of EXIF & UUID-named.
- [ ] `Cache-Control: no-store, private` on authenticated API responses.
- [ ] `python manage.py check --deploy` clean on production settings.
