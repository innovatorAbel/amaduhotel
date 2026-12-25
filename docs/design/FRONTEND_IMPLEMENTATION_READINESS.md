# Frontend Implementation Readiness — Amadu Hotel (`M2.5`)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DES-005` |
| **Audit Date** | `2026-12-25` |
| **Verdict** | **`READY WITH CONDITIONS — RESOLVE PALETTE CONFLICT & MYSQL BLOCKER FIRST`** |

---

## 1. Readiness Scorecard

| Area | Status | Notes |
| :--- | :---: | :--- |
| Stitch Project & Screen Access | **PASS** | All `19` screens + `1` Design System indexed with exact IDs |
| Design System Structure | **PASS (70%)** | Strong editorial typography (`Cormorant Garamond` + `Lato` + `Source Code Pro`), flat surfaces, `0px–2px` chamfer; missing operational components |
| Color Palette Alignment | **BLOCKED** | **Conflict:** *Highland Editorial* (`#163328` moss) vs. *Ethiopian Warmth* (`#754936` coffee brown) + real logo (`INFO-02`) pending |
| Route Coverage | **PARTIAL** | `14 / 30` routes mocked in Stitch; remaining `16` follow shared editorial & operational templates |
| Visual Markup Spot-Check | **PENDING** | MCP `download_file` timed out; manually glance at key screens in Stitch UI before coding |
| Backend Readiness (for integration) | **BLOCKED** | Phase 2 models/migrations exist, but local `backend/.env` + MySQL `3307` migrations & API endpoints (`Phase 3`) are not yet running |

---

## 2. Recommended Frontend Implementation Sequence (When Authorized)

1. **Resolve Token Choice First:** Confirm final color palette (*Moss `#163328`* vs. *Coffee Brown `#754936`* vs. real logo palette) and configure semantic CSS variables in `frontend/src/styles/globals.css` + `tailwind.config.js`.
2. **Build Shared Primitive Library (`src/components/ui/`):** `Button`, `Input`, `Select`, `Textarea`, `Checkbox`, `Toggle`, `Badge`/`StatusBadge`, `Alert`, `Modal`, `ConfirmDialog`, `Drawer`, `DataTable`, `FilterToolbar`, `LoadingSkeleton`, `EmptyState`.
3. **Build Public Shell & Core Pages:** `EditorialHeader`/`MobileNavDrawer`, `Footer`, `/` (Home), `/rooms`, `/rooms/:slug`, `/reserve` (+ confirmation), `/about`, `/facilities`, `/gallery`, `/contact`, `/*`.
4. **Build Mobile-First Display-Only QR Menus:** `/menu/restaurant`, `/menu/room-service` (zero cart/order UI).
5. **Build Auth & Route Guards:** `/staff/login`, `/403`, `AuthContext` + `ProtectedRoute`.
6. **Build Reception Operational Portal:** `/reception`, `/reception/reservations`, `/reception/reservations/:id` (lifecycle modals + `409` alerts), Manual Booking, `/reception/guests`, `/reception/rooms`.
7. **Build Admin Portal:** `/admin-portal`, Categories (+ images/reconciliation), Physical Rooms, Menus (+ optional QR `FR-036b`), Content & Settings, Facilities, Testimonials (dual gate), Gallery (permission gate), Staff, Audit Logs.

---

## 3. Outstanding Decisions Requiring Human Approval

1. **Final Color Direction:** Choose between Stitch's **Highland Editorial** (`#163328` moss + `#904C2B` clay + `#FAF9F5` limestone) and `STITCH_PROMPT_PACK.md` v1.0.2's **Ethiopian Warmth** (`#754936` coffee brown + `#BD805D` terracotta + `#E9DDC9` ivory) — ideally reconciled with the **real Amadu Hotel logo (`INFO-02`)**.
2. **Visual Spot-Check:** Confirm in Stitch web UI that no screen contains unintended fake data, payment fields, or ordering buttons (since MCP HTML downloads timed out).
3. **Backend & MySQL Unblock:** Configure `backend/.env` (`DATABASE_PORT=3307`) and run Phase 2 migrations before starting Phase 3 APIs.
4. **Optional Missing Stitch Mockups:** Confirm whether to proceed directly with shared templates for the 16 unmocked routes or generate additional mockups first.
