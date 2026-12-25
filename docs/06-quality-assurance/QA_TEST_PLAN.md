# Quality Assurance Test Plan — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-QA-001` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

---

## 1. QA Strategy & Test Levels

| Test Level | Scope | Primary Tooling (Planned) | Gate |
| :--- | :--- | :--- | :--- |
| **Unit Tests** | Availability sweep-line math, date overlap rules, status transition guards, Zod schemas | `pytest`, Vitest | Every PR / milestone |
| **API Integration & RBAC Tests** | All DRF endpoints, permission matrix (`ANONYMOUS` / `RECEPTIONIST` / `ADMIN`), upload validation, throttling | `pytest` + DRF `APIClient` (MySQL InnoDB) | M2, M3, M5, M6, M7 |
| **Concurrency Tests** | Simultaneous reservation approvals & room assignments competing for the last unit/room | Multi-threaded `pytest` against real MySQL InnoDB | M3 & M7 (Mandatory) |
| **UI / Responsive / E2E Tests** | Public website, QR menus, reservation form, Reception 3-click flows, Admin CRUD | Manual cross-viewport + optional Playwright smoke | M4–M7 |
| **Security & Performance Checks** | HTTPS, cookies, CSRF, headers, upload safety, Lighthouse mobile | Manual checklist + Lighthouse | M7 |
| **User Acceptance Testing (UAT)** | Real staff walkthrough using actual Amadu Hotel data | Sponsor, Admin & Receptionist | Before Go-Live |

> [!WARNING]
> **Database Parity:** Concurrency tests (`QA-015`, `QA-017`) **must** run against **MySQL InnoDB**, never SQLite, because SQLite ignores row-level `SELECT ... FOR UPDATE` semantics.

---

## 2. Master Test Case Catalog (`QA-001` – `QA-034`)

### Module A: Public Hotel Website
| Test ID | Test Case | Covered FRs | Type |
| :--- | :--- | :--- | :--- |
| `QA-001` | Homepage, About, Facilities, Contact render CMS data responsively (360px, 768px, 1440px) with no horizontal overflow | `FR-001`–`FR-003`, `FR-007`, `NFR-014` | E2E / Visual |
| `QA-002` | Only active room categories appear publicly; detail page shows images, capacity, rate, amenities & reservation CTA | `FR-004`, `FR-008`, `FR-011` | Integration / E2E |
| `QA-003` | Only testimonials with `is_active=True`, `is_verified=True`, `permission_granted=True` appear publicly | `FR-005`, `FR-039` | API / Security |
| `QA-004` | Gallery renders only active permission-cleared images; lightbox opens/closes via click & keyboard (`Esc`) | `FR-006`, `NFR-016` | E2E / A11y |

### Module B: Room Category Management
| Test ID | Test Case | Covered FRs | Type |
| :--- | :--- | :--- | :--- |
| `QA-005` | Admin creates, edits, validates negative price/inventory rejection, and updates category details | `FR-009`, `FR-010` | API / UI |
| `QA-006` | Deactivating a category hides it publicly and blocks new bookings while retaining historical reservations | `FR-011` | Integration |
| `QA-007` | Image upload accepts valid `jpg`/`png`/`webp` within size limit; rejects spoofed/oversized/non-image files | `FR-012`, `NFR-005` | Security / API |

### Module C: Physical Room Management
| Test ID | Test Case | Covered FRs | Type |
| :--- | :--- | :--- | :--- |
| `QA-008` | Admin registers unique room numbers linked to mandatory category; duplicate room number rejected | `FR-013`, `BR-002` | API / DB |
| `QA-009` | Operational status transitions update correctly; room with active/future assignment cannot be deactivated or recategorized | `FR-014`, `FR-015` | API / Integration |
| `QA-010` | Reconciliation view accurately flags mismatch when `inventory_count != active_physical_rooms` | `FR-016`, `BR-001` | API / UI |

### Module D: Reservation Management & Concurrency
| Test ID | Test Case | Covered FRs | Type |
| :--- | :--- | :--- | :--- |
| `QA-011` | Public reservation submission creates `PENDING` record with unique `AMD-YYYY-XXXXXX` code & approval notice | `FR-017`, `FR-019` | E2E / API |
| `QA-012` | Validation rejects `check_out <= check_in`, past check-in (public), guest count > category max, invalid contact info | `FR-018`, `BR-008` | Unit / API |
| `QA-013` | Multiple `PENDING` requests for the same last available room succeed without consuming inventory | `FR-017`, `BR-007` | Integration |
| `QA-014` | Back-to-back stays `[Mon, Tue)` and `[Tue, Wed)` do **not** conflict (half-open interval) | `FR-021`, `BR-008` | Unit / DB |
| `QA-015` | **Concurrency:** 5 parallel approval threads compete for 1 remaining unit → **exactly 1** returns `200 OK`, **4** return `409 Conflict` | `FR-021`, `NFR-008` | Concurrency (MySQL) |
| `QA-016` | Rejection & Cancellation transition properly, record reason, release inventory & active room assignment | `FR-020`, `FR-024`, `BR-006` | Integration |
| `QA-017` | **Concurrency:** 2 parallel room assignments of the same physical room for overlapping dates → **exactly 1** succeeds, **1** returns `409` | `FR-025`, `BR-009`, `NFR-008` | Concurrency (MySQL) |
| `QA-018` | Manual booking (`WALK_IN`/`PHONE`) and date/category edit on `APPROVED` enforce identical availability checks | `FR-022`, `FR-023`, `BR-010` | Integration |
| `QA-019` | Check-in requires assigned physical room **with `operational_status == 'AVAILABLE'`** (rejects `CLEANING`/`MAINTENANCE` with `409 ROOM_NOT_READY`) & sets room `OCCUPIED`; check-out closes assignment & sets room `CLEANING` (`BR-015`); full history recorded | `FR-026`, `FR-027`, `FR-028` | Integration |

### Module E: Reception Interface
| Test ID | Test Case | Covered FRs | Type |
| :--- | :--- | :--- | :--- |
| `QA-020` | Dashboard accurately counts pending requests, today's arrivals, departures, and current occupancy | `FR-029` | Integration / UI |
| `QA-021` | Reservation search/filters (reference, guest, phone, email, status, category, date range) & pagination work cleanly | `FR-030`, `NFR-013` | API / UI |
| `QA-022` | Guest directory lookup, contact update, stay history, and single-action valid-transition buttons work cleanly | `FR-031`, `FR-032`, `NFR-015` | E2E / UAT |

### Module F: Digital Menu (Display Only)
| Test ID | Test Case | Covered FRs | Type |
| :--- | :--- | :--- | :--- |
| `QA-023` | `/menu/restaurant` and `/menu/room-service` display only their own active categories & items with zero cart/order/payment UI | `FR-033`, `FR-034`, `ADR-007` | E2E / Visual |
| `QA-024` | Admin creates/edits/reorders menu items, uploads photo, toggles availability/visibility → reflected publicly | `FR-035` | API / UI |
| `QA-025` | Permanent canonical QR URLs (`/menu/restaurant`, `/menu/room-service`) resolve over HTTPS on mobile; optional in-app QR generator (`FR-036b`) downloads valid scannable image | `FR-036`, `FR-036b`, `NFR-014` | Mobile Manual |

### Module G: Content Management
| Test ID | Test Case | Covered FRs | Type |
| :--- | :--- | :--- | :--- |
| `QA-026` | Admin updates hotel content and facilities; changes appear on public site | `FR-037`, `FR-038` | API / UI |
| `QA-027` | Attempting to publish testimonial (`is_active=True`) without `is_verified=True` AND `permission_granted=True` fails server-side validation | `FR-039` | API / Security |

### Module H: Auth, RBAC & Audit
| Test ID | Test Case | Covered FRs | Type |
| :--- | :--- | :--- | :--- |
| `QA-028` | Valid login sets `HttpOnly`/`Secure` cookie; invalid login throttled; deactivated staff blocked | `FR-041`, `NFR-001`, `NFR-004` | Security / API |
| `QA-029` | Unauthenticated requests to `/reception/*` and `/admin/*` return `401`; `RECEPTIONIST` calling `/admin/*` returns `403` | `FR-042`, `FR-043`, `BR-012` | Security / RBAC |
| `QA-030` | Admin staff management prevents deactivating last active Admin; sensitive actions write immutable `audit_logs` rows | `FR-044`, `FR-045`, `BR-011` | API / Integration |

### Second-Pass Remediation Edge-Case Tests (`v1.0.1`)
| Test ID | Test Case | Covered IDs | Type |
| :--- | :--- | :--- | :--- |
| `QA-031` | **Deadlock & Retry:** Two concurrent edits swap `APPROVED` reservations between Category A→B and B→A; ascending lock order prevents deadlock and bounded MySQL `1213` retry handles transient contention safely | `CRIT-01`, `FR-021`, `FR-023`, `NFR-008` | Concurrency (MySQL) |
| `QA-032` | **Assignment Sync & Release:** Extending dates on an `APPROVED` reservation with an `ACTIVE` assignment updates `room_assignments` dates atomically (or rejects `409` on room conflict); changing `room_category_id` automatically marks old assignment `RELEASED` | `CRIT-02`, `FR-023`, `BR-009` | Integration (MySQL) |
| `QA-033` | **Hotel Timezone Boundary:** "Today's Arrivals", "Today's Departures", and past check-in validation evaluate strictly against configured hotel `TIME_ZONE` rather than UTC midnight | `MAJ-02`, `FR-018`, `FR-029`, `NFR-006` | Unit / Integration |
| `QA-034` | **Gallery Permission Gate:** Attempting to activate a gallery image (`is_active=True`) when `permission_granted=False` fails server-side validation and never appears on `/public/gallery/` | `MAJ-06`, `FR-040` | API / Security |

---

## 3. Defect Severity & Release Gate

| Severity | Definition | Release Gate |
| :--- | :--- | :--- |
| **Critical** | Overbooking, double room assignment, auth/RBAC bypass, data loss, site outage | **0 open required** |
| **High** | Core workflow broken (`FR` failing), broken upload validation, broken HTTPS | **0 open required** |
| **Medium** | Non-blocking UI glitch, minor validation phrasing, optional `P1` issue | Documented workaround or fix |
| **Low** | Cosmetic polish, minor spacing | Backlog / optional |
