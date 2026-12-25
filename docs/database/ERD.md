# Entity Relationship Diagram (ERD) — Amadu Hotel Digital Platform (Phase 2)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DB-P2-001` |
| **Version** | `2.0.0` (Phase 2 Implementation Baseline) |
| **Date** | `2026-12-25` |
| **Engine** | MySQL `8.4` (`InnoDB`, `utf8mb4_unicode_ci`) |
| **Status** | `DESIGN COMPLETE — MIGRATIONS GENERATED (NOT YET APPLIED)` |

*Supersedes/extends the conceptual `docs/04-database/` baseline (which is preserved intact for traceability). Conflicts/evolutions are documented in [OPEN_DATABASE_DECISIONS.md](OPEN_DATABASE_DECISIONS.md).*

---

## 1. Domain Architecture Diagram

```mermaid
erDiagram
    staff_users ||--o{ reservations : "created_by / approved_by / rejected_by / cancelled_by"
    staff_users ||--o{ room_assignments : "assigned_by"
    staff_users ||--o{ reservation_history : "actor"
    staff_users ||--o{ testimonials : "verified_by"
    staff_users ||--o{ audit_logs : "actor"

    hotels ||--|| hotel_settings : "has settings"

    room_categories ||--o{ rooms : "contains physical rooms"
    room_categories ||--o{ room_category_images : "has images"
    room_categories ||--o{ reservations : "requested for"

    guests ||--o{ guest_documents : "has restricted ID docs"
    guests ||--o{ reservations : "primary guest"
    guests ||--o{ reservation_guests : "additional stay link"

    reservations ||--o{ reservation_guests : "lists stay guests"
    reservations ||--o{ room_assignments : "assigned physical room"
    reservations ||--o{ reservation_history : "tracks status changes"
    rooms ||--o{ room_assignments : "occupied via"

    menus ||--o{ menu_categories : "contains categories"
    menu_categories ||--o{ menu_items : "contains items"

    staff_users {
        bigint id PK
        varchar username UK
        varchar email UK
        varchar full_name
        varchar role
        boolean is_active
        datetime date_joined
    }

    hotels {
        bigint id PK
        varchar name
        varchar slug UK
        varchar email
        varchar phone
        text address
        varchar timezone
        varchar currency
    }

    hotel_settings {
        bigint id PK
        bigint hotel_id FK UK
        time check_in_time
        time check_out_time
        int max_stay_nights
        int max_booking_lead_days
        boolean allow_same_day_booking
        time same_day_cutoff_time
        varchar post_checkout_room_status
        boolean enforce_physical_room_cap
        varchar price_snapshot_policy
    }

    room_categories {
        bigint id PK
        varchar name UK
        varchar slug UK
        text description
        int base_capacity
        int max_occupancy
        decimal base_price
        varchar currency
        boolean is_published
        int display_order
        varchar featured_image
    }

    room_category_images {
        bigint id PK
        bigint room_category_id FK
        varchar image
        varchar alt_text
        boolean is_primary
        int display_order
    }

    rooms {
        bigint id PK
        bigint room_category_id FK
        varchar room_number UK
        varchar floor_label
        varchar operational_status
        boolean is_active
        text internal_notes
    }

    guests {
        bigint id PK
        varchar full_name
        varchar phone_raw
        varchar phone_normalized "IDX (non-unique)"
        varchar email
        varchar nationality
        text address
        text notes
        datetime created_at
        datetime updated_at
    }

    guest_documents {
        bigint id PK
        bigint guest_id FK
        varchar document_type
        varchar document_number
        varchar issuing_country
        date expiration_date
        datetime created_at
    }

    reservations {
        bigint id PK
        varchar reference_code UK
        bigint guest_id FK
        bigint room_category_id FK
        date check_in_date
        date check_out_date
        int number_of_guests
        varchar status
        decimal price_snapshot
        varchar currency_snapshot
        text special_requests
        varchar source_channel
        datetime created_at
        datetime approved_at
        bigint created_by_id FK
        bigint approved_by_id FK
        bigint rejected_by_id FK
        bigint cancelled_by_id FK
        datetime cancelled_at
        text cancellation_reason
    }

    reservation_guests {
        bigint id PK
        bigint reservation_id FK
        bigint guest_id FK
        boolean is_primary
    }

    room_assignments {
        bigint id PK
        bigint reservation_id FK
        bigint room_id FK
        date start_date
        date end_date
        varchar status
        bigint assigned_by_id FK
        datetime assigned_at
        datetime released_at
    }

    reservation_history {
        bigint id PK
        bigint reservation_id FK
        bigint actor_id FK
        varchar from_status
        varchar to_status
        text reason
        json metadata
        datetime created_at
    }

    menus {
        bigint id PK
        varchar menu_type UK
        varchar title
        text description
        boolean is_published
    }

    menu_categories {
        bigint id PK
        bigint menu_id FK
        varchar name
        varchar description
        int display_order
        boolean is_active
    }

    menu_items {
        bigint id PK
        bigint menu_category_id FK
        varchar name
        text description
        decimal price
        varchar currency
        varchar image
        boolean is_available
        boolean is_visible
        int display_order
    }

    page_contents {
        bigint id PK
        varchar page_key
        varchar section_key
        varchar heading
        text body
        boolean is_published
        int display_order
    }

    gallery_images {
        bigint id PK
        varchar category
        varchar image
        varchar caption
        boolean permission_granted
        boolean is_published
        int display_order
    }

    testimonials {
        bigint id PK
        varchar guest_name
        varchar guest_affiliation
        text quote
        varchar attribution_source
        boolean is_verified
        boolean permission_granted
        bigint verified_by_id FK
        datetime verified_at
        boolean is_published
        int display_order
    }

    audit_logs {
        bigint id PK
        bigint actor_id FK
        varchar actor_role
        varchar action
        varchar target_model
        varchar target_id
        json metadata
        varchar ip_address
        datetime created_at
    }
```

---

## 2. Key Architectural Distinctions

1. **Category Inventory vs. Physical Rooms:** Guests book **`room_categories`**; reception assigns **`rooms`**. Physical room numbers are never exposed on public category endpoints.
2. **Phone Number Lookup (Non-Unique):** `guests.phone_normalized` is indexed for fast reception lookup while allowing shared family numbers and changed contact details without merging records automatically.
3. **Historical Safety:** `PROTECT` foreign keys guard `room_categories`, `rooms`, `guests`, `reservations`, and `menus` against accidental cascade deletion of historical operational data.
4. **Half-Open Intervals:** `reservations` and `room_assignments` evaluate `[check_in_date, check_out_date)` / `[start_date, end_date)` so adjacent stays never conflict.
5. **Display-Only Menus:** Zero cart, order, or payment tables exist in V1.
