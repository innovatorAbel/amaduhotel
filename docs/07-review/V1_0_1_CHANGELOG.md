# Amadu Hotel Digital Platform — `v1.0.1` Changelog

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-REV-002` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Source Audit** | [SECOND_PASS_REVIEW.md](SECOND_PASS_REVIEW.md) (16 findings: 2 Critical, 8 Major, 6 Minor) |
| **Status** | `COMPLETE` |

---

## Summary of Resolutions (All 16 Findings Closed)

### Critical Findings
| Finding | Resolution Applied | Updated Files |
| :--- | :--- | :--- |
| **CRIT-01** | Defined strict canonical ascending-order locking for all involved `room_categories` (`ORDER BY id FOR UPDATE`), `physical_rooms` (asc `id`), and `reservations` (asc `id`). Added lock rule for room status/deactivation when `BR-013` cap is active. Defined bounded retry (max 3 attempts with jitter) for MySQL InnoDB deadlock (`1213`) / lock-wait timeout (`1205`). Added `QA-031`. | `BACKEND_ARCHITECTURE.md`, `DATABASE_DESIGN.md`, `ARCHITECTURE_DECISIONS.md` (`ADR-006`), `FUNCTIONAL_REQUIREMENTS.md` (`FR-021`), `TASK_BREAKDOWN.md` (`TASK-302`, `TASK-306`), `QA_TEST_PLAN.md` (`QA-031`) |
| **CRIT-02** | Defined atomic reservation and active `room_assignments` date synchronization on `FR-023` edits (re-validating assigned room conflict), plus automatic `RELEASED` transition of active assignments when `room_category_id` changes. Added `QA-032`. | `FUNCTIONAL_REQUIREMENTS.md` (`FR-023`), `BUSINESS_RULES.md` (`BR-009`), `DATABASE_DESIGN.md` (§4.3), `ACCEPTANCE_CRITERIA.md` (`FR-023`), `QA_TEST_PLAN.md` (`QA-032`) |

### Major Findings
| Finding | Resolution Applied | Updated Files |
| :--- | :--- | :--- |
| **MAJ-01** | Specified Django 5.2 LTS minimum DB requirement (**MySQL 8.0.11+ or MariaDB 10.6+**, MySQL 5.7 unsupported) and added `mysqlclient` vs `PyMySQL` + SSH pre-purchase verification. | `SYSTEM_ARCHITECTURE.md`, `DATABASE_DESIGN.md`, `ARCHITECTURE_DECISIONS.md` (`ADR-003`), `NON_FUNCTIONAL_REQUIREMENTS.md` (`NFR-007`, `NFR-018`), `TASK_BREAKDOWN.md` (`TASK-101`), `RELEASE_CHECKLIST.md` |
| **MAJ-02** | Documented reverse-proxy TLS headers (`SECURE_PROXY_SSL_HEADER`, `USE_X_FORWARDED_HOST`), trusted `X-Forwarded-For` client IP resolution for `audit_logs`, and authoritative hotel-local `TIME_ZONE` (`TBD`) for date logic & dashboard stats. Added `QA-033`. | `BACKEND_ARCHITECTURE.md` (§6), `NON_FUNCTIONAL_REQUIREMENTS.md` (`NFR-001`, `NFR-006`), `RELEASE_CHECKLIST.md`, `QA_TEST_PLAN.md` (`QA-033`) |
| **MAJ-03** | Explicitly required `physical_room.operational_status == 'AVAILABLE'` at check-in time (`409 ROOM_NOT_READY` otherwise). | `FUNCTIONAL_REQUIREMENTS.md` (`FR-026`), `ACCEPTANCE_CRITERIA.md` (`FR-026`), `QA_TEST_PLAN.md` (`QA-019`) |
| **MAJ-04** | Added structured singleton table #17 **`hotel_settings`** for runtime operational policy configuration (`BR-013`–`BR-018`). All policy values remain `PENDING CLIENT CONFIRMATION`. | `DATABASE_DESIGN.md`, `ENTITY_RELATIONSHIPS.md`, `DATA_DICTIONARY.md`, `BUSINESS_RULES.md`, `TASK_BREAKDOWN.md` (`TASK-501`) |
| **MAJ-05** | Split `FR-036`: canonical permanent menu URLs (`/menu/restaurant`, `/menu/room-service`) are **`P0` `APPROVED`**; optional in-app downloadable QR image generator moved to **`FR-036b` (`P1` `PROPOSED`)**. | `FUNCTIONAL_REQUIREMENTS.md`, `ACCEPTANCE_CRITERIA.md`, `PROJECT_SCOPE.md`, `ARCHITECTURE_DECISIONS.md` (`ADR-010`), `DEVELOPMENT_MILESTONES.md`, `IMPLEMENTATION_PLAN.md`, `TASK_BREAKDOWN.md` (`TASK-604`), `QA_TEST_PLAN.md` (`QA-025`) |
| **MAJ-06** | Tightened `FR-040` to block `is_active = true` unless `permission_granted = true`. Split `QA-027` (testimonials only) and added `QA-034` (gallery permission gate), plus `QA-031`–`QA-033`. | `FUNCTIONAL_REQUIREMENTS.md` (`FR-040`), `ACCEPTANCE_CRITERIA.md` (`FR-040`), `DATA_DICTIONARY.md`, `QA_TEST_PLAN.md` (`QA-027`, `QA-031`–`QA-034`), `TASK_BREAKDOWN.md` (`TASK-502`) |
| **MAJ-07** | Defined collision-safe random uppercase alphanumeric `reference_code` (`AMD-YYYY-XXXXXX`, excluding `0/O/1/I`), `UNIQUE (menu_type, name)` on `menu_categories`, and service-layer single-primary invariant on `room_category_images`. | `DATABASE_DESIGN.md` (§5), `DATA_DICTIONARY.md` |
| **MAJ-08** | Clarified proposed `BR-017` snapshot timing (snapshot on submission, refresh only on `room_category_id` change with audit entry) while preserving `PENDING CLIENT CONFIRMATION` status. | `BUSINESS_RULES.md` (`BR-017`), `DATA_DICTIONARY.md` |

### Minor Findings
| Finding | Resolution Applied | Updated Files |
| :--- | :--- | :--- |
| **MIN-01** | Clarified `CHECK (base_price >= 0)` on `room_categories` and `CHECK (price >= 0)` on `menu_items`. | `DATABASE_DESIGN.md` (§5), `DATA_DICTIONARY.md` |
| **MIN-02** | Removed `'TBD'` as a runtime default for `currency` columns; require explicit ISO 4217 code. | `DATA_DICTIONARY.md` |
| **MIN-03** | Added explicit `DEFAULT 0` on `room_categories.inventory_count` and documented `audit_logs` Django Admin immutability (`has_change_permission = False`, `has_delete_permission = False`). | `DATA_DICTIONARY.md`, `DATABASE_DESIGN.md` |
| **MIN-04** | Standardized frontend `api/client.ts` on native `fetch` wrapper (no extra HTTP library dependency). | `FRONTEND_ARCHITECTURE.md` |
| **MIN-05** | Documented file-cleanup service on `room_category_images` removal to avoid orphaned cPanel disk files. | `ENTITY_RELATIONSHIPS.md` |
| **MIN-06** | Aligned all 21 baseline docs to version `1.0.1` and clarified scope-approved vs detailed-spec-proposed status wording. | `README.md`, `PROJECT_STATUS.md`, `PROJECT_CHARTER.md`, `PROJECT_SCOPE.md`, `STAKEHOLDERS.md`, `DEPENDENCIES_AND_RISKS.md`, `SRS.md`, `FUNCTIONAL_REQUIREMENTS.md` |
