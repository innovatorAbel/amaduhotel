# Screen Design Completion Plan — `M2.7` Status & Web UI Prompts

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DES-P27-003` |
| **Version** | `2.0.0` |
| **Date** | `2026-12-25` |
| **Status** | **`READY FOR STITCH WEB UI EXECUTION OR DIRECT REACT IMPLEMENTATION`** |

> [!WARNING]
> **MCP Write Limitation Encountered:** Both `edit_screens` and `generate_screen_from_text` on `projects/3498805190591556043` returned **`Precondition check failed.`** via the remote Stitch MCP API. Per execution rules, no blind retries were run and **no new screens are claimed as generated**.

---

## 1. Status of Required M2.7 Visual Updates

| Item | Route / Target | Stitch Status | Action Path |
| :--- | :--- | :---: | :--- |
| Design System | `assets/canvas_node_node_16273676075509905337` | **Already aligned** | Preserves `#163328`, `#2D4A3E`, `#904C2B`, `#FAF9F5`, `Cormorant Garamond` + `Lato` |
| Homepage Reconciliation | `node_14016326272332901909` (`/`) | **MCP Edit Failed (`Precondition check failed`)** | Apply Moss `#163328` / Laterite `#904C2B` / Limestone `#FAF9F5` + remove **`Journal`** link in Stitch Web UI or directly in React |
| Operational Screen 1 | `/reception/reservations` | **MCP Generate Failed** | Use Prompt A below in Stitch Web UI (or build directly from `COMPONENT_SPECIFICATION.md`) |
| Operational Screen 2 | `/reception/reservations/new` | **Not submitted** *(blocked by same precondition)* | Use Prompt B below in Stitch Web UI (or build in React) |
| Operational Screen 3 | `/reception/guests` | **Not submitted** | Use Prompt C below in Stitch Web UI (or build in React) |
| Operational Screen 4 | `/reception/rooms` & `/admin-portal/rooms` | **Not submitted** | Use Prompt D below in Stitch Web UI (or build in React) |
| Responsive Variants | Mobile `/`, `/rooms`, `/rooms/:slug`, `/reserve`, confirm, login; Desktop menus | **Not submitted** | Handle via shared Tailwind responsive breakpoints during React implementation |

---

## 2. Ready-to-Use Stitch Web UI Prompts (Copy/Paste If Mocking Manually)

- **Homepage Patch (`node_14016326272332901909`):** Replace warm coffee/terracotta tones (`#4A2C22`, `#95482D`, `#FDF9F1`) with approved **Primary Moss `#163328`**, **Secondary Moss `#2D4A3E`**, **Laterite Clay `#904C2B`**, **Limestone `#FAF9F5`**. Remove out-of-scope **`Journal`** nav link. Keep exact hero composition, copy, and `Cormorant Garamond` + `Lato`.
- **Prompt A (`/reception/reservations`):** Neutral `#F5F6F8`/`#FFFFFF`/`Inter`/`#163328` accent. Sidebar nav, search, status tabs, date/category filters, paginated table (Ref, Guest Name & Phone, Category — no room #, Dates, Status badge, View), plus empty/loading/error state previews.
- **Prompt B (`/reception/reservations/new`):** Neutral ops theme. Phone lookup → existing guest select OR new guest creation (full name, optional email), category select, check-in/out dates, guest count, price summary, Create button, validation & insufficient-inventory alerts. **No physical room assignment during creation.**
- **Prompt C (`/reception/guests`):** Neutral ops theme. Search by phone & name (phone non-unique!), guest list, detail drawer with contact info & reservation history, Create/Edit guest modal, empty/loading/error states.
- **Prompt D (`/reception/rooms` & `/admin-portal/rooms`):** Neutral ops theme. Clear distinction from room categories; room number, category, operational status (`AVAILABLE`/`OCCUPIED`/`CLEANING`/`MAINTENANCE`/`OUT_OF_SERVICE`), occupancy, current reservation, reconciliation strip, Admin Add/Edit controls (hidden for Reception), Reception assignment/readiness view.
