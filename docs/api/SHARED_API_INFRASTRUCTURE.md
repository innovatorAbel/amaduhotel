# Shared API Infrastructure & Usage Guide (`M3.3`)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-API-M33-001` |
| **Version** | `1.0.0` |
| **Date** | `2026-12-25` |
| **Status** | `IMPLEMENTED & VERIFIED` |

All shared non-model DRF infrastructure lives under **`backend/config/api/`** (preserving the exact 8-app domain boundary with no monolithic `core` app).

---

## 1. Error Envelope & `409 Conflict` (`config/api/exceptions.py`)
- Wraps **all** DRF errors and unhandled exceptions in:
  ```json
  { "error": { "code": "...", "message": "...", "details": {}, "request_id": "req_..." } }
  ```
- Reuses `request.request_id` and echoes `X-Request-ID`.
- Unexpected server exceptions log safely server-side and return generic `500 INTERNAL_ERROR` (zero stack traces, SQL, or secrets).
- Raise `ConflictAPIException("...", code="ROOM_CONFLICT")` to return structured `409 Conflict` responses.

## 2. Pagination (`config/api/pagination.py`)
- Default global paginator: `StandardPagination` (`page_size=25`, `?page_size=` up to `max_page_size=100`).
- Rejects non-integer, `< 1`, or `> 100` `page_size` values with `400 VALIDATION_ERROR`.

## 3. Filtering & Ordering (`config/api/filters.py`)
- Use `AllowlistedOrderingFilter` on list views with explicit `ordering_fields`.
- Rejects any unsupported or sensitive ordering field (e.g., `?ordering=password`) with `400 VALIDATION_ERROR`.

## 4. Shared Validators (`config/api/validators.py`)
- `validate_half_open_date_range(check_in, check_out, *, min_check_in=None, max_stay_nights=None)`
- `validate_currency_code(value)` (strict uppercase ISO 4217 3-letter code)
- `validate_non_negative_decimal(value)`
- `validate_phone_number(value)` (uses `apps.guests.utils.normalize_phone_number`, 7–15 digits)
- `validate_trimmed_non_empty(value, field_label="Value")`

## 5. Request Tracing & Structured Logging (`config/api/observability.py`)
- `RequestIdMiddleware` preserves safe incoming `X-Request-ID` (`^[A-Za-z0-9_-]{8,64}$`) or generates `req_<16-hex>`, stores it in `ContextVar`, and echoes `X-Request-ID` on every response.
- `RequestIdFilter` injects `[request_id]` into every log line and redacts accidental `password=`, `token=`, `csrf=`, `sessionid=`, `api_key=`, `secret=`, `document_number=` patterns.

## 6. Transaction & Post-Commit Conventions (`config/api/transactions.py`)
- Keep DB writes in domain `services.py` inside `transaction.atomic()`.
- Trigger external side effects (e.g., optional SMTP per `ADR-008`) strictly via `run_after_commit(callback)` / `transaction.on_commit()`.
- Use `run_with_deadlock_retry()` for InnoDB lock-contention operations (`1213` / `1205`).

## 7. Health & OpenAPI Endpoints
- `GET /api/v1/health/live/` — lightweight liveness probe (`AllowAny`, zero DB queries).
- `GET /api/v1/health/` — readiness probe (`AllowAny`, `SELECT 1`, `503` on DB failure, zero internal details).
- `GET /api/v1/schema/` & `GET /api/v1/docs/` — OpenAPI 3.0 schema & Swagger UI via **`drf-spectacular==0.30.0`** (`AllowAny` in `DEBUG=True`; restricted to **`IsAdminRole`** in production `DEBUG=False`).
- Validate anytime with: `python manage.py spectacular --validate --fail-on-warn`.
- Frontend contract types live in [api.ts](../../frontend/src/types/api.ts) and match [apiClient.ts](../../frontend/src/services/apiClient.ts).
