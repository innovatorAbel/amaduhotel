# Entity Relationship Diagram — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DB-002` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

---

## 1. Mermaid ER Diagram

```mermaid
erDiagram
    roles ||--o{ staff_users : "assigns role"
    staff_users ||--o{ reservations : "approves / creates"
    staff_users ||--o{ room_assignments : "assigns"
    staff_users ||--o{ reservation_status_history : "performs"
    staff_users ||--o{ audit_logs : "generates"
    staff_users ||--o{ testimonials : "verifies"

    room_categories ||--o{ room_category_images : "has images"
    room_categories ||--o{ physical_rooms : "contains"
    room_categories ||--o{ reservations : "booked for"

    guests ||--o{ reservations : "makes"
    reservations ||--o{ room_assignments : "assigned via"
    reservations ||--o{ reservation_status_history : "logs transitions"
    physical_rooms ||--o{ room_assignments : "occupied in"

    menu_categories ||--o{ menu_items : "groups"

    roles {
        bigint id PK
        varchar code UK
        varchar name
    }

    staff_users {
        bigint id PK
        bigint role_id FK
        varchar username UK
        varchar email UK
        varchar full_name
        varchar password
        boolean is_active
        datetime last_login
    }

    room_categories {
        bigint id PK
        varchar name UK
        varchar slug UK
        text description
        int max_adults
        int max_children
        int max_total_guests
        decimal base_price
        varchar currency
        int inventory_count
        boolean is_active
    }

    room_category_images {
        bigint id PK
        bigint room_category_id FK
        varchar image_path
        varchar alt_text
        boolean is_primary
        int display_order
    }

    physical_rooms {
        bigint id PK
        bigint room_category_id FK
        varchar room_number UK
        varchar floor_label
        varchar operational_status
        boolean is_active
    }

    guests {
        bigint id PK
        varchar full_name
        varchar email
        varchar phone
        varchar nationality
    }

    reservations {
        bigint id PK
        varchar reference_code UK
        bigint guest_id FK
        bigint room_category_id FK
        bigint created_by_id FK
        bigint approved_by_id FK
        date check_in_date
        date check_out_date
        int adults
        int children
        decimal unit_price_snapshot
        varchar currency
        varchar status
        varchar source_channel
        datetime created_at
    }

    room_assignments {
        bigint id PK
        bigint reservation_id FK
        bigint physical_room_id FK
        bigint assigned_by_id FK
        date check_in_date
        date check_out_date
        varchar assignment_status
        datetime assigned_at
    }

    reservation_status_history {
        bigint id PK
        bigint reservation_id FK
        bigint actor_id FK
        varchar from_status
        varchar to_status
        text reason
        datetime created_at
    }

    menu_categories {
        bigint id PK
        varchar menu_type
        varchar name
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
        varchar image_path
        boolean is_available
        boolean is_visible
        int display_order
    }

    hotel_content {
        bigint id PK
        varchar hotel_name
        text story
        varchar address
        varchar phone
        varchar email
        datetime updated_at
    }

    hotel_settings {
        bigint id PK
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

    facilities {
        bigint id PK
        varchar name
        text description
        varchar image_path
        int display_order
        boolean is_active
    }

    testimonials {
        bigint id PK
        varchar guest_name
        varchar guest_title
        text quote
        boolean is_verified
        boolean permission_granted
        bigint verified_by_id FK
        boolean is_active
    }

    gallery_images {
        bigint id PK
        varchar category
        varchar image_path
        varchar caption
        boolean permission_granted
        int display_order
        boolean is_active
    }

    audit_logs {
        bigint id PK
        bigint actor_id FK
        varchar actor_role
        varchar action
        varchar entity_type
        varchar entity_id
        json metadata
        varchar ip_address
        datetime created_at
    }
```

---

## 2. Relationship Cardinality Matrix

| Parent Entity | Relationship | Child Entity | Cardinality | On Delete Policy |
| :--- | :--- | :--- | :---: | :--- |
| `roles` | assigns | `staff_users` | `1 : N` | `PROTECT` |
| `room_categories` | has | `room_category_images` | `1 : N` | `CASCADE` *(with file cleanup service; category soft-deactivated in UI)* |
| `room_categories` | contains | `physical_rooms` | `1 : N` | `PROTECT` |
| `room_categories` | booked for | `reservations` | `1 : N` | `PROTECT` |
| `guests` | submits | `reservations` | `1 : N` | `PROTECT` |
| `reservations` | assigned via | `room_assignments` | `1 : N` (max 1 `ACTIVE`) | `PROTECT` |
| `physical_rooms` | occupied in | `room_assignments` | `1 : N` | `PROTECT` |
| `reservations` | logs | `reservation_status_history` | `1 : N` | `PROTECT` |
| `staff_users` | creates/approves | `reservations` | `1 : N` (nullable) | `SET_NULL` |
| `staff_users` | verifies | `testimonials` | `1 : N` (nullable) | `SET_NULL` |
| `staff_users` | acts in | `audit_logs` | `1 : N` (nullable) | `SET_NULL` |
| `menu_categories` | groups | `menu_items` | `1 : N` | `PROTECT` |
