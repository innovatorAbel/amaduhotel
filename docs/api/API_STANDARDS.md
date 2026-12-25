# REST API Standards & Endpoint Specification (`M3.1`)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-API-M31-001` |
| **Version** | `1.0.0` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED — AWAITING M3.1 APPROVAL` |
| **Base Path** | `/api/v1/` (Django Admin remains separately at `/admin/`) |

---

## 1. Core Conventions

- **Resource naming:** Lowercase, plural, kebab-case nouns (e.g., `/room-categories/`, `/audit-logs/`). Lifecycle state transitions use explicit POST action sub-routes (e.g., `/approve/`, `/reject/`, `/cancel/`, `/assign-room/`, `/check-in/`, `/check-out/`).
- **HTTP methods:** `GET` (safe reads), `POST` (create / workflow actions), `PATCH` (partial update), `PUT` (full singleton/resource replacement), `DELETE` (only where permitted — never historical reservations/guests/audit logs).
- **JSON field casing:** `snake_case` matching Django model fields directly.
- **No silent mutations:** Unknown fields rejected on sensitive write endpoints where appropriate; clients cannot set server-managed fields (`status` on public booking, `reference_code`, `approved_by`, `price_snapshot`).

---

## 2. Standard HTTP Status Codes

| Code | Meaning / Amadu Usage |
| :---: | :--- |
| `200 OK` | Successful read, update, or action (`approve`, `check-in`, etc.) |
| `201 Created` | Successful creation (`POST /public/reservations/`, staff CRUD) |
| `204 No Content` | Successful delete or logout with empty body |
| `400 Bad Request` | Field/business validation failure (`check_out <= check_in`, invalid phone, missing gate) |
| `401 Unauthorized` | Unauthenticated request to a protected endpoint |
| `403 Forbidden` | Authenticated user lacks required role/permission, or missing/invalid CSRF token |
| `404 Not Found` | Resource missing or unpublished on public endpoints |
| `409 Conflict` | Inventory, room assignment, readiness, or status-transition conflict |
| `429 Too Many Requests` | Rate limit / throttle triggered (login, public reservation submit) |
| `500` / `503` | Generic non-leaking server error / DB unavailable (`health` or exhausted retry) |

---

## 3. Consistent Error-Response Envelope

Configure a custom DRF `EXCEPTION_HANDLER` in `config/api/exceptions.py` returning:

```json
{
  "error": {
    "code": "INSUFFICIENT_INVENTORY",
    "message": "No remaining inventory in this category for the selected dates.",
    "details": {},
    "request_id": "req_01J..."
  }
}
```

### Standard `409 Conflict` Codes
| Code | Trigger |
| :--- | :--- |
| `INSUFFICIENT_INVENTORY` | Approval or edit exceeds effective category capacity |
| `ROOM_CONFLICT` | Overlapping `ACTIVE` `RoomAssignment` exists for the physical room |
| `ROOM_NOT_READY` | Check-in attempted when `Room.operational_status != 'AVAILABLE'` |
| `ROOM_UNAVAILABLE` | Room assignment attempted on inactive or `OUT_OF_SERVICE` physical room *(currently raised by `services.py`)* |
| `CATEGORY_MISMATCH` | Assigned `Room.room_category_id != Reservation.room_category_id` |
| `INVALID_STATUS_TRANSITION` | Disallowed reservation lifecycle change |
| `CONCURRENCY_CONFLICT` | Bounded InnoDB deadlock (`1213`) / timeout (`1205`) retries exhausted |

*Never expose stack traces, SQL errors, or `document_number` values in `message` or `details`.*

---

## 4. Pagination, Filtering, Searching & Ordering

- **Pagination (`PageNumberPagination`):** Default `page_size=25`, configurable via `?page_size=` up to `max_page_size=100`:
  ```json
  { "count": 42, "next": "/api/v1/reception/reservations/?page=2", "previous": null, "results": [] }
  ```
- **Filtering:** `snake_case` params (`?status=PENDING`, `?source_channel=WEBSITE`, `?phone_normalized=+251911...`, `?check_in_date_from=2026-06-01&check_in_date_to=2026-06-30`).
- **Searching:** `?search=` (allow-listed fields only).
- **Ordering:** Allow-listed `?ordering=` (e.g., `?ordering=-created_at`, `?ordering=display_order,name`).
- **Server-side public guards:** Public endpoints **always** enforce `is_published=True` (and `is_verified`/`permission_granted`/`is_visible`) regardless of query params.

---

## 5. Dates, Timezone, Decimals & Idempotency

- **Dates:** ISO `YYYY-MM-DD`, evaluated in authoritative hotel-local timezone (`Hotel.timezone` / `timezone.localdate()`).
- **Half-open intervals:** `[check_in_date, check_out_date)` — checkout morning never conflicts with same-day check-in. Overlap condition: `existing.start < new.end AND existing.end > new.start`.
- **Timestamps:** ISO 8601 UTC (`Z`) in API JSON (`DATETIME(6)` in MySQL).
- **Money / Decimals:** `COERCE_DECIMAL_TO_STRING = True` explicitly set — always fixed 2-decimal strings (`"120.00"`) paired with ISO 4217 `currency` / `currency_snapshot`. **Never floats.**
- **Idempotency:** Lifecycle POST actions fail safely (`409 INVALID_STATUS_TRANSITION`) if re-submitted after state already changed. For `POST /public/reservations/`, optional `Idempotency-Key` support may be considered later; V1 relies on button disable + throttling + reception review.

---

## 6. Canonical `/api/v1/` Endpoint Map

### System (`AllowAny`)
- `GET /health/` *(implemented)* — service & DB connectivity check.

### Public (`AllowAny`, throttled on writes)
*Never expose `rooms.Room`, `room_number`, `internal_notes`, `Guest` PII, `GuestDocument`, or unpublished/unverified records.*
- `GET /public/hotel/` — `Hotel` profile + guest-safe `HotelSettings` policy fields.
- `GET /public/content/` & `GET /public/content/{page_key}/` — published `PageContent` sections *(note: facilities served via `page_key='facilities'` unless a dedicated `Facility` model is approved)*.
- `GET /public/room-categories/` & `GET /public/room-categories/{slug}/` — published categories + images + optional category-level availability (`?check_in_date=&check_out_date=&guests=`).
- `GET /public/testimonials/` — `is_published=True`, `is_verified=True`, `permission_granted=True`.
- `GET /public/gallery/` — `is_published=True`, `permission_granted=True`.
- `GET /public/menus/` & `GET /public/menus/{menu_type}/` — kebab-case path segments (`restaurant` / `room-service`) mapped internally to `Menu.MenuType` (`RESTAURANT` / `ROOM_SERVICE`); display-only (`menu.is_published`, `category.is_active`, `item.is_visible`).
- `POST /public/reservations/` — creates `PENDING` request (`source_channel='WEBSITE'`). Returns `reference_code`, status, dates, category, `price_snapshot`, `currency_snapshot` only — **never** leaks matched existing guests or IDs.

### Auth
- `GET /auth/csrf/` (`AllowAny`, sets `csrftoken` cookie + returns token, `Cache-Control: no-store`).
- `POST /auth/login/` (`AllowAny`, throttled) — creates session cookie.
- `POST /auth/logout/` (`IsAuthenticated`) — flushes session.
- `GET /auth/me/` (`IsAuthenticated`) — returns `{id, username, email, full_name, role}`.

### Reception (`RECEPTIONIST` or `ADMIN`)
- `GET /reception/dashboard/`
- `GET, POST /reception/reservations/` (search, filter, paginate, manual create)
- `GET, PATCH /reception/reservations/{id}/`
- `POST /reception/reservations/{id}/{approve|reject|cancel|assign-room|release-room|check-in|check-out}/`
- `GET, POST /reception/reservations/{id}/guests/` & `DELETE /reception/reservations/{id}/guests/{guest_id}/`
- `GET /reception/reservations/{id}/history/` *(read-only)*
- `GET, POST /reception/guests/` & `GET, PATCH /reception/guests/{id}/`
- `GET, POST /reception/guests/{id}/documents/` & `PATCH, DELETE /reception/guests/{id}/documents/{doc_id}/` *(restricted PII; omitted from guest list responses; never log raw `document_number`)*
- `GET /reception/rooms/` & `PATCH /reception/rooms/{id}/status/`
- `GET /reception/room-categories/{id}/availability/`

### Admin (`ADMIN` only)
- `GET, PUT/PATCH /admin/hotel/` & `/admin/hotel-settings/`
- `CRUD /admin/room-categories/` & `/admin/room-categories/{id}/images/`
- `CRUD /admin/rooms/`
- `CRUD /admin/menus/`, `/admin/menu-categories/`, `/admin/menu-items/`
- `CRUD /admin/page-contents/`, `/admin/gallery/`, `/admin/testimonials/`
- `CRUD /admin/staff/`
- `GET /admin/audit-logs/` *(read-only, paginated, filterable)*

---

## 7. Frontend `apiClient.ts` Alignment Checklist (For M3.2+)

Findings from inspecting `frontend/src/services/apiClient.ts`:
1. Add `X-CSRFToken` cookie reading + header injection on unsafe methods (`POST`/`PUT`/`PATCH`/`DELETE`).
2. Fix header spread bug (`...init` currently placed *after* `headers`, overwriting `Accept`/`Content-Type`).
3. Skip forcing `Content-Type: application/json` when `init.body instanceof FormData`.
4. Parse structured `{ error: { code, message, details, request_id } }` into typed `ApiError` fields.
5. Handle `204 No Content` by returning `undefined` instead of calling `response.text()`.

---

## 8. API Documentation Convention

- Maintain endpoint specs in `docs/api/` (and/or add `drf-spectacular` OpenAPI 3 generation in a future milestone if approved — do **not** install new dependencies in M3.1).
