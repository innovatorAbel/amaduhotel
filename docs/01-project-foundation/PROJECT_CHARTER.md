# Project Charter — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-FND-001` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` (Pending client sponsor sign-off; V1 scope boundaries approved) |
| **Client** | Amadu Hotel |
| **Project Type** | Hospitality Digital Platform (Website + Reservation Operations + Digital Menus) |

---

## 1. Executive Summary

Amadu Hotel currently manages guest room reservations manually using paper records and has no existing social media accounts or centralized digital reservation system. To meet international guest expectations associated with **COP32** and modernize daily front-desk operations, the hotel requires a bespoke, premium digital platform delivered on the fastest safe path to production.

This charter establishes the business justification, objectives, high-level scope, constraints, governance, and success criteria for **Version 1 (V1)** of the **Amadu Hotel Digital Platform**.

---

## 2. Business Context & Problem Statement

| Current State | Operational Impact |
| :--- | :--- |
| Paper-based reservation ledger | Risk of double bookings, illegible entries, lost records, and slow guest lookup |
| No official hotel website | Limited discoverability and reduced credibility with international COP32 visitors |
| No professional photography currently available | Website launch requires scheduled photography or staged high-priority photo capture |
| No social media presence | The website must serve as the primary authoritative digital touchpoint |
| No domain or hosting purchased yet | Deployment timeline depends on domain registration and cPanel compatibility verification |
| Single receptionist expected to operate the desk | Operational UI must be simple, fast, unambiguous, and low-friction |

### Existing Brand Assets
- Existing **Amadu Hotel logo** (source file to be supplied by client: `TBD`).
- Existing **testimonials from distinguished international and national guests**, including elite athletes (exact text, attribution, and publication permission to be verified by client: `TBD`).

---

## 3. Project Objectives

| ID | Objective | Measurable Outcome |
| :--- | :--- | :--- |
| **OBJ-01** | Establish a premium international online presence | English-only responsive website live over HTTPS with verified brand assets and photography |
| **OBJ-02** | Digitize room reservation intake and approval | 100% of online and manual reservation requests tracked in MySQL with mandatory reception approval |
| **OBJ-03** | Eliminate double-booking and room assignment conflicts | Zero overlapping approved assignments under concurrent approval testing |
| **OBJ-04** | Separate category inventory from physical room operations | Admin manages category inventory and physical room records independently with consistency checks |
| **OBJ-05** | Provide contactless display-only digital menus | QR-accessible Restaurant and Room-Service menus live without ordering/payment complexity |
| **OBJ-06** | Enable secure, auditable staff operations | Role-based access (`ADMIN` vs. `RECEPTIONIST`) with audit logs for all sensitive actions |
| **OBJ-07** | Ready for COP32 expectations | Critical-path V1 launch achieved ahead of client-confirmed target deadline (`TBD`) |

---

## 4. High-Level Scope Summary

V1 comprises eight functional modules (**A–H**):
- **Module A:** Premium Hotel Website (English only)
- **Module B:** Room Category Management (Admin)
- **Module C:** Physical Room Management (Admin / Reception read & operational use)
- **Module D:** Reservation Management (Public request + Reception workflow)
- **Module E:** Reception Interface
- **Module F:** Digital Menu (Restaurant & Room-Service, display-only + QR access)
- **Module G:** Content Management (Admin)
- **Module H:** Authentication, Authorization & Audit Logging

Detailed boundaries and explicit exclusions are governed by [PROJECT_SCOPE.md](PROJECT_SCOPE.md).

---

## 5. Key Constraints & Assumptions

### Constraints
1. **Technology Stack (`APPROVED`):** React + TypeScript + Vite + Tailwind CSS + Framer Motion + React Router + TanStack Query + React Hook Form + Zod frontend; Django 5.2 LTS + DRF + Django ORM backend; MySQL (InnoDB) database.
2. **Architecture (`APPROVED`):** Modular monolithic backend, single React SPA, single centralized database, REST API. No microservices.
3. **Hosting (`PENDING CONFIRMATION`):** cPanel Python hosting + static React build + MySQL + HTTPS. Must be verified for Python version, Passenger/WSGI support, and MySQL InnoDB support **before purchase**.
4. **Language (`APPROVED`):** English only in V1.
5. **Budget & Launch Date (`PENDING CONFIRMATION`):** Not provided in brief; deadline recorded as `TBD` pending client confirmation.

### Assumptions
- The client will supply the original hotel logo file in usable resolution/vector format.
- Professional hotel and food photography will be organized during execution prior to final launch.
- Initially **one receptionist** operates the front desk; however, the system supports multiple staff accounts structurally.
- Guest reservations require **mandatory manual reception approval**; online payments are excluded in V1.
- Guests and elite athlete testimonials will only be published after explicit verification and permission confirmation.

---

## 6. Success Criteria

1. All `P0` (launch-critical) functional requirements (`FR-001`–`FR-045`) pass acceptance criteria in [ACCEPTANCE_CRITERIA.md](../06-quality-assurance/ACCEPTANCE_CRITERIA.md).
2. Zero unresolved `Critical` or `High` defects in QA release testing.
3. Concurrent reservation approval test proves database transaction locking prevents overbooking.
4. Security verification confirms `RECEPTIONIST` cannot access `ADMIN`-only APIs or views.
5. Production deployment succeeds on verified cPanel hosting with active HTTPS and automated backup procedure documented.
6. Client formally signs off on UAT and confirms brand/testimonial accuracy before public launch.

---

## 7. Governance & Approval

| Role | Responsibility | Name / Contact | Status |
| :--- | :--- | :--- | :--- |
| Project Sponsor | Final scope, budget, deadline, testimonial & photography sign-off | `TBD` | `PENDING CONFIRMATION` |
| Hotel Operations Lead | Confirm operational rules, check-in/out times, cancellation policy | `TBD` | `PENDING CONFIRMATION` |
| Technical Lead / Architect | Architecture, DB design, security, cPanel verification | Assigned Engineering Lead | `APPROVED` |
| QA Lead | Test plan, concurrency validation, release checklist sign-off | Assigned QA Lead | `APPROVED` |
