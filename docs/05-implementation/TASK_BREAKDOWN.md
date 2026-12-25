# Task Breakdown — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-IMP-003` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

---

## M1 — Scaffolding & Hosting Verification
| Task ID | Task Description | Related IDs | Priority |
| :--- | :--- | :--- | :---: |
| `TASK-101` | Verify target cPanel host: Python 3.11+/3.12+, Passenger WSGI, **MySQL ≥ 8.0.11 / MariaDB ≥ 10.6** InnoDB (no 5.7), `mysqlclient`/`PyMySQL`, SSH, AutoSSL, Pillow, backups | `NFR-007`, `NFR-018` | `P0` |
| `TASK-102` | Initialize Django 5.2 LTS + DRF project (`backend/`) with split settings & `.env.example` | `ADR-001`, `NFR-017` | `P0` |
| `TASK-103` | Configure MySQL InnoDB local dev DB connection and verify `utf8mb4` engine | `ADR-003`, `NFR-007` | `P0` |
| `TASK-104` | Initialize React + TypeScript + Vite + Tailwind + Router + TanStack Query + RHF + Zod (`frontend/`) | `ADR-002`, `NFR-017` | `P0` |
| `TASK-105` | Configure shared API client with CSRF/session credentials, linting, and type-checking scripts | `ADR-005` | `P0` |

## M2 — Auth, RBAC, Audit & Room Management
| Task ID | Task Description | Related IDs | Priority |
| :--- | :--- | :--- | :---: |
| `TASK-201` | Implement `accounts` app (`roles`, `staff_users`, seed `ADMIN`/`RECEPTIONIST`, auth endpoints, throttle) | `FR-041`–`FR-044`, `NFR-002`, `NFR-004` | `P0` |
| `TASK-202` | Implement `core` RBAC permission classes (`IsAdminOnly`, `IsReceptionistOrAdmin`) & image validator | `NFR-003`, `NFR-005` | `P0` |
| `TASK-203` | Implement `audit` app (`audit_logs`, helper service, Admin read-only endpoint) | `FR-045`, `BR-011` | `P0` |
| `TASK-204` | Implement `rooms` app (`room_categories`, `room_category_images`, `physical_rooms`, reconciliation endpoint) | `FR-009`–`FR-016`, `BR-001`, `BR-002` | `P0` |
| `TASK-205` | Build Staff Login page & protected route guards (`ADMIN` / `RECEPTIONIST`) | `FR-041`–`FR-043` | `P0` |
| `TASK-206` | Build Admin UI: Staff Accounts & Audit Log viewer | `FR-044`, `FR-045` | `P0` |
| `TASK-207` | Build Admin UI: Room Categories (with image upload & inventory), Physical Rooms & Reconciliation | `FR-009`–`FR-016` | `P0` |

## M3 — Reservation Engine & Concurrency Safety
| Task ID | Task Description | Related IDs | Priority |
| :--- | :--- | :--- | :---: |
| `TASK-301` | Implement `reservations` models (`guests`, `reservations`, `room_assignments`, `reservation_status_history`) | `FR-017`–`FR-028` | `P0` |
| `TASK-302` | Implement availability sweep-line check, ascending multi-category lock order (`ORDER BY id FOR UPDATE`), `room_assignments` sync/release, and bounded MySQL `1213` deadlock retry | `FR-021`, `FR-023`, `BR-005`–`BR-009`, `NFR-008` | `P0` |
| `TASK-303` | Implement reservation lifecycle services (`approve`, `reject`, `cancel`, `manual`, `edit`, `assign_room`, `check_in`, `check_out`) | `FR-020`–`FR-028`, `BR-010`, `BR-011` | `P0` |
| `TASK-304` | Expose Public `POST /public/reservations/` (throttled) + Reception endpoints + Dashboard stats query | `FR-017`–`FR-031`, `NFR-004`, `NFR-013` | `P0` |
| `TASK-305` | Implement optional SMTP email notification hook stubs (`transaction.on_commit`) | `ADR-008` | `P1` |
| `TASK-306` | Write automated pytest suite: concurrent approval, AB-BA deadlock retry, `room_assignments` date sync & category release, timezone boundaries | `QA-011`–`QA-019`, `QA-031`–`QA-033` | `P0` |

## M4 — Reception Operational Interface
| Task ID | Task Description | Related IDs | Priority |
| :--- | :--- | :--- | :---: |
| `TASK-401` | Build Reception layout & Dashboard (pending, arrivals, departures, occupancy, quick links) | `FR-029`, `NFR-015` | `P0` |
| `TASK-402` | Build searchable, filterable, paginated Reservations list | `FR-030`, `NFR-013` | `P0` |
| `TASK-403` | Build Reservation Detail with lifecycle action controls, room assignment modal & status history timeline | `FR-020`–`FR-028`, `FR-032` | `P0` |
| `TASK-404` | Build Manual Reservation creation modal/page | `FR-022`, `BR-010` | `P0` |
| `TASK-405` | Build Guest Directory & Physical Room status/reconciliation view | `FR-014`, `FR-016`, `FR-031` | `P0` |

## M5 — CMS, Public Website & Reservation Form
| Task ID | Task Description | Related IDs | Priority |
| :--- | :--- | :--- | :---: |
| `TASK-501` | Implement `content` app (`hotel_content`, `hotel_settings`, `facilities`, `testimonials`, `gallery_images`) + Admin APIs | `FR-037`–`FR-040`, `MAJ-04` | `P0` |
| `TASK-502` | Enforce dual testimonial verification gate (`FR-039`) & gallery permission gate (`FR-040`) server-side | `FR-005`, `FR-039`, `FR-040` | `P0` |
| `TASK-503` | Build Admin CMS UI for Hotel Info, Facilities, Testimonials & Gallery | `FR-037`–`FR-040` | `P0` |
| `TASK-504` | Establish brand design tokens (from real logo) & responsive public layout shell | `FR-001`, `NFR-014`, `NFR-016` | `P0` |
| `TASK-505` | Build Public pages: Home, Story/About, Rooms & Detail, Facilities, Gallery (lightbox), Contact/Directions | `FR-001`–`FR-007` | `P0` |
| `TASK-506` | Build Direct Reservation Request form (`/reserve`) with Zod validation & reference code confirmation | `FR-008`, `FR-017`–`FR-019` | `P0` |

## M6 — Digital Menus (Display Only + QR)
| Task ID | Task Description | Related IDs | Priority |
| :--- | :--- | :--- | :---: |
| `TASK-601` | Implement `menus` app (`menu_categories`, `menu_items`) scoped to `RESTAURANT` / `ROOM_SERVICE` | `FR-033`–`FR-035`, `ADR-007` | `P0` |
| `TASK-602` | Build Admin UI for Menu Categories & Items (images, prices, availability/visibility toggles) | `FR-035` | `P0` |
| `TASK-603` | Build mobile-first public `/menu/restaurant` & `/menu/room-service` pages (no ordering/cart) | `FR-033`, `FR-034`, `NFR-014` | `P0` |
| `TASK-604` | Ensure permanent canonical menu URLs (`P0`, `FR-036`) & optional in-app downloadable QR generator (`P1`, `FR-036b`) | `FR-036`, `FR-036b`, `ADR-010` | `P0` / `P1` |

## M7 — QA, Deployment & Handover
| Task ID | Task Description | Related IDs | Priority |
| :--- | :--- | :--- | :---: |
| `TASK-701` | Execute full QA test plan (`QA-001`–`QA-034`) & resolve all Critical/High defects | `QA_TEST_PLAN.md` | `P0` |
| `TASK-702` | Run Lighthouse mobile check, image optimization verification & accessibility spot-check | `NFR-011`, `NFR-016` | `P1` |
| `TASK-703` | Configure cPanel production: Passenger WSGI, `.htaccess` SPA fallback & `/media/` hardening, SSL/HTTPS, env vars | `NFR-001`, `NFR-006`, `NFR-018` | `P0` |
| `TASK-704` | Seed real hotel rooms, categories, verified testimonials, gallery, menus & production Admin account | `INFO-03`–`INFO-07` | `P0` |
| `TASK-705` | Configure daily MySQL + media backups and verify dry-run restore | `NFR-010` | `P0` |
| `TASK-706` | Complete Release Checklist, staff onboarding walkthrough & Admin/Reception quick-start guide | `RELEASE_CHECKLIST.md` | `P0` |
