# UX Open Questions & Client Inputs Needed

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-UX-008` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PENDING CLIENT CONFIRMATION` |

*Do **not** invent answers to any item below. Lock answers before finalizing Stitch brand styling and starting M1/M5 UI implementation.*

---

## 1. Brand Identity & Visual Direction Questions

| ID | Question | Impact | Status |
| :--- | :--- | :--- | :--- |
| **UXQ-01** | Please provide the **original Amadu Hotel logo** (SVG or high-res PNG, plus light/dark variants if available). | Unlocks real `--color-brand-*` tokens, header lockup & favicon (`INFO-02`). | `PENDING CLIENT` |
| **UXQ-02** | Which of the 3 visual directions feels most authentic to Amadu Hotel: **(1) Contemporary Luxury**, **(2) Warm Boutique Hospitality**, or **(3) Modern Architectural Minimalism**? | Guides final Stitch system & typography pairing. | `PENDING CLIENT` |
| **UXQ-03** | Do you have any existing brand guidelines, typography preferences, or colors to preserve/avoid? | Prevents off-brand visual exploration. | `PENDING CLIENT` |

---

## 2. Photography & Content Questions

| ID | Question | Impact | Status |
| :--- | :--- | :--- | :--- |
| **UXQ-04** | When will **professional hotel, room, facility, and food photography** be captured (`INFO-04`)? Will exterior/interior hero shots be ready before COP32 launch? | Determines launch readiness and photo aspect ratio shot list. | `PENDING CLIENT` |
| **UXQ-05** | Please confirm official **hotel story/about copy**, **address**, **phone**, **email**, **directions text**, **timezone**, and **map link** (`INFO-05`). | Replaces `TBD` placeholders on public site & powers dashboard "Today" dates. | `PENDING CLIENT` |
| **UXQ-06** | Which **verified guest & elite athlete testimonials** are cleared with documented permission for public display (`INFO-06`)? Can guest names/titles be shown? | Required legally before enabling testimonials (`FR-039`). | `PENDING CLIENT` |
| **UXQ-07** | What are the **room category names, descriptions, capacities, amenities, nightly prices, and currency** (e.g., USD, ETB) (`INFO-03`)? | Replaces placeholders on Rooms, Reserve & Admin UI. | `PENDING CLIENT` |
| **UXQ-08** | What are the **Restaurant & Room-Service menu categories, dishes, descriptions, prices, dietary tags, and photos** (`INFO-07`)? | Populates both QR digital menus. | `PENDING CLIENT` |

---

## 3. Operational UX & Policy Questions

| ID | Question | Linked Rule | Status |
| :--- | :--- | :--- | :--- |
| **UXQ-09** | Should **in-app downloadable QR code generation** (`FR-036b`, `P1`) be included at launch, or will printed QR cards be generated externally from the live URLs? | `ADR-010`, `FR-036b` | `PENDING CLIENT` |
| **UXQ-10** | Should `SCR-ADM-05` expose editable **operational settings** (`hotel_settings`: check-in/out times, max stay, lead days, same-day cutoff, post-checkout status, operational cap) to Admins, or keep them environment-configured? | `BR-013`–`BR-018` | `PENDING CLIENT` |
| **UXQ-11** | Does Reception prefer a **dedicated modal** or a **full page** for creating manual walk-in/phone reservations (`SCR-REC-04`)? | `FR-022` | `PENDING CLIENT` |
| **UXQ-12** | Should public room rates show **currency symbol + code** (e.g., `$120 USD`) for international COP32 visitors? | `FR-004`, `FR-017` | `PENDING CLIENT` |
| **UXQ-13** | Do you want a subtle **"Recommended for COP32 Guests"** or event-readiness notice on the homepage, or keep messaging timeless? | `FR-001` | `PENDING CLIENT` |
