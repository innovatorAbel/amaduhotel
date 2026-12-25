# Development Milestones — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-IMP-002` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

*Calendar target dates: `TBD` pending client confirmation.*

---

## M0: Project Foundation & Documentation (`COMPLETE — PENDING APPROVAL`)
- **Objective:** Establish complete requirements, architecture, DB design, implementation plan, and QA documentation before writing code.
- **Deliverables:** Root `README.md` + `docs/01-*` through `docs/06-*` + `PROJECT_STATUS.md`.
- **Dependencies:** Project brief.
- **Priority:** `P0`
- **Acceptance Criteria:** All 23 foundation documents exist, trace cleanly across `FR`/`NFR`/`BR`/`DB`/`QA`, and flag all `TBD` client info.
- **Testing:** Documentation traceability audit.
- **Effort:** Completed.

---

## M1: Project Scaffolding & Hosting Compatibility Verification
- **Objective:** Verify cPanel hosting compatibility and initialize clean Django 5.2 + React/Vite/TS monorepo structure with MySQL InnoDB local dev database.
- **Deliverables:** Verified hosting checklist, `backend/` Django 5.2 skeleton, `frontend/` Vite + React + TS + Tailwind skeleton, `.env.example`, lint/type-check scripts, base `roles` seed.
- **Tasks:** See `TASK-101`–`TASK-105`.
- **Dependencies:** Approval of M0 baseline; `ADR-005` confirmation; candidate cPanel host specs (`INFO-08`).
- **Priority:** `P0`
- **Acceptance Criteria:** Backend runs health check against MySQL InnoDB; Frontend builds cleanly (`npm run build`); Passenger/Python 3.11+ confirmed on target host.
- **Testing:** Smoke check DB engine (`InnoDB`), TypeScript `tsc --noEmit`, ESLint, Django `check`.
- **Estimated Effort:** 2–3 dev-days.

---

## M2: Auth, RBAC, Audit Logging & Room Inventory Foundation
- **Objective:** Implement Modules H, B, and C backend & admin UI core (`FR-009`–`FR-016`, `FR-041`–`FR-045`).
- **Deliverables:** `accounts`, `audit`, and `rooms` Django apps; migrations; staff login/logout/CSRF; RBAC permission classes; Admin UI for Staff, Room Categories (with images & `inventory_count`), Physical Rooms, and Reconciliation view.
- **Tasks:** See `TASK-201`–`TASK-207`.
- **Dependencies:** M1.
- **Priority:** `P0`
- **Acceptance Criteria:** `ADMIN` can manage categories, images, rooms, and staff; `RECEPTIONIST` is denied `403` on all Admin endpoints; audit entries logged automatically.
- **Testing:** Unit & API RBAC tests (`QA-005`–`QA-010`, `QA-028`–`QA-030`).
- **Estimated Effort:** 5–6 dev-days.

---

## M3: Reservation Engine & Concurrency Safety
- **Objective:** Implement Module D transactional backend (`FR-017`–`FR-028`) with MySQL row-level locking.
- **Deliverables:** `reservations` Django app (`guests`, `reservations`, `room_assignments`, `reservation_status_history`), transactional service layer (`approve`, `reject`, `cancel`, `manual`, `edit`, `assign_room`, `check_in`, `check_out`), DRF endpoints, throttling.
- **Tasks:** See `TASK-301`–`TASK-306`.
- **Dependencies:** M2; confirmation of `BR-013`, `BR-015`, `BR-016`, `BR-017`.
- **Priority:** `P0`
- **Acceptance Criteria:** Zero overbookings and zero overlapping room assignments under parallel threaded test; `PENDING` requests never deduct inventory; every transition logs history + audit entry.
- **Testing:** Automated lifecycle & multi-threaded concurrency tests (`QA-011`–`QA-019`).
- **Estimated Effort:** 6–7 dev-days.

---

## M4: Reception Operational Interface
- **Objective:** Deliver Module E frontend (`FR-029`–`FR-032`) optimized for the single receptionist.
- **Deliverables:** Reception Dashboard, searchable/paginated Reservations list, Reservation Detail with quick lifecycle actions & room assignment modal, Manual Booking form, Guest Directory, Physical Rooms status view, Reconciliation badge.
- **Tasks:** See `TASK-401`–`TASK-405`.
- **Dependencies:** M3.
- **Priority:** `P0`
- **Acceptance Criteria:** Receptionist can view today's arrivals/departures, approve/reject, create manual booking, assign room, check in/out in ≤ 3 clicks; conflict errors (`409`) display clearly.
- **Testing:** Component & E2E reception workflow tests (`QA-020`–`QA-022`).
- **Estimated Effort:** 4–5 dev-days.

---

## M5: CMS, Public Boutique Website & Reservation Form
- **Objective:** Deliver Module G (`FR-037`–`FR-040`) and Module A (`FR-001`–`FR-008`).
- **Deliverables:** `content` Django app + Admin CMS UI (hotel info, facilities, testimonials with verification gate, gallery); Public responsive English website grounded in actual Amadu Hotel logo & photography; direct reservation request form (`/reserve`).
- **Tasks:** See `TASK-501`–`TASK-506`.
- **Dependencies:** M2, M3; client logo (`INFO-02`), copy (`INFO-05`), verified testimonials (`INFO-06`), photography (`INFO-04` — needed before final visual sign-off).
- **Priority:** `P0`
- **Acceptance Criteria:** Unverified/unpermitted testimonials never appear publicly; responsive 360px–1920px; public reservation form creates `PENDING` record and displays reference code + approval notice.
- **Testing:** Public API/UI tests, testimonial verification gate test, mobile responsiveness QA (`QA-001`–`QA-004`, `QA-026`–`QA-027`).
- **Estimated Effort:** 7–9 dev-days.

---

## M6: Display-Only Digital Menus & QR Access
- **Objective:** Deliver Module F (`FR-033`–`FR-036`).
- **Deliverables:** `menus` Django app + Admin Menu Management UI; mobile-first public `/menu/restaurant` and `/menu/room-service` routes (strictly display-only); QR code target verification (optional in-app QR generator `P1`).
- **Tasks:** See `TASK-601`–`TASK-604`.
- **Dependencies:** M2; client menu data & photos (`INFO-07`).
- **Priority:** `P0` (`FR-033`–`FR-036` canonical URLs), `P1` (`FR-036b` in-app generator).
- **Acceptance Criteria:** Separate Restaurant and Room-Service pages render cleanly on mobile; no cart/order/payment controls exist; toggling visibility/availability immediately reflects publicly.
- **Testing:** Menu API/UI & QR URL verification (`QA-023`–`QA-025`).
- **Estimated Effort:** 3–4 dev-days.

---

## M7: Full QA, Security Hardening, cPanel Deployment & Handover
- **Objective:** Validate release readiness, deploy to verified cPanel production environment over HTTPS, verify backups, and train staff.
- **Deliverables:** Full QA pass report, production cPanel deployment (`Passenger` + static `dist/` + MySQL InnoDB + SSL), daily backup & dry-run restore confirmation, Admin & Reception quick-start handover guide, staff walkthrough.
- **Tasks:** See `TASK-701`–`TASK-706`.
- **Dependencies:** M4, M5, M6; purchased domain & hosting (`INFO-08`); final real content/photography/testimonials.
- **Priority:** `P0`
- **Acceptance Criteria:** All items in [RELEASE_CHECKLIST.md](../06-quality-assurance/RELEASE_CHECKLIST.md) signed off; zero open `Critical`/`High` defects; HTTPS & backups verified; Sponsor go-live approval.
- **Testing:** Full regression, security review, concurrency re-run on MySQL, Lighthouse mobile check, UAT sign-off.
- **Estimated Effort:** 4–5 dev-days.
