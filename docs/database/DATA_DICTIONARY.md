# Data Dictionary — Amadu Hotel Digital Platform (Phase 2)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DB-P2-002` |
| **Version** | `2.0.0` |
| **Date** | `2026-12-25` |
| **DBMS** | MySQL `8.4` (`InnoDB`, `utf8mb4_unicode_ci`) |

*Every table uses `BIGINT` auto-increment primary key `id` and timezone-aware `DATETIME(6)` timestamps.*

---

## 1. `accounts.User` (`staff_users`) *(Existing Phase 1 Model)*
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `username` | `VARCHAR(150)` | No | `UNIQUE` | Staff login identifier |
| `email` | `VARCHAR(254)` | No | `UNIQUE` | Unique staff email |
| `full_name` | `VARCHAR(150)` | No | `''` | Display name in UI & audit logs |
| `role` | `VARCHAR(32)` | No | `''`, `IDX(role, is_active)` | `ADMIN` or `RECEPTIONIST` |
| `is_active` | `BOOLEAN` | No | `TRUE` | Active account toggle |
| `is_staff` / `is_superuser` | `BOOLEAN` | No | `FALSE` | Django admin access |
| `password` | `VARCHAR(128)` | No | — | Salted hash |
| `date_joined` / `last_login` | `DATETIME(6)` | No / Yes | Auto / `NULL` | Standard Django timestamps |

## 2. `hotels.Hotel` (`hotels`)
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `name` | `VARCHAR(150)` | No | — | Hotel name (configured at setup; no invented real values) |
| `slug` | `VARCHAR(160)` | No | `UNIQUE` | Identifier |
| `email` / `phone` | `VARCHAR(254)` / `VARCHAR(40)` | Yes | `''` | Official contact info |
| `address` | `TEXT` | No | `''` | Street address |
| `timezone` | `VARCHAR(64)` | No | `'Africa/Addis_Ababa'` | Authoritative hotel-local timezone (configurable) |
| `currency` | `VARCHAR(3)` | No | `'USD'` *(placeholder, TBD)* | Default ISO 4217 currency code |
| `created_at` / `updated_at` | `DATETIME(6)` | No | Auto | Timestamps |

## 3. `hotels.HotelSettings` (`hotel_settings`)
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `hotel_id` | `BIGINT` | No | `OneToOne → hotels.id` (`CASCADE`) | Parent hotel |
| `check_in_time` / `check_out_time` | `TIME` | Yes | `NULL` | Official policy times (`BR-014`, pending confirmation) |
| `max_stay_nights` | `INT UNSIGNED` | No | `30`, `CHECK >= 1` | Max nights per booking (`BR-016`, pending) |
| `max_booking_lead_days` | `INT UNSIGNED` | No | `365`, `CHECK >= 1` | Max advance booking window (`BR-016`, pending) |
| `allow_same_day_booking` | `BOOLEAN` | No | `TRUE` | Same-day request policy (`BR-018`, pending) |
| `same_day_cutoff_time` | `TIME` | Yes | `NULL` | Local cutoff time (`BR-018`, pending) |
| `post_checkout_room_status` | `VARCHAR(32)` | No | `'CLEANING'` | `CLEANING` or `AVAILABLE` (`BR-015`, pending) |
| `enforce_physical_room_cap` | `BOOLEAN` | No | `TRUE` | Cap effective inventory at operational rooms (`BR-013`, pending) |
| `price_snapshot_policy` | `VARCHAR(32)` | No | `'ON_SUBMIT'` | `ON_SUBMIT` or `ON_APPROVAL` (`BR-017`, pending) |

## 4. `rooms.RoomCategory` (`room_categories`)
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `name` | `VARCHAR(120)` | No | `UNIQUE` | Guest-facing room category name |
| `slug` | `VARCHAR(140)` | No | `UNIQUE` | Public URL slug |
| `description` | `TEXT` | No | `''` | Detailed description |
| `base_capacity` | `INT UNSIGNED` | No | `1`, `CHECK >= 1` | Base occupancy |
| `max_occupancy` | `INT UNSIGNED` | No | `2`, `CHECK >= base_capacity` | Maximum allowed guests |
| `base_price` | `DECIMAL(10,2)` | No | `CHECK >= 0` | Base nightly rate (never float!) |
| `currency` | `VARCHAR(3)` | No | — | ISO 4217 currency code |
| `featured_image` | `VARCHAR(255)` | Yes | `''` | Featured image path (`ImageField`) |
| `is_published` | `BOOLEAN` | No | `TRUE`, `IDX` | Controls public visibility & bookability |
| `display_order` | `INT` | No | `0` | Sort order |

## 5. `rooms.RoomCategoryImage` (`room_category_images`)
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `room_category_id` | `BIGINT` | No | `FK → room_categories.id` (`CASCADE`) | Parent category |
| `image` | `VARCHAR(255)` | No | — | Image path (`ImageField`) |
| `alt_text` | `VARCHAR(200)` | No | `''` | Accessibility alt text |
| `is_primary` | `BOOLEAN` | No | `FALSE` | Primary cover indicator (max 1 via service) |
| `display_order` | `INT` | No | `0` | Gallery ordering |

## 6. `rooms.Room` (`rooms`)
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `room_category_id` | `BIGINT` | No | `FK → room_categories.id` (`PROTECT`) | Mandatory category link |
| `room_number` | `VARCHAR(32)` | No | `UNIQUE` | Physical room identifier (never public) |
| `floor_label` | `VARCHAR(64)` | No | `''` | Optional floor/wing |
| `operational_status` | `VARCHAR(32)` | No | `'AVAILABLE'`, `IDX` | `AVAILABLE`, `OCCUPIED`, `CLEANING`, `MAINTENANCE`, `OUT_OF_SERVICE` |
| `is_active` | `BOOLEAN` | No | `TRUE`, `IDX` | Soft deactivation flag |
| `internal_notes` | `TEXT` | No | `''` | Staff-only notes |

## 7. `guests.Guest` (`guests`)
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `full_name` | `VARCHAR(150)` | No | `IDX` | Guest full name |
| `phone_raw` | `VARCHAR(40)` | No | — | Original input phone |
| `phone_normalized` | `VARCHAR(32)` | No | `IDX` **(non-unique!)** | Normalized E.164-like primary lookup key (allows shared family phones) |
| `email` | `VARCHAR(254)` | No | `''`, `IDX` | Optional contact email |
| `nationality` | `VARCHAR(100)` | No | `''` | Optional nationality |
| `address` | `TEXT` | No | `''` | Optional address |
| `notes` | `TEXT` | No | `''` | Restricted staff notes |

## 8. `guests.GuestDocument` (`guest_documents`)
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `guest_id` | `BIGINT` | No | `FK → guests.id` (`PROTECT`) | Linked guest (restricted access, never public) |
| `document_type` | `VARCHAR(32)` | No | — | `PASSPORT`, `NATIONAL_ID`, `DRIVERS_LICENSE`, `OTHER` |
| `document_number` | `VARCHAR(64)` | No | `IDX` | Document number (restricted) |
| `issuing_country` | `VARCHAR(100)` | No | `''` | Optional issuing country |
| `expiration_date` | `DATE` | Yes | `NULL` | Optional expiration date |

## 9. `reservations.Reservation` (`reservations`)
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `reference_code` | `VARCHAR(32)` | No | `UNIQUE` | Random collision-safe `AMD-YYYY-XXXXXX` |
| `guest_id` | `BIGINT` | No | `FK → guests.id` (`PROTECT`) | Primary guest |
| `room_category_id` | `BIGINT` | No | `FK → room_categories.id` (`PROTECT`) | Requested room category |
| `check_in_date` | `DATE` | No | `IDX` | Arrival date (inclusive) |
| `check_out_date` | `DATE` | No | `CHECK > check_in_date` | Departure date (exclusive) |
| `number_of_guests` | `INT UNSIGNED` | No | `1`, `CHECK >= 1` | Total guests |
| `status` | `VARCHAR(32)` | No | `'PENDING'`, `IDX` | `PENDING`, `APPROVED`, `REJECTED`, `CANCELLED`, `CHECKED_IN`, `CHECKED_OUT` |
| `price_snapshot` | `DECIMAL(10,2)` | No | `CHECK >= 0` | Historical nightly rate snapshot |
| `currency_snapshot` | `VARCHAR(3)` | No | — | ISO 4217 currency snapshot |
| `special_requests` | `TEXT` | No | `''` | Guest requests |
| `source_channel` | `VARCHAR(32)` | No | `'WEBSITE'` | `WEBSITE`, `WALK_IN`, `PHONE`, `EMAIL`, `OTHER` |
| `approved_at` / `cancelled_at` | `DATETIME(6)` | Yes | `NULL` | Lifecycle timestamps |
| `created_by_id` / `approved_by_id` / `rejected_by_id` / `cancelled_by_id` | `BIGINT` | Yes | `FK → staff_users.id` (`SET_NULL`) | Staff attribution |
| `cancellation_reason` | `TEXT` | No | `''` | Reason when cancelled/rejected |

## 10. `reservations.ReservationGuest` (`reservation_guests`)
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `reservation_id` | `BIGINT` | No | `FK → reservations.id` (`PROTECT`) | Parent reservation |
| `guest_id` | `BIGINT` | No | `FK → guests.id` (`PROTECT`) | Accompanying/primary guest |
| `is_primary` | `BOOLEAN` | No | `FALSE` | Primary flag; `UNIQUE(reservation_id, guest_id)` |

## 11. `reservations.RoomAssignment` (`room_assignments`)
| Field | Type | Null | Default / Constraint | Business Meaning |
| :--- | :--- | :---: | :--- | :--- |
| `reservation_id` | `BIGINT` | No | `FK → reservations.id` (`PROTECT`) | Parent reservation |
| `room_id` | `BIGINT` | No | `FK → rooms.id` (`PROTECT`) | Assigned physical room |
| `start_date` | `DATE` | No | — | Inclusive start date |
| `end_date` | `DATE` | No | `CHECK > start_date` | Exclusive end date |
| `status` | `VARCHAR(32)` | No | `'ACTIVE'`, `IDX` | `ACTIVE`, `RELEASED`, `COMPLETED` |
| `assigned_by_id` | `BIGINT` | Yes | `FK → staff_users.id` (`SET_NULL`) | Staff who assigned |
| `assigned_at` / `released_at` | `DATETIME(6)` | No / Yes | Auto / `NULL` | Timestamps |

## 12. `reservations.ReservationHistory` (`reservation_history`)
Append-only immutable status trail (`reservation_id`, `actor_id`, `from_status`, `to_status`, `reason`, `metadata` JSON, `created_at`).

## 13. `menus.Menu`, `MenuCategory`, `MenuItem`
- `menus`: `menu_type` (`UNIQUE`: `RESTAURANT`, `ROOM_SERVICE`), `title`, `description`, `is_published`.
- `menu_categories`: `menu_id` (`PROTECT`), `name`, `UNIQUE(menu_id, name)`, `description`, `display_order`, `is_active`.
- `menu_items`: `menu_category_id` (`PROTECT`), `name`, `description`, `price` (`DECIMAL(10,2) >= 0`), `currency`, `image`, `is_available`, `is_visible`, `display_order`.

## 14. `content.PageContent`, `GalleryImage`, `Testimonial`
- `page_contents`: `page_key`, `section_key` (`UNIQUE(page_key, section_key)`), `heading`, `body`, `is_published`, `display_order`.
- `gallery_images`: `category`, `image`, `caption`, `permission_granted` (required to publish), `is_published`, `display_order`.
- `testimonials`: `guest_name`, `guest_affiliation`, `quote`, `attribution_source`, `is_verified`, `permission_granted`, `verified_by_id` (`SET_NULL`), `verified_at`, `is_published`, `display_order`.

## 15. `audit.AuditLog` (`audit_logs`)
Append-only immutable record (`actor_id` `SET_NULL`, `actor_role`, `action`, `target_model`, `target_id`, `metadata` JSON without secrets/passwords/ID numbers, `ip_address`, `created_at`).
