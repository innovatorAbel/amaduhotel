# Open Database Decisions — Amadu Hotel Digital Platform (Phase 2)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DB-P2-005` |
| **Version** | `2.0.0` |
| **Date** | `2026-12-25` |

---

## 1. Documented Schema Evolution / Conflicts Reported

| ID | Topic | Earlier Baseline (`docs/04-database/`) | Phase 2 Implementation | Status |
| :--- | :--- | :--- | :--- | :--- |
| **ODD-01** | Hotel Config Separation | `hotel_content` + `hotel_settings` | `hotels.Hotel` + `hotels.HotelSettings` + `content.PageContent` | Clean evolution |
| **ODD-02** | Category Inventory Count | Separate `room_categories.inventory_count` column | Derived dynamically from active non-`OUT_OF_SERVICE` `Room` records (avoids stale duplicate count) | **PENDING CLIENT CONFIRMATION** (Confirm whether manual over-allocation override is ever desired; `BR-013`) |
| **ODD-03** | Guest Phone Uniqueness | `email` & `phone` plain indexes | `phone_raw` + non-unique indexed `phone_normalized` (supports international & shared family phones) | Aligned with Phase 2 brief |
| **ODD-04** | Menu Modeling | `menu_categories.menu_type` | Explicit `menus.Menu` (`RESTAURANT` / `ROOM_SERVICE`) → `MenuCategory` → `MenuItem` | Clean normalization |
| **ODD-05** | Identity Documents | Not modeled in v1.0.1 | `guests.GuestDocument` added with restricted access, **no ID image upload** | **PENDING LEGAL/HOTEL CONFIRMATION** (Mandatory vs. optional fields & retention period) |

---

## 2. Pending Client / Policy Decisions

| ID | Open Question | Linked Rule | Status |
| :--- | :--- | :--- | :--- |
| **ODD-06** | Official hotel **check-in / check-out times**, **max stay**, **lead days**, and **same-day cutoff** values. | `BR-014`, `BR-016`, `BR-018` | `PENDING CLIENT CONFIRMATION` |
| **ODD-07** | Post-checkout room status: `CLEANING` (recommended) vs. `AVAILABLE`. | `BR-015` | `PENDING CLIENT CONFIRMATION` |
| **ODD-08** | Reservation **price snapshot timing**: `ON_SUBMIT` (recommended) vs. `ON_APPROVAL`, and whether category edit refreshes snapshot. | `BR-017` | `PENDING CLIENT CONFIRMATION` |
| **ODD-09** | Whether **`NotificationRecord`** table is needed in V1 (automated SMTP disabled by default per `ADR-008`). | `ADR-008` | `PENDING CLIENT CONFIRMATION` |
| **ODD-10** | Official hotel **timezone** (`Africa/Addis_Ababa` currently configured as default) and **ISO 4217 currency** (`USD` placeholder). | `INFO-03`, `INFO-05` | `PENDING CLIENT CONFIRMATION` |
| **ODD-11** | Data retention period for **`audit_logs`** and **`guest_documents`**. | Legal / Compliance | `PENDING CLIENT CONFIRMATION` |
