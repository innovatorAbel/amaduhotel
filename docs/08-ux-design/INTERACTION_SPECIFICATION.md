# Interaction Specification — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-UX-005` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

---

## 1. Reservation Request Workflow (`SCR-RES-01` → `SCR-RES-02`)
1. Guest selects active **Room Category** (pre-filled if arriving from `/rooms/:slug`).
2. Guest selects **Check-In** and **Check-Out** dates (auto-sets min check-out = check-in + 1 day; blocks past check-in dates in hotel timezone; respects `hotel_settings` max stay/lead days once confirmed).
3. Guest sets **Adults** (≥ 1) and **Children** (≥ 0), validated against `max_adults`, `max_children`, and `max_total_guests`.
4. Guest enters **Full Name**, **Email**, **Phone**, and optional **Special Requests**.
5. Live estimate sidebar shows nights count × category base rate (clearly labeled **"Estimated stay total — payment handled at hotel upon approval"**).
6. Submit triggers inline Zod validation → POST `/public/reservations/` (button disabled with spinner).
7. On `201 Created` → transitions to `SCR-RES-02` displaying `AMD-YYYY-XXXXXX` reference code and mandatory approval notice.
8. On `400` / `429` / network error → preserves all user inputs and shows targeted inline/banner message.

---

## 2. Reception Approval / Rejection / Cancellation Workflow (`SCR-REC-03`)
- **Action visibility matrix:** Only legally valid buttons appear for the current reservation status (`BR-005`–`BR-007`):
  - `PENDING`: **Approve**, **Reject**, **Edit**, **Cancel**
  - `APPROVED`: **Assign / Change Room**, **Check In**, **Edit**, **Cancel**
  - `CHECKED_IN`: **Check Out**, **Move Room** (reassign), **Edit Notes/Contact**
  - `REJECTED` / `CANCELLED` / `CHECKED_OUT`: Read-only (history visible)
- **Confirmations:**
  - **Approve:** Lightweight confirm dialog showing dates, category, and note input; executes locked backend transaction. On `409 INSUFFICIENT_INVENTORY`, displays persistent error alert highlighting conflicting dates while keeping status `PENDING`.
  - **Reject** *(destructive)*: Required confirmation modal with optional rejection reason dropdown/text (e.g., *Fully Booked*, *Invalid Dates*, *Unreachable Guest*, *Other*).
  - **Cancel** *(destructive)*: Confirmation modal warning that **inventory and any assigned physical room will be immediately released**; includes optional reason (e.g., `"NO_SHOW"` per `BR-018`).
- **Feedback:** Immediate success toast + TanStack Query invalidation of `['reception', 'dashboard']`, `['reception', 'reservations']`, and detail history.

---

## 3. Room Assignment Workflow (`SCR-REC-03`)
1. Receptionist clicks **Assign Room** (or **Change Room**) on an `APPROVED` (or `CHECKED_IN`) reservation.
2. Modal fetches only **active, matching-category physical rooms** with no overlapping `ACTIVE` assignments for `[check_in_date, check_out_date)`.
3. Each eligible room displays its `room_number`, optional `floor_label`, and current `operational_status` badge (`AVAILABLE`, `CLEANING`, `MAINTENANCE`). `OUT_OF_SERVICE` rooms are excluded.
4. Warning note shown if selected room is currently `CLEANING` or `MAINTENANCE` ("Eligible for future assignment; must be `AVAILABLE` before check-in").
5. Confirm executes locked assignment transaction. If another session grabbed the room concurrently (`409 ROOM_CONFLICT`), modal refreshes list and shows clear conflict alert.

---

## 4. Check-In / Check-Out Workflow (`SCR-REC-03`)
- **Check In (`APPROVED` → `CHECKED_IN`):**
  - Disabled/blocked with clear tooltip if **no physical room is assigned** ("Assign a room before checking in").
  - If assigned room's status is not `AVAILABLE`, server returns `409 ROOM_NOT_READY` with alert offering a quick link to update room status (`SCR-REC-06`).
  - Confirmation dialog summarizes guest name + room number + dates; confirming sets reservation `CHECKED_IN` and room `OCCUPIED`.
- **Check Out (`CHECKED_IN` → `CHECKED_OUT`):**
  - Confirmation dialog clearly notes: *"This closes the stay, releases the room assignment, and marks Room [X] as `CLEANING`"* (`BR-015` proposed).
  - Success toast + immediate dashboard departure/occupancy refresh.

---

## 5. Room Category Management Workflow (`SCR-ADM-02`)
- Create/Edit uses a slide-over drawer with tabs: **Details & Capacity**, **Pricing & Inventory**, **Images**.
- Editing `inventory_count` shows side-by-side active physical room count and flags any discrepancy live (`BR-001`).
- **Deactivate Category** *(destructive)*: Confirmation modal explaining it hides the category publicly and blocks new bookings while preserving historical reservations.
- **Image Upload:** Drag/drop or browse (`jpg`/`png`/`webp`, max 5 MB `PROPOSED`), live preview, reorder arrows/drag, "Set Primary" toggle (clears previous primary), required alt text prompt, delete confirmation.

---

## 6. Physical Room Management Workflow (`SCR-ADM-03` & `SCR-REC-06`)
- **Create/Edit (Admin):** Validates unique `room_number` and mandatory `room_category_id`.
- **Deactivate / Recategorize (Admin):** Confirmation modal; if active or future `ACTIVE` assignments exist, displays `409 Conflict` listing the blocking reservation reference code(s) (`FR-015`).
- **Status Update (Admin / Reception):** Inline status dropdown on `SCR-REC-06` (`AVAILABLE`, `CLEANING`, `MAINTENANCE`, `OUT_OF_SERVICE`) with immediate visual badge update (`OCCUPIED` managed via check-in/out lifecycle).

---

## 7. Menu Management Workflow (`SCR-ADM-04`)
- Explicit segmented tabs separate **Restaurant Menu** and **Room-Service Menu** so items are never accidentally cross-posted.
- Creating/editing categories validates `UNIQUE(menu_type, name)`.
- Item form supports name, description, price (`DECIMAL(10,2)`), optional dietary tags, photo upload, `display_order`, and independent **`is_visible`** (shown on menu) vs. **`is_available`** (shown with *"Currently Unavailable"* tag) toggles.
- **Zero ordering/cart/payment controls** anywhere.
- Optional **QR Code modal (`FR-036b`, `P1`)** previews permanent URL and offers PNG/SVG download.

---

## 8. Website Content Management Workflow (`SCR-ADM-05`–`08`)
- **Hotel Info & Settings (`SCR-ADM-05`):** Clear visual separation between public display fields (`hotel_content`) and operational policy controls (`hotel_settings`, marked pending client confirmation until approved). Unsaved-changes warning before leaving tab.
- **Testimonials (`SCR-ADM-07`):** Dual checkbox gate (`Verified` + `Permission Granted`) visually disables the **Publish (`Active`)** toggle until both are checked; backend enforces the same rule (`FR-039`).
- **Gallery (`SCR-ADM-08`):** Single checkbox gate (`Permission Granted`) disables **Publish (`Active`)** until checked; backend enforces the same rule (`FR-040`). Delete image requires destructive confirmation modal explaining permanent file removal.

---

## 9. Destructive & Sensitive Action Guardrails Summary

| Action | Risk | Required Confirmation |
| :--- | :--- | :--- |
| Reject / Cancel Reservation | Medium–High | Modal + reason input + release warning |
| Check Out Guest | Medium | Modal confirming room status change |
| Deactivate Room Category / Physical Room | High | Modal explaining visibility/booking impact (+ `409` block if assigned) |
| Delete Gallery / Category Image | Medium | Modal confirming permanent removal |
| Deactivate Staff User / Change Role | High | Modal (+ hard block on last active `ADMIN`) |
| Publish Testimonial / Gallery Image | Legal / Rep. | Explicit verification/permission gate checkboxes |
