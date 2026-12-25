# Business Rules Specification

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-REQ-004` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `APPROVED` (`BR-001`–`BR-012`) / `PENDING CLIENT CONFIRMATION` (`BR-013`–`BR-018`) |

---

## 1. Confirmed Core Business Rules (`APPROVED`)

| ID | Business Rule | Enforced By |
| :--- | :--- | :--- |
| **BR-001** | **Inventory & Physical Room Separation:** Category-level inventory (`room_categories.inventory_count`) and physical room records (`physical_rooms`) are distinct entities and managed separately, but the system must highlight any discrepancy between them for operational consistency. | `FR-010`, `FR-013`, `FR-016` |
| **BR-002** | **Mandatory Room Category Membership:** Every physical room must belong to exactly one room category (`NOT NULL` foreign key). A room number must be unique across the hotel. | `FR-013`, DB FK/UQ |
| **BR-003** | **Category-Level Reservations:** Guests request reservations against a **room category**, not a specific room number. | `FR-004`, `FR-017` |
| **BR-004** | **Reception Room Assignment:** Reception (or Admin) assigns the actual physical room number after a reservation is `APPROVED`. Guests cannot self-select physical rooms. | `FR-025`, `FR-026` |
| **BR-005** | **Inventory Consumption on Approval:** Only reservations in active inventory-consuming statuses (`APPROVED` and `CHECKED_IN`) consume category-level availability for each night in `[check_in_date, check_out_date)`. | `FR-020`, `FR-021` |
| **BR-006** | **Inventory Release on Cancellation:** Transitioning an `APPROVED` reservation to `CANCELLED` (or completing stay via `CHECKED_OUT`) immediately stops consuming inventory for future dates and releases any active physical room assignment. | `FR-024`, `FR-027` |
| **BR-007** | **Pending Requests Do Not Consume Inventory:** Reservations in `PENDING` status (or `REJECTED` / `CANCELLED`) must **not** deduct from category-level availability. Multiple pending requests may coexist for the same dates until reception approves up to available capacity. | `FR-017`, `FR-021` |
| **BR-008** | **Date Range Semantics (Half-Open Interval):** Stays are evaluated as half-open intervals `[check_in_date, check_out_date)` — check-out morning does **not** conflict with a new guest checking in the same afternoon. Two stays `[A_in, A_out)` and `[B_in, B_out)` overlap if and only if `A_in < B_out AND B_in < A_out`. Minimum stay is 1 night (`check_out_date > check_in_date`). | `FR-018`, `FR-021`, `FR-025` |
| **BR-009** | **No Overlapping Room Assignments & Date Synchronization:** A single physical room cannot have two `ACTIVE` assignments with overlapping date ranges `[check_in_date, check_out_date)`. Any date change on an `APPROVED` reservation must atomically re-validate and update its `ACTIVE` `room_assignment` dates; any category change must `RELEASE` the existing assignment. | `FR-015`, `FR-023`, `FR-025` |
| **BR-010** | **Manual Reservations Follow Identical Rules:** Manual reservations created by Reception (walk-in, phone, email) must pass the exact same date, capacity, category availability, and locking rules as online requests. | `FR-022` |
| **BR-011** | **Mandatory Auditability:** All critical reservation transitions (`APPROVE`, `REJECT`, `CANCEL`, `CHECK_IN`, `CHECK_OUT`, `EDIT`), manual bookings, room assignments, room/category edits, staff changes, and testimonial/content publications must be recorded in `audit_logs` and/or `reservation_status_history`. | `FR-028`, `FR-045` |
| **BR-012** | **Least-Privilege Access:** Unauthorized or unauthenticated users must never access protected operations. `RECEPTIONIST` must never access `ADMIN`-only configuration, pricing, inventory counts, CMS, menus, or staff management. | `FR-042`, `FR-043` |

---

## 2. Reservation Status Transition Matrix

```mermaid
stateDiagram-v2
    [*] --> PENDING : Public Request / Manual Pending
    [*] --> APPROVED : Manual Approved (availability locked)
    PENDING --> APPROVED : Reception Approves (availability locked)
    PENDING --> REJECTED : Reception Rejects
    PENDING --> CANCELLED : Reception Cancels
    APPROVED --> CANCELLED : Reception Cancels (releases room/inventory)
    APPROVED --> CHECKED_IN : Reception Checks In (room assigned)
    CHECKED_IN --> CHECKED_OUT : Reception Checks Out (room released)
    REJECTED --> [*]
    CANCELLED --> [*]
    CHECKED_OUT --> [*]
```

| From \ To | `PENDING` | `APPROVED` | `REJECTED` | `CANCELLED` | `CHECKED_IN` | `CHECKED_OUT` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`PENDING`** | — | Yes (lock check) | Yes | Yes | No | No |
| **`APPROVED`** | No | — | No | Yes | Yes (room req.) | No |
| **`REJECTED`** | No | No | — | No | No | No |
| **`CANCELLED`** | No | No | No | — | No | No |
| **`CHECKED_IN`** | No | No | No | No | — | Yes |
| **`CHECKED_OUT`** | No | No | No | No | No | — |

---

## 3. Unresolved Operational Rules (`PENDING CLIENT CONFIRMATION`)

Do **not** hardcode unconfirmed policies without client approval. Structured runtime settings for these rules are modeled in `hotel_settings` (`DATA_DICTIONARY.md`).

| ID | Open Operational Question | Proposed Default (Configurable) | Status | Confirmation Needed From |
| :--- | :--- | :--- | :---: | :--- |
| **BR-013** | **Inventory vs. Operational Physical Rooms on Approval:** Should effective sellable inventory be capped at `min(inventory_count, active_operational_physical_rooms)`? | **Strongly Recommended:** Cap sellable inventory so approvals cannot exceed operational physical rooms (requires locking `room_categories` when rooms change status). | `PENDING CLIENT CONFIRMATION` | Hotel Operations Lead |
| **BR-014** | **Standard Check-In & Check-Out Times:** Official hotel check-in and check-out times stored as configurable settings (`TIME`). | `TBD` (Configured via `hotel_settings`) | `PENDING CLIENT CONFIRMATION` | Hotel Operations Lead |
| **BR-015** | **Post-Checkout Room Status:** Should checking out a guest automatically mark the physical room `CLEANING` or directly `AVAILABLE`? | **Strongly Recommended:** `CLEANING` (reception confirms room ready before next check-in). | `PENDING CLIENT CONFIRMATION` | Hotel Operations Lead |
| **BR-016** | **Maximum Stay & Booking Lead Time:** Configurable caps for nights-per-reservation and days-in-advance. | `TBD` (Proposed initial defaults: max 30 nights, max 365 days ahead) | `PENDING CLIENT CONFIRMATION` | Hotel Operations Lead |
| **BR-017** | **Price Snapshot Policy:** Snapshot nightly rate on guest **submission** (recommended for quote transparency) vs. approval; refresh snapshot only if `room_category_id` changes (`FR-023`), logged in `audit_logs`. | **Strongly Recommended:** Snapshot on submission; refresh only on category change with audit entry. | `PENDING CLIENT CONFIRMATION` | Sponsor / Admin |
| **BR-018** | **Same-Day Public Requests & No-Shows:** Controlled by configurable reception policies (`allow_same_day_booking`, `same_day_cutoff_time`). Record no-shows as `CANCELLED` with reason `"NO_SHOW"` in V1. | Same-day cutoff `TBD`; no-show logged under `CANCELLED` (no new status enum without CR). | `PENDING CLIENT CONFIRMATION` | Hotel Operations Lead |
