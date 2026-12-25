# Canonical Design Tokens — Amadu Hotel Digital Platform (`M2.7` Approved)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DES-P27-001` |
| **Version** | `2.0.0` (Developer Approved — V1 Final) |
| **Date** | `2026-12-25` |
| **Stitch Design System** | `assets/canvas_node_node_16273676075509905337` (*Amadu Hotel — Highland Editorial*) |
| **Status** | **`APPROVED FOR V1 IMPLEMENTATION`** |

---

## 1. Public Hospitality Website Tokens (`.theme-editorial`)

**Direction:** *Highland Editorial — Ethiopian Warmth Reinterpreted*

| Token | Value | Usage |
| :--- | :---: | :--- |
| `--color-brand-primary` | **`#163328`** *(Primary Moss)* | Primary buttons, wordmark/headings anchor, key CTAs |
| `--color-brand-primary-hover` | **`#2D4A3E`** *(Secondary Moss)* | Hover states, secondary dark editorial bands |
| `--color-brand-accent` | **`#904C2B`** *(Laterite Clay)* | Restrained uppercase kickers, hairlines, subtle editorial emphasis |
| `--color-brand-on-primary` | `#FFFFFF` | Text on `#163328` / `#2D4A3E` |
| `--surface-canvas` | **`#FAF9F5`** *(Limestone)* | Main public page background |
| `--surface-subtle` | `#F4F4F0` | Alternating editorial bands |
| `--surface-container` | `#EEEEEA` | Framed panels / quiet card tint |
| `--text-primary` | `#1A1C1A` | Primary headings & body ink (WCAG AAA on `#FAF9F5`) |
| `--text-secondary` | `#424844` | Secondary descriptions & captions |
| `--border-default` | `#C1C8C3` | `1px` hairline dividers & outlines |
| `--border-strong` | `#727974` | Input borders & focused control outlines |
| `--color-error` | `#BA1A1A` (bg `#FFDAD6`) | Form errors & destructive states |

### Logo Rule (Approved)
- Preserve the **original [logo.png](../../logo.png)** (`1448×1449 px`). Do **not** recolor or alter the original file.
- **Strictly prohibit bright lime green `#68FF00`** as a general UI background, button, border, or body text color (~1.3:1 contrast on white).
- Only use an alternate logo variant if an official variant already exists and is verified.

### Navigation Rule (Approved)
- Remove the out-of-scope **`Journal`** link from the homepage header navigation. Do not introduce blog or journal features.

---

## 2. Staff Operational Interface Tokens (`.theme-ops`)

**Direction:** *Neutral High-Legibility Operational Workspace* (Reception & Admin)

| Token | Value | Usage |
| :--- | :---: | :--- |
| `--ops-bg` | **`#F5F6F8`** | Workspace page canvas |
| `--ops-surface` | **`#FFFFFF`** | Cards, tables, forms, modals, drawers |
| `--ops-surface-subtle` | **`#F9FAFB`** | Table headers, secondary panels, hover rows |
| `--ops-accent` | **`#163328`** *(Primary Moss)* | Primary operational buttons & active sidebar indicator only |
| `--ops-accent-hover` | `#2D4A3E` | Primary button hover |
| `--ops-text-primary` | `#111827` | Headings, primary values |
| `--ops-text-secondary` | `#374151` | Table cells, labels |
| `--ops-text-muted` | `#6B7280` | Hints, secondary metadata |
| `--ops-border` | `#E5E7EB` | Crisp `1px` structural borders |
| `--status-success` | `#065F46` / bg `#D1FAE5` | `CHECKED_IN`, `AVAILABLE` |
| `--status-info` | `#1E40AF` / bg `#DBEAFE` | `APPROVED`, `OCCUPIED` |
| `--status-warning` | `#92400E` / bg `#FEF3C7` | `PENDING`, `CLEANING` |
| `--status-orange` | `#9A3412` / bg `#FFEDD5` | `MAINTENANCE` |
| `--status-danger` | `#991B1B` / bg `#FEE2E2` | `REJECTED`, `OUT_OF_SERVICE`, `409 Conflict` |
| `--status-neutral` | `#374151` / bg `#F3F4F6` | `CHECKED_OUT`, `CANCELLED` |

---

## 3. Typography Tokens

| Environment | Role | Font Family | Size (Desktop / Mobile) | Weight | Line Height |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Public** | Display Hero | `Cormorant Garamond` | `64px` / `32px` | `500` | `1.08` |
| **Public** | Display MD / H1 | `Cormorant Garamond` | `48px` / `28px` | `500` | `1.12` |
| **Public** | Headline LG / H2 | `Cormorant Garamond` | `36px` / `26px` | `500` | `1.18` |
| **Public** | Headline MD / H3 | `Cormorant Garamond` | `28px` / `22px` | `500` | `1.22` |
| **Public** | Body LG / MD | `Lato` | `17px` / `15px` | `400` | `1.65` |
| **Public** | Nav / Button Label | `Lato` | `13px` uppercase | `700` | `1.20` |
| **Public** | Index / Mono Meta | `Source Code Pro` | `12px` | `400` | `1.30` |
| **Staff Ops** | Page Title | `Inter` | `24px` | `600` | `1.30` |
| **Staff Ops** | Section / Card Title | `Inter` | `16px` | `600` | `1.40` |
| **Staff Ops** | Body / Table Cell | `Inter` | `14px` | `400–500` | `1.45` |
| **Staff Ops** | Caption / Badge | `Inter` | `12px` | `500–600` | `1.30` |
| **Both** | Numeric Alignment | `tabular-nums` | Inherited | — | All prices, room numbers, dates, KPIs, ref codes |

---

## 4. Layout, Spacing, Shape, Elevation & Motion

- **Max Content Width:** `1440px` editorial outer frame (`1280px` standard content container); margins `48px` desktop / `16px–20px` mobile.
- **Grid:** 12-col desktop, 8-col tablet (`768px`), 4-col mobile (`390px`).
- **Spacing Scale:** `4px, 8px, 16px, 24px, 32px, 48px, 64px, 96px`.
- **Breakpoints:** `sm: 640px`, `md: 768px`, `lg: 1024px`, `xl: 1280px`, `2xl: 1536px`.
- **Border Radius:** Public images `0px`, buttons/tags `2px` (`4px` max); Ops cards/inputs/modals `4px–6px`.
- **Elevation:** Flat matte tonal layers + `1px` borders. No glassmorphism, neon glows, or heavy drop shadows.
- **Motion:** `150ms` state changes (`cubic-bezier(0.2, 0, 0, 1)`), `300ms` editorial enter; respect `prefers-reduced-motion`.
