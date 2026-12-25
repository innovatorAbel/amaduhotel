# Acceptance Criteria — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-QA-002` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

Every functional requirement (`FR-001`–`FR-045`, plus `FR-036b`) has explicit, testable acceptance criteria below.

---

## Module A: Premium Hotel Website
| FR | Acceptance Criteria |
| :--- | :--- |
| **FR-001** | Given a visitor opens `/`, the homepage renders in English with the Amadu Hotel logo, story teaser, active room categories, facilities preview, verified testimonials preview, and a visible reservation CTA across mobile (360px) and desktop (1440px). |
| **FR-002** | Given a visitor opens `/about`, hotel story/introduction content loaded from `hotel_content` displays cleanly with zero hardcoded fake copy. |
| **FR-003** | Given active facilities exist, `/facilities` renders each facility's name, description, and image/icon in `display_order`; inactive facilities are excluded. |
| **FR-004** | Given active room categories exist, `/rooms` lists them and `/rooms/:slug` displays description, capacity, nightly price, amenities, image gallery, and a "Request Reservation" button pre-selecting that category. |
| **FR-005** | Given testimonials exist in mixed states, only those with `is_active=true`, `is_verified=true`, AND `permission_granted=true` are returned by `/public/testimonials/` and shown in the UI. |
| **FR-006** | Given gallery images exist, `/gallery` displays active permission-cleared images filterable by category, and selecting an image opens an accessible full-size lightbox. |
| **FR-007** | Given hotel contact data is saved in CMS, `/contact` displays address, phone, email, check-in/out policy, and directions/map link accurately. |
| **FR-008** | A visitor can navigate directly to `/reserve` from the header navigation, homepage hero CTA, and any room detail page. |

## Module B: Room Category Management
| FR | Acceptance Criteria |
| :--- | :--- |
| **FR-009** | Admin can create and update a room category with all required fields; invalid inputs (missing name, negative price, capacity < 1) return field-level validation errors. |
| **FR-010** | Admin can set/update `inventory_count` independently of physical room count; negative values are rejected by server and DB constraint. |
| **FR-011** | Toggling a category inactive removes it from `/public/room-categories/`, rejects new reservation requests targeting it, and leaves existing historical reservations intact. |
| **FR-012** | Admin can upload valid images (`jpg`/`png`/`webp`), set one primary image, reorder images, edit alt text, and remove images; invalid file types/sizes are rejected. |

## Module C: Physical Room Management
| FR | Acceptance Criteria |
| :--- | :--- |
| **FR-013** | Admin can register a physical room with a unique `room_number` and mandatory `room_category_id`; duplicate room numbers return `400` validation error. |
| **FR-014** | Authorized staff can update `operational_status` among the 5 approved enum values, and changes persist and reflect in room availability lists. |
| **FR-015** | Attempting to deactivate or change the category of a physical room with an active/future `ACTIVE` assignment returns `409 Conflict` with a descriptive message. |
| **FR-016** | The reconciliation view displays per category: `inventory_count`, total active physical rooms, operational physical rooms, and a visible mismatch indicator when counts differ. |

## Module D: Reservation Management
| FR | Acceptance Criteria |
| :--- | :--- |
| **FR-017** | Submitting `/reserve` creates a reservation with `status = PENDING` and `source_channel = WEBSITE`, linked to a guest record, regardless of any client-supplied status payload. |
| **FR-018** | Submitting `check_out_date <= check_in_date`, past check-in (public), or guest count exceeding category max fails validation on both client and server. |
| **FR-019** | Successful submission displays a unique `AMD-YYYY-XXXXXX` reference code and explicitly states the booking is pending reception approval and not yet confirmed. |
| **FR-020** | Reception can approve or reject a `PENDING` reservation with optional note/reason; invalid source states (e.g., approving `CANCELLED`) return `409`. |
| **FR-021** | Under concurrent MySQL approval requests competing for the last remaining unit, exactly one succeeds (`200`) and all others fail (`409 INSUFFICIENT_INVENTORY`); back-to-back stays sharing a checkout/checkin day are allowed. |
| **FR-022** | Manual reservations created by Reception enforce the exact same date, capacity, and transactional availability checks as online requests. |
| **FR-023** | Editing dates or category on an `APPROVED` reservation re-runs transactional availability validation under ascending lock order, **atomically synchronizes `room_assignments` dates** (rejecting `409` if the assigned room conflicts), and **automatically marks any `ACTIVE` assignment `RELEASED`** when `room_category_id` changes. |
| **FR-024** | Cancelling a `PENDING` or `APPROVED` reservation sets `status = CANCELLED`, releases any `ACTIVE` room assignment (`RELEASED`), and frees inventory for those dates. |
| **FR-025** | Assigning a physical room enforces matching category, active/non-`OUT_OF_SERVICE` status, and zero overlapping `ACTIVE` assignments under row-level locking. |
| **FR-026** | Check-in succeeds only for `APPROVED` reservations with an assigned physical room whose `operational_status` is **`AVAILABLE`** (returning `409 ROOM_NOT_READY` if `CLEANING`/`MAINTENANCE`/`OUT_OF_SERVICE`/`OCCUPIED`); sets status to `CHECKED_IN`, records `checked_in_at`, and updates room status to `OCCUPIED`. |
| **FR-027** | Check-out succeeds only for `CHECKED_IN` reservations; sets status to `CHECKED_OUT`, marks assignment `COMPLETED`, records `checked_out_at`, and sets room status to `CLEANING` (`BR-015`). |
| **FR-028** | Every creation and lifecycle transition appends an immutable row to `reservation_status_history` visible in chronological order on the reservation detail page. |

## Module E: Reception Interface
| FR | Acceptance Criteria |
| :--- | :--- |
| **FR-029** | Reception dashboard displays accurate real-time counts for pending requests, today's arrivals, today's departures, occupied rooms, and occupancy percentage. |
| **FR-030** | Reception can filter/search reservations by reference, guest name, phone, email, status, category, source, and date range with paginated results. |
| **FR-031** | Reception can search guests, edit guest contact details, and inspect each guest's reservation history. |
| **FR-032** | Reservation detail displays only legally valid next-action buttons for the current status and refreshes dashboard/list data immediately after mutation. |

## Module F: Digital Menu (Display Only)
| FR | Acceptance Criteria |
| :--- | :--- |
| **FR-033** | `/menu/restaurant` displays only `RESTAURANT` active categories and visible items on mobile and desktop with zero ordering, cart, or payment UI. |
| **FR-034** | `/menu/room-service` displays only `ROOM_SERVICE` active categories and visible items separately from Restaurant, with zero automated ordering UI. |
| **FR-035** | Admin can create, edit, reorder, upload photos, and toggle availability/visibility for menu categories and items; hidden items immediately disappear from public menu APIs. |
| **FR-036** | Both menus resolve cleanly over HTTPS via permanent canonical URLs (`/menu/restaurant`, `/menu/room-service`) suitable for printed QR codes (`P0`). |
| **FR-036b** | *(Optional `P1`)* Admin can generate/download scannable SVG/PNG QR codes targeting the exact canonical menu URLs. |

## Module G: Content Management
| FR | Acceptance Criteria |
| :--- | :--- |
| **FR-037** | Admin can update global hotel info (`hotel_content`) and changes immediately reflect on public pages. |
| **FR-038** | Admin can create, edit, reorder, upload optional image, and activate/deactivate facilities. |
| **FR-039** | Admin can record verification metadata on testimonials; enabling `is_active=true` fails server-side unless both `is_verified=true` AND `permission_granted=true`. |
| **FR-040** | Admin can upload, categorize, caption, toggle permission/active status, and remove gallery images; enabling `is_active=true` fails server-side unless `permission_granted=true`. |

## Module H: Authentication, Authorization & Audit Logging
| FR | Acceptance Criteria |
| :--- | :--- |
| **FR-041** | Staff login/logout works via CSRF-protected session cookies; passwords are hashed; failed logins are rate-limited; inactive users cannot sign in. |
| **FR-042** | Unauthenticated calls to protected APIs return `401`; unauthorized UI navigation redirects to login or forbidden screen. |
| **FR-043** | `RECEPTIONIST` receives `403 Forbidden` on every Admin-only endpoint (`/admin/*`), regardless of UI manipulation. |
| **FR-044** | Admin can manage staff accounts and roles; deactivating the last active `ADMIN` account is blocked by server-side validation. |
| **FR-045** | Every sensitive action writes an immutable `audit_logs` entry containing actor, role snapshot, action, entity type/ID, summary, IP, and timestamp; Admin can filter/view logs read-only. |
