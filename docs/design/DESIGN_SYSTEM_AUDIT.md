# Design System Audit — Stitch vs. Documentation (`M2.5`)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DES-002` |
| **Audit Date** | `2026-12-25` |
| **Stitch Design System Asset** | `assets/canvas_node_node_16273676075509905337` (*Amadu Hotel — Highland Editorial*) |
| **Status** | **`CONFLICT DETECTED — HUMAN APPROVAL REQUIRED`** |

---

## 1. Critical Color-System Conflict Discovered

| Token Role | Stitch Design System (`Highland Editorial`) | `STITCH_PROMPT_PACK.md` v1.0.2 (`Ethiopian Warmth, Reinterpreted`) |
| :--- | :--- | :--- |
| **Primary** | **Bale Mountains Moss** `#163328` / `#2D4A3E` | **Coffee Brown** `#754936` |
| **Secondary / Accent** | **Laterite Clay** `#904C2B` / `#A65D3B` | **Muted Terracotta** `#BD805D` |
| **Background / Surface** | **Limestone Chalk** `#FAF9F5` / `#F4F4F0` / `#EEEEEA` | **Warm Ivory / Linen** `#E9DDC9` + warm cream / natural beige |
| **Body Ink** | `#1A1C1A` (muted `#424844`) | Restrained charcoal |
| **Outline / Hairline** | `#C1C8C3` / `#727974` | Subtle warm neutral |
| **Error** | `#BA1A1A` (container `#FFDAD6`) | Semantic red |

> [!WARNING]
> **Action Required Before Coding CSS Tokens:** The Stitch project contains a polished, complete Design System using **Moss `#163328` + Laterite Clay `#904C2B` + Limestone `#FAF9F5`**, whereas `STITCH_PROMPT_PACK.md` v1.0.2 specified **Coffee Brown `#754936` + Muted Terracotta `#BD805D` + Warm Ivory `#E9DDC9`**. Additionally, **the real Amadu Hotel logo (`INFO-02`) has not been provided yet**. Do **not** hardcode either palette into production Tailwind tokens until the client approves the final visual direction.

---

## 2. Documented Stitch Design System Tokens (`node_16273676075509905337`)

### Typography
- **Display:** `Cormorant Garamond` (`display-lg` `64px/68px` desktop, `32px/36px` mobile; `display-md` `48px/54px` / `28px/32px`; `headline-lg` `36px/42px` / `26px/32px`; `headline-md` `28px/34px`; weight `500`).
- **Body / UI:** `Lato` (`title-lg` `20px/28px`; `title-md` `16px/24px` bold; `body-lg` `17px/28px`; `body-md` `15px/24px`; `body-sm` `13px/20px`; `label-lg` `13px/16px` bold uppercase).
- **Mono / Indices:** `Source Code Pro` (`label-md` `12px/16px`; `label-sm` `12px/14px` uppercase).

### Layout, Spacing, Shape & Elevation
- **Grid:** 12-column editorial grid, max width `1440px`, outer page margin `48px`, `8px` base spacing rhythm (`4, 8, 16, 24, 32, 64`). *(Note: Stitch screen frames were rendered at `1280px` width — normalize container width cleanly in Tailwind.)*
- **Elevation:** Strictly flat, matte tonal layers + `1px` hairline rules. Drop shadows, glassmorphism, neon glows, and decorative gradients are **explicitly prohibited**.
- **Border Radius:** Sharp `0px` on photography/editorial frames; subtle `2px` chamfer on buttons/tags (`4px` max).
- **Motion:** `150ms` state changes (`cubic-bezier(0.2, 0, 0, 1)`), `300ms` surface enter.

### Available Canonical Sticker-Sheet Components
- **Button (`components/button.html`):** `Primary`, `Primary Disabled`, `Secondary`, `Icon`, `With Icon`.
- **Typography (`components/typography.html`):** `Display`, `Body`, `Label`.

### Missing Operational Components in Stitch Design System
The Stitch Design System currently defines **only** `Button` and `Typography`. It lacks canonical definitions for:
- Form inputs, selects, date pickers, checkboxes, toggle switches, error/helper states
- Cards (Room category, KPI stat card, dish row)
- Data tables & pagination
- Modals, drawers, confirmation dialogs, toast/alert banners (`409 Conflict`)
- Navigation bars, sidebars, breadcrumbs, and semantic **Reservation / Physical Room status badges** (warning amber, success green, info blue, danger red)
- Loading skeletons and empty states

**Readiness Verdict:** **Ready as a structural editorial base (`70%`), NOT yet complete for operational UI implementation** — requires color palette reconciliation + Tailwind primitive tokens for forms, tables, modals, and semantic badges during Phase 3.
