# Index & Constraint Plan — Amadu Hotel Digital Platform (Phase 2)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DB-P2-004` |
| **Version** | `2.0.0` |
| **Date** | `2026-12-25` |

---

## 1. Key Composite & Lookup Indexes

| Table | Index Name | Columns | Query Purpose |
| :--- | :--- | :--- | :--- |
| `staff_users` | `idx_staff_role_active` | `(role, is_active)` | Role-scoped active staff queries |
| `rooms` | `idx_room_cat_active_status` | `(room_category_id, is_active, operational_status)` | Category inventory count & assignment dropdown |
| `guests` | `idx_guest_phone_norm` | `(phone_normalized)` | Primary reception phone lookup (non-unique) |
| `guests` | `idx_guest_full_name` | `(full_name)` | Secondary name search |
| `guest_documents` | `idx_gdoc_number` | `(document_number)` | Restricted document lookup |
| `reservations` | `idx_res_cat_status_dates` | `(room_category_id, status, check_in_date, check_out_date)` | Critical availability sweep-line query |
| `reservations` | `idx_res_status_checkin` | `(status, check_in_date)` | Pending queue & Today's Arrivals |
| `reservations` | `idx_res_status_checkout` | `(status, check_out_date)` | Today's Departures & current occupancy |
| `reservations` | `idx_res_guest_created` | `(guest_id, created_at)` | Guest stay history |
| `room_assignments` | `idx_assign_room_status_dates` | `(room_id, status, start_date, end_date)` | Conflict check for room assignment |
| `room_assignments` | `idx_assign_res_status` | `(reservation_id, status)` | Lookup active assignment for reservation |
| `reservation_history` | `idx_reshist_res_created` | `(reservation_id, created_at)` | Chronological history timeline |
| `menu_categories` | `idx_menucat_menu_order` | `(menu_id, is_active, display_order)` | Public menu rendering |
| `menu_items` | `idx_menuitem_cat_vis_order` | `(menu_category_id, is_visible, is_available, display_order)` | Menu item rendering |
| `page_contents` | `idx_pagecontent_key_pub` | `(page_key, is_published, display_order)` | Public CMS page lookup |
| `testimonials` | `idx_testim_pub_gates` | `(is_published, is_verified, permission_granted, display_order)` | Public verified testimonials query |
| `gallery_images` | `idx_gallery_cat_pub` | `(category, is_published, permission_granted, display_order)` | Public gallery query |
| `audit_logs` | `idx_audit_target_created` | `(target_model, target_id, created_at)` | Entity audit timeline |
| `audit_logs` | `idx_audit_actor_created` | `(actor_id, created_at)` | Staff activity timeline |

---

## 2. Database-Level Constraints (`MySQL 8.4` / `InnoDB`)

| Table | Constraint | Type |
| :--- | :--- | :--- |
| `room_categories` | `chk_rc_max_gte_base`: `max_occupancy >= base_capacity` | `CHECK` |
| `room_categories` | `chk_rc_base_price_gte_0`: `base_price >= 0` | `CHECK` |
| `hotel_settings` | `chk_hs_max_stay_pos`: `max_stay_nights >= 1` | `CHECK` |
| `reservations` | `chk_res_checkout_after_checkin`: `check_out_date > check_in_date` | `CHECK` |
| `reservations` | `chk_res_guests_gte_1`: `number_of_guests >= 1` | `CHECK` |
| `reservations` | `chk_res_price_gte_0`: `price_snapshot >= 0` | `CHECK` |
| `room_assignments` | `chk_ra_end_after_start`: `end_date > start_date` | `CHECK` |
| `menu_categories` | `uq_menucat_menu_name`: `UNIQUE (menu_id, name)` | `UNIQUE` |
| `menu_items` | `chk_mi_price_gte_0`: `price >= 0` | `CHECK` |
| `page_contents` | `uq_pagecontent_page_section`: `UNIQUE (page_key, section_key)` | `UNIQUE` |
| `reservation_guests` | `uq_resguest_res_guest`: `UNIQUE (reservation_id, guest_id)` | `UNIQUE` |

*Foreign keys use `PROTECT` on all historical parents (`room_categories`, `rooms`, `guests`, `reservations`, `menus`, `menu_categories`) and `SET_NULL` on staff attribution FKs so historical audit records survive staff deactivation.*
