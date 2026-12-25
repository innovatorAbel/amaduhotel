# Second-Pass Architecture & Requirements Review — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-REV-001` |
| **Review Date** | `2026-12-25` |
| **Reviewed Baseline** | V1.0.0 Documentation Baseline (23 files) |
| **Reviewer Role** | Independent Senior Software Architect & QA Reviewer |
| **Review Status** | `COMPLETE — CONDITIONAL HOLD PENDING SPEC CORRECTIONS & CLIENT CONFIRMATIONS` |
| **Implementation Authorization** | **NOT YET AUTHORIZED** (Resolve Critical/Major items before M1 kickoff) |

---

## 1. Executive Review

The V1.0.0 documentation baseline for the **Amadu Hotel Digital Platform** is well-structured, cohesive, free of invented client data, and properly scoped against V1 exclusions (no OTAs, no online payments, no food ordering, English only, modular monolith). All 45 functional requirements (`FR-001`–`FR-045`) map to acceptance criteria and test IDs, and the core technology stack is well suited to a boutique hotel platform.

However, an independent line-by-line inspection of the actual documents uncovered **2 Critical findings**, **8 Major findings**, and **6 Minor findings**—most notably around:
1. Multi-row locking order and deadlock handling when editing an `APPROVED` reservation's category or dates.
2. Date synchronization between `reservations` and `room_assignments`.
3. Missing Django 5.2 LTS minimum MySQL/MariaDB and cPanel operational prerequisites (MySQL 8.0.11+, `mysqlclient` vs `PyMySQL`, SSH, proxy SSL headers, timezone).
4. Missing structured configuration fields in the database for proposed operational rules (`BR-013`–`BR-018`).
5. A priority classification mismatch on canonical QR menu URLs (`FR-036`) and an incomplete QA test assertion for gallery image permissions (`QA-027`).

None of these defects require changing the approved technology stack or expanding V1 scope. They should be corrected in a **v1.0.1 baseline update** alongside client confirmation of `BR-013`–`BR-018` and hosting verification prior to authorizing M1.

---

## 2. Critical Findings (`MUST RESOLVE BEFORE IMPLEMENTATION`)

### CRIT-01: AB-BA Deadlock Risk & Missing Retry Policy on Multi-Category / Status Mutations
- **Location:** [BACKEND_ARCHITECTURE.md](../03-architecture/BACKEND_ARCHITECTURE.md) §5, [DATABASE_DESIGN.md](../04-database/DATABASE_DESIGN.md) §4
- **Finding:** The documented canonical lock order locks `room_categories` → `physical_rooms` (ascending `id`) → `reservations`. However:
  1. When `FR-023` edits an `APPROVED` reservation and changes its `room_category_id` (e.g., Category `A` → Category `B`), **two `room_categories` rows** must be locked. If concurrent requests move `A → B` and `B → A` without locking `room_categories` in **strict ascending `id` order**, MySQL InnoDB will deadlock (`Error 1213`).
  2. If `BR-013` caps sellable inventory by operational physical rooms, then **Admin/Reception mutations that deactivate a physical room or move it to `OUT_OF_SERVICE`/`MAINTENANCE`** also compete with reservation approvals and must acquire the parent `room_categories` lock first.
  3. There is **no documented bounded retry strategy** for InnoDB transient deadlock (`1213`) or lock-wait timeout (`1205`) errors.
- **Recommendation:**
  - Lock **all** involved `room_categories` rows in ascending `id` order (`ORDER BY id FOR UPDATE`) before locking `physical_rooms` (ascending `id`) and `reservations` (ascending `id`).
  - Wrap reservation mutation service calls in a small bounded retry helper (e.g., up to 2–3 retries with brief jitter on MySQL `1213`, returning HTTP `409` or `503` if exhausted).

### CRIT-02: `room_assignments` Date Synchronization Gap During `APPROVED` Reservation Edits
- **Location:** [FUNCTIONAL_REQUIREMENTS.md](../02-requirements/FUNCTIONAL_REQUIREMENTS.md) `FR-023`, [DATABASE_DESIGN.md](../04-database/DATABASE_DESIGN.md) §4.2
- **Finding:** `FR-023` allows editing `check_in_date`, `check_out_date`, or `room_category_id` on an `APPROVED` reservation—which may **already have an `ACTIVE` `room_assignment`**. Neither `FR-023` nor `DATABASE_DESIGN.md` specifies that the transaction must simultaneously:
  - Re-validate that the currently assigned physical room has **no overlapping `ACTIVE` assignments** for the new date range,
  - Synchronize `room_assignments.check_in_date` / `check_out_date` with the updated reservation dates, and
  - Automatically `RELEASE` the existing `ACTIVE` assignment if `room_category_id` changes (since the old room belongs to the old category!).
- **Impact:** Without this rule, extending an `APPROVED` stay leaves `room_assignments` stale and allows another guest to be assigned the same room on the extended nights—causing a **real double-booking conflict**.
- **Recommendation:** Explicitly add this invariant to `FR-023`, `BR-009`, `DATABASE_DESIGN.md`, and `QA-018`.

---

## 3. Major Findings

### MAJ-01: Django 5.2 LTS Minimum MySQL/MariaDB Version & Driver Risk
- **Location:** [SYSTEM_ARCHITECTURE.md](../03-architecture/SYSTEM_ARCHITECTURE.md) §2, [DATABASE_DESIGN.md](../04-database/DATABASE_DESIGN.md) Header
- **Finding:** `SYSTEM_ARCHITECTURE.md` says "MySQL 8.0+ (or MariaDB 10.6+)" and `DATABASE_DESIGN.md` notes `CHECK` constraints require MySQL 8.0.16+. However, the docs omit two common cPanel blockers:
  1. **MySQL 5.7 is explicitly unsupported by Django 5.2 LTS** (minimum is MySQL 8.0.11+ or MariaDB 10.5+). Many legacy shared cPanel hosts still run MySQL 5.7.
  2. Installing `mysqlclient` on shared cPanel often fails due to missing `gcc` / `libmysqlclient-dev` headers unless prebuilt wheels or `PyMySQL` compatibility are verified.
- **Recommendation:** Verify exact DB version (`>= 8.0.11` MySQL or `>= 10.6` MariaDB) and Python MySQL driver installation inside cPanel's virtualenv **before purchase**.

### MAJ-02: Missing Reverse-Proxy SSL, Host & Timezone Configuration
- **Location:** [BACKEND_ARCHITECTURE.md](../03-architecture/BACKEND_ARCHITECTURE.md), [NON_FUNCTIONAL_REQUIREMENTS.md](../02-requirements/NON_FUNCTIONAL_REQUIREMENTS.md)
- **Finding:** On cPanel Apache/LiteSpeed + Passenger, TLS is terminated at the web server. Without `SECURE_PROXY_SSL_HEADER`, `USE_X_FORWARDED_HOST`, and proper `X-Forwarded-For` parsing, Django may trigger redirect loops or log `127.0.0.1` instead of real client IPs in `audit_logs.ip_address`. Additionally, **no authoritative hotel `TIME_ZONE` is specified**, yet "Today's Arrivals", "Today's Departures" (`FR-029`), and "no past check-in dates" (`FR-018`) depend entirely on comparing dates in the **hotel's local timezone**, not UTC.
- **Recommendation:** Add explicit `TIME_ZONE` configuration (hotel local timezone `TBD` pending client confirmation) and reverse-proxy header configuration to `NFR-001`, `NFR-006`, and `RELEASE_CHECKLIST.md`.

### MAJ-03: Check-In Readiness Gate (`FR-026`) Ambiguous on Room Operational Status
- **Location:** [FUNCTIONAL_REQUIREMENTS.md](../02-requirements/FUNCTIONAL_REQUIREMENTS.md) `FR-025`, `FR-026`
- **Finding:** Assigning a physical room in `CLEANING` or `MAINTENANCE` status for a *future* reservation is valid (as long as it's not `OUT_OF_SERVICE`). However, `FR-026` only states the room must be "assigned and eligible" at check-in without explicitly enforcing `physical_room.operational_status == 'AVAILABLE'` at the moment of check-in.
- **Recommendation:** Require `operational_status == 'AVAILABLE'` on `POST .../check-in/` (returning `409 ROOM_NOT_READY` otherwise).

### MAJ-04: Missing Structured Configuration Columns for Proposed Operational Rules
- **Location:** [DATA_DICTIONARY.md](../04-database/DATA_DICTIONARY.md) (`hotel_content`), [BUSINESS_RULES.md](../02-requirements/BUSINESS_RULES.md) (`BR-013`–`BR-018`)
- **Finding:** `BR-014`, `BR-016`, and `BR-018` are intended to be **configurable hotel settings**, yet `hotel_content` only defines text labels (`check_in_time_label`, `check_out_time_label`). There are no typed columns for:
  - `check_in_time` / `check_out_time` (`TIME`)
  - `max_stay_nights` (`INT UNSIGNED`)
  - `max_booking_lead_days` (`INT UNSIGNED`)
  - `allow_same_day_booking` (`BOOLEAN`) / `same_day_cutoff_time` (`TIME`)
  - `post_checkout_room_status` (`VARCHAR(32)` — default `CLEANING`)
  - `enforce_physical_room_cap` (`BOOLEAN` — for `BR-013`)
- **Recommendation:** Either add a small `hotel_settings` table (or extend `hotel_content`) once the client confirms which rules need runtime Admin editing vs. environment config.

### MAJ-05: Priority Mismatch on Canonical Menu URLs (`FR-036`)
- **Location:** [PROJECT_SCOPE.md](../01-project-foundation/PROJECT_SCOPE.md) §2 & §4 vs. [FUNCTIONAL_REQUIREMENTS.md](../02-requirements/FUNCTIONAL_REQUIREMENTS.md) `FR-036`
- **Finding:** `PROJECT_SCOPE.md` treats QR-accessible menus as **V1 core (`P0`)** and only the *printable QR poster PDF generator* as optional (`P1`). However, `FUNCTIONAL_REQUIREMENTS.md` marks the **entire `FR-036`** (including permanent QR-code-friendly URLs) as `P1` / `PROPOSED`.
- **Recommendation:** Split `FR-036`:
  - Canonical permanent URLs (`/menu/restaurant`, `/menu/room-service`) → **`P0` `APPROVED`**.
  - In-app downloadable/printable QR code image generator → **`P1` `PROPOSED`**.

### MAJ-06: Incomplete QA Coverage for Gallery Permission Gate (`FR-040`) & Key Edge Cases
- **Location:** [QA_TEST_PLAN.md](../06-quality-assurance/QA_TEST_PLAN.md) (`QA-027`), [FUNCTIONAL_REQUIREMENTS.md](../02-requirements/FUNCTIONAL_REQUIREMENTS.md) `FR-040`
- **Finding:**
  1. `QA-027` lists `FR-039, FR-040` in "Covered FRs", but its test description only verifies testimonial gating (`FR-039`)—not gallery image `permission_granted` gating (`FR-040`).
  2. `FR-040` mentions "mark permission-cleared", whereas `FR-039` explicitly blocks publishing without permission. `FR-040` should enforce the same server-side block (`is_active = TRUE` requires `permission_granted = TRUE`).
  3. No dedicated test case currently covers: (a) date/category edit syncing `room_assignments`, (b) AB-BA category-swap deadlock retry, or (c) hotel-local timezone boundary on dashboard arrivals/departures.

### MAJ-07: Missing `reservation.reference_code` Generation & `room_category_images` Primary Uniqueness
- **Location:** [DATA_DICTIONARY.md](../04-database/DATA_DICTIONARY.md), [DATABASE_DESIGN.md](../04-database/DATABASE_DESIGN.md)
- **Finding:**
  1. `AMD-YYYY-XXXXXX` generation method is unspecified. Sequential counters create lock contention; random uppercase alphanumeric (excluding ambiguous chars like `0/O`, `1/I`) with unique retry loop is simpler, collision-safe, and hides booking volume.
  2. `room_category_images.is_primary` has no uniqueness invariant (two images could accidentally be marked primary). Add a transactional rule inside the service layer (setting one primary clears any previous primary in the same category).
  3. `menu_categories` lacks a `UNIQUE (menu_type, name)` constraint.

### MAJ-08: Unclear Price Snapshot Timing & Re-Snapshot Rule (`BR-017`)
- **Location:** [BUSINESS_RULES.md](../02-requirements/BUSINESS_RULES.md) `BR-017`, [DATA_DICTIONARY.md](../04-database/DATA_DICTIONARY.md) (`reservations.unit_price_snapshot`)
- **Finding:** `DATA_DICTIONARY.md` marks `unit_price_snapshot` as `NOT NULL`, while `BR-017` is still `PENDING CONFIRMATION`. Additionally, the docs do not specify whether `unit_price_snapshot` is:
  - Set at **submission** (recommended for guest transparency) vs. **approval**, and
  - Kept frozen or refreshed when Reception changes `room_category_id` (`FR-023`).
- **Recommendation:** Confirm with client; if approved, snapshot on **submission** and refresh only when `room_category_id` changes (logged in `audit_logs`).

---

## 4. Minor Findings

| ID | Location | Observation & Recommendation |
| :--- | :--- | :--- |
| **MIN-01** | [DATABASE_DESIGN.md](../04-database/DATABASE_DESIGN.md) §5 | `CHECK (price >= 0)` should clarify `base_price >= 0` for `room_categories` and `price >= 0` for `menu_items`. |
| **MIN-02** | [DATA_DICTIONARY.md](../04-database/DATA_DICTIONARY.md) | `room_categories.currency` and `menu_items.currency` list default `TBD` — ensure no placeholder string `'TBD'` is ever hardcoded as a default in Django models; require explicit ISO 4217 code (`USD`, `ETB`, etc.) in seed/env config. |
| **MIN-03** | [DATA_DICTIONARY.md](../04-database/DATA_DICTIONARY.md) | Clarify `DEFAULT 0` on `room_categories.inventory_count` and whether `audit_logs` uses Django `has_change_permission=False` / `has_delete_permission=False` to enforce immutability at the application layer. |
| **MIN-04** | [FRONTEND_ARCHITECTURE.md](../03-architecture/FRONTEND_ARCHITECTURE.md) §2 | `api/client.ts` says "fetch/axios wrapper" — standardize on native `fetch` (zero extra bundle dependency) or explicitly choose `axios` before M1. |
| **MIN-05** | [ENTITY_RELATIONSHIPS.md](../04-database/ENTITY_RELATIONSHIPS.md) §2 | `room_category_images` uses `ON DELETE CASCADE` on `room_categories`, whereas `DATABASE_DESIGN.md` prefers soft deactivation. Acceptable if Django Admin delete is disabled; explicitly note file-cleanup signal/service so orphaned files don't accumulate on cPanel disk. |
| **MIN-06** | Header Status Consistency | `PROJECT_SCOPE.md` is labeled `APPROVED` while `PROJECT_CHARTER.md`, `SRS.md`, and `FUNCTIONAL_REQUIREMENTS.md` are `PROPOSED`. Note clearly that **V1 scope boundaries are approved**, while detailed functional specs & ADRs await final sign-off. |

---

## 5. ADR Review & Recommended Changes

| ADR | Current Status | Review Assessment & Recommendation |
| :--- | :--- | :--- |
| **ADR-001** (Modular Monolith Django 5.2) | `APPROVED` | Sound. Keep modular apps cohesive; avoid Celery/Redis/Docker. |
| **ADR-002** (Single React/Vite/TS SPA) | `APPROVED` | Sound. Keep `React.lazy` code splitting across Public, Reception, and Admin bundles. |
| **ADR-003** (MySQL InnoDB) | `APPROVED` | Sound, **provided host runs MySQL ≥ 8.0.11 or MariaDB ≥ 10.6** (not MySQL 5.7). |
| **ADR-004** (Separate Category Inventory & Physical Rooms) | `APPROVED` | Sound; pair with `BR-013` recommendation so sellable cap cannot exceed operational rooms. |
| **ADR-005** (Staff Auth: Session Cookie + CSRF) | `PROPOSED` | **Recommend `APPROVE` with same-origin `/api/v1/` deployment** (see comparison below). |
| **ADR-006** (Row-Level Locking) | `APPROVED` | **Amend** to mandate sorted ascending `room_categories.id` locking + bounded retry on `1213`. |
| **ADR-007** (Display-Only Menus) | `APPROVED` | Sound. Zero ordering/cart surface area. |
| **ADR-008** (Email Notifications) | `PROPOSED` | Keep disabled behind `ENABLE_EMAIL_NOTIFICATIONS=False` until client confirms SMTP requirement & credentials. |
| **ADR-009** (Local cPanel Media Storage) | `PROPOSED` | Sound for V1. **Add explicit requirement** to disable script execution in `/media/.htaccess`, strip EXIF/metadata with Pillow, and include `/media/` in daily backups. |
| **ADR-010** (QR Code Strategy) | `PROPOSED` | Split: permanent canonical URLs are **`P0`**, in-app downloadable QR generator is **`P1`**. |

### ADR-005 Deep Comparison: Same-Origin `/api/v1/` vs. Separate Subdomains

| Dimension | Option A: Same-Origin (`hotel.com` + `hotel.com/api/v1/`) *(Recommended)* | Option B: Separate Subdomains (`hotel.com` + `api.hotel.com`) |
| :--- | :--- | :--- |
| **Cookie & CSRF Simplicity** | Native `SameSite=Lax`, `HttpOnly`, `Secure` cookies work cleanly without cross-site tweaks | Requires `CORS_ALLOW_CREDENTIALS=True`, `CSRF_TRUSTED_ORIGINS`, careful cookie `Domain` scoping; more error-prone across browsers |
| **Browser Privacy / ITP** | Immune to third-party cookie restrictions | Edge cases if frontend ever moves to a different apex domain |
| **cPanel Setup** | Single domain AutoSSL certificate; `.htaccess` excludes `/api/v1/` and `/media/` from SPA fallback | Requires separate subdomain setup, separate SSL cert, and CORS preflight (`OPTIONS`) overhead on every request |
| **Performance** | Zero CORS preflight latency | Extra `OPTIONS` round-trip on mutating API calls |
| **Deployment Risk** | **Lower — simpler to configure and debug on ordinary cPanel** | Higher — frequent source of silent CSRF/403 cookie issues |

**Verdict for ADR-005:** **Use Option A — Same-origin deployment via `/api/v1/`** on ordinary cPanel hosting, using Django session authentication with `HttpOnly`, `Secure`, `SameSite=Lax` cookies and CSRF protection.

---

## 6. Reservation Concurrency Review

| Scenario | Safe Today? | Weakness / Required Fix |
| :--- | :---: | :--- |
| Multiple simultaneous public `PENDING` requests | **Yes** | Does not consume inventory (`BR-007`). Add DRF throttling + optional honeypot to deter queue spam. |
| Simultaneous approvals of final available room | **Yes (with fix)** | `SELECT ... FOR UPDATE` on `room_categories` + sweep-line per-night count prevents overbooking. **Must** ensure sweep-line uses exact half-open `[check_in, check_out)` boundaries. |
| Category inventory vs. physical room inventory | **Partial** | Pending `BR-013` confirmation. If operational cap is enforced, status changes moving a room to `OUT_OF_SERVICE`/`MAINTENANCE` must also lock `room_categories` first. |
| Manual `APPROVED` reservations | **Yes** | Must call the exact same locked service function as online approval (`BR-010`). |
| Editing `APPROVED` reservation dates / category | **No (`CRIT-01`, `CRIT-02`)** | Must sort multiple `room_category_id`s ascending to prevent AB-BA deadlocks, **and** re-validate/sync/release `room_assignments` atomically. |
| Concurrent room assignment of same physical room | **Yes** | Locking `room_categories` → `physical_rooms` (asc `id`) → `reservations` prevents double assignment. |
| Cancellation & inventory release | **Yes** | Atomic status flip to `CANCELLED` + closing `ACTIVE` assignment to `RELEASED` frees both inventory and physical room. |
| Check-in & check-out | **Partial (`MAJ-03`)** | Must verify `physical_room.operational_status == 'AVAILABLE'` at check-in time. |
| Same-day reservations & no-shows | **Partial** | Depends on hotel local `TIME_ZONE` (`MAJ-02`) and client policy (`BR-018`). |
| Deadlock & lock-timeout handling | **Missing (`CRIT-01`)** | Add bounded retry wrapper (2–3 attempts) on MySQL `1213` deadlock; log retries; keep transactions short (notifications via `transaction.on_commit()`). |

---

## 7. Database Review (All 16 Proposed Tables)

| # | Table | Review Verdict | Notes / Required Tightening |
| :---: | :--- | :---: | :--- |
| 1 | `roles` | **Pass** | Static lookup (`ADMIN`, `RECEPTIONIST`); `UNIQUE(code)`. |
| 2 | `staff_users` | **Pass** | Soft deactivate; `UNIQUE(username)`, `UNIQUE(email)`; never delete last active Admin. |
| 3 | `room_categories` | **Pass (Minor)** | `DECIMAL(10,2)` pricing, `inventory_count >= 0`, `UNIQUE(slug, name)`. Specify `DEFAULT 0` on `inventory_count`; no `'TBD'` runtime default for `currency`. |
| 4 | `room_category_images` | **Pass (Minor)** | Enforce at-most-one `is_primary=TRUE` per category in service layer; add file cleanup on delete. |
| 5 | `physical_rooms` | **Pass** | `UNIQUE(room_number)`, mandatory `FK → room_categories.id` (`PROTECT`). |
| 6 | `guests` | **Pass** | Indexed `email`/`phone`; nullable `email` supports walk-ins. |
| 7 | `reservations` | **Pass (Minor/Major)** | Good composite indexes & `DECIMAL(10,2)` snapshot. Specify `reference_code` random collision-safe generation; clarify `unit_price_snapshot` rule (`BR-017`). |
| 8 | `room_assignments` | **Pass (Major)** | Good composite conflict index. Sync dates on `FR-023` edit (`CRIT-02`). |
| 9 | `reservation_status_history` | **Pass** | Append-only immutable trail (`PROTECT` FK). |
| 10 | `menu_categories` | **Minor Gap** | Add `UNIQUE (menu_type, name)`. |
| 11 | `menu_items` | **Pass (Minor)** | `DECIMAL(10,2)` pricing; remove `'TBD'` runtime currency default. |
| 12 | `hotel_content` | **Major Gap (`MAJ-04`)** | Add structured settings fields (or separate `hotel_settings` table) once `BR-013`–`BR-018` confirmed. |
| 13 | `facilities` | **Pass** | Clean soft-deactivate design. |
| 14 | `testimonials` | **Pass** | Dual gate `is_verified` AND `permission_granted` enforced before `is_active=TRUE`. |
| 15 | `gallery_images` | **Minor Gap (`MAJ-06`)** | Explicitly enforce `is_active=TRUE` requires `permission_granted=TRUE` server-side. |
| 16 | `audit_logs` | **Pass (Minor)** | Good JSON metadata & indexes; enforce read-only immutability in app/Django Admin (`has_change/delete_permission=False`). |

**Overall MySQL Compatibility:** `utf8mb4` / InnoDB / `DATETIME(6)` / `DECIMAL(10,2)` / `JSON` are all supported on **MySQL 8.0.11+** (and MariaDB 10.6+ with Django service-layer `CHECK` parity). **Do not deploy on MySQL 5.7.**

---

## 8. Business Rules Review (`BR-013` – `BR-018`)

None of these policies are invented or approved yet—they require explicit client confirmation:

| ID | Proposed Rule Under Review | Architectural Assessment | Status |
| :--- | :--- | :--- | :--- |
| **BR-013** | Effective sellable inventory must never exceed operational physical room capacity. | **Strongly Recommended.** Protects against approving a reservation that has zero physically operational rooms to assign, while still keeping category inventory & physical rooms managed separately (`BR-001`). Requires locking `room_categories` when rooms change status. | `PENDING CLIENT CONFIRMATION` |
| **BR-014** | Check-in and check-out times are configurable hotel settings. | **Recommended.** Add structured `TIME` settings once exact hotel times are supplied. | `PENDING CLIENT CONFIRMATION` |
| **BR-015** | Post-checkout rooms transition to `CLEANING` before `AVAILABLE`. | **Strongly Recommended.** Prevents accidentally checking a new guest into an uncleaned room (`MAJ-03`). | `PENDING CLIENT CONFIRMATION` |
| **BR-016** | Maximum stay and booking lead time are configurable. | **Recommended.** Protects against accidental typos (e.g., 10-year stay) and far-future bookings. Exact values `TBD`. | `PENDING CLIENT CONFIRMATION` |
| **BR-017** | Reservation price is snapshotted when the guest submits the request. | **Strongly Recommended.** Ensures historical integrity and transparent quoting when category rates change. Clarify refresh behavior if Reception changes category (`FR-023`). | `PENDING CLIENT CONFIRMATION` |
| **BR-018** | Same-day booking and no-show handling are controlled by reception policies. | **Recommended.** Keep no-shows recorded as `CANCELLED` with reason `"NO_SHOW"` in V1 (avoid expanding status enum without CR). Cutoff time `TBD`. | `PENDING CLIENT CONFIRMATION` |

---

## 9. Pre-Purchase cPanel Hosting Verification Checklist

Verify **every** item below with the hosting provider **before purchasing**:

| Requirement | Minimum Acceptable Spec | Verification Question to Ask Host |
| :--- | :--- | :--- |
| **Python Version** | **Python 3.11 or 3.12+** (Django 5.2 LTS requirement) | "Is Python 3.11 or 3.12 available in Setup Python App?" |
| **Passenger / WSGI** | Phusion Passenger enabled in cPanel ("Setup Python App") | "Does this plan support custom Django apps via Passenger WSGI?" |
| **MySQL / MariaDB Version** | **MySQL 8.0.11+** or **MariaDB 10.6+** (MySQL 5.7 **NOT** supported) | "What exact MySQL or MariaDB version runs on this server?" |
| **InnoDB Engine** | InnoDB enabled as default storage engine with transactions & FKs | "Is InnoDB enabled with full foreign-key and transaction support?" |
| **SSH Access** | SSH terminal access enabled (key or password) | "Is SSH access included for running migrations, `collectstatic`, and deployments?" |
| **Static Frontend Hosting** | Apache or LiteSpeed supporting `.htaccess` `mod_rewrite` SPA fallback | "Does the domain root support custom `.htaccess` rewrite rules for SPAs?" |
| **SSL / HTTPS** | AutoSSL / Let's Encrypt free automated TLS 1.2+ | "Is AutoSSL included and does it auto-renew?" |
| **Media Storage & Inodes** | Adequate disk space (≥ 10–20 GB recommended) & high inode limit; Pillow image libs | "What are the disk/inode limits, and can Pillow process JPEG/PNG/WebP?" |
| **MySQL Driver** | Ability to install `mysqlclient` (or `PyMySQL` fallback) inside virtualenv | "Are Python MySQL drivers supported in the cPanel virtualenv?" |
| **Backups** | Automated daily backups (DB + `/media/` files) + manual export | "Are daily backups included and restorable, including databases and uploaded files?" |
| **Database Access** | Dedicated MySQL user with full privileges on app DB + `phpMyAdmin` / `mysqldump` | "Can we run `mysqldump` via SSH/cron for automated backups?" |
| **Environment Config** | Support for setting env vars in cPanel Python App UI or `.env` outside webroot | "Can we store `.env` files outside `public_html` safely?" |

---

## 10. Final Approval Recommendation

- **Overall Assessment:** **Strong architecture & clean scope — CONDITIONAL HOLD (Minor Documentation Revision Required).**
- **Recommended Action Before Authorizing M1:**
  1. Update the baseline docs (`v1.0.1`) to incorporate **`CRIT-01`** (sorted category locks + deadlock retry), **`CRIT-02`** (`room_assignments` date sync on `FR-023` edit), **`MAJ-01`–`MAJ-08`**, and the minor polish items.
  2. Obtain client confirmation on **`BR-013`–`BR-018`**, **`ADR-005` (Option A: same-origin)**, **`ADR-008` (email SMTP)**, and target launch date (`INFO-01`).
  3. Complete the **cPanel Pre-Purchase Verification Checklist** (§9) before purchasing hosting.
- **Authorization Status:** **STOPPED.** Do not begin application implementation until explicitly authorized.
