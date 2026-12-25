# Information Architecture & Navigation — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-UX-004` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

---

## 1. Platform Sitemap (Single React SPA — Three Experiences + Digital Menus)

```mermaid
flowchart TB
    Root["Amadu Hotel Platform"]

    Root --> Pub["Public Website (Unauthenticated)"]
    Pub --> P1["/ (Home)"]
    Pub --> P2["/about (Story)"]
    Pub --> P3["/rooms (Categories)"]
    P3 --> P4["/rooms/:slug (Detail)"]
    Pub --> P5["/facilities"]
    Pub --> P6["/gallery"]
    Pub --> P7["/contact"]
    Pub --> P8["/reserve (Request Form)"]

    Root --> Menus["QR Digital Menus (Display Only)"]
    Menus --> M1["/menu/restaurant"]
    Menus --> M2["/menu/room-service"]

    Root --> Auth["Staff Entry"]
    Auth --> A1["/staff/login"]
    Auth --> A2["/403 (Access Denied)"]

    Root --> Rec["Reception Portal (RECEPTIONIST / ADMIN)"]
    Rec --> R1["/reception (Dashboard)"]
    Rec --> R2["/reception/reservations"]
    R2 --> R3["/reception/reservations/:id"]
    Rec --> R4["/reception/guests"]
    Rec --> R5["/reception/rooms"]

    Root --> Adm["Admin Portal (ADMIN Only)"]
    Adm --> AD1["/admin-portal (Overview)"]
    Adm --> AD2["/admin-portal/categories"]
    Adm --> AD3["/admin-portal/rooms"]
    Adm --> AD4["/admin-portal/menus"]
    Adm --> AD5["/admin-portal/content"]
    Adm --> AD6["/admin-portal/facilities"]
    Adm --> AD7["/admin-portal/testimonials"]
    Adm --> AD8["/admin-portal/gallery"]
    Adm --> AD9["/admin-portal/staff"]
    Adm --> AD10["/admin-portal/audit-logs"]
```

---

## 2. Public Website Navigation

- **Top Header (Sticky, Calm, Low Clutter):**
  - Left: Amadu Hotel Logo (links to `/`)
  - Center/Right Links (max 5 primary items): **About**, **Rooms**, **Facilities**, **Gallery**, **Contact**
  - Primary CTA Button: **Request Reservation** (`/reserve`)
  - Mobile (`< 1024px`): Logo + compact Menu drawer trigger + prominent Reservation CTA inside drawer and/or hero.
- **Footer:**
  - Brand mark + concise positioning line (`TBD`)
  - Quick links: About, Rooms, Facilities, Gallery, Contact, **Restaurant Menu**, **Room-Service Menu**
  - Contact summary (`TBD` phone, email, address)
  - Subtle, low-emphasis **Staff Portal** link (`/staff/login`) — *never competing with guest CTAs*
  - No social media icons until verified accounts exist (`EX-011`).

---

## 3. Digital Menu Navigation (QR-First)

Digital menus use a **minimal standalone header** optimized for guests scanning a QR code with one hand:
- Compact logo linking back to `/` (optional unobtrusive link)
- Clear menu title indicator: **Restaurant Menu** or **Room-Service Menu**
- One-tap sibling switch tab/link: *"View Room-Service Menu →"* / *"← View Restaurant Menu"*
- Horizontal scrollable sticky category pills (e.g., Starters, Mains, Drinks — `TBD`) jumping smoothly to sections
- Zero footer clutter, zero login prompts, zero cart/order icons.

---

## 4. Reception Navigation (Left Sidebar / Compact Top Bar on Mobile)

Persistent operational shell shared by `RECEPTIONIST` and `ADMIN`:
1. **Dashboard** (`/reception`) — with pending count badge
2. **Reservations** (`/reception/reservations`)
3. **Guests** (`/reception/guests`)
4. **Rooms** (`/reception/rooms`) — with mismatch warning dot if inventory ≠ physical rooms
5. *Conditional (only if signed in as `ADMIN`):* **Switch to Admin Portal →** (`/admin-portal`)
6. Bottom utility: Current staff name/role badge + **Sign Out**

---

## 5. Admin Navigation (Grouped Left Sidebar)

Strictly accessible to `ADMIN` role only:
- **Overview** (`/admin-portal`)
- **Hotel Inventory**
  - Room Categories (`/admin-portal/categories`)
  - Physical Rooms (`/admin-portal/rooms`)
- **Dining**
  - Digital Menus (`/admin-portal/menus`)
- **Website Content**
  - Hotel Info & Settings (`/admin-portal/content`)
  - Facilities (`/admin-portal/facilities`)
  - Testimonials (`/admin-portal/testimonials`)
  - Gallery (`/admin-portal/gallery`)
- **System & Security**
  - Staff Accounts (`/admin-portal/staff`)
  - Audit Logs (`/admin-portal/audit-logs`)
- Utility links: **Switch to Reception →** (`/reception`), **View Public Site ↗** (`/`), **Sign Out**.

---

## 6. Cross-Interface Transition & Guard Rules

- Unauthenticated visit to `/reception/*` or `/admin-portal/*` → redirect to `/staff/login?next=<encoded_path>`.
- Post-login redirect: `RECEPTIONIST` → `/reception`; `ADMIN` → `/admin-portal` (or safe `next` path).
- `RECEPTIONIST` visiting `/admin-portal/*` → render `SCR-AUT-02` (403 Access Denied) with single button back to `/reception`.
- Clicking "View Public Site" opens in a new tab so staff don't lose operational context.
