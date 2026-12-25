# Frontend Architecture — React + TypeScript + Vite

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-ARC-004` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

---

## 1. Approved Frontend Stack

| Library / Tool | Purpose |
| :--- | :--- |
| **React + TypeScript** | UI component architecture & strict compile-time typing |
| **Vite** | Fast dev server & optimized static production bundle (`dist/`) |
| **Tailwind CSS** | Design-token-driven styling & responsive layouts |
| **Framer Motion** | Subtle, tasteful boutique hospitality motion (respecting `prefers-reduced-motion`) |
| **React Router** | Nested layouts, route guards, lazy-loaded route splitting |
| **TanStack Query** | Server-state caching, loading/error states, mutation invalidation |
| **React Hook Form + Zod** | Performant form handling & schema validation matching backend contracts |

---

## 2. Planned Source Directory Structure

```text
frontend/
├── public/
│   └── .htaccess              # cPanel SPA fallback + cache headers
├── src/
│   ├── app/
│   │   ├── router.tsx         # Route tree with lazy chunks for public/reception/admin
│   │   ├── providers.tsx      # QueryClient, AuthProvider, ToastProvider
│   │   └── guards.tsx         # ProtectedRoute (ADMIN / RECEPTIONIST)
│   ├── api/
│   │   ├── client.ts          # Typed native fetch wrapper with CSRF & credentials (no extra HTTP dep)
│   │   ├── public.ts          # Public site & menu API hooks
│   │   ├── auth.ts            # Login, logout, session check
│   │   ├── reception.ts       # Dashboard, reservations, guests, room assignment
│   │   └── admin.ts           # Categories, rooms, menus, CMS, staff, audit logs
│   ├── components/
│   │   ├── ui/                # Reusable primitives (Button, Input, Modal, Badge, Table, EmptyState)
│   │   └── shared/            # BrandLogo, StatusBadge, LoadingSkeleton, ErrorBoundary, ConfirmDialog
│   ├── features/
│   │   ├── public/            # Home, Story, Rooms, RoomDetail, Facilities, Gallery, Contact, Reserve
│   │   ├── menus/             # RestaurantMenu, RoomServiceMenu (mobile-first display-only)
│   │   ├── auth/              # StaffLoginPage
│   │   ├── reception/         # Dashboard, ReservationList/Detail, ManualBooking, Guests, Rooms
│   │   └── admin/             # Categories, PhysicalRooms, Menus, Content, Facilities, Testimonials, Gallery, Staff, AuditLogs
│   ├── schemas/               # Zod schemas mirroring DRF serializers
│   ├── types/                 # Shared TypeScript interfaces & status enums
│   ├── styles/
│   │   └── globals.css        # Tailwind layers + custom CSS design tokens
│   └── main.tsx
├── index.html
├── package.json
├── tsconfig.json
└── vite.config.ts
```

---

## 3. Route Structure & Code Splitting

Three lazy-loaded layout groups ensure public visitors load minimal JS:

| Path | Interface | Auth Guard |
| :--- | :--- | :--- |
| `/` | Public Website — Homepage | None |
| `/about` | Public Website — Hotel Story & Heritage | None |
| `/rooms`, `/rooms/:slug` | Public Website — Room Categories & Detail | None |
| `/facilities` | Public Website — Facilities & Services | None |
| `/gallery` | Public Website — Photo Gallery | None |
| `/contact` | Public Website — Contact & Directions | None |
| `/reserve` | Public Website — Direct Reservation Request Form | None |
| `/menu/restaurant` | Digital Menu — Restaurant (Display Only) | None |
| `/menu/room-service` | Digital Menu — Room Service (Display Only) | None |
| `/staff/login` | Staff Authentication | None (redirect if signed in) |
| `/reception`, `/reception/reservations`, `/reception/reservations/:id`, `/reception/guests`, `/reception/rooms` | Reception Interface | `RECEPTIONIST` or `ADMIN` |
| `/admin-portal`, `/admin-portal/categories`, `/admin-portal/rooms`, `/admin-portal/menus`, `/admin-portal/content`, `/admin-portal/facilities`, `/admin-portal/testimonials`, `/admin-portal/gallery`, `/admin-portal/staff`, `/admin-portal/audit-logs` | Administration Interface | `ADMIN` only |

---

## 4. Design Direction (Boutique International Hospitality)

- **Identity-Led:** Color palette, typography pairing, and visual rhythm must derive directly from the **existing Amadu Hotel logo** (once provided: `INFO-02`) and **authentic hotel photography** (`INFO-04`). Do **not** commit arbitrary brand hex codes until the logo is inspected.
- **Anti-Generic Standards:** Avoid cluttered stock-template layouts, heavy neon gradients, or overly dense marketing widgets. Favor generous whitespace, editorial serif/sans-serif typography pairing, refined contrast, calm micro-interactions (Framer Motion subtle reveal transitions), and clear conversion paths to `/reserve`.
- **Two Distinct Experiences:**
  - *Public & Menus:* Editorial, warm, serene, photography-first, mobile-optimized (especially QR menus).
  - *Reception & Admin:* Crisp, high-legibility operational workspace prioritizing speed, status clarity, keyboard accessibility, and unambiguous confirmation dialogs on destructive/lifecycle actions.
- **Accessibility:** Semantic HTML, visible focus rings, `prefers-reduced-motion` support, minimum 4.5:1 text contrast, explicit labels on all form controls.

---

## 5. State Management Strategy

- **Server State:** TanStack Query with targeted query keys (`['public', 'rooms']`, `['reception', 'dashboard']`, `['reception', 'reservations', filters]`). Mutations invalidate affected keys immediately upon success so dashboard counts stay accurate.
- **Form State:** React Hook Form + Zod resolver with inline field errors mirroring backend validation messages.
- **Auth State:** Lightweight `AuthContext` hydrated once from `GET /api/v1/auth/me/`. No sensitive data stored in `localStorage`.
- **Error Handling:** Unified API error parser handling `400` validation errors, `401` session expiry (redirect to login), `403` forbidden notice, and `409` reservation/room conflict alerts.
