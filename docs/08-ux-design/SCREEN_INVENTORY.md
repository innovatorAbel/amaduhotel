# Screen Inventory — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-UX-003` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Total Screens** | **30** (Public: 8, Reservation: 2, Digital Menus: 2, Auth: 2, Reception: 6, Admin: 10) |
| **Status** | `PROPOSED` |

*All screen entries trace directly to `FUNCTIONAL_REQUIREMENTS.md` (`v1.0.1`) and `ACCEPTANCE_CRITERIA.md` (`v1.0.1`).*

---

## 1. Public Website (8 Screens — `ANONYMOUS`)

| Screen ID | Name & Route | Purpose | Main Components | Key Actions | Data Needs | Responsive | States (Load / Empty / Err) | FR / AC |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SCR-PUB-01` | Homepage `/` | First impression, brand identity & conversion entry | Sticky header, hero visual, story teaser, featured rooms grid, facilities strip, verified testimonials, CTA band, footer | Browse sections, click "Request Reservation", open room detail | `hotel_content`, active `room_categories`, `facilities`, verified `testimonials` | Fluid 1→3 cols; hamburger nav on mobile | Hero/card skeletons; hide empty sections; retry banner | `FR-001`, `FR-008` |
| `SCR-PUB-02` | Hotel Story `/about` | Brand heritage & hospitality philosophy | Editorial hero, rich story blocks, philosophy/values strip, CTA | Read story, navigate to Rooms/Reserve | `hotel_content` | Single editorial column on mobile; split layout desktop | Skeleton text; "Story coming soon" fallback if `TBD` | `FR-002` |
| `SCR-PUB-03` | Room Categories `/rooms` | Compare all active room categories | Page header, room category cards (cover image, capacity, nightly rate, summary) | View category detail, start reservation | Active `room_categories` + primary image | 1 col mobile, 2 col tablet, 2–3 col desktop | Card skeletons; contact-reception empty state | `FR-004` |
| `SCR-PUB-04` | Room Category Detail `/rooms/:slug` | Detailed room view & direct booking entry | Image gallery/carousel, description, spec bar (adults/children/max), amenities, rate, sticky Reserve CTA | Switch photos, click "Request Reservation" (pre-selects category) | Category detail + ordered `room_category_images` | Stacked gallery+info mobile; 2-col desktop | Skeleton; 404/inactive redirect notice | `FR-004`, `FR-008` |
| `SCR-PUB-05` | Facilities & Services `/facilities` | Showcase hotel amenities & services | Editorial header, alternating feature rows / clean grid | Browse facilities, jump to Reserve/Contact | Active `facilities` | 1 col mobile, 2 col desktop | Skeleton; clean empty notice | `FR-003` |
| `SCR-PUB-06` | Photo Gallery `/gallery` | Visual showcase with accessible lightbox | Category filter chips (`ALL`, `HOTEL`, `ROOMS`, `DINING`, `FACILITIES`), masonry/grid, lightbox modal | Filter category, open/close/navigate lightbox (`Esc`, arrows) | Active, `permission_granted` `gallery_images` | 2 col mobile, 3–4 col desktop | Grid skeletons; empty filter state | `FR-006` |
| `SCR-PUB-07` | Contact & Directions `/contact` | Direct hotel contact, hours & location | Contact info card (address/phone/email), check-in/out policy block, directions text, optional verified map | Tap-to-call/email, copy address, open directions | `hotel_content`, `hotel_settings` (times) | Stacked mobile; 2-col desktop | Skeleton; `TBD` safe omission for unset fields | `FR-007` |
| `SCR-PUB-08` | Not Found `/*` | Graceful handling of broken URLs | Branded minimal 404 notice, Home/Rooms links | Return Home or browse Rooms | None | Centered responsive | Static | `FR-001` |

---

## 2. Reservation Experience (2 Screens — `ANONYMOUS`)

| Screen ID | Name & Route | Purpose | Main Components | Key Actions | Data Needs | Responsive | States | FR / AC |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SCR-RES-01` | Reservation Request `/reserve` | Submit category-level reservation request | Category selector, check-in/out date pickers, adult/child counters, guest contact fields, special requests, rate estimate summary, explicit "Approval Required" note | Edit dates/guests, validate, submit request | Active `room_categories`, `hotel_settings` (limits/same-day) | Single col mobile; form + sticky summary desktop | Loading categories; inline errors; `429` throttle & network retry preserving input | `FR-008`, `FR-017`, `FR-018` |
| `SCR-RES-02` | Request Submitted Confirmation *(state/route after submit)* | Acknowledge receipt clearly without claiming confirmation | Reference code (`AMD-YYYY-XXXXXX`), summary card, clear **"Pending Reception Approval"** banner, copy code button, Home link | Copy reference code, return Home or browse Rooms | Submitted reservation response | Centered single column | Static success view | `FR-019` |

---

## 3. Digital Menus — Display Only (2 Screens — `ANONYMOUS`, Mobile-First QR)

| Screen ID | Name & Route | Purpose | Main Components | Key Actions | Data Needs | Responsive | States | FR / AC |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SCR-MNU-01` | Restaurant Menu `/menu/restaurant` | QR-accessible, display-only restaurant menu | Compact hotel logo header, sticky category anchor pills, dish cards (photo, name, desc, price, dietary tags, "Currently Unavailable" label) | Jump to category, switch to Room-Service link | Active `RESTAURANT` `menu_categories` & visible `menu_items` | Mobile-first 360px single col; 2-col desktop | Skeleton list; empty menu notice; retry banner. **Zero cart/order UI.** | `FR-033`, `FR-036` |
| `SCR-MNU-02` | Room-Service Menu `/menu/room-service` | QR-accessible, display-only in-room dining menu | Distinct "Room Service" header badge, sticky category pills, item rows (photo, name, desc, price, dietary tags, availability label) | Jump to category, switch to Restaurant link | Active `ROOM_SERVICE` `menu_categories` & visible `menu_items` | Mobile-first 360px single col; 2-col desktop | Skeleton list; empty notice; retry banner. **Zero ordering UI.** | `FR-034`, `FR-036` |

---

## 4. Staff Authentication & Access Control (2 Screens)

| Screen ID | Name & Route | Role | Purpose | Main Components | Key Actions | Responsive | States | FR / AC |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SCR-AUT-01` | Staff Login `/staff/login` | Public (Staff) | Secure sign-in for Reception & Admin | Hotel logo, username/email input, password toggle, Sign In button | Submit credentials | Centered card | Loading spinner; generic invalid-credential error; `429` throttle message | `FR-041` |
| `SCR-AUT-02` | Access Denied `/403` | Authenticated | Safe fallback when role lacks permission | Lock icon, clear role notice, link back to allowed workspace | Return to `/reception` or sign out | Centered card | Static | `FR-042`, `FR-043` |

---

## 5. Reception Interface (6 Screens — `RECEPTIONIST` / `ADMIN`)

| Screen ID | Name & Route | Purpose | Main Components | Key Actions | Data Needs | Responsive | States | FR / AC |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SCR-REC-01` | Reception Dashboard `/reception` | Daily front-desk overview | KPI cards (Pending, Today's Arrivals, Today's Departures, Occupied Rooms, Occupancy %), compact action queues, Reconciliation alert banner | Jump to pending/arrivals/departures, open reservation, launch Manual Booking | `/reception/dashboard/`, reconciliation summary | 2-col KPI grid mobile; 4–5 col desktop | Card skeletons; zero-queue empty states; retry banner | `FR-029`, `FR-016` |
| `SCR-REC-02` | Reservations List `/reception/reservations` | Search, filter & paginate all bookings | Search bar, status tabs, filter controls (category, source, date range), paginated table (card list on mobile) | Search, filter, paginate, open detail, start Manual Booking | Paginated `/reception/reservations/` | Horizontal scroll / cards mobile; full table desktop | Table skeleton; "No matching reservations" empty state | `FR-030` |
| `SCR-REC-03` | Reservation Detail `/reception/reservations/:id` | Execute entire reservation lifecycle | Status banner, guest card, stay/rate summary, assigned room card, valid-transition action bar, Assign Room modal, Edit modal, Status History timeline | Approve, Reject, Edit, Cancel, Assign/Reassign Room, Check In, Check Out | Reservation detail, history, eligible rooms | Stacked mobile; 2-col desktop | Skeleton; `409` conflict banner (`INSUFFICIENT_INVENTORY`, `ROOM_CONFLICT`, `ROOM_NOT_READY`) | `FR-020`–`FR-028`, `FR-032` |
| `SCR-REC-04` | Manual Reservation *(modal or `/reception/reservations/new`)* | Create walk-in, phone, or email booking | Source channel selector, guest lookup/create fields, category, dates, guest counts, initial status (`PENDING` or `APPROVED`) | Create manual booking under identical availability rules | Active `room_categories`, `guests` search | Full-screen modal mobile; centered modal desktop | Validation & `409` availability conflict errors | `FR-022` |
| `SCR-REC-05` | Guest Directory `/reception/guests` | Lookup guests, edit contact info & view history | Search bar, paginated guest table, slide-over guest profile + past/active/upcoming stays | Search guest, edit phone/email/notes, open linked reservation | `/reception/guests/` | Cards mobile; table + drawer desktop | Skeleton; empty search state | `FR-031` |
| `SCR-REC-06` | Physical Rooms & Reconciliation `/reception/rooms` | Track operational room statuses & inventory alignment | Category reconciliation summary strip (mismatch badges), room status filter, room grid/table with quick status dropdown | Filter rooms, update operational status (`AVAILABLE`, `CLEANING`, `MAINTENANCE`, `OUT_OF_SERVICE`) | `/reception/rooms/`, `/reception/room-reconciliation/` | 1–2 col mobile; grid/table desktop | Skeleton; mismatch warnings highlighted | `FR-014`, `FR-016` |

---

## 6. Administration Interface (10 Screens — `ADMIN` only)

| Screen ID | Name & Route | Purpose | Main Components | Key Actions | Data Needs | Responsive | States | FR / AC |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SCR-ADM-01` | Admin Overview `/admin-portal` | Central hub for management & alerts | Summary cards (categories, physical rooms, reconciliation alerts, pending reviews, active menu items), quick links | Navigate to management modules or Reception | Aggregated admin summaries | Grid responsive | Skeletons; mismatch alert highlight | `FR-042`, `FR-016` |
| `SCR-ADM-02` | Room Categories `/admin-portal/categories` | Manage categories, rates, `inventory_count` & photos | Category table, reconciliation count indicator, Create/Edit drawer, image upload/reorder/primary manager | Create, edit, set `inventory_count`, activate/deactivate, upload/set primary/delete image | `/admin/room-categories/` | Cards mobile; table + drawer desktop | Skeleton; image validation errors; soft-deactivate confirm | `FR-009`–`FR-012` |
| `SCR-ADM-03` | Physical Rooms `/admin-portal/rooms` | Register, edit, categorize & deactivate rooms | Room table, category/status filters, Create/Edit modal, reconciliation strip | Create, edit, reassign category, update status, deactivate | `/admin/physical-rooms/` | Cards mobile; table desktop | Duplicate room error; `409` active-assignment block | `FR-013`–`FR-016` |
| `SCR-ADM-04` | Menu Management `/admin-portal/menus` | Manage Restaurant & Room-Service display-only menus | Tab switcher (`Restaurant` / `Room Service`), category sidebar/list, items table, item form modal w/ photo upload, optional QR modal (`FR-036b`) | CRUD categories & items, reorder, toggle visibility/availability, optional QR download | `/admin/menu-categories/`, `/admin/menu-items/` | Stacked mobile; split desktop | Duplicate category name error; upload errors | `FR-035`, `FR-036b` |
| `SCR-ADM-05` | Hotel Info & Settings `/admin-portal/content` | Edit global hotel story, contact info & policy settings | Tab 1: Content (`hotel_content`), Tab 2: Operational Settings (`hotel_settings` — pending client confirmation) | Save text/contact/directions & configurable policy fields | `/admin/hotel-content/`, `/admin/hotel-settings/` | Single-column forms | Loading; save confirmation toast; validation errors | `FR-037`, `BR-013`–`BR-018` |
| `SCR-ADM-06` | Facilities Management `/admin-portal/facilities` | Manage hotel facilities & services | Sortable facility list/table, Create/Edit modal w/ optional image | Create, edit, reorder, activate/deactivate | `/admin/facilities/` | Responsive table/cards | Skeleton; empty state | `FR-038` |
| `SCR-ADM-07` | Testimonials Management `/admin-portal/testimonials` | Manage verified guest & athlete testimonials | Table with Verified / Permission / Published badges, verification checkbox gate, Create/Edit modal | Create, record verification & permission, publish/unpublish | `/admin/testimonials/` | Responsive table/cards | Blocked publish error if unverified/unpermitted | `FR-039` |
| `SCR-ADM-08` | Gallery Management `/admin-portal/gallery` | Upload & curate permission-cleared gallery photos | Filterable photo grid, upload modal, caption/category/permission/active controls | Upload, edit caption/category, reorder, toggle permission/active, delete | `/admin/gallery/` | 2 col mobile; 4 col desktop | Upload errors; blocked publish if `permission_granted=false` | `FR-040` |
| `SCR-ADM-09` | Staff Accounts `/admin-portal/staff` | Manage staff users & RBAC roles | Staff table (role, active status, last login), Create/Edit modal, Reset Password dialog | Create staff, change role, activate/deactivate, reset password | `/admin/staff/` | Responsive table | Blocked deactivation of last active `ADMIN` | `FR-044` |
| `SCR-ADM-10` | Audit Logs `/admin-portal/audit-logs` | Read-only immutable operational audit trail | Search/filters (actor, action, entity type, date range), paginated table, JSON metadata viewer drawer | Filter, search, inspect diff metadata | `/admin/audit-logs/` | Compact table / drawer | Skeleton; empty filter state; strictly read-only | `FR-045` |
