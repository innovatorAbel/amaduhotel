# Component Specification — Amadu Hotel Digital Platform (`M2.7` Approved)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DES-P27-002` |
| **Version** | `2.0.0` |
| **Date** | `2026-12-25` |
| **Status** | **`APPROVED FOR REACT IMPLEMENTATION`** |

*Stitch Design System (`node_16273676075509905337`) provides canonical `Button` and `Typography` sticker sheets only. All remaining components below are specified for standardized React + Tailwind CSS implementation under `frontend/src/components/`.*

| Component | Environment | Approved Tokens & Behavior | Mandatory States |
| :--- | :--- | :--- | :--- |
| **Button** | Split | Public: `#163328` bg, `2px` radius, `Lato` uppercase `13px`. Ops: `#163328` primary / `#FFFFFF` bordered secondary / `#991B1B` destructive, `4px` radius, `Inter`. | Default, hover (`#2D4A3E`), focus-ring (`2px` offset), disabled (`opacity-60`), loading spinner |
| **Input / Select / Textarea** | Both | Explicit `<label htmlFor>`, `1px` `#727974` / `#D1D5DB` border, clear inline error slot | Default, focus, filled, error, disabled, read-only |
| **DateRangePicker** | Both | Enforces `check_out_date > check_in_date`, hotel-local timezone, disables invalid past dates | Empty, selected, invalid, disabled |
| **Checkbox / Toggle** | Admin | Accessible keyboard toggle with explanation text when gated | On, off, **disabled (permission gate unmet)** |
| **Editorial Card** | Public | `RoomCategoryCard`: sharp `0px` `4:3` image frame, `Cormorant Garamond` title, `Lato` summary, `tabular-nums` capacity/rate | Loading skeleton, image fallback |
| **KpiStatCard** | Ops | `#FFFFFF` surface, `1px` `#E5E7EB`, `Inter` label + large `tabular-nums` value | Loading skeleton, clickable filter state |
| **DataTable** | Ops | Sticky `#F9FAFB` header, server pagination, sort indicators, **mobile card fallback** | Loading rows, empty state, error retry banner |
| **FilterToolbar** | Ops | Search input, status tabs/pills, dropdown filters, "Clear filters" action | Active filter count indicator |
| **StatusBadge** | Ops | Always **color + dot + text** (never color-only!) using M2.7 semantic colors | All 6 reservation statuses + 5 room statuses |
| **Modal / ConfirmDialog** | Ops | Focus trap, `Esc` close, backdrop scrim, optional reason textarea | Required on Reject, Cancel, Check Out, Deactivate, Delete |
| **Slide-Over Drawer** | Ops | Right sheet (`480–640px`), tab support, unsaved-change guard | Category Edit, Guest Profile, Audit JSON |
| **Alert / Toast** | Both | Inline banner & transient toast for `409 Conflict`, `429` throttle, and mutations | `info`, `success`, `warning`, `danger` |
| **EditorialHeader** | Public | Left original `logo.png` (no neon lime UI), **5 approved links ONLY (About, Rooms, Facilities, Gallery, Contact — NO `Journal`)**, CTA `Request Reservation` | Sticky scroll, mobile drawer (`< 1024px`) |
| **OpsSidebarNav** | Ops | Neutral `#FFFFFF` rail, `1px` `#E5E7EB` right border, `#163328` active marker, pending count & reconciliation dot, role footer | Expanded desktop, collapsible mobile drawer |
| **Image Treatment** | Public | Sharp `0px` aspect-locked frames (`4:3`, `16:10`, `1:1` menus), `object-cover`, `alt` text required | Lazy load, placeholder frame when `TBD` |
