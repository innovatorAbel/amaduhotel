# Dependencies & Risk Register — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-IMP-004` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `ACTIVE` |

---

## 1. External & Client Dependencies

| ID | Dependency | Owner | Blocks Milestone | Status |
| :--- | :--- | :--- | :--- | :--- |
| **DEP-01** | Target launch deadline (COP32 readiness date) | Sponsor | Schedule planning | `PENDING CONFIRMATION` |
| **DEP-02** | Domain selection & cPanel hosting compatibility verification + purchase | Sponsor / Tech Lead | M1 (verify) / M7 (deploy) | `PENDING CONFIRMATION` |
| **DEP-03** | Existing Amadu Hotel logo (high-res SVG/PNG) | Sponsor | M5 (Design tokens) | `PENDING CONFIRMATION` |
| **DEP-04** | Professional hotel, room, facility & food photography | Photographer / Sponsor | M5–M7 (Go-Live) | `PENDING CONFIRMATION` |
| **DEP-05** | Physical room numbers, categories, capacities, prices & currency | Hotel Admin | M2/M7 (Seed data) | `PENDING CONFIRMATION` |
| **DEP-06** | Hotel story, contact details, address & directions | Sponsor | M5 (Public site) | `PENDING CONFIRMATION` |
| **DEP-07** | Verified testimonials + written permission confirmations | Sponsor | M5 (Testimonials) | `PENDING CONFIRMATION` |
| **DEP-08** | Restaurant & Room-Service menu items, descriptions & prices | Hotel Admin | M6 (Digital menus) | `PENDING CONFIRMATION` |
| **DEP-09** | Operational policies (`BR-013`–`BR-018`) | Hotel Operations Lead | M3 (Reservation Engine) | `PENDING CONFIRMATION` |

---

## 2. Technical & Project Risk Register

| ID | Risk Description | Likelihood | Impact | Severity | Mitigation Strategy |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **RISK-01** | **cPanel Hosting Incompatibility:** Shared host offers outdated Python (<3.11), no Passenger WSGI, or MyISAM-only defaults. | Medium | High | **HIGH** | Verify Python 3.11+/3.12, Passenger WSGI, MySQL 8/InnoDB, and Pillow support *before* purchase (`TASK-101`). |
| **RISK-02** | **Delayed Photography / Missing Content:** Launch approaches without professional photos, forcing delay or subpar visual presence for COP32. | High | High | **HIGH** | Schedule photography early; launch architecture uses Admin CMS so photos can be uploaded immediately without code deploys. Never launch with fake/stock hotel photos. |
| **RISK-03** | **COP32 Timeline Compression:** Undefined deadline may trigger rushed scope or skipped QA. | High | High | **HIGH** | Confirm concrete target date immediately (`INFO-01`); protect `P0` critical path; defer `P1`/`P2` polish if required. |
| **RISK-04** | **Overbooking Race Condition:** Concurrent reservation approvals or edits bypass naive availability counts. | Low (with design) | Critical | **HIGH** | Implement `SELECT ... FOR UPDATE` row locking (`ADR-006`) + sweep-line per-night occupancy check + automated multi-threaded concurrency tests (`QA-015`). |
| **RISK-05** | **Inventory vs. Physical Room Drift (`BR-001`):** Admin sets `inventory_count` higher than operational physical rooms, leaving approved guests without an assignable room. | Medium | High | **HIGH** | Display prominent reconciliation warnings (`FR-016`) in Admin & Reception; seek client confirmation on hard-cap rule (`BR-013`). |
| **RISK-06** | **Unverified Testimonial Publication:** Publishing distinguished guest/athlete quotes without documented permission creates reputational/legal risk. | Low | High | **MEDIUM** | Enforce dual boolean gate (`is_verified` AND `permission_granted`) in DB/API/UI (`FR-039`). |
| **RISK-07** | **Scope Creep During COP32 Rush:** Requests for online payments, Booking.com sync, or food ordering derail V1 launch. | Medium | High | **HIGH** | Enforce strict V1 exclusion list (`PROJECT_SCOPE.md`) and written Change Request process. |
| **RISK-08** | **Single Point of Failure (1 Receptionist / Manual Paper Transition):** Staff unfamiliar with digital workflow during busy COP32 arrivals. | Medium | Medium | **MEDIUM** | Keep Reception UI ≤ 3-click flows (`NFR-015`), provide hands-on UAT walkthrough, keep printable backup checklist during initial cutover week. |
| **RISK-09** | **Data Loss on Shared cPanel Hosting:** Accidental deletion or host outage without off-site backups. | Low | Critical | **HIGH** | Configure daily MySQL + `/media/` backups (`NFR-010`), test restore before launch, and recommend periodic off-site copy download. |
| **RISK-10** | **Spam / Brute Force on Public Form & Login:** Bots flooding pending queue or attacking staff login. | Medium | Medium | **MEDIUM** | Apply DRF throttling (`NFR-004`), strict server-side validation, strong passwords, and optional honeypot field on `/reserve`. |
