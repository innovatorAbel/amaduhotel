# Functional Requirements Specification

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-REQ-002` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` (Detailed requirements awaiting client confirmation; V1 scope boundaries approved) |

Priority Legend: **`P0`** = Launch-critical, **`P1`** = Important V1, **`P2`** = Optional V1 polish.

---

## Module A: Premium Hotel Website (Public, English Only)

| ID | Requirement | Actor | Priority | Status |
| :--- | :--- | :--- | :---: | :--- |
| **FR-001** | The system shall display a responsive English homepage featuring Amadu Hotel's logo, brand story teaser, featured room categories, key facilities, verified testimonials preview, and a primary reservation CTA. | Public Guest | `P0` | `APPROVED` |
| **FR-002** | The system shall provide a dedicated Hotel Story / About page presenting hotel history, hospitality philosophy, and brand identity (`TBD` content managed via CMS). | Public Guest | `P0` | `APPROVED` |
| **FR-003** | The system shall display active hotel facilities and services with title, description, and optional image/icon. | Public Guest | `P0` | `APPROVED` |
| **FR-004** | The system shall list active room categories and provide a detail view showing full description, guest capacity, nightly rate (currency `TBD`), amenities, photography gallery, and a direct "Request Reservation" action. | Public Guest | `P0` | `APPROVED` |
| **FR-005** | The system shall display only guest testimonials that are marked **active**, **verified**, and **permission-granted** by an Administrator. | Public Guest | `P0` | `APPROVED` |
| **FR-006** | The system shall display a categorized photo gallery of active, permission-cleared hotel images with a full-size responsive lightbox view. | Public Guest | `P0` | `APPROVED` |
| **FR-007** | The system shall display hotel contact information, address, phone, email, check-in/out information, and location/directions (`TBD` until client supplies data). | Public Guest | `P0` | `APPROVED` |
| **FR-008** | The system shall provide a direct reservation request entry point accessible from the header navigation, homepage, and each room category detail page. | Public Guest | `P0` | `APPROVED` |

---

## Module B: Room Category Management (Administration)

| ID | Requirement | Actor | Priority | Status |
| :--- | :--- | :--- | :---: | :--- |
| **FR-009** | The system shall allow Administrators to create, view, and edit room categories including name, URL slug, short summary, full description, max adults, max children, max total guests, base nightly price, currency code, and amenities list. | Admin | `P0` | `APPROVED` |
| **FR-010** | The system shall allow Administrators to configure category-level `inventory_count` (bookable units) independently from physical room records, rejecting negative integers. | Admin | `P0` | `APPROVED` |
| **FR-011** | The system shall allow Administrators to activate or deactivate a room category. Deactivated categories must be hidden from the public website and blocked from new reservation requests while preserving all historical reservations. | Admin | `P0` | `APPROVED` |
| **FR-012** | The system shall allow Administrators to upload, reorder, designate as primary, add alt text to, and remove room category images. | Admin | `P0` | `APPROVED` |

---

## Module C: Physical Room Management (Administration + Reception Read)

| ID | Requirement | Actor | Priority | Status |
| :--- | :--- | :--- | :---: | :--- |
| **FR-013** | The system shall allow Administrators to register and edit physical rooms with a unique room number, optional floor/wing label, assigned room category (mandatory FK), operational notes, and active status. | Admin | `P0` | `APPROVED` |
| **FR-014** | The system shall track each physical room's operational status (`AVAILABLE`, `OCCUPIED`, `CLEANING`, `MAINTENANCE`, `OUT_OF_SERVICE`) and allow authorized staff to update statuses per role rules. | Admin / Receptionist | `P0` | `APPROVED` |
| **FR-015** | The system shall prevent deactivating, changing the category of, or archiving a physical room that has any active or future overlapping `APPROVED` or `CHECKED_IN` assignment. | Admin | `P0` | `APPROVED` |
| **FR-016** | The system shall provide a reconciliation view comparing each room category's configured `inventory_count` against the count of active physical rooms and operational (non-out-of-service) rooms in that category, flagging mismatches. | Admin / Receptionist | `P0` | `APPROVED` |

---

## Module D: Reservation Management (Public + Reception)

| ID | Requirement | Actor | Priority | Status |
| :--- | :--- | :--- | :---: | :--- |
| **FR-017** | The system shall allow Public Guests to submit a reservation request containing: selected active room category, check-in date, check-out date, adult/child guest counts, full name, email, phone number, and optional special requests. Every public request must be created with status `PENDING`. | Public Guest | `P0` | `APPROVED` |
| **FR-018** | The system shall validate on both client and server that `check_out_date > check_in_date`, check-in is not in the past for public requests, guest count does not exceed category capacity, and required contact fields are valid. | System | `P0` | `APPROVED` |
| **FR-019** | Upon successful submission, the system shall return and display a unique human-readable reservation reference code (e.g., `AMD-YYYY-XXXXXX`) with an explicit notice that the booking is **pending reception approval and not yet confirmed**. | System | `P0` | `APPROVED` |
| **FR-020** | The system shall allow Receptionists (and Admins) to `APPROVE` or `REJECT` a `PENDING` reservation, with optional internal notes and a rejection reason recorded in history. | Receptionist / Admin | `P0` | `APPROVED` |
| **FR-021** | During reservation approval (and manual `APPROVED` creation or date/category edits), the system shall execute inside a MySQL InnoDB transaction using deterministic ascending-order row-level locking (`SELECT ... FOR UPDATE` on all involved `room_categories` rows ordered by ascending `id`) with bounded deadlock retry (MySQL `1213`) to verify remaining category availability across every night in `[check_in_date, check_out_date)` before committing. Overbooking under concurrent approvals must be prevented. | System | `P0` | `APPROVED` |
| **FR-022** | The system shall allow Receptionists (and Admins) to create manual reservations (e.g., walk-in, phone, email) specifying source channel, creating them as `PENDING` or directly `APPROVED` subject to the **exact same availability and validation rules** as online requests. | Receptionist / Admin | `P0` | `APPROVED` |
| **FR-023** | The system shall allow Receptionists (and Admins) to edit reservation details (dates, room category, guest count, guest contact info, special requests, internal notes) on eligible statuses (`PENDING`, `APPROVED`, and limited guest/note edits on `CHECKED_IN`). Whenever dates or category change on an `APPROVED` reservation, the transaction must re-validate category availability under ascending lock order, synchronize `room_assignments` dates atomically (verifying zero conflicts for the assigned physical room), and automatically `RELEASE` any existing `ACTIVE` room assignment if `room_category_id` changes. | Receptionist / Admin | `P0` | `APPROVED` |
| **FR-024** | The system shall allow Receptionists (and Admins) to cancel a `PENDING` or `APPROVED` reservation (`-> CANCELLED`) with an optional cancellation reason, immediately releasing any consumed category inventory and releasing any assigned physical room assignment. | Receptionist / Admin | `P0` | `APPROVED` |
| **FR-025** | The system shall allow Receptionists (and Admins) to assign (or reassign) an active, category-matching physical room to an `APPROVED` (or `CHECKED_IN` move) reservation, preventing overlapping active assignments for the same physical room across `[check_in_date, check_out_date)` using transactional locking. | Receptionist / Admin | `P0` | `APPROVED` |
| **FR-026** | The system shall allow Receptionists (and Admins) to check in an `APPROVED` reservation (`-> CHECKED_IN`) only if a physical room is assigned **and** that room's `operational_status` is strictly `AVAILABLE` at check-in time (returning `409 ROOM_NOT_READY` otherwise), recording the actual check-in timestamp and setting the physical room status to `OCCUPIED`. | Receptionist / Admin | `P0` | `APPROVED` |
| **FR-027** | The system shall allow Receptionists (and Admins) to check out a `CHECKED_IN` reservation (`-> CHECKED_OUT`), recording the actual check-out timestamp, closing the room assignment, and transitioning the physical room status to `CLEANING` (`PROPOSED`; see `BR-015`). | Receptionist / Admin | `P0` | `APPROVED` |
| **FR-028** | The system shall maintain and display an immutable chronological status and action history for every reservation (previous status, new status, actor, timestamp, reason/notes). | Receptionist / Admin | `P0` | `APPROVED` |

---

## Module E: Reception Interface

| ID | Requirement | Actor | Priority | Status |
| :--- | :--- | :--- | :---: | :--- |
| **FR-029** | The system shall provide a Reception Dashboard summarizing: `PENDING` reservation count, Today's Arrivals (`APPROVED` with `check_in_date = today`), Today's Departures (`CHECKED_IN` with `check_out_date = today`), currently occupied rooms count, and overall occupancy rate. | Receptionist / Admin | `P0` | `APPROVED` |
| **FR-030** | The system shall allow Receptionists to search and filter reservations by reference code, guest name, phone, email, status, room category, source channel, and check-in/check-out date range, with server-side pagination. | Receptionist / Admin | `P0` | `APPROVED` |
| **FR-031** | The system shall provide a Guest Directory where Receptionists can search guests, view/update contact details, and inspect a guest's past, active, and upcoming reservations. | Receptionist / Admin | `P0` | `APPROVED` |
| **FR-032** | The system shall provide clear, single-action controls on reservation detail and dashboard views for Approve, Reject, Assign Room, Check In, Check Out, and Cancel, showing only legally valid transitions for the current status. | Receptionist / Admin | `P0` | `APPROVED` |

---

## Module F: Digital Menu (Display Only + QR Access)

| ID | Requirement | Actor | Priority | Status |
| :--- | :--- | :--- | :---: | :--- |
| **FR-033** | The system shall display the **Restaurant Menu** on a dedicated mobile-first public route (`/menu/restaurant`) grouped by active menu categories, showing item name, description, price (currency `TBD`), optional dietary tags, and food photograph. **Display-only: no cart, checkout, or ordering.** | Public Guest | `P0` | `APPROVED` |
| **FR-034** | The system shall display the **Room-Service Menu** on a separate dedicated mobile-first public route (`/menu/room-service`) grouped by active menu categories, showing item name, description, price, optional dietary tags, and food photograph. **Display-only: no automated ordering or payment.** | Public Guest | `P0` | `APPROVED` |
| **FR-035** | The system shall allow Administrators to create, edit, reorder, upload/replace photographs for, and toggle availability/visibility of menu categories and menu items scoped to `RESTAURANT` or `ROOM_SERVICE`. | Admin | `P0` | `APPROVED` |
| **FR-036** | The system shall provide canonical, permanent, QR-code-friendly public URLs for both menus (`/menu/restaurant` and `/menu/room-service`) over HTTPS so printed QR codes remain valid permanently. | Admin / Public Guest | `P0` | `APPROVED` |
| **FR-036b** | The system may provide an in-app downloadable/printable QR code image generator (SVG/PNG) inside the Admin portal targeting the canonical menu URLs (`ADR-010`). Static QR files generated externally also satisfy V1 launch. | Admin | `P1` | `PROPOSED` |

---

## Module G: Content Management (Administration)

| ID | Requirement | Actor | Priority | Status |
| :--- | :--- | :--- | :---: | :--- |
| **FR-037** | The system shall allow Administrators to manage global hotel content: hotel name, tagline, story/about text, address, phone, email, check-in/out policy text, directions, and optional map coordinates/embed link. | Admin | `P0` | `APPROVED` |
| **FR-038** | The system shall allow Administrators to create, edit, reorder, upload an optional image for, and activate/deactivate hotel facilities and services. | Admin | `P0` | `APPROVED` |
| **FR-039** | The system shall allow Administrators to create, edit, reorder, activate/deactivate, and record verification metadata (`is_verified`, `permission_granted`, `verified_by`, `verified_at`, optional source note) for guest testimonials. Publishing must be blocked unless both `is_verified` and `permission_granted` are `true`. | Admin | `P0` | `APPROVED` |
| **FR-040** | The system shall allow Administrators to upload, caption, categorize, reorder, mark permission-cleared (`permission_granted`), and activate/deactivate gallery images. Publishing (`is_active = true`) must be blocked server-side unless `permission_granted` is `true`. | Admin | `P0` | `APPROVED` |

---

## Module H: Authentication, Authorization & Audit Logging

| ID | Requirement | Actor | Priority | Status |
| :--- | :--- | :--- | :---: | :--- |
| **FR-041** | The system shall provide secure staff login and logout using Django password hashing (Argon2 or PBKDF2), account active checks, rate limiting on failed attempts, and CSRF-protected session authentication (`PROPOSED`; see `ADR-005`). | Staff | `P0` | `APPROVED` |
| **FR-042** | The system shall enforce Role-Based Access Control (RBAC) with deny-by-default permissions on every protected backend API endpoint and frontend route guard for `ADMIN` and `RECEPTIONIST` roles. | System | `P0` | `APPROVED` |
| **FR-043** | The system shall deny `RECEPTIONIST` users access to room category creation/editing/pricing/inventory updates, physical room creation/deletion/category reassignment, menu management, CMS management, staff account management, and full audit log configuration. | System | `P0` | `APPROVED` |
| **FR-044** | The system shall allow Administrators to create, view, edit, assign roles (`ADMIN` / `RECEPTIONIST`), activate/deactivate, and trigger password resets for staff accounts. An Admin must not accidentally deactivate the last remaining active Admin account. | Admin | `P0` | `APPROVED` |
| **FR-045** | The system shall record immutable audit log entries (actor, role, action type, entity type, entity ID, summary/diff JSON, IP address, timestamp) for all sensitive operations including reservation lifecycle changes, manual bookings, room assignments, check-in/out, room/category edits, staff/role changes, and testimonial/content publishing. | System / Admin (Read) | `P0` | `APPROVED` |
