# Backend Architecture — Django 5.2 LTS & DRF

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-ARC-003` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

---

## 1. Modular Django Project Layout (Planned)

```text
backend/
├── config/
│   ├── settings/
│   │   ├── base.py          # Shared settings, installed apps, DRF defaults
│   │   ├── local.py         # Local development overrides
│   │   └── production.py    # DEBUG=False, HTTPS cookies, MySQL, logging
│   ├── urls.py              # Root /api/v1/ URL router
│   └── wsgi.py              # Passenger WSGI entry point for cPanel
├── apps/
│   ├── core/                # Shared permissions, pagination, exceptions, image validators, base models
│   ├── accounts/            # StaffUser, Role, Auth endpoints (login/logout/me/csrf), Staff management
│   ├── rooms/               # RoomCategory, RoomCategoryImage, PhysicalRoom, reconciliation API
│   ├── reservations/        # Guest, Reservation, RoomAssignment, StatusHistory, locking service layer
│   ├── menus/               # MenuCategory, MenuItem (RESTAURANT / ROOM_SERVICE)
│   ├── content/             # HotelContent, Facility, Testimonial, GalleryImage
│   └── audit/               # AuditLog model, service helper, Admin read-only API
├── passenger_wsgi.py        # cPanel Passenger shim
├── manage.py
├── requirements.txt
└── .env.example
```

---

## 2. Layering Convention

To keep business logic testable, auditable, and isolated from HTTP concerns:
1. **Views / ViewSets (`views.py`):** Parse requests, enforce DRF permissions, call service functions, serialize responses. Minimal business logic.
2. **Serializers (`serializers.py`):** Structural validation, field mapping, read/write separation.
3. **Services (`services.py`):** Transactional business workflows (e.g., `approve_reservation()`, `assign_physical_room()`, `check_in_reservation()`, `check_out_reservation()`, `cancel_reservation()`, `check_category_availability()`).
4. **Selectors / Queries (`selectors.py`):** Reusable read queries optimized with `select_related` / `prefetch_related`.
5. **Models (`models.py`):** Schema, constraints, indexes, minimal invariant checks.

---

## 3. REST API Endpoint Map (`/api/v1/`)

### Public Endpoints (`AllowAny`, throttled on writes)
| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/public/hotel/` | Hotel info, story, contact, check-in/out policy |
| `GET` | `/public/facilities/` | Active hotel facilities & services |
| `GET` | `/public/room-categories/` | Active room categories + primary image |
| `GET` | `/public/room-categories/{slug}/` | Room category detail + all images |
| `GET` | `/public/testimonials/` | Active, verified & permission-granted testimonials only |
| `GET` | `/public/gallery/` | Active, permission-cleared gallery images (filterable) |
| `GET` | `/public/menus/restaurant/` | Active Restaurant categories & available items |
| `GET` | `/public/menus/room-service/` | Active Room-Service categories & available items |
| `POST` | `/public/reservations/` | Submit new reservation request (always `PENDING`) |

### Authentication Endpoints
| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/auth/csrf/` | Issue CSRF token cookie |
| `POST` | `/auth/login/` | Authenticate staff user (session cookie) |
| `POST` | `/auth/logout/` | End session |
| `GET` | `/auth/me/` | Return current staff profile & role |

### Reception Endpoints (`RECEPTIONIST` or `ADMIN`)
| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/reception/dashboard/` | Pending count, today's arrivals/departures, occupancy |
| `GET`, `POST` | `/reception/reservations/` | List/filter/search & create manual reservations |
| `GET`, `PATCH` | `/reception/reservations/{id}/` | View & edit eligible reservation details |
| `POST` | `/reception/reservations/{id}/approve/` | Transactionally approve `PENDING` reservation |
| `POST` | `/reception/reservations/{id}/reject/` | Reject `PENDING` reservation |
| `POST` | `/reception/reservations/{id}/cancel/` | Cancel `PENDING`/`APPROVED` reservation |
| `POST` | `/reception/reservations/{id}/assign-room/` | Assign/reassign physical room (locked) |
| `POST` | `/reception/reservations/{id}/check-in/` | Check guest in (`APPROVED` → `CHECKED_IN`) |
| `POST` | `/reception/reservations/{id}/check-out/` | Check guest out (`CHECKED_IN` → `CHECKED_OUT`) |
| `GET` | `/reception/reservations/{id}/history/` | View immutable status history |
| `GET`, `POST`, `PATCH` | `/reception/guests/`, `/reception/guests/{id}/` | Guest directory & contact updates |
| `GET` | `/reception/rooms/` | List physical rooms, operational status, availability |
| `PATCH` | `/reception/rooms/{id}/status/` | Update room status (e.g., `CLEANING` → `AVAILABLE`) |
| `GET` | `/reception/room-reconciliation/` | Category inventory vs. physical room count view |

### Administration Endpoints (`ADMIN` only)
| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `CRUD` | `/admin/room-categories/` | Manage room categories & `inventory_count` |
| `CRUD` | `/admin/room-categories/{id}/images/` | Upload, reorder, set primary category images |
| `CRUD` | `/admin/physical-rooms/` | Create, edit, deactivate physical rooms |
| `CRUD` | `/admin/menu-categories/` | Manage `RESTAURANT` / `ROOM_SERVICE` categories |
| `CRUD` | `/admin/menu-items/` | Manage menu items, prices, images, availability |
| `GET`, `PUT`/`PATCH` | `/admin/hotel-content/` | Edit global hotel info & story |
| `CRUD` | `/admin/facilities/` | Manage facilities & services |
| `CRUD` | `/admin/testimonials/` | Manage testimonials & verification flags |
| `CRUD` | `/admin/gallery/` | Manage gallery images & permissions |
| `CRUD` | `/admin/staff/` | Manage staff users, roles, activation |
| `GET` | `/admin/audit-logs/` | Paginated, filterable read-only audit log viewer |

---

## 4. RBAC Permission Matrix

| Capability | Public | `RECEPTIONIST` | `ADMIN` |
| :--- | :---: | :---: | :---: |
| Browse public site, rooms, verified testimonials, menus | Yes | Yes | Yes |
| Submit public reservation request (`PENDING`) | Yes | Yes | Yes |
| View reception dashboard, search reservations & guests | No | Yes | Yes |
| Approve / Reject / Cancel / Edit / Manual reservations | No | Yes | Yes |
| Assign physical rooms, Check-in, Check-out | No | Yes | Yes |
| Update physical room operational status (`AVAILABLE`/`CLEANING`/`MAINTENANCE`) | No | Yes | Yes |
| Create / edit / deactivate room categories, prices, `inventory_count` | No | **No** | Yes |
| Create / edit / reassign / deactivate physical rooms | No | **No** | Yes |
| Manage Restaurant & Room-Service menus | No | **No** | Yes |
| Manage hotel content, facilities, testimonials, gallery | No | **No** | Yes |
| Manage staff accounts & roles | No | **No** | Yes |
| View full system `audit_logs` | No | **No** | Yes |

---

## 5. Locking Order, Deadlock Prevention & Bounded Retry

To guarantee zero deadlocks and safe concurrency in MySQL InnoDB (`CRIT-01`, `CRIT-02`):
1. **Always acquire locks in strict canonical ascending order:**
   - First: **all involved `room_categories` rows** ordered by ascending `id` (`SELECT ... FROM room_categories WHERE id IN (...) ORDER BY id FOR UPDATE`) — prevents AB-BA deadlocks when editing an `APPROVED` reservation from Category A → B simultaneously with B → A.
   - Second: **all involved `physical_rooms` rows** ordered by ascending `id` (including when Admin/Reception changes `is_active`, `operational_status`, or `room_category_id` if `BR-013` operational capping is active).
   - Third: **all involved `reservations` rows** ordered by ascending `id`.
2. **Bounded Deadlock Retry (`Error 1213` / `1205`):** Wrap transactional reservation service calls in a helper retrying up to **3 attempts** with short random jitter (e.g., 20–80 ms) on transient InnoDB deadlock/lock-wait timeout errors, logging retries; return structured `409` or `503` if retries are exhausted.
3. Keep transactions short — perform image processing, logging formatters, or optional email sends **outside** the `transaction.atomic()` block (using `transaction.on_commit()` for notifications).
4. Use explicit HTTP `409 Conflict` responses with structured codes (`INSUFFICIENT_INVENTORY`, `ROOM_CONFLICT`, `ROOM_NOT_READY`, `INVALID_STATUS_TRANSITION`).

---

## 6. Proxy, HTTPS, Client IP & Timezone Configuration

Because cPanel Apache/LiteSpeed terminates TLS in front of Passenger WSGI (`MAJ-02`):
- Configure `SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')` and `USE_X_FORWARDED_HOST = True` in `production.py` to prevent redirect loops and preserve HTTPS awareness.
- Extract `audit_logs.ip_address` using a trusted proxy helper (only trusting the appropriate `X-Forwarded-For` hop from the local proxy rather than arbitrary spoofed client headers).
- Define an explicit authoritative `TIME_ZONE` setting matching **Amadu Hotel's local timezone (`TBD` pending client confirmation)**; use `timezone.localdate()` consistently for `FR-018` (past check-in validation), `FR-029` (Today's Arrivals / Today's Departures), and `BR-018` (same-day booking cutoff).
