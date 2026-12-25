# Software Requirements Specification (SRS)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-REQ-001` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` (Detailed baseline awaiting client confirmation; V1 scope boundaries approved) |
| **Standard Basis** | ISO/IEC/IEEE 29148-aligned structure |

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) defines the complete functional, non-functional, business rule, interface, and data requirements for **Version 1 (V1)** of the **Amadu Hotel Digital Platform**.

### 1.2 Product Perspective
The platform replaces paper-based reservation tracking with a unified web system composed of:
- **Frontend:** Single React + TypeScript + Vite SPA serving three logical interfaces (Public Website, Reception, Administration).
- **Backend:** Modular monolithic Django 5.2 LTS + Django REST Framework API.
- **Database:** Centralized MySQL database using the **InnoDB** transactional storage engine.

### 1.3 User Classes
1. **Public Guest (`ANONYMOUS`):** International and national hotel visitors, including COP32 delegates and athletes, browsing the site, viewing digital menus via QR code, and submitting reservation requests.
2. **Receptionist (`RECEPTIONIST`):** Single front-desk operator (initially) handling daily reservation requests, approvals, manual bookings, room assignments, guest records, and check-in/check-out.
3. **Administrator (`ADMIN`):** Hotel management role configuring room categories, inventory, physical rooms, menus, CMS content, verified testimonials, gallery images, staff accounts, and audit logs.

---

## 2. Requirements Document Map

| Document | Contents |
| :--- | :--- |
| [FUNCTIONAL_REQUIREMENTS.md](FUNCTIONAL_REQUIREMENTS.md) | Detailed specifications for `FR-001` through `FR-045` across Modules A–H |
| [NON_FUNCTIONAL_REQUIREMENTS.md](NON_FUNCTIONAL_REQUIREMENTS.md) | Quality attributes `NFR-001` through `NFR-018` |
| [BUSINESS_RULES.md](BUSINESS_RULES.md) | Core business rules `BR-001`–`BR-012` & unresolved rules `BR-013`–`BR-018` |
| [ACCEPTANCE_CRITERIA.md](../06-quality-assurance/ACCEPTANCE_CRITERIA.md) | Verifiable acceptance criteria for every `FR-xxx` |
| [QA_TEST_PLAN.md](../06-quality-assurance/QA_TEST_PLAN.md) | Test coverage `QA-001`–`QA-034` |

---

## 3. High-Level Module Traceability Matrix

| Module | FR Range | Primary Entities (DB) | Primary BRs | QA Coverage |
| :--- | :--- | :--- | :--- | :--- |
| **A: Premium Hotel Website** | `FR-001`–`FR-008` | `hotel_content`, `facilities`, `room_categories`, `room_category_images`, `testimonials`, `gallery_images` | `BR-003` | `QA-001`–`QA-004` |
| **B: Room Category Management** | `FR-009`–`FR-012` | `room_categories`, `room_category_images` | `BR-001`, `BR-002` | `QA-005`–`QA-007` |
| **C: Physical Room Management** | `FR-013`–`FR-016` | `physical_rooms`, `room_categories`, `room_assignments` | `BR-001`, `BR-002`, `BR-009` | `QA-008`–`QA-010` |
| **D: Reservation Management** | `FR-017`–`FR-028` | `reservations`, `guests`, `room_assignments`, `reservation_status_history`, `room_categories`, `physical_rooms`, `hotel_settings` | `BR-003`–`BR-011`, `BR-013`–`BR-018` | `QA-011`–`QA-019`, `QA-031`–`QA-033` |
| **E: Reception Interface** | `FR-029`–`FR-032` | `reservations`, `guests`, `physical_rooms`, `room_assignments` | `BR-004`, `BR-009`, `BR-010`, `BR-012` | `QA-020`–`QA-022`, `QA-033` |
| **F: Digital Menu (Display Only)** | `FR-033`–`FR-036b` | `menu_categories`, `menu_items` | — | `QA-023`–`QA-025` |
| **G: Content Management** | `FR-037`–`FR-040` | `hotel_content`, `hotel_settings`, `facilities`, `testimonials`, `gallery_images` | `BR-012` | `QA-026`–`QA-027`, `QA-034` |
| **H: Auth, RBAC & Audit** | `FR-041`–`FR-045` | `staff_users`, `roles`, `audit_logs` | `BR-011`, `BR-012` | `QA-028`–`QA-030` |

---

## 4. Potential Requirement Conflicts & Clarifications Identified

| ID | Observation / Tension | Resolution / Confirmation Required |
| :--- | :--- | :--- |
| **CONF-01** | **Category Inventory vs. Physical Room Count (`BR-001`):** Admins set `inventory_count` on a category separately from creating physical rooms. If `inventory_count` > active physical rooms, reception may approve a booking with no physical room available to assign. | System allows independent management per brief, **plus** displays a prominent reconciliation warning (`FR-016`) and blocks check-in without a physical room. Client to confirm whether approval should hard-block when `inventory_count` exceeds active operational physical rooms (`BR-013`). |
| **CONF-02** | **No Professional Photography vs. Premium Boutique Website:** The brief requires a premium photo-driven website, yet no professional photos currently exist. | Architecture supports image uploads via Admin CMS. Initial launch requires placeholder-free real photography prior to go-live (`INFO-04`). |
| **CONF-03** | **COP32 Urgency vs. Unconfirmed Launch Date:** "As soon as possible" for COP32 is requested, but no concrete target date is supplied. | Milestone estimates are effort-based rather than calendar-dated (`TBD`). Client must confirm launch target (`INFO-01`). |
| **CONF-04** | **Room Checkout Status:** After check-out, should the physical room automatically become `CLEANING` or `AVAILABLE`? | `PROPOSED`: default to `CLEANING` so reception confirms readiness before re-assignment. Flagged as `BR-015` (`PENDING CONFIRMATION`). |

---

## 5. External Interface Requirements

- **User Interface:** Responsive web UI (mobile 360px+ through desktop 1440px+), English only.
- **Software Interfaces:** RESTful JSON API over HTTPS (`/api/v1/...`). No external OTA, payment, or social APIs in V1.
- **Hardware / QR Interface:** Standard smartphone cameras scanning printed QR codes targeting `/menu/restaurant` and `/menu/room-service`.
