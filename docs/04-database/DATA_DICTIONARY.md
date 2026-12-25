# Data Dictionary — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DB-003` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

*All tables include standard InnoDB `BIGINT UNSIGNED AUTO_INCREMENT` primary key `id`, plus `created_at` and `updated_at` (`DATETIME(6)`) timestamps unless noted.*

---

## 1. Accounts & RBAC

### `roles`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `code` | `VARCHAR(32)` | No | `UNIQUE` | Enum: `ADMIN`, `RECEPTIONIST` |
| `name` | `VARCHAR(64)` | No | — | Human-readable role label |
| `description` | `VARCHAR(255)` | Yes | `''` | Role responsibility summary |

### `staff_users`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `role_id` | `BIGINT` | No | `FK → roles.id` | Assigned RBAC role |
| `username` | `VARCHAR(64)` | No | `UNIQUE` | Login username |
| `email` | `VARCHAR(254)` | No | `UNIQUE` | Staff email address |
| `full_name` | `VARCHAR(150)` | No | — | Display name used in audit logs |
| `password` | `VARCHAR(255)` | No | — | Django salted hash |
| `is_active` | `BOOLEAN` | No | `TRUE` | Active account flag |
| `is_staff` | `BOOLEAN` | No | `FALSE` | Django admin flag (restricted) |
| `last_login` | `DATETIME(6)` | Yes | `NULL` | Last successful login |
| `created_at` / `updated_at` | `DATETIME(6)` | No | Auto | Audit timestamps |

---

## 2. Rooms & Inventory

### `room_categories`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `name` | `VARCHAR(120)` | No | `UNIQUE` | Category title (e.g., TBD by client) |
| `slug` | `VARCHAR(140)` | No | `UNIQUE` | URL-safe slug |
| `short_summary` | `VARCHAR(255)` | Yes | `''` | Card summary text |
| `description` | `TEXT` | No | — | Full room category description |
| `max_adults` | `INT UNSIGNED` | No | `>= 1` | Maximum adult guests |
| `max_children` | `INT UNSIGNED` | No | `0` | Maximum child guests |
| `max_total_guests` | `INT UNSIGNED` | No | `>= 1` | Total combined guest capacity |
| `base_price` | `DECIMAL(10,2)` | No | `CHECK (base_price >= 0)` | Nightly base rate |
| `currency` | `VARCHAR(3)` | No | Required ISO 4217 (no `'TBD'` runtime default) | ISO 4217 currency code (`USD`, `ETB`, etc. — client to confirm) |
| `amenities` | `JSON` | Yes | `[]` | List of amenity strings |
| `inventory_count` | `INT UNSIGNED` | No | `DEFAULT 0`, `>= 0` | Bookable category-level unit count |
| `display_order` | `INT` | No | `0` | Sort order on public site |
| `is_active` | `BOOLEAN` | No | `TRUE` | Visibility & bookability flag |

### `room_category_images`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `room_category_id` | `BIGINT` | No | `FK → room_categories.id` | Parent category |
| `image_path` | `VARCHAR(500)` | No | — | Relative path inside `/media/rooms/` |
| `alt_text` | `VARCHAR(200)` | Yes | `''` | Accessibility alt text |
| `is_primary` | `BOOLEAN` | No | `FALSE` (max 1 `TRUE` per category via service) | Primary cover photo flag |
| `display_order` | `INT` | No | `0` | Gallery sort order |

### `physical_rooms`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `room_category_id` | `BIGINT` | No | `FK → room_categories.id` | Mandatory category assignment (`BR-002`) |
| `room_number` | `VARCHAR(32)` | No | `UNIQUE` | Physical room identifier (e.g., `101`) |
| `floor_label` | `VARCHAR(64)` | Yes | `''` | Optional floor/wing label |
| `operational_status` | `VARCHAR(32)` | No | `'AVAILABLE'` | Enum: `AVAILABLE`, `OCCUPIED`, `CLEANING`, `MAINTENANCE`, `OUT_OF_SERVICE` |
| `notes` | `TEXT` | Yes | `''` | Internal operational notes |
| `is_active` | `BOOLEAN` | No | `TRUE` | Active record flag |

---

## 3. Guests & Reservations

### `guests`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `full_name` | `VARCHAR(150)` | No | — | Guest full name |
| `email` | `VARCHAR(254)` | Yes | `IDX` | Guest email (required on online form) |
| `phone` | `VARCHAR(40)` | No | `IDX` | Contact telephone / WhatsApp |
| `nationality` | `VARCHAR(100)` | Yes | `''` | Optional nationality |
| `notes` | `TEXT` | Yes | `''` | Internal reception notes |

### `reservations`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `reference_code` | `VARCHAR(32)` | No | `UNIQUE` | Collision-safe random code (`AMD-YYYY-XXXXXX`, excluding `0/O/1/I`) |
| `guest_id` | `BIGINT` | No | `FK → guests.id` | Guest record |
| `room_category_id` | `BIGINT` | No | `FK → room_categories.id` | Booked room category |
| `check_in_date` | `DATE` | No | — | Arrival date (inclusive) |
| `check_out_date` | `DATE` | No | `> check_in_date` | Departure date (exclusive) |
| `adults` | `INT UNSIGNED` | No | `>= 1` | Adult guest count |
| `children` | `INT UNSIGNED` | No | `0` | Child guest count |
| `unit_price_snapshot` | `DECIMAL(10,2)` | No | `CHECK (unit_price_snapshot >= 0)` | Nightly rate snapshot on submission; refreshed only on category change (`BR-017`, `PENDING CLIENT CONFIRMATION`) |
| `currency` | `VARCHAR(3)` | No | — | Currency snapshot |
| `status` | `VARCHAR(32)` | No | `'PENDING'` | Enum: `PENDING`, `APPROVED`, `REJECTED`, `CANCELLED`, `CHECKED_IN`, `CHECKED_OUT` |
| `source_channel` | `VARCHAR(32)` | No | `'WEBSITE'` | Enum: `WEBSITE`, `WALK_IN`, `PHONE`, `EMAIL`, `OTHER` |
| `special_requests` | `TEXT` | Yes | `''` | Guest-submitted requests |
| `internal_notes` | `TEXT` | Yes | `''` | Staff-only notes |
| `rejection_or_cancel_reason` | `TEXT` | Yes | `''` | Reason when rejected/cancelled |
| `created_by_id` | `BIGINT` | Yes | `FK → staff_users.id` | Null for public website requests |
| `approved_by_id` | `BIGINT` | Yes | `FK → staff_users.id` | Staff who approved |
| `approved_at` | `DATETIME(6)` | Yes | `NULL` | Timestamp of approval |
| `checked_in_at` | `DATETIME(6)` | Yes | `NULL` | Actual check-in timestamp |
| `checked_out_at` | `DATETIME(6)` | Yes | `NULL` | Actual check-out timestamp |

### `room_assignments`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `reservation_id` | `BIGINT` | No | `FK → reservations.id` | Parent reservation |
| `physical_room_id` | `BIGINT` | No | `FK → physical_rooms.id` | Assigned physical room |
| `assigned_by_id` | `BIGINT` | Yes | `FK → staff_users.id` | Staff performing assignment |
| `check_in_date` | `DATE` | No | — | Assigned start date (inclusive) |
| `check_out_date` | `DATE` | No | `> check_in_date` | Assigned end date (exclusive) |
| `assignment_status` | `VARCHAR(32)` | No | `'ACTIVE'` | Enum: `ACTIVE`, `RELEASED`, `COMPLETED` |
| `assigned_at` | `DATETIME(6)` | No | Auto | Assignment timestamp |
| `released_at` | `DATETIME(6)` | Yes | `NULL` | Release / completion timestamp |

### `reservation_status_history`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `reservation_id` | `BIGINT` | No | `FK → reservations.id` | Parent reservation |
| `actor_id` | `BIGINT` | Yes | `FK → staff_users.id` | Null for public submission |
| `from_status` | `VARCHAR(32)` | Yes | `NULL` | Null on initial creation |
| `to_status` | `VARCHAR(32)` | No | — | New reservation status |
| `reason` | `TEXT` | Yes | `''` | Optional reason / note |
| `created_at` | `DATETIME(6)` | No | Auto | Immutable timestamp |

---

## 4. Digital Menus (Display Only)

### `menu_categories`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `menu_type` | `VARCHAR(32)` | No | — | Enum: `RESTAURANT`, `ROOM_SERVICE` |
| `name` | `VARCHAR(120)` | No | `UNIQUE(menu_type, name)` | Category heading |
| `description` | `VARCHAR(255)` | Yes | `''` | Optional subtitle |
| `display_order` | `INT` | No | `0` | Ordering inside menu |
| `is_active` | `BOOLEAN` | No | `TRUE` | Public visibility toggle |

### `menu_items`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `menu_category_id` | `BIGINT` | No | `FK → menu_categories.id` | Parent menu category |
| `name` | `VARCHAR(150)` | No | — | Dish / beverage name |
| `description` | `TEXT` | Yes | `''` | Item description |
| `price` | `DECIMAL(10,2)` | No | `>= 0` | Display price |
| `currency` | `VARCHAR(3)` | No | Required ISO 4217 (no `'TBD'` runtime default) | ISO 4217 currency code (client to confirm) |
| `dietary_tags` | `JSON` | Yes | `[]` | Optional tags (e.g., vegetarian, vegan) |
| `image_path` | `VARCHAR(500)` | Yes | `''` | Relative path in `/media/menus/` |
| `is_available` | `BOOLEAN` | No | `TRUE` | In-stock / available indicator |
| `is_visible` | `BOOLEAN` | No | `TRUE` | Public visibility toggle |
| `display_order` | `INT` | No | `0` | Sort order within category |

---

## 5. Content Management & Audit

### `hotel_content`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Singleton row (`id = 1`) |
| `hotel_name` | `VARCHAR(150)` | No | `'Amadu Hotel'` | Official brand name |
| `tagline` | `VARCHAR(255)` | Yes | `''` | Hero tagline (`TBD`) |
| `story` | `TEXT` | Yes | `''` | Hotel introduction / story (`TBD`) |
| `address` | `TEXT` | Yes | `''` | Physical address (`TBD`) |
| `phone` | `VARCHAR(64)` | Yes | `''` | Official phone (`TBD`) |
| `email` | `VARCHAR(254)` | Yes | `''` | Official email (`TBD`) |
| `check_in_time_label` | `VARCHAR(64)` | Yes | `''` | Display policy (`TBD`, `BR-014`) |
| `check_out_time_label` | `VARCHAR(64)` | Yes | `''` | Display policy (`TBD`, `BR-014`) |
| `directions_text` | `TEXT` | Yes | `''` | Directions & transport note (`TBD`) |
| `map_embed_url` | `VARCHAR(500)` | Yes | `''` | Optional verified map link (`TBD`) |

### `hotel_settings` *(Added in `v1.0.1` for `MAJ-04` — Structured Operational Policy Storage)*
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Singleton row (`id = 1`) |
| `check_in_time` | `TIME` | Yes | `NULL` | Official check-in time (`BR-014`, `PENDING CLIENT CONFIRMATION`) |
| `check_out_time` | `TIME` | Yes | `NULL` | Official check-out time (`BR-014`, `PENDING CLIENT CONFIRMATION`) |
| `max_stay_nights` | `INT UNSIGNED` | No | `30` *(proposed)* | Configurable max stay nights (`BR-016`, `PENDING CLIENT CONFIRMATION`) |
| `max_booking_lead_days` | `INT UNSIGNED` | No | `365` *(proposed)* | Configurable max advance days (`BR-016`, `PENDING CLIENT CONFIRMATION`) |
| `allow_same_day_booking` | `BOOLEAN` | No | `TRUE` *(proposed)* | Allow same-day public requests (`BR-018`, `PENDING CLIENT CONFIRMATION`) |
| `same_day_cutoff_time` | `TIME` | Yes | `NULL` | Optional local cutoff time (`BR-018`, `PENDING CLIENT CONFIRMATION`) |
| `post_checkout_room_status` | `VARCHAR(32)` | No | `'CLEANING'` *(proposed)* | `CLEANING` or `AVAILABLE` (`BR-015`, `PENDING CLIENT CONFIRMATION`) |
| `enforce_physical_room_cap` | `BOOLEAN` | No | `TRUE` *(proposed)* | Cap sellable inventory at operational rooms (`BR-013`, `PENDING CLIENT CONFIRMATION`) |
| `price_snapshot_policy` | `VARCHAR(32)` | No | `'ON_SUBMIT'` *(proposed)* | `ON_SUBMIT` vs `ON_APPROVAL` (`BR-017`, `PENDING CLIENT CONFIRMATION`) |
| `updated_at` | `DATETIME(6)` | No | Auto | Last updated timestamp |

### `facilities`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `name` | `VARCHAR(120)` | No | — | Facility / service title |
| `description` | `TEXT` | No | — | Description |
| `icon_name` | `VARCHAR(64)` | Yes | `''` | Optional UI icon identifier |
| `image_path` | `VARCHAR(500)` | Yes | `''` | Optional photo path |
| `display_order` | `INT` | No | `0` | Sort order |
| `is_active` | `BOOLEAN` | No | `TRUE` | Public visibility |

### `testimonials`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `guest_name` | `VARCHAR(150)` | No | — | Verified guest name |
| `guest_title` | `VARCHAR(150)` | Yes | `''` | Guest role/affiliation (e.g., athlete, diplomat — verified) |
| `quote` | `TEXT` | No | — | Testimonial quote |
| `source_note` | `VARCHAR(255)` | Yes | `''` | Verification source (e.g., guestbook entry) |
| `is_verified` | `BOOLEAN` | No | `FALSE` | Must be `TRUE` to publish (`FR-039`) |
| `permission_granted` | `BOOLEAN` | No | `FALSE` | Must be `TRUE` to publish (`FR-039`) |
| `verified_by_id` | `BIGINT` | Yes | `FK → staff_users.id` | Admin who verified |
| `verified_at` | `DATETIME(6)` | Yes | `NULL` | Verification timestamp |
| `display_order` | `INT` | No | `0` | Sort order |
| `is_active` | `BOOLEAN` | No | `FALSE` | Public display flag |

### `gallery_images`
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `category` | `VARCHAR(64)` | No | `'HOTEL'` | e.g., `HOTEL`, `ROOMS`, `DINING`, `FACILITIES` |
| `image_path` | `VARCHAR(500)` | No | — | Relative path in `/media/gallery/` |
| `caption` | `VARCHAR(255)` | Yes | `''` | Image caption / alt text |
| `permission_granted` | `BOOLEAN` | No | `FALSE` | Publication rights confirmed (required for `is_active = TRUE`, `FR-040`) |
| `display_order` | `INT` | No | `0` | Sort order |
| `is_active` | `BOOLEAN` | No | `FALSE` | Public visibility |

### `audit_logs`
*Application-level immutability: Django Admin enforces `has_change_permission = False` and `has_delete_permission = False` (`MIN-03`).*
| Column | Type | Null | Constraint / Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `id` | `BIGINT` | No | `PK` | Primary key |
| `actor_id` | `BIGINT` | Yes | `FK → staff_users.id` | Staff user performing action |
| `actor_role` | `VARCHAR(32)` | Yes | `''` | Role snapshot at time of action |
| `action` | `VARCHAR(64)` | No | — | e.g., `RESERVATION_APPROVED`, `ROOM_ASSIGNED`, `STAFF_UPDATED` |
| `entity_type` | `VARCHAR(64)` | No | — | Target entity name |
| `entity_id` | `VARCHAR(64)` | No | — | Target record ID |
| `summary` | `VARCHAR(255)` | Yes | `''` | Concise human-readable description |
| `metadata` | `JSON` | Yes | `{}` | Safe before/after diff (no passwords/secrets) |
| `ip_address` | `VARCHAR(45)` | Yes | `NULL` | Client IPv4/IPv6 address |
| `created_at` | `DATETIME(6)` | No | Auto | Immutable timestamp |
