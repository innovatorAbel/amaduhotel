# Google Stitch Prompt Pack — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-UX-007` |
| **Version** | `1.0.2` |
| **Date** | `2026-12-25` |
| **Selected Creative Direction** | **Direction B — Ethiopian Warmth, Reinterpreted** *(working direction; not yet final official brand guidelines)* |
| **Status** | `ACTIVE — CONTINUING FROM APPROVED STITCH HERO` |

---

## 1. Selected Visual Direction (Working Design Tokens)

Use the following **working design tokens** consistently across **public-facing** Amadu Hotel screens:

| Token Role | Working Value | Usage Guidance |
| :--- | :--- | :--- |
| **Warm Ivory / Natural Linen** | `#E9DDC9` | Primary warm surface accents, alternating bands, quiet framed panels |
| **Coffee Brown** | `#754936` | Primary brand accent, key buttons, headings/emphasis, deep warm accents |
| **Muted Terracotta** | `#BD805D` | Restrained editorial accent, fine hairlines, uppercase kickers, subtle highlights |
| **Supporting Neutrals** | Warm cream, natural beige, restrained charcoal | Main breathable canvases, subtle borders, high-contrast readable body ink (`≥ 4.5:1`) |
| **Display Typography** | Editorial serif | Public website & digital menu headings |
| **Body / UI Typography** | Clean, understated sans-serif | Paragraphs, metadata, navigation, forms, tabular numerals (`tabular-nums`) for prices/specs |
| **Composition & Imagery** | Purposeful whitespace, asymmetric editorial rhythm | Atmospheric hospitality photography, calm contemporary boutique-hotel poise |

> [!IMPORTANT]
> **Working Tokens & Scope Rules:**
> - These colors are **working design tokens**, **not** a declaration of Amadu Hotel's official brand colors. The **actual existing logo and brand guidelines** must still be reviewed when supplied (`INFO-02`).
> - **Athletic heritage** may be considered a subtle future storytelling influence, but **must not** dominate the hotel identity or introduce unverified claims.
> - **English only** across all screens (`EX-007`).
> - **No invented facts:** Never fabricate facilities, room categories, prices, addresses, phone numbers, guest identities, star ratings, or testimonials. Use explicit editable placeholders (`[... TBD]`).
> - **No excluded V1 features:** Zero online payment forms, shopping carts, "Instant Booking Confirmed" messaging, guest login portals, social media icons/feeds, or Booking.com/OTA badges.
> - **Visual Separation:** Public hotel screens use **Ethiopian Warmth, Reinterpreted**. Reception and Admin screens use a **clean, high-legibility, neutral operational design system** with restrained semantic status colors—never a hospitality marketing layout.

---

## 2. Stitch Execution Protocol

Follow this disciplined sequence in **one continuous Google Stitch project**:

1. **One continuous project:** Extend the existing Stitch project containing the approved Hero. Do not restart visual exploration.
2. **Approved Hero as source of truth:** Reference the approved Hero and already-generated sections for typography, colors, spacing, corner treatment, photography framing, and component styles.
3. **One section or screen at a time:** Generate only the single requested section or screen per prompt.
4. **Review & approve before proceeding:** Inspect desktop and mobile layout, readability, contrast, and placeholder hygiene before moving to the next prompt.
5. **Do not regenerate approved sections:** Preserve the approved Hero and previously accepted sections untouched.
6. **Consistent design system:** Reuse identical header, footer, button, badge, input, and card patterns across all subsequent screens.
7. **Archive approved outputs:** Save approved screenshots and design decisions for Antigravity React + Tailwind implementation.
8. **Keep placeholders replaceable:** Design image frames, text lengths, and cards so real hotel photography and CMS content drop in cleanly without breaking layout.

---

## 3. Homepage Section Sequence (Continuing Existing Stitch Project)

| Order | Section | Stitch Status | Action |
| :---: | :--- | :--- | :--- |
| **1** | **Header & Navigation** | Reference existing | Keep existing approved header if already generated; verify links & mobile drawer |
| **2** | **Hero** | **`APPROVED — EXISTING`** | **Do NOT regenerate.** Visual source of truth for all prompts below |
| **3** | **The Amadu Philosophy** | **`ALREADY PROMPTED`** | Preserve as the section immediately following the Hero; do not regenerate |
| **4** | **Rooms & Accommodation** | Ready to generate | Use Prompt `HP-04` below |
| **5** | **Dining at Amadu** | Ready to generate | Use Prompt `HP-05` below |
| **6** | **The Amadu Experience** *(reconciles Facilities & Services)* | Ready to generate | Use Prompt `HP-06` below |
| **7** | **Guest Stories & Verified Testimonials** | Ready to generate | Use Prompt `HP-07` below |
| **8** | **Find Amadu — Location & Contact** | Ready to generate | Use Prompt `HP-08` below |
| **9** | **Final Reservation CTA & Footer** | Ready to generate | Use Prompt `HP-09` below |

> [!NOTE]
> **Facilities & Services Reconciliation (`FR-003`):** The *Facilities & Services* band from `v1.0.1` is **not removed**—it is consolidated into **Section 6: The Amadu Experience**. Display **only actual verified hotel facilities and services** supplied by Amadu Hotel; do **not** invent a generic feature grid (e.g., fake spa, pool, or rooftop bar).

---

### Prompt `HP-01` — Header & Navigation *(Reference Only — Verify Existing)*
```text
Do NOT regenerate the approved Hero or overwrite an existing approved header.
If the header in this Stitch project is not yet finalized, ensure it matches the approved Hero and Direction B ("Ethiopian Warmth, Reinterpreted": #E9DDC9 warm ivory/linen, #754936 coffee brown, #BD805D muted terracotta, warm cream/charcoal neutrals; editorial serif display + clean sans-serif UI):
- Sticky, calm, minimal top bar aligned to the existing project grid.
- Left: "[Amadu Hotel Logo Placeholder]" linking to Home.
- Center/Right: 5 clean navigation links — About, Rooms, Facilities, Gallery, Contact.
- Right CTA button: "Request Reservation" (Coffee Brown #754936, crisp readable label).
- Mobile (390px): Logo placeholder + minimal menu drawer trigger opening the exact same links and "Request Reservation" CTA.
- English only. No social media icons, no guest login, no payment/cart icons.
```

### Section 2 — Hero *(APPROVED — DO NOT REGENERATE)*
- **Status:** Existing approved design in Google Stitch.
- **Role:** Primary visual source of truth for typography, spacing rhythm, surface warmth, imagery treatment, and CTA styling across all subsequent prompts.

### Section 3 — The Amadu Philosophy *(ALREADY PROMPTED — PRESERVE)*
- **Status:** Already prompted in the existing Stitch project immediately below the approved Hero.
- **Role:** Establishes the editorial story rhythm and transitions into **Section 4: Rooms & Accommodation**. Do **not** regenerate unless adjustments are explicitly requested.

---

### Prompt `HP-04` — Rooms & Accommodation
*Generate **ONLY** this section, extending the existing Stitch homepage below "The Amadu Philosophy".*
```text
Extend the existing "Amadu Hotel" homepage in this Stitch project by adding ONLY the next section: "Rooms & Accommodation", placed immediately below "The Amadu Philosophy".
Do NOT regenerate or modify the approved Header, Hero, or Philosophy sections.
Use the existing approved Hero and Philosophy sections as the visual source of truth — exact same "Ethiopian Warmth, Reinterpreted" design system (#E9DDC9 warm ivory/natural linen, #754936 coffee brown, #BD805D muted terracotta, warm cream/natural beige/charcoal neutrals), editorial serif display headings, clean understated sans-serif body, generous whitespace, asymmetric editorial balance, and consistent button/link styling.

Design ONLY the "Rooms & Accommodation" section for BOTH Desktop (1440px) and Mobile (390px):
- Subtle muted-terracotta uppercase kicker: "ROOMS & ACCOMMODATION"
- Editorial serif heading: "Thoughtfully Prepared Spaces" (editable placeholder copy)
- Concise 1-line intro: "[Short rooms introduction TBD — editable CMS copy]"
- Clean asymmetric or balanced 3-card showcase of room categories using replaceable 4:3 atmospheric photography placeholders (do NOT invent real room names, bed sizes, or prices):
  1. "[Room Category 1 Name TBD]" | "[Capacity TBD] Guests" | "[Rate TBD] / night" | link "View Details"
  2. "[Room Category 2 Name TBD]" | "[Capacity TBD] Guests" | "[Rate TBD] / night" | link "View Details"
  3. "[Room Category 3 Name TBD]" | "[Capacity TBD] Guests" | "[Rate TBD] / night" | link "View Details"
- Use tabular numerals for capacity and rate placeholders.
- Subtle secondary action link below grid: "Explore All Rooms" (routes to /rooms).
- Mobile (390px): Clean vertical single-column stack with comfortable spacing and uncrowded typography.
Strict exclusions: English only. No fake room specs, no availability badges, no "Book Now — Instant Confirmation", no online payment or booking-bar widgets.
```

### Prompt `HP-05` — Dining at Amadu
*Generate **ONLY** this section, extending the existing Stitch homepage below "Rooms & Accommodation".*
```text
Extend the existing "Amadu Hotel" homepage in this Stitch project by adding ONLY the next section: "Dining at Amadu", placed immediately below "Rooms & Accommodation".
Do NOT regenerate or modify any previous approved sections.
Use the existing approved Hero and prior sections as the visual source of truth — identical "Ethiopian Warmth, Reinterpreted" palette (#E9DDC9 warm ivory/natural linen, #754936 coffee brown, #BD805D muted terracotta, warm cream/natural beige/charcoal neutrals), editorial serif headings, clean sans-serif body, generous whitespace, and asymmetric editorial composition.

Design ONLY the "Dining at Amadu" section for BOTH Desktop (1440px) and Mobile (390px):
- Subtle kicker: "DINING AT AMADU"
- Asymmetric 2-column editorial layout:
  - One side: Atmospheric replaceable dining/culinary photography placeholder labeled "[Dining Photo TBD]" (optional subtle inset detail frame "[Dish / Coffee Ceremony Detail TBD]" — keep tasteful and replaceable).
  - Other side: Editorial serif heading "Dining & In-Room Hospitality" (placeholder copy), brief editable intro "[Dining description TBD — coffee, restaurant & room-service highlights]", and TWO clearly distinguished display-only menu links/buttons:
    1. "View Restaurant Menu" (routes to /menu/restaurant)
    2. "View Room-Service Menu" (routes to /menu/room-service)
- Subtle calm note: "Digital menus are view-only for browsing dishes and prices."
- Mobile (390px): Photo cleanly above text, stacked easy-to-tap menu buttons.
Strict exclusions: English only. No invented dish names or prices, no shopping cart, no "Order Online" / "Add to Cart" buttons, no delivery/checkout UI.
```

### Prompt `HP-06` — The Amadu Experience *(Reconciles Facilities & Services)*
*Generate **ONLY** this section, extending the existing Stitch homepage below "Dining at Amadu".*
```text
Extend the existing "Amadu Hotel" homepage in this Stitch project by adding ONLY the next section: "The Amadu Experience", placed immediately below "Dining at Amadu".
Do NOT regenerate or modify any previous approved sections.
Use the existing approved Hero and prior sections as the visual source of truth — identical "Ethiopian Warmth, Reinterpreted" palette (#E9DDC9 warm ivory/natural linen, #754936 coffee brown, #BD805D muted terracotta, warm cream/natural beige/charcoal neutrals), editorial serif headings, clean sans-serif body, purposeful whitespace, and understated linework.

Design ONLY "The Amadu Experience" section for BOTH Desktop (1440px) and Mobile (390px). This section presents the hotel's verified Facilities & Services (reconciled from v1.0.1) without inventing a generic feature grid:
- Subtle kicker: "THE AMADU EXPERIENCE"
- Editorial serif heading: "Calm Comfort, Thoughtful Service" (placeholder copy)
- Clean, minimal editorial list / alternating rows (NOT a cluttered 6-icon SaaS box grid) with 3–4 replaceable slots for **verified facilities & services only**:
  - "[Verified Facility / Service 1 TBD]" — "[Brief verified description TBD]"
  - "[Verified Facility / Service 2 TBD]" — "[Brief verified description TBD]"
  - "[Verified Facility / Service 3 TBD]" — "[Brief verified description TBD]"
  - "[Verified Facility / Service 4 TBD]" — "[Brief verified description TBD]"
- Optional single replaceable atmospheric photography frame "[Hotel Space / Experience Photo TBD]" balancing the asymmetric layout.
- Subtle link: "View All Facilities" (routes to /facilities).
- Subtle editorial note in design annotation: athletic/international guest heritage may inform future verified storytelling, but do NOT display unverified claims or invented awards.
- Mobile (390px): Clean stacked editorial list with crisp hairline dividers.
Strict exclusions: English only. Do NOT invent a spa, swimming pool, rooftop bar, gym, shuttle, or star rating. Use explicit TBD placeholders only.
```

### Prompt `HP-07` — Guest Stories & Verified Testimonials
*Generate **ONLY** this section, extending the existing Stitch homepage below "The Amadu Experience".*
```text
Extend the existing "Amadu Hotel" homepage in this Stitch project by adding ONLY the next section: "Guest Stories & Verified Testimonials", placed immediately below "The Amadu Experience".
Do NOT regenerate or modify any previous approved sections.
Use the existing approved Hero and prior sections as the visual source of truth — identical "Ethiopian Warmth, Reinterpreted" palette (#E9DDC9 warm ivory/natural linen, #754936 coffee brown, #BD805D muted terracotta, warm cream/natural beige/charcoal neutrals), editorial serif headings, clean sans-serif body, generous whitespace, and serene boutique poise.

Design ONLY the "Guest Stories & Verified Testimonials" section for BOTH Desktop (1440px) and Mobile (390px):
- Subtle kicker: "GUEST STORIES"
- Editorial serif heading: "Voices of Our Guests" (placeholder copy)
- Quiet, dignified editorial layout showcasing 2–3 **verified & permission-cleared** guest testimonial placeholders (NO invented names, NO fake elite athlete names, NO star ratings, NO review-aggregator logos):
  - Quote 1: "[Verified Guest Testimonial Quote 1 TBD]" — "[Verified Guest Name & Affiliation TBD]"
  - Quote 2: "[Verified Guest Testimonial Quote 2 TBD]" — "[Verified Guest / Athlete Name & Affiliation TBD]"
- Gentle hairline dividers or warm ivory (#E9DDC9) tonal quote framing — calm, authoritative, and uncluttered.
- Mobile (390px): Comfortable single-column quote stack with generous line height and readable attribution.
Strict exclusions: English only. No fabricated quotes, no invented guest photos, no 5-star icons, no Booking.com / TripAdvisor badges.
```

### Prompt `HP-08` — Find Amadu — Location & Contact
*Generate **ONLY** this section, extending the existing Stitch homepage below "Guest Stories & Verified Testimonials".*
```text
Extend the existing "Amadu Hotel" homepage in this Stitch project by adding ONLY the next section: "Find Amadu — Location & Contact", placed immediately below "Guest Stories & Verified Testimonials".
Do NOT regenerate or modify any previous approved sections.
Use the existing approved Hero and prior sections as the visual source of truth — identical "Ethiopian Warmth, Reinterpreted" palette (#E9DDC9 warm ivory/natural linen, #754936 coffee brown, #BD805D muted terracotta, warm cream/natural beige/charcoal neutrals), editorial serif headings, clean sans-serif body, and asymmetric spacing rhythm.

Design ONLY the "Find Amadu" section for BOTH Desktop (1440px) and Mobile (390px):
- Subtle kicker: "FIND AMADU"
- Asymmetric 2-column layout:
  - Left column: Clean editorial map/location placeholder frame labeled "[Verified Location Map / Directions Visual TBD]" (no fake pin or invented street map).
  - Right column: Editorial serif heading "Location & Contact", structured contact rows with editable placeholders:
    - Address: "[Hotel Address TBD]"
    - Telephone: "[Phone Number TBD]"
    - Email: "[Email Address TBD]"
    - Check-in / Check-out: "[Check-in & Check-out Times TBD]"
    - Directions summary: "[Directions & Arrival Guidance TBD]"
  - Subtle text link: "View Full Contact & Directions" (routes to /contact).
- Mobile (390px): Clean stacked layout with tap-friendly phone/email placeholders.
Strict exclusions: English only. No invented street address, phone, email, distance to airport, or fake coordinates.
```

### Prompt `HP-09` — Final Reservation CTA & Footer
*Generate **ONLY** this section, extending the existing Stitch homepage below "Find Amadu".*
```text
Extend the existing "Amadu Hotel" homepage in this Stitch project by adding ONLY the final two closing bands: "Final Reservation CTA" and "Footer", placed immediately below "Find Amadu".
Do NOT regenerate or modify any previous approved sections.
Use the existing approved Hero and prior sections as the visual source of truth — identical "Ethiopian Warmth, Reinterpreted" palette (#E9DDC9 warm ivory/natural linen, #754936 coffee brown, #BD805D muted terracotta, warm cream/natural beige/charcoal neutrals, restrained deep charcoal/espresso neutral for the footer), editorial serif headings, clean sans-serif body.

Design ONLY these closing bands for BOTH Desktop (1440px) and Mobile (390px):
1. Final Reservation CTA Band:
   - Calm, inviting full-width warm-toned band (#E9DDC9 or deep warm coffee #754936 with high-contrast text ≥ 4.5:1).
   - Editorial serif heading: "Plan Your Stay"
   - Concise line: "All reservation requests are personally reviewed and confirmed by our reception team. No online payment required."
   - Single primary button: "Request Reservation" (routes to /reserve).
2. Minimal Footer:
   - "[Amadu Hotel Logo Placeholder]"
   - Organized clean navigation columns:
     - Hotel: About, Rooms, Facilities, Gallery, Contact
     - Dining: Restaurant Menu (/menu/restaurant), Room-Service Menu (/menu/room-service)
     - Contact: "[Address, Phone & Email TBD]"
   - Bottom hairline bar: "© [Year] Amadu Hotel. All rights reserved." and a subtle, low-emphasis link "Staff Portal" (/staff/login).
- Mobile (390px): Centered CTA band, clean stacked footer columns.
Strict exclusions: English only. No social media icons/links (hotel has no accounts), no newsletter popup, no online payment icons, no fake contact data, no "Instant Confirmation" copy.
```

---

## 4. Remaining Public, Menu & Operational Screen Prompts (Prompts 2–7)

> [!TIP]
> **Two Distinct Design Expressions:**
> - **Prompts 2–4 (Public Website, Reservation & Digital Menus):** Inherit **Direction B — Ethiopian Warmth, Reinterpreted** from the approved Stitch homepage.
> - **Prompts 5–7 (Staff Login, Reception & Admin Portals):** Use a **clean, high-legibility, neutral operational design system** with restrained semantic status colors (optional subtle `#754936` coffee-brown focus/accent hint only). **Do NOT design Reception or Admin like a hospitality marketing website.**

---

## Prompt 2 — Room Category Listing & Detail (`/rooms`, `/rooms/:slug`)
```text
Extend the existing "Amadu Hotel" Stitch project to design TWO responsive public screens (Desktop 1440px AND Mobile 390px): (A) Room Categories Listing (/rooms) and (B) Room Category Detail (/rooms/:slug).
Visual identity: Inherit the approved Hero and Direction B ("Ethiopian Warmth, Reinterpreted": #E9DDC9 warm ivory/linen, #754936 coffee brown, #BD805D muted terracotta, warm cream/charcoal neutrals; editorial serif headings + clean sans-serif body; generous whitespace). Reuse the existing approved Header and Footer.

Screen A — Room Categories Listing (/rooms):
- Calm editorial page header: kicker "ACCOMMODATION", heading "Rooms & Suites", short editable intro "[Rooms intro TBD]".
- Clean 2-to-3 column grid of active room category cards (4:3 replaceable photo placeholder "[Room Photo TBD]", category title "[Room Category Name TBD]", short summary, capacity with tabular numerals "[Capacity TBD] Guests", nightly rate "[Rate TBD] / night", and "View Details").

Screen B — Room Category Detail (/rooms/:slug):
- Large primary replaceable gallery viewer with thumbnail strip (and clean lightbox cue).
- Category title, full description placeholder "[Room Description TBD]".
- Structured capacity spec bar (tabular numerals): Max Adults "[TBD]", Max Children "[TBD]", Total Guests "[TBD]".
- Clean amenities list ("[Amenity TBD]" placeholders).
- Nightly rate placeholder "[Rate TBD] / night" (explicit note: "Final confirmation by reception; no online payment required").
- Prominent CTA button: "Request Reservation" (routes to /reserve with category pre-selected).

English only. No instant booking confirmation, no online payment, no physical room number picker, no fake room counts or invented specs.
```

---

## Prompt 3 — Direct Reservation Request & Confirmation (`/reserve`)
```text
Extend the existing "Amadu Hotel" Stitch project to design TWO responsive mobile-first screens (Desktop 1440px AND Mobile 390px): (A) Reservation Request Form (/reserve) and (B) Request Submitted Confirmation screen.
Visual identity: Inherit Direction B ("Ethiopian Warmth, Reinterpreted": #E9DDC9 warm ivory/linen, #754936 coffee brown, #BD805D muted terracotta, warm cream/charcoal neutrals; editorial serif headings + clean sans-serif body). Reuse the existing approved Header and Footer.

Screen A — Reservation Request Form (/reserve):
- 2-column layout on desktop (stacked single-column on mobile).
- Left column form with clear accessible labels & inline error slots:
  - Room Category selector (pre-fillable from /rooms/:slug)
  - Check-In & Check-Out date pickers (check-out > check-in)
  - Adults (≥ 1) & Children (≥ 0) counters validated against category capacity
  - Full Name, Email, Phone
  - Optional Special Requests textarea
  - Primary submit button: "Submit Reservation Request" (includes loading state)
- Right column sticky summary card (warm ivory #E9DDC9 framing): Selected category preview, nights count, guest count, estimated stay total ("[Rate TBD]"), and clear calm notice: "No online payment required. Your request will be reviewed and confirmed personally by reception."

Screen B — Request Submitted Confirmation:
- Centered calm card displaying unique reference code placeholder "AMD-2026-XXXXXX" with Copy button.
- Concise summary of requested category, dates, and guest count.
- Prominent amber/neutral status banner explicitly reading: "Pending Reception Approval — Not Yet Confirmed."
- Secondary links: "Return Home" and "Explore Rooms".

English only. No credit card fields, no payment gateway logos, no guest login/account creation prompt, no instant confirmation messaging.
```

---

## Prompt 4 — Digital Menus: Restaurant & Room-Service (`/menu/restaurant`, `/menu/room-service`)
```text
Extend the existing "Amadu Hotel" Stitch project to design TWO separate, mobile-first (390px / 360px primary AND clean 2-column Desktop 1440px) DISPLAY-ONLY digital menu screens accessed via permanent QR-code URLs.
Visual identity: Inherit Direction B ("Ethiopian Warmth, Reinterpreted": #E9DDC9 warm ivory/linen, #754936 coffee brown, #BD805D muted terracotta, warm cream/charcoal neutrals; editorial serif headings + high-legibility sans-serif body for dim restaurant/bedroom lighting).

Screen A — Restaurant Menu (/menu/restaurant):
- Minimal standalone header with "[Amadu Hotel Logo Placeholder]", clear title "Restaurant Menu", and one-tap switch link "View Room-Service Menu →".
- Horizontal scrollable sticky category pills (e.g., "[Category 1 TBD]", "[Category 2 TBD]", "[Category 3 TBD]").
- Clean dish cards/rows: square replaceable food photo placeholder "[Dish Photo TBD]", item name "[Dish Name TBD]", brief description "[Description TBD]", right-aligned price with tabular numerals "[Price TBD]", optional dietary tag, and one example of a quiet "Currently Unavailable" label.

Screen B — Room-Service Menu (/menu/room-service):
- Visually distinct header label/badge "Room-Service Menu" (so guests never confuse it with Restaurant) and one-tap switch link "← View Restaurant Menu".
- Same clean sticky category pills and legible dish list with replaceable placeholders.

Strict exclusions: DISPLAY-ONLY in V1. ZERO shopping cart icons, ZERO "Add to Order" buttons, ZERO quantities, ZERO checkout/payment UI, ZERO automated room-service ordering, ZERO login prompts. URLs must remain stable and QR-friendly (/menu/restaurant and /menu/room-service).
```

---

## Prompt 5 — Staff Login & Access Denied (`/staff/login`, `/403`)
```text
Design TWO crisp, minimal internal authentication screens (Desktop 1440px AND Mobile 390px) for the "Amadu Hotel" staff portal using a CLEAN, NEUTRAL OPERATIONAL DESIGN SYSTEM (not a hospitality marketing layout; light neutral canvas, crisp borders, high-contrast sans-serif typography, restrained #754936 coffee-brown primary button/focus accent only).

Screen A — Staff Login (/staff/login):
- Centered elevated card: "[Amadu Hotel Logo Placeholder]", heading "Staff Portal Sign In", Username / Email input, Password input with visibility toggle, primary "Sign In" button (with loading state), space for generic inline error alert ("Invalid credentials" / rate-limit notice).
- Subtle secondary link: "← Back to Public Website".

Screen B — Access Denied (/403):
- Centered clean card with minimal lock icon, heading "Access Restricted", brief plain explanation ("This area requires Administrator permissions."), and a single clear button "Return to Reception".

Strict exclusions: English only. No social login buttons, no self-registration link, no decorative hospitality photography cluttering the operational entry.
```

---

## Prompt 6 — Reception Dashboard & Reservation Detail (`/reception`, `/reception/reservations/:id`)
```text
Design a fast, crisp, high-legibility operational Reception Interface for a SINGLE front-desk receptionist at "Amadu Hotel" (Desktop-first 1440px, responsive Tablet/Mobile).
Visual style: NEUTRAL OPERATIONAL DESIGN SYSTEM — crisp 1px borders, clean light neutral canvas, compact spacing, tabular numerals, high-contrast semantic status badges (color + text + dot, never color-only), restrained #754936 coffee-brown accent for primary actions/active nav only. Do NOT style this like a hospitality marketing website or add decorative serif hero banners.

Screen A — Reception Dashboard (/reception):
- Left sidebar nav: Dashboard (with pending count badge), Reservations, Guests, Rooms (with subtle mismatch dot when category inventory ≠ physical rooms), conditional "Switch to Admin Portal →" (Admin only), and bottom Staff Role + Sign Out.
- Top bar: "Reception Dashboard" + primary "+ Manual Reservation" button (opens manual booking modal/page enforcing identical availability rules).
- Row of 5 crisp KPI cards (tabular numbers): Pending Requests, Today's Arrivals, Today's Departures, Occupied Rooms, Occupancy %.
- Compact warning banner when mismatch exists: "Category inventory mismatch detected — review Rooms."
- Two clean queue panels/tables: "Pending Requests" (quick View/Approve) and "Today's Arrivals & Departures".

Screen B — Reservation Detail (/reception/reservations/:id):
- Header: Reference code "AMD-2026-XXXXXX" (tabular), clear Status Badge (PENDING / APPROVED / CHECKED_IN / CHECKED_OUT / REJECTED / CANCELLED), and legally valid action bar ONLY (Approve, Reject, Edit, Assign Room, Check In, Check Out, Cancel).
- 2-column layout: Guest contact info, Stay & Rate summary (category-level booking; no online payment), Assigned Physical Room card (shows room number & operational status — Check In disabled unless status is AVAILABLE), and chronological immutable Status History timeline.
- Include compact "Assign Physical Room" modal listing ONLY active, matching-category, conflict-free physical rooms with operational status badges (AVAILABLE / CLEANING / MAINTENANCE; OUT_OF_SERVICE excluded).
- Include clear conflict alert style example (409 INSUFFICIENT_INVENTORY / ROOM_CONFLICT / ROOM_NOT_READY).

Role specificity: Designed strictly for RECEPTIONIST / ADMIN operations. No Admin-only CMS, pricing, or staff management controls inside Reception.
```

---

## Prompt 7 — Admin Management Workspace (`/admin-portal/...`)
```text
Design a structured, high-legibility Administration Interface for "Amadu Hotel" sharing the EXACT same neutral operational design system as the Reception Dashboard (Desktop-first 1440px, responsive Tablet/Mobile). No marketing aesthetics or decorative clutter.

Grouped left sidebar (ADMIN role only):
- Overview
- Hotel Inventory: Room Categories, Physical Rooms
- Dining: Digital Menus
- Website Content: Hotel Info & Settings, Facilities, Testimonials, Gallery
- System & Security: Staff Accounts, Audit Logs
- Utility footer: "Switch to Reception →", "View Public Site ↗", "Sign Out"

Design these 3 key Admin desktop screens (all maintaining consistent table, drawer, modal, and semantic badge patterns):
1. Room Categories Management (/admin-portal/categories):
   - Paginated table showing thumbnail, category name, guest capacity (tabular), nightly rate, separate "Inventory Count" vs "Active Physical Rooms" reconciliation badge, Active toggle, and Edit button.
   - Slide-over Edit drawer with tabs: Details & Capacity, Pricing & Inventory, Images (upload, reorder, "Set Primary", alt text, delete).
2. Testimonials Management (/admin-portal/testimonials):
   - Table displaying guest name, affiliation, quote preview, explicit "Verified" badge, "Permission Granted" badge, Published toggle (visually disabled unless BOTH gates are checked), and Edit modal.
   - Same clear permission-gate pattern noted for Gallery Management (/admin-portal/gallery).
3. Digital Menu Management (/admin-portal/menus):
   - Clear segmented tabs: "Restaurant" vs "Room Service" (preventing cross-posting).
   - Category list on left, menu items table on right with photo thumbnail, price (tabular), independent "Visible" and "Available" toggles, "+ Add Item" button, and an optional subtle "QR Codes" button (canonical URLs /menu/restaurant & /menu/room-service + optional PNG/SVG download per FR-036b).

No online ordering/payment settings, no OTA channel manager tabs, no accounting/payroll modules.
```

---

## 5. Document Changelog

| Version | Date | Author | Summary |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `2026-12-25` | UX Architect | Initial Stitch prompt pack baseline |
| `1.0.1` | `2026-12-25` | UX Architect | Added 3 Ethiopian-inspired comparable homepage exploration prompts (`1A`, `1B`, `1C`) with desktop/mobile specs |
| `1.0.2` | `2026-12-25` | Senior UX Architect | Locked **Direction B — Ethiopian Warmth, Reinterpreted** (`#E9DDC9`, `#754936`, `#BD805D`, supporting neutrals) as active working direction; preserved approved Hero & already-prompted Philosophy; updated homepage sequence to 9 sections reconciling Facilities & Services into *The Amadu Experience*; added Stitch Execution Protocol; updated Prompts 2–7 preserving all functional requirements and separating public editorial vs. operational neutral systems |
