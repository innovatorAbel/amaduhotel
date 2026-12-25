# User Journeys — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-UX-002` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

Every journey covers normal flow plus key **loading, empty, error, success, and permission-denied** states.

---

## Journey 1: Public Website Visitor (Discovery & Trust)
- **Actor:** Prospective international/national guest (desktop or mobile).
- **Goal:** Understand Amadu Hotel, inspect rooms/facilities/testimonials/gallery, and decide whether to request a stay.
- **Screens:** `SCR-PUB-01` → `SCR-PUB-02` / `SCR-PUB-03` → `SCR-PUB-04` / `SCR-PUB-05` / `SCR-PUB-06` / `SCR-PUB-07`.

| Step | User Action | Normal Outcome | Key States Handled |
| :---: | :--- | :--- | :--- |
| 1 | Lands on `/` (`SCR-PUB-01`) | Views logo, hero visual, story teaser, room preview, verified testimonials, CTA | **Loading:** Subtle hero/card skeletons. **Error:** Graceful retry banner if API unreachable. |
| 2 | Opens `/rooms` (`SCR-PUB-03`) & selects category | Views full room details, images, capacity, nightly rate, amenities (`SCR-PUB-04`) | **Empty:** "No rooms currently available to browse. Please contact reception." |
| 3 | Browses `/facilities` & `/gallery` | Views active facilities; opens keyboard-accessible photo lightbox | **Empty:** Clean placeholder hiding empty sections rather than blank boxes. |
| 4 | Opens `/contact` (`SCR-PUB-07`) | Views verified phone, email, address, check-in/out policy, directions | **Loading:** Skeleton blocks. |
| 5 | Clicks "Request Reservation" | Navigates to `/reserve` with selected category pre-filled | — |

---

## Journey 2: Guest Submitting a Reservation Request
- **Actor:** Prospective guest (`ANONYMOUS`).
- **Goal:** Submit a valid room reservation request without creating an account or paying online.
- **Screens:** `SCR-PUB-04` (or header CTA) → `SCR-RES-01` → `SCR-RES-02`.

```mermaid
flowchart LR
    A["Select Category & Dates"] --> B["Enter Guest Count & Contact Info"]
    B --> C{"Client + Server Validation"}
    C -->|"Invalid"| D["Inline Field Errors (Dates/Capacity/Email)"]
    D --> B
    C -->|"Valid & Throttled OK"| E["PENDING Reservation Created"]
    E --> F["Reference Code AMD-YYYY-XXXXXX + Approval Notice"]
```

- **Loading:** Submit button disables with spinner ("Submitting request…") to prevent double submission.
- **Error States:**
  - Inline Zod/DRF field errors (`check_out <= check_in`, past check-in in hotel timezone, guest count > category max, invalid phone/email).
  - `429 Too Many Requests`: Clear message asking guest to wait briefly before retrying.
  - Inactive category or network error: Preserves user-entered form values and displays non-destructive retry banner.
- **Success (`SCR-RES-02`):** Displays unique `AMD-YYYY-XXXXXX` reference code, summary of requested category/dates/guests, and prominent notice: **"Your request is pending reception approval. This is not yet a confirmed booking."**

---

## Journey 3: Receptionist Managing Reservations (Intake & Approval)
- **Actor:** `RECEPTIONIST` (or `ADMIN`).
- **Goal:** Review incoming `PENDING` requests, approve/reject, create manual walk-in/phone bookings, edit or cancel reservations.
- **Screens:** `SCR-AUT-01` → `SCR-REC-01` → `SCR-REC-02` → `SCR-REC-03` / `SCR-REC-04`.

| Step | Action | System Behavior |
| :---: | :--- | :--- |
| 1 | Signs in at `/staff/login` | Redirects to `/reception` dashboard (`SCR-REC-01`). |
| 2 | Views pending badge & clicks through | Opens `/reception/reservations?status=PENDING` (`SCR-REC-02`). |
| 3 | Opens a request (`SCR-REC-03`) | Shows guest info, dates, category, current status history, valid actions only. |
| 4 | Clicks **Approve** (or **Reject** with reason) | Runs locked transaction on backend; refreshes dashboard & status timeline. |
| 5 | Creates Manual Booking (`SCR-REC-04`) | Same date/capacity/availability validation rules as online requests. |

- **Loading:** Table & KPI card skeletons during fetches; action button spinner during mutation.
- **Empty:** "No pending reservation requests right now."
- **Error States:**
  - `409 INSUFFICIENT_INVENTORY`: Clear alert explaining which night(s) lack remaining capacity; reservation remains `PENDING`.
  - `409 INVALID_STATUS_TRANSITION`: Toast advising refresh because status changed elsewhere.
  - `401 Session Expired`: Redirects to `/staff/login` preserving return path.
- **Permission Denied:** Navigating to `/admin-portal/...` displays `SCR-AUT-02` (403 Access Denied) with link back to `/reception`.

---

## Journey 4: Receptionist Assigning Rooms & Managing Check-In / Check-Out
- **Actor:** `RECEPTIONIST` (or `ADMIN`).
- **Goal:** Assign conflict-free physical rooms, check arriving guests in, check departing guests out, and update room readiness.
- **Screens:** `SCR-REC-01` → `SCR-REC-03` → `SCR-REC-06`.

```mermaid
flowchart LR
    A["APPROVED Reservation"] --> B["Open Assign Room Modal"]
    B --> C["Select Active Matching-Category Room"]
    C -->|"409 Conflict"| D["Show Conflict Alert & Refresh List"]
    C -->|"Assigned"| E{"Room Status == AVAILABLE?"}
    E -->|"No (CLEANING/MAINT)"| F["Block Check-In (409 ROOM_NOT_READY)"]
    E -->|"Yes"| G["Check In -> CHECKED_IN (Room OCCUPIED)"]
    G --> H["Check Out -> CHECKED_OUT (Room CLEANING*)"]
```
*\*`CLEANING` proposed pending `BR-015` client confirmation.*

- **Loading:** Room picker shows loading state while querying conflict-free rooms for `[check_in, check_out)`.
- **Empty:** If zero eligible physical rooms exist for that category/dates, show empty state linking to `SCR-REC-06` (reconciliation check).
- **Success:** Immediate toast + updated room badge + new entry appended to reservation status history timeline.

---

## Journey 5: Administrator Managing Hotel Operations
- **Actor:** `ADMIN` only.
- **Goal:** Configure room categories & inventory, register physical rooms, resolve inventory mismatches, manage staff accounts, and review audit logs.
- **Screens:** `SCR-ADM-01` → `SCR-ADM-02` / `SCR-ADM-03` / `SCR-ADM-09` / `SCR-ADM-10`.

- **Normal:** Create/edit categories (`inventory_count`, price, images), create/edit physical rooms, inspect reconciliation warnings (`SCR-ADM-02`/`SCR-ADM-03`), create staff accounts & toggle roles (`SCR-ADM-09`), inspect filterable immutable audit logs (`SCR-ADM-10`).
- **Error / Guardrails:**
  - Deactivating or recategorizing a physical room with active/future assignment → `409 Conflict` modal explaining the blocking reservation(s).
  - Deactivating the last remaining active `ADMIN` account → blocked with inline error.
  - Invalid image upload (oversized/non-image) → clear file error banner.
- **Permission Denied:** If a `RECEPTIONIST` attempts direct URL access or API call → `403` (`SCR-AUT-02`).

---

## Journey 6: Administrator Managing Website Content & Digital Menus
- **Actor:** `ADMIN` only.
- **Goal:** Keep hotel story, contact info, facilities, verified testimonials, gallery photos, and both display-only digital menus accurate.
- **Screens:** `SCR-ADM-04`, `SCR-ADM-05`, `SCR-ADM-06`, `SCR-ADM-07`, `SCR-ADM-08`.

- **Normal:** Edit `hotel_content` & operational `hotel_settings` (`SCR-ADM-05`); manage facilities (`SCR-ADM-06`); record testimonial verification (`is_verified` + `permission_granted`) before publishing (`SCR-ADM-07`); upload permission-cleared gallery photos (`SCR-ADM-08`); edit `RESTAURANT` and `ROOM_SERVICE` menu categories, items, prices, photos, and visibility/availability toggles (`SCR-ADM-04`).
- **Guardrails:**
  - Attempting to activate a testimonial without **both** `is_verified` and `permission_granted` → server-blocked warning banner (`FR-039`).
  - Attempting to activate a gallery image without `permission_granted` → server-blocked warning banner (`FR-040`).
  - Duplicate menu category name within the same menu type → inline validation error (`UNIQUE(menu_type, name)`).
- **Success:** Confirmation toast + live reflection on public routes and `/menu/restaurant` / `/menu/room-service`.
