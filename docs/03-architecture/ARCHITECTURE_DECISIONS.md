# Architecture Decision Records (ADR)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-ARC-002` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |

---

## ADR Summary Index

| ID | Decision | Status |
| :--- | :--- | :--- |
| **ADR-001** | Modular Monolithic Django 5.2 Backend | `APPROVED` |
| **ADR-002** | Single React + TypeScript + Vite SPA for All 3 Interfaces | `APPROVED` |
| **ADR-003** | MySQL with InnoDB Storage Engine | `APPROVED` |
| **ADR-004** | Category-Level Inventory + Separate Physical Room Assignment | `APPROVED` |
| **ADR-005** | Staff Auth: Same-Origin Session Cookie + CSRF (`/api/v1/`) | `CONDITIONALLY APPROVED` *(Verify cPanel topology before impl.)* |
| **ADR-006** | Deterministic Ascending Row-Level Locking + Bounded Deadlock Retry | `APPROVED` *(Amended v1.0.1)* |
| **ADR-007** | Display-Only Digital Menus Without Cart/Ordering Engine | `APPROVED` |
| **ADR-008** | Optional SMTP Email Notification Hooks (Disabled by Default) | `APPROVED` |
| **ADR-009** | Local cPanel Media Storage with Hardened Upload Controls | `CONDITIONALLY APPROVED` *(Verify controls before prod.)* |
| **ADR-010** | QR Code Strategy (`P0` Permanent URLs / `P1` In-App Generator) | `PROPOSED` *(Amended v1.0.1)* |

---

### ADR-001: Modular Monolithic Django 5.2 Backend
- **Status:** `APPROVED`
- **Context:** Amadu Hotel needs fast, maintainable delivery on cPanel Python hosting with a small operational footprint.
- **Decision:** Build one Django 5.2 LTS + DRF project partitioned into clean domain apps (`accounts`, `rooms`, `reservations`, `menus`, `content`, `audit`).
- **Consequences:** Simple deployment, shared database transactions across modules, zero distributed-system overhead.

### ADR-002: Single React + TypeScript + Vite SPA
- **Status:** `APPROVED`
- **Context:** Three interfaces (Public, Reception, Admin) share design tokens, API client helpers, and Zod/TypeScript types.
- **Decision:** One React SPA with route-level code splitting (`React.lazy`) so public visitors do not download Reception/Admin bundles.
- **Consequences:** Fast public load times, single frontend build pipeline (`npm run build`), straightforward cPanel static hosting.

### ADR-003: MySQL with InnoDB Storage Engine
- **Status:** `APPROVED`
- **Context:** Reservation approvals require strict ACID transactions and row-level locking on cPanel hosting. Django 5.2 LTS dropped support for MySQL 5.7.
- **Decision:** Use **MySQL 8.0.11+ (or MariaDB 10.6+)** with InnoDB (`utf8mb4_unicode_ci`) exclusively. MyISAM and MySQL 5.7 are prohibited. Verify `mysqlclient` wheel or `PyMySQL` fallback on cPanel.
- **Consequences:** Foreign keys enforced at DB level, reliable `SELECT ... FOR UPDATE` locking, Django 5.2 compatibility guaranteed.

### ADR-004: Separate Category Inventory and Physical Room Records
- **Status:** `APPROVED`
- **Context:** Guests book room categories; reception assigns physical rooms after approval.
- **Decision:** Keep `room_categories.inventory_count` distinct from `physical_rooms`, while providing a reconciliation API/UI view (`FR-016`) flagging mismatches.
- **Consequences:** Preserves brief flexibility; requires client confirmation on `BR-013` regarding mismatch behavior during approval.

### ADR-005: Staff Authentication via Same-Origin Session Cookie + CSRF
- **Status:** `CONDITIONALLY APPROVED` *(Owner Approved — Verify cPanel Compatibility Before Implementation)*
- **Context:** React SPA and Django API target ordinary cPanel hosting.
- **Decision:** Preferred topology is **same-origin** (`https://<domain>` + `/api/v1/`) using Django session authentication with `HttpOnly`, `Secure`, `SameSite=Lax` cookies and CSRF protection (`/api/v1/auth/csrf/`).
- **Condition:** Actual cPanel Apache/LiteSpeed + Passenger WSGI routing compatibility must be verified **before** implementation.
- **Fallback Alternative (if same-origin is infeasible):** Subdomain API (`https://api.<domain>/api/v1/`) with `django-cors-headers` restricted to the exact SPA origin (`CORS_ALLOW_CREDENTIALS=True`), explicit `CSRF_TRUSTED_ORIGINS`, careful cookie `Domain` scoping, and `SameSite=Lax` (or `None; Secure` only if cross-site). Do not move JWTs into `localStorage`.

### ADR-006: Deterministic Row-Level Locking & Bounded Deadlock Retry
- **Status:** `APPROVED` *(Amended in `v1.0.1` for `CRIT-01`)*
- **Context:** Concurrent approvals, category changes (`FR-023`), room status updates (`BR-013`), and room assignments must never overbook, double-assign, or suffer AB-BA deadlocks.
- **Decision:** Wrap all competing mutations in `transaction.atomic()` acquiring locks in **strict canonical ascending order**:
  1. All involved `room_categories` rows ordered by ascending `id` (`ORDER BY id FOR UPDATE`) — prevents AB-BA deadlocks when swapping categories.
  2. All involved `physical_rooms` rows ordered by ascending `id`.
  3. All involved `reservations` rows ordered by ascending `id`.
  Wrap mutation services in a bounded retry helper (up to 3 attempts with jitter) for MySQL InnoDB deadlock (`Error 1213`) / lock-wait timeout (`Error 1205`).
- **Consequences:** Eliminates race conditions and handles rare transient InnoDB deadlocks safely without Redis/external locks.

### ADR-007: Display-Only Digital Menus
- **Status:** `APPROVED`
- **Context:** Brief explicitly excludes online food ordering and automated room-service ordering in V1.
- **Decision:** Implement `menu_categories` and `menu_items` strictly for display and admin management, with separate `RESTAURANT` and `ROOM_SERVICE` menu types. No cart, order, or payment tables.
- **Consequences:** Fast delivery, minimal surface area; V2 ordering can be added cleanly later if approved.

### ADR-008: Optional SMTP Email Notification Hooks
- **Status:** `APPROVED`
- **Context:** Core reservation intake and approval workflows must never depend on external email reliability in V1.
- **Decision:** Provide optional SMTP notification hooks (`ENABLE_EMAIL_NOTIFICATIONS=False` by default) invoked via `transaction.on_commit()`. Email failures must be logged safely and **must never roll back or break core reservation workflows**. Activate only after SMTP credentials and operational templates are confirmed.

### ADR-009: Local cPanel Media Storage & Hardened Upload Controls
- **Status:** `CONDITIONALLY APPROVED` *(Verify Controls Before Production Readiness)*
- **Context:** No external CDN/S3 is budgeted for V1.
- **Decision:** Store uploaded images in local cPanel `/media/` organized by domain folder (`rooms/`, `gallery/`, `menus/`, `facilities/`). Mandatory controls:
  - Upload validation (magic-byte check via `Pillow`; allow `JPEG`, `PNG`, `WebP` only — disallow SVG).
  - File-size limits (e.g., 5 MB) & image resizing/EXIF stripping.
  - Access controls (Admin-only uploads; `/media/.htaccess` disables script execution & sets `X-Content-Type-Options: nosniff`).
  - Daily backup **and tested restoration verification** covering `/media/` alongside MySQL.
- **Condition:** Do **not** claim production readiness until all controls above are verified on target cPanel hosting.

### ADR-010: QR Code Strategy for Digital Menus
- **Status:** `PROPOSED` *(Amended in `v1.0.1` for `MAJ-05`)*
- **Context:** Guests need QR-code access to Restaurant and Room-Service menus.
- **Decision:** Permanent canonical public URLs (`/menu/restaurant`, `/menu/room-service`) are **mandatory `P0` (`FR-036`)**. An in-app downloadable SVG/PNG QR generator inside Admin is **optional `P1` (`FR-036b`)** — externally generated static QR codes pointing to the canonical URLs also satisfy V1 launch.
- **Confirmation Required:** Confirm whether printed QR codes should be generated in-app (`FR-036b`) or externally.
