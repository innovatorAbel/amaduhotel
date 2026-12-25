# Screen Gap Analysis — Amadu Hotel (`M2.5`)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DES-004` |
| **Audit Date** | `2026-12-25` |

---

## 1. Missing Screens by Priority

### `P0` — Launch-Critical Missing Screens (Design Pattern Exists)
- **Public:** `/about`, `/facilities`, `/gallery` (+ Lightbox), `/contact`, `/*` (404)
- **Reception:** `/reception/reservations` (list/search/filter), Manual Reservation modal/page, `/reception/guests`, `/reception/rooms` (status + reconciliation)
- **Admin:** `/admin-portal` (overview), `/admin-portal/rooms` (physical rooms), `/admin-portal/content` (hotel info & settings), `/admin-portal/facilities`, `/admin-portal/gallery`, `/admin-portal/staff`, `/admin-portal/audit-logs`

*Important:* **We do NOT need 16 brand-new Stitch mockups to build these cleanly!** Every missing public page reuses the exact editorial layout, header, footer, and typography from `node_14016326272332901909` + `node_15034845640106064010`. Every missing Reception/Admin page reuses the exact operational shell (`DataTable`, `FilterToolbar`, `Modal`/`Drawer`, `StatusBadge`) from `/reception`, `/admin-portal/categories`, `/admin-portal/testimonials`, and `/admin-portal/menus`.

### Missing Responsive Counterparts
- **Desktop `1280px` / `1440px` missing:** `/menu/restaurant`, `/menu/room-service` (designed mobile-first only — easy 2-column desktop scale-up).
- **Mobile `390px` missing:** Standalone full-page homepage `/` (plus missing *The Amadu Philosophy* mobile slice!), `/rooms`, `/rooms/:slug`, `/reserve`, confirmation screen, `/staff/login`, `/403`, and Reception views.

### Missing UI States (Must Be Implemented in React)
- Loading skeletons on all data-driven pages/tables
- Empty states (zero rooms, zero pending reservations, empty menus, empty search results)
- Form validation error states & `429 Too Many Requests` throttle banner
- `409 Conflict` banners (`INSUFFICIENT_INVENTORY`, `ROOM_CONFLICT`, `ROOM_NOT_READY`)
- Destructive confirmation modals (Reject, Cancel, Check Out, Deactivate Category/Room/Staff, Delete Image)
- Disabled Publish toggles on Testimonials (`FR-039`) & Gallery (`FR-040`) when gates are unchecked

---

## 2. Inconsistencies & Limitations Flagged

1. **Color Palette Conflict (`HIGH`):** Stitch Design System uses **Moss `#163328` + Laterite `#904C2B` + Limestone `#FAF9F5`**, while `STITCH_PROMPT_PACK.md` v1.0.2 specified **Coffee Brown `#754936` + Muted Terracotta `#BD805D` + Warm Ivory `#E9DDC9`**.
2. **Viewport Width Drift (`LOW`):** Design system specifies `1440px` max editorial grid; generated desktop frames use `1280px`.
3. **HTML Markup Inspection Limitation (`MEDIUM`):** Remote MCP `download_file` calls timed out (`context deadline exceeded`), so pixel-level verification of internal copy, nav links, button labels, and absence of fake data/payment UI could **not** be completed via MCP and should be visually spot-checked in the Stitch web UI before implementation.
4. **Operational Component Gap (`MEDIUM`):** Stitch Design System includes only `Button` and `Typography` — form inputs, tables, modals, drawers, and semantic status badges must be standardized in code.
5. **Scope Check:** **Zero** out-of-scope features (OTA, payments, ordering, multilingual, accounting) appear in the screen inventory.
