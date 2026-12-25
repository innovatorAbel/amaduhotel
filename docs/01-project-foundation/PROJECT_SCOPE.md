# Project Scope Statement — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-FND-002` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `APPROVED` (V1 scope boundaries approved; detailed functional specs & operational rules pending confirmation) |

---

## 1. Purpose

This document defines the exact boundaries of **Version 1 (V1)** of the Amadu Hotel Digital Platform, specifying what is **in scope**, what is **explicitly excluded**, and how future scope changes must be controlled.

---

## 2. In-Scope Functional Modules (V1)

| Module | Name | Target Interface | Priority | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Module A** | Premium Hotel Website (English only) | Public | Launch Critical (`P0`) | `APPROVED` |
| **Module B** | Room Category Management | Admin | Launch Critical (`P0`) | `APPROVED` |
| **Module C** | Physical Room Management | Admin (Manage) / Reception (View & Assign) | Launch Critical (`P0`) | `APPROVED` |
| **Module D** | Reservation Management | Public (Request) / Reception (Operate) | Launch Critical (`P0`) | `APPROVED` |
| **Module E** | Reception Interface | Reception | Launch Critical (`P0`) | `APPROVED` |
| **Module F** | Digital Menu (Restaurant & Room-Service, display-only + QR) | Public (Display) / Admin (Manage) | Launch Critical (`P0` / `P1` QR assets) | `APPROVED` |
| **Module G** | Content Management (Hotel info, facilities, testimonials, gallery) | Admin | Launch Critical (`P0`) | `APPROVED` |
| **Module H** | Authentication, Authorization & Audit Logging | All Protected Interfaces | Launch Critical (`P0`) | `APPROVED` |

### Key Interface Boundaries

The platform consists of **one React SPA** serving three logical experiences over **one Django REST API** and **one MySQL database**:

1. **Public Website (`/`, `/about`, `/rooms`, `/facilities`, `/gallery`, `/contact`, `/reserve`, `/menu/restaurant`, `/menu/room-service`)** — Unauthenticated, mobile- and desktop-responsive, English only.
2. **Reception Interface (`/reception/...`)** — Authenticated (`RECEPTIONIST` or `ADMIN`). Focused strictly on daily reservation intake, approval/rejection, manual bookings, guest directory, room assignment, and check-in/out.
3. **Administration Interface (`/admin-portal/...`)** — Authenticated (`ADMIN` only). Full control over room categories, physical rooms, menus, website content, testimonials, gallery, staff accounts, and audit logs.

---

## 3. Explicitly Excluded from V1 (Out of Scope)

The following capabilities are **strictly excluded** from V1 design, database implementation, API endpoints, and UI screens:

| ID | Excluded Capability | Reason / Future Phase Note |
| :--- | :--- | :--- |
| **EX-001** | Booking.com integration | External OTA dependency; candidate for V2+ |
| **EX-002** | Third-party booking platform integrations | Excluded to keep V1 lean and on critical path |
| **EX-003** | External channel synchronization (iCal/XML/API) | Excluded; no external channel manager in V1 |
| **EX-004** | Online payment gateways (Stripe, Chapa, PayPal, etc.) | Reservations require manual approval; payment occurs offline in V1 |
| **EX-005** | Online restaurant ordering / shopping cart | Digital menu is strictly display-only in V1 |
| **EX-006** | Automated room-service ordering | Room-service menu is strictly display-only in V1 |
| **EX-007** | Multilingual functionality (i18n / multiple languages) | Website language is English only in V1 |
| **EX-008** | Native mobile applications (iOS / Android) | Responsive web design covers mobile visitors and QR scans |
| **EX-009** | Advanced hotel accounting (ledgers, invoicing, tax reports) | Outside V1 operational scope |
| **EX-010** | Payroll / HR management | Outside V1 operational scope |
| **EX-011** | Social media feed integrations | Hotel has no existing social media accounts |
| **EX-012** | Guest self-service account portal / login | Guests submit reservation requests directly without creating accounts |

---

## 4. Launch-Critical vs. Optional V1 Polish

To protect the fastest safe path to production for COP32:

- **Critical Launch Path (`P0`):**
  - Core website pages, room category display, direct reservation form
  - Admin room category & physical room management
  - Full reservation lifecycle (`PENDING` → `APPROVED` / `REJECTED` / `CANCELLED` → `CHECKED_IN` → `CHECKED_OUT`) with concurrency locking
  - Reception dashboard, search, room assignment, manual bookings
  - Staff authentication, RBAC, and audit logging
  - Restaurant & Room-Service display-only menus, permanent canonical QR URLs (`FR-036`), and Admin menu management
  - Basic CMS for hotel info, facilities, testimonials, and gallery
- **Optional Post-Core Polish (`P1`/`P2`, if timeline allows):**
  - In-app downloadable/printable QR code image & poster generator (`FR-036b`; static QR images generated externally still satisfy V1 launch)
  - Enhanced Framer Motion choreography refinements
  - CSV export of reservations or audit logs (not required for launch unless requested)

---

## 5. Scope Change Control Process

1. Any request to add excluded items or materially alter approved modules requires a written **Change Request (CR)** noting business justification, affected requirements (`FR`/`NFR`/`BR`), database/API impact, and timeline/cost impact.
2. Changes must be reviewed by the Technical Lead and approved by the Project Sponsor before entering active development.
3. No developer may silently expand V1 scope during implementation.
