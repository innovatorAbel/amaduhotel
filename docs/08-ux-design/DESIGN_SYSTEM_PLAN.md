# Design System Plan — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-UX-006` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` (Semantic token structure ready; exact brand hex values `TBD` pending logo `INFO-02`) |

---

## 1. Dual-Surface System Architecture

One shared token core in Tailwind CSS powers two purposeful visual expressions:
- **Public Hospitality Theme (`.theme-editorial`):** Generous spacing, editorial display headings, refined photography framing, restrained Framer Motion transitions.
- **Operational Workspace Theme (`.theme-ops`):** Compact density, crisp borders, high-contrast tabular numbers, instant state feedback, zero decorative distraction.

---

## 2. Color Token Structure *(Brand Values `TBD` — Do Not Invent Hex Codes Yet)*

Define **semantic CSS variables** mapped in `tailwind.config`:

| Token Group | Semantic Tokens | Purpose |
| :--- | :--- | :--- |
| **Brand** | `--color-brand-primary`, `--color-brand-primary-hover`, `--color-brand-accent`, `--color-brand-on-primary` | Derived strictly from the **actual Amadu Hotel logo** once provided (`INFO-02`) |
| **Surfaces** | `--surface-canvas`, `--surface-elevated`, `--surface-subtle`, `--surface-inverted` | Page backgrounds, cards/modals, alternating editorial bands, dark footer/hero overlay |
| **Text** | `--text-primary`, `--text-secondary`, `--text-muted`, `--text-inverse` | Enforce ≥ **4.5:1** contrast (≥ 3:1 large display text) |
| **Borders** | `--border-subtle`, `--border-default`, `--border-strong`, `--focus-ring` | Hairline editorial dividers, form borders, accessible keyboard focus rings |
| **Semantic Feedback** | `--status-info`, `--status-success`, `--status-warning`, `--status-danger` (+ `-bg` / `-text` pairs) | Alerts, validation errors, `409 Conflict` banners, reservation/room badges |

### Exploration Candidate Palettes *(Ethiopian Hospitality-Inspired — NOT Final Brand Identity)*

> [!NOTE]
> The palettes below exist **solely for Google Stitch visual exploration** alongside `STITCH_PROMPT_PACK.md`. Final brand tokens **must** be calibrated after inspecting the actual **Amadu Hotel logo** (`INFO-02`).

| Exploration Direction | Candidate Name | Primary (Tentative) | Accent (Tentative) | Canvas / Subtle Surface | Deep Surface / Footer | Ink |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Contemporary Luxury** | **Highland Jade** | `#1F4A42` | `#B08D57` *(Burnished Brass)* | `#FAF9F6` / `#F2F0EB` | `#161A19` | `#1C201F` |
| **2. Warm Boutique Hospitality** | **Coffee Terracotta** | `#8E4B35` | `#C28E5C` *(Honey Clay)* | `#FAF6F0` / `#EFE8DE` | `#2B211C` | `#2A211C` |
| **3. Architectural Minimalism** | **Highland Olive** | `#4E5B3E` | `#7D7262` *(Weathered Bronze)* | `#F9F9F6` / `#EEEEE8` | `#1E211E` | `#222422` |

*Alternative fallback candidates if the real logo skews cool or monochrome: **Abyssinian Indigo** (deep indigo-slate + warm sand) or **Volcanic Basalt & Teff Amber** (charcoal stone + soft amber-ochre).*

---

## 3. Typography System

- **Display Font (`--font-display`):** Refined serif pairing for Public Website & Menu headings (candidate family selected after Stitch exploration + logo review, e.g., editorial serif class).
- **UI & Body Font (`--font-sans`):** Clean, highly legible humanist/geometric sans-serif used across body copy, forms, Reception, and Admin tables.
- **Numerals:** `font-variant-numeric: tabular-nums` on **all prices, room numbers, dates, KPI cards, and reference codes** so columns align crisply.

| Role | Size (Desktop / Mobile) | Weight | Line Height | Usage |
| :--- | :--- | :---: | :---: | :--- |
| Display Hero | `clamp(2.5rem, 5vw, 4.25rem)` | 400–500 | 1.08 | Homepage hero title |
| H1 Page Title | `clamp(2rem, 3.5vw, 3rem)` | 400–500 | 1.15 | Public inner pages |
| H2 Section | `clamp(1.5rem, 2.5vw, 2.125rem)` | 500 | 1.25 | Editorial sections |
| Ops Page Title | `1.5rem` (24px) | 600 | 1.3 | Reception & Admin titles |
| Body Default | `1rem` (16px) | 400 | 1.65 (public) / 1.5 (ops) | Paragraphs & forms |
| UI Compact / Table | `0.875rem` (14px) | 400–500 | 1.4 | Operational tables & badges |
| Caption / Label | `0.75rem` (12px) | 500–600 | 1.35 | Metadata, form hints, uppercase kickers |

---

## 4. Spacing Scale & Responsive Breakpoints

- **Base Unit:** `4px` Tailwind scale (`4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128`).
- **Editorial Section Padding:** `64px` mobile → `96px–128px` desktop.
- **Operational Card Padding:** `16px–24px`.
- **Breakpoints:**
  - `sm`: `640px` (large phones / landscape)
  - `md`: `768px` (tablets)
  - `lg`: `1024px` (nav drawer → desktop header/sidebar)
  - `xl`: `1280px` (standard laptop)
  - `2xl`: `1536px` (wide desktop, public container capped cleanly around `1280px–1360px`)

---

## 5. Component Inventory (Public vs. Operational Separation)

### Shared Primitives (`components/ui/` & `components/shared/`)
- **Button:** Primary, Secondary, Ghost, Destructive; `sm`/`md`/`lg`; loading spinner state; disabled state.
- **Form Controls:** Input, Textarea, Select, DatePicker, Checkbox, Toggle Switch, FileDropzone — all with explicit `<label>`, helper text, and inline error slot.
- **Feedback:** Alert Banner (`info`, `success`, `warning`, `danger`), Toast Notification, Loading Skeleton, EmptyState, ErrorBoundary.
- **Overlays:** Accessible Modal Dialog (focus-trapped, `Esc` to close), ConfirmDialog, Slide-Over Drawer.
- **BrandLogo:** Supports light/dark surface variants using real SVG/PNG logo once supplied.

### Public Hospitality Components (`features/public/` & `features/menus/`)
- **EditorialHeader / MobileNavDrawer:** Calm sticky header with single primary CTA.
- **RoomCategoryCard:** Large aspect-ratio image (`4:3` or `16:10`), clean title, brief summary, capacity & rate row, text link / subtle button.
- **TestimonialQuote:** Minimal framed quote with verified guest name & title (zero fake star-rating clutter).
- **GalleryGrid + LightboxModal:** Filter chips, responsive grid, keyboard-accessible fullscreen image viewer.
- **MenuCategoryNav + MenuItemRow:** Mobile-first sticky anchor pills, crisp price alignment (`tabular-nums`), dietary tags, quiet *"Currently Unavailable"* pill. **No cart/add buttons.**
- **ReservationSummaryCard:** Sticky stay summary showing nights, category, guest count, rate estimate, and explicit *"Pending Reception Approval"* note.

### Operational Dashboard Components (`features/reception/` & `features/admin/`)
- **AppShell / SidebarNav:** Grouped sidebar navigation with active state, pending counter badge, reconciliation alert dot, role footer.
- **KpiStatCard:** Clean numeric readout (`tabular-nums`), crisp label, optional clickable filter link.
- **DataTable:** Server-paginated, sortable header, mobile card fallback, row hover state, empty/skeleton states.
- **FilterToolbar:** Search input + status tabs + compact dropdown filters + clear-filters action.
- **StatusBadge:** Consistent color + text + subtle dot (never color-only for accessibility!).
- **HistoryTimeline:** Vertical chronological list of reservation transitions with actor, timestamp, and reason.
- **ReconciliationBanner:** Prominent warning showing `inventory_count` vs. active/operational physical rooms per category.

---

## 6. Status Indicator Mapping (Consistent Across App)

### Reservation Statuses
| Status | Visual Tone | Meaning |
| :--- | :--- | :--- |
| `PENDING` | Warning / Amber | Awaiting reception decision (does not consume inventory) |
| `APPROVED` | Info / Blue | Confirmed by reception (consumes inventory; awaiting room/check-in) |
| `CHECKED_IN` | Success / Green | Guest currently in house |
| `CHECKED_OUT` | Neutral / Slate | Stay completed |
| `REJECTED` | Danger / Red | Declined by reception |
| `CANCELLED` | Neutral / Muted Red-Outline | Cancelled; inventory & room released |

### Physical Room Operational Statuses
| Status | Visual Tone | Check-In Eligible? |
| :--- | :--- | :---: |
| `AVAILABLE` | Success / Green | **Yes** |
| `OCCUPIED` | Info / Blue | No |
| `CLEANING` | Warning / Amber | No *(future assign OK)* |
| `MAINTENANCE` | Warning-Strong / Orange | No *(future assign OK)* |
| `OUT_OF_SERVICE` | Danger / Red | No *(excluded from assign)* |
