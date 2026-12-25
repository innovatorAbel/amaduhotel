# Stakeholders & Roles — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-FND-003` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PENDING CONFIRMATION` (Client contact names TBD) |

---

## 1. Stakeholder Matrix

| Stakeholder Group | Role / Interest | Key Concerns | Contact / Name | Engagement Level |
| :--- | :--- | :--- | :--- | :--- |
| **Hotel Management / Owner (Sponsor)** | Approves scope, budget, launch date, branding, testimonials, and go-live | Reputation for COP32, fast delivery, reliability, security | `TBD` | High (Decision Maker) |
| **Front-Desk Receptionist** | Primary daily operator (1 receptionist expected initially) | Simple workflow, fast approvals, zero double bookings, easy room assignment | `TBD` | High (Primary User) |
| **Hotel Administrator** | Manages room categories, inventory, physical rooms, menus, CMS, staff accounts | Accurate pricing/inventory, control over published testimonials/photos | `TBD` | High (Primary User) |
| **Prospective & Staying Guests** | International/national visitors (incl. COP32 delegates, athletes) | Trustworthy premium UI, clear room info, easy reservation request, QR menu access | External Public | High (End User) |
| **Photographer / Creative Vendor** | Captures hotel interior, room, and food photography | Clear shot list, aspect ratios, upload deadlines | `TBD` | Medium (Dependency) |
| **Domain & Hosting Provider** | Provides domain DNS, cPanel Python hosting, MySQL InnoDB, SSL/HTTPS | Python/Passenger compatibility, uptime, backups | `TBD` | Medium (External Dependency) |
| **Engineering & QA Team** | Designs, implements, tests, deploys, and hands over platform | Clear requirements, timely client assets, verified hosting environment | Assigned Team | High (Delivery) |

---

## 2. System Access Roles (V1)

| System Role | Code | Summary of Permissions |
| :--- | :--- | :--- |
| **Public Guest** | `ANONYMOUS` | Browse public website, active room categories, verified testimonials, gallery, menus; submit reservation requests. No login required. |
| **Receptionist** | `RECEPTIONIST` | Access Reception Interface only. View dashboard, search reservations, approve/reject requests, create/edit/cancel reservations, view guests, assign physical rooms, check-in/check-out, view physical room statuses. **Cannot** manage room categories, pricing, inventory counts, CMS, menus, staff accounts, or system configuration. |
| **Administrator** | `ADMIN` | Full access to Administration Interface and Reception Interface. Manage room categories, inventory, physical rooms, menus, website content, testimonials, gallery, staff accounts, roles, and view audit logs. |

> [!NOTE]
> Detailed permission matrices are defined in [BACKEND_ARCHITECTURE.md](../03-architecture/BACKEND_ARCHITECTURE.md) and enforced by `FR-042`, `FR-043`, and `BR-012`.

---

## 3. Decision Authority (RACI Summary)

| Activity | Sponsor | Admin | Receptionist | Tech Lead | QA Lead |
| :--- | :---: | :---: | :---: | :---: | :---: |
| V1 Scope & Change Requests | **A** | C | I | R | C |
| Launch Deadline Confirmation | **A** | C | I | C | I |
| Operational Rules (check-in/out times, cancellation policy) | **A** | R | C | C | I |
| Brand Logo, Photography & Testimonial Verification | **A** | R | I | I | I |
| Hosting Provider Selection & Purchase | **A** | I | I | **R** (Verification) | I |
| Architecture & Database Design | I | I | I | **A/R** | C |
| Go-Live Release Approval | **A** | C | I | R | **R** (Sign-off) |

*Legend: **R** = Responsible, **A** = Accountable, **C** = Consulted, **I** = Informed.*
