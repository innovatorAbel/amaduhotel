# Design System Decision — Amadu Hotel (`M2.6`)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DES-P26-001` |
| **Date** | `2026-12-25` |
| **Status** | **`PROPOSED — REQUIRES HOTEL OWNER & DEVELOPER APPROVAL`** |

---

## 1. Brand Assets Inspected (Verified Facts)

| Asset Type | Found in Workspace? | Evidence |
| :--- | :---: | :--- |
| **Official Hotel Logo** | **YES** | [logo.png](../../logo.png) (`1448×1449 px`). Bilingual circular seal (**`አማዱ ሆቴል`** / **`Amadu Hotel`**) featuring a stylized Ethiopian *tukul* forming **`A`/`H`**. Dominant colors: bright lime green **`#68FF00`** + **`#FFFFFF`**. |
| **Brand Guidelines PDF** | **NO** | None found in workspace. |
| **Professional Hotel Photography** | **NO** | None found in workspace (`INFO-04` pending). |

---

## 2. Visual Verification Evidence (Verified vs. Unverified)

| Source | Verified Method | Actual Palette & Typography Found |
| :--- | :--- | :--- |
| **Stitch Design System** (`node_16273676075509905337`) | `list_design_systems` (full `designMd`) | **Moss `#163328` / `#2D4A3E`**, Laterite `#904C2B`, Limestone `#FAF9F5`; `Cormorant Garamond` + `Lato` + `Source Code Pro` |
| **Homepage Hero HTML** (`node_14016326272332901909`) | `download_file` (6.58 MB HTML) | **Warm Coffee/Terracotta (`#4A2C22`, `#95482D`, `#31170F`)** + Warm Cream (`#FDF9F1`, `#F7F3EB`, `#F1EDE6`); `Cormorant Garamond` + `Lato`. *Header bug found: includes out-of-scope **`Journal`** link.* |
| **Reception Dashboard HTML** (`node_1972903144788111154`) | `download_file` (29.6 KB HTML) | **Neutral Ops (`#F5F6F8`, `#FFFFFF`, `#F9FAFB`, `#374151`)** + semantic Green/Blue/Amber; **`Inter`**. |
| **Remaining 17 Stitch Screens** | Metadata only | *HTML bodies not downloaded individually in M2.6 due to prior MCP concurrency timeout; spot-check in Stitch web UI before coding.* |

---

## 3. Palette Comparison & Evidence-Based Recommendation

| Criterion | **Direction A — Highland Editorial** (`#163328` Moss) | **Direction B — Ethiopian Warmth** (`#754936` / `#4A2C22` Coffee) |
| :--- | :--- | :--- |
| **Alignment with Real Logo (`#68FF00` Green)** | **Stronger** — matures the logo's green family into luxury WCAG-safe deep moss | **Weaker** — shifts completely to brown/terracotta (visual clash if bright lime logo sits directly in header) |
| **Alignment with Existing Stitch Hero HTML** | Does **not** match current hero (`#4A2C22`/`#95482D`) | **Exact match** with current rendered Homepage Hero |
| **Alignment with Stitch Design System Asset** | **Exact match** with `node_16273676075509905337` | Does **not** match Design System asset |
| **International Boutique Hospitality Feel** | Calm, timeless, architectural luxury | Warm, welcoming, coffee-culture inspired |
| **Usability & WCAG Contrast** | High (`#163328` on `#FAF9F5` > 13:1) | High (`#4A2C22` / `#754936` on `#FDF9F1` > 7:1) |

> [!IMPORTANT]
> **Critical Logo Rule (Both Directions):** Raw neon lime **`#68FF00` must NEVER be used for UI backgrounds, buttons, or body text** (~1.3:1 contrast on white — severe WCAG failure).

### Recommendation (`PROPOSED — OWNER APPROVAL REQUIRED`)
- **Recommended Direction:** **Direction A — Highland Editorial (`#163328` Bale Mountains Moss + `#904C2B` Laterite Clay + `#FAF9F5` Limestone Chalk)** **IF** the hotel owner keeps green as Amadu Hotel's core brand identity (pairing with a refined **monochrome/deep-moss digital logo variant** or restrained circular seal in the header).
- **Alternative:** If the hotel owner explicitly prefers **warm Ethiopian coffee/terracotta** (*Direction B*, matching the already-rendered Homepage Hero HTML), approve **`#4A2C22`/`#754936` + `#95482D`/`#BD805D` + `#FDF9F1`/`#E9DDC9`** and decide whether to display `logo.png` in a subtle recolored monochrome/espresso variant so `#68FF00` does not clash with coffee brown.
- **Operational UI (Reception & Admin):** **VERIFIED & RECOMMENDED** — Keep the crisp **neutral operational palette (`#F5F6F8` / `#FFFFFF` / `Inter` / semantic badges)** seen in `node_1972903144788111154`, using only a subtle primary brand accent for active buttons/nav.

---

## 4. Decision Ownership Matrix

| Decision | Status | Approver |
| :--- | :---: | :--- |
| Keep Reception/Admin in neutral `Inter` operational system | **Verified / Recommended** | Developer / Tech Lead |
| Use `Cormorant Garamond` + `Lato` for Public editorial UI | **Verified Existing** | Developer / Owner |
| Remove out-of-scope **`Journal`** link from Hero header nav | **Required Fix** | Developer (scope rule) |
| **Final Public Palette: Moss (`A`) vs. Coffee (`B`)** | **`PENDING APPROVAL`** | **Hotel Owner + Developer** |
| **Digital Logo Treatment** (`#68FF00` original vs. monochrome/deep-tone web variant) | **`PENDING APPROVAL`** | **Hotel Owner** |
