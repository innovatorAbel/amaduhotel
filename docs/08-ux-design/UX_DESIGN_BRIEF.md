# UX Design Brief — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-UX-001` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` (Pending client logo, photography & visual direction selection) |
| **Source Baseline** | `PROJECT_SCOPE.md`, `SRS.md`, `FUNCTIONAL_REQUIREMENTS.md`, `FRONTEND_ARCHITECTURE.md` |

---

## 1. Purpose & Design Mission

This UX Design Brief guides visual exploration in **Google Stitch** and subsequent **React + TypeScript + Tailwind CSS** implementation for **Amadu Hotel Digital Platform V1.0.1**.

The platform serves two fundamentally different mindsets inside one unified system:
1. **Guest & Hospitality Experience (Public Website + Digital Menus):** Calm, refined, trustworthy, photography-led, English-only boutique hospitality experience designed to welcome international and national guests—including **COP32** visitors and elite athletes.
2. **Operational Experience (Reception & Admin Portals):** Crisp, high-legibility, error-resistant workspace enabling a **single receptionist** to replace paper ledgers with fast, confident, ≤ 3-click daily workflows.

---

## 2. Core UX Principles

| Principle | Practical Rule |
| :--- | :--- |
| **Brand-True, Never Generic** | No stock-template hotel look or cliché AI gradients. Color palette and logo lockup must wait for the **existing Amadu Hotel logo** (`INFO-02`) and **authentic photography** (`INFO-04`). |
| **Photography-Led Hierarchy** | Generous whitespace, deliberate framing, and minimal text clutter so real rooms, spaces, and dishes carry emotional weight. |
| **Restrained, Purposeful Motion** | Subtle Framer Motion fade/reveal transitions on public pages only (`prefers-reduced-motion` respected). Zero distracting bounce or heavy parallax; near-instant transitions in Reception/Admin. |
| **Mobile-First for Guests & QR** | Every guest page and especially `/menu/restaurant` & `/menu/room-service` must feel effortless on a 360px phone screen on 4G connections. |
| **Unambiguous Booking Expectations** | Never imply instant booking confirmation or online payment. Every submission screen clearly communicates **"Pending Reception Approval"**. |
| **Operational Clarity Over Decoration** | Reception and Admin prioritize scanability, high-contrast status badges, clear confirmation dialogs, and obvious `409 Conflict` feedback. |
| **Accessible by Default** | Minimum 4.5:1 text contrast, visible keyboard focus indicators, semantic headings, labeled form inputs, and `alt` text on all images. |

---

## 3. Target Audiences

| Audience | Context | Primary UX Need |
| :--- | :--- | :--- |
| **International / COP32 Guests** | Mobile & desktop browsing from abroad; high expectations for credibility | Immediate trust, clear room options/rates, verified guest testimonials, frictionless reservation request |
| **Elite Athletes & Distinguished Guests** | Discretion, calm professionalism, comfort & dietary clarity | Understated luxury tone, readable verified testimonials, clean facility & menu info |
| **Dining & In-Room Guests** | Scanning printed QR codes on mobile in dim restaurant or bedroom lighting | Fast-loading, legible, high-contrast, **display-only** menu with zero popups or checkout clutter |
| **Receptionist (1 operator initially)** | Front desk desktop/tablet during live check-ins & phone calls | Today's arrivals/departures at a glance, fast approvals, conflict-free room assignment |
| **Hotel Administrator** | Occasional desktop management sessions | Safe category/room/inventory controls, reconciliation warnings, testimonial/gallery permission gates |

---

## 4. Three Proposed Public Website Visual Directions (For Stitch Exploration)

> [!IMPORTANT]
> **No brand colors or logo redesigns are invented below.** All three directions use **semantic neutral placeholders** in Stitch until the real Amadu Hotel logo (`INFO-02`) is supplied. Evaluate layout, typography feel, spacing rhythm, and editorial mood first.

### Direction 1: Contemporary Luxury
- **Aesthetic Character:** Editorial, high-contrast, poised, international boutique hotel feel.
- **Typography Feel:** Refined high-contrast serif display headings paired with a clean geometric/humanist sans-serif body (`UI` clarity).
- **Layout Rhythm:** Full-bleed hero frame, generous asymmetric whitespace, delicate hairline dividers, quiet framed photography, calm sticky header with restrained CTA.
- **Best Photography Fit:** Dramatic architectural lighting, crisp suite interiors, evening dining ambiance.
- **Advantages:** Strongly appeals to international COP32 delegates and distinguished guests; naturally elevates brand perception; feels bespoke rather than templated.
- **Limitations:** Demands **high-quality professional photography**—weak or unevenly lit photos stand out harshly; requires strict discipline to keep mobile typography comfortable.

### Direction 2: Warm Boutique Hospitality
- **Aesthetic Character:** Welcoming, tactile, serene, grounded, personal service warmth.
- **Typography Feel:** Soft editorial serif headings paired with warm, approachable grotesque/humanist sans-serif body.
- **Layout Rhythm:** Balanced split hero or layered editorial framing, rounded-none to subtle `4px–8px` card edges, gentle surface tonal shifts separating story, rooms, and verified testimonials.
- **Best Photography Fit:** Natural daylight interiors, hospitality details, welcoming lounge/dining scenes, authentic textures.
- **Advantages:** Feels immediately inviting and human—especially aligned with a heritage/story-driven hotel with verified athlete/guest testimonials; slightly more forgiving if photography varies across spaces.
- **Limitations:** Can feel generic if over-rounded or filled with too many boxed cards; must stay disciplined with spacing and restrained accents.

### Direction 3: Modern Architectural Minimalism
- **Aesthetic Character:** Gallery-like, disciplined, structured, calm, confident restraint.
- **Typography Feel:** Clean neo-grotesque sans-serif or tightly set modern serif headings with crisp uppercase metadata labels and tabular numerals for prices/capacities.
- **Layout Rhythm:** Strict modular grid, sharp `0px–2px` corners, crisp hairline borders, generous open canvas, structured room spec tables directly adjacent to photography.
- **Best Photography Fit:** Clean lines, daylight symmetry, spacious wide-angle room shots.
- **Advantages:** Seamless visual continuity with the crisp Reception/Admin design system; exceptionally fast and legible on mobile; timeless and unlikely to feel dated.
- **Limitations:** Can feel overly sterile or cold for hospitality if photography lacks warmth or human atmosphere; relies heavily on typography craft and image curation.

### Direction Comparison Summary

| Criterion | 1. Contemporary Luxury | 2. Warm Boutique | 3. Architectural Minimalism |
| :--- | :---: | :---: | :---: |
| International / COP32 Credibility | Very High | High | Very High |
| Forgiving of Transitional Photography | Low | Medium–High | Medium |
| Mobile & QR Menu Clarity | High | High | Very High |
| Alignment with Operational UI | Medium | Medium | Very High |
| Risk of Feeling Generic | Low | Medium (if over-carded) | Low (if warmed by photos) |

*Client selects 1 primary direction after reviewing Stitch homepage explorations alongside the actual Amadu Hotel logo (`INFO-02`).*

---

## 5. Design Constraints (V1 Non-Negotiables)

- **English only** across all screens (`EX-007`).
- **No online payment UI, cart, checkout, or "Instant Booking Confirmed" messaging** (`EX-004`, `EX-005`, `EX-006`).
- **No guest login/account portal** (`EX-012`).
- **No social media feed embeds or icons pointing to non-existent accounts** (`EX-011`).
- **No fake hotel stats, invented room names, invented prices, or fabricated guest testimonials** — mark missing items `TBD` in Stitch wireframes.
- **No Booking.com / OTA badges or widgets** (`EX-001`–`EX-003`).
