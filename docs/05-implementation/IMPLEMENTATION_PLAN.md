# Implementation Plan — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-IMP-001` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` (Pending baseline approval & launch date confirmation) |
| **Target Launch Date** | `TBD` (Pending client confirmation ahead of COP32) |

---

## 1. Delivery Strategy: Fastest Safe Path to Production

Given the COP32 readiness objective and paper-based current operations, implementation follows a **vertical, risk-first, critical-path sequence**:

1. **De-risk Hosting & Decisions First (`M0` → `M1`):** Verify cPanel Python 3.11+/Passenger/MySQL InnoDB compatibility **before** purchasing hosting. Lock down open rules (`BR-013`–`BR-018`) and ADRs (`ADR-005`, `ADR-008`, `ADR-009`).
2. **Build the Transactional Core Early (`M2` → `M3`):** Auth/RBAC, Room Categories, Physical Rooms, and the concurrency-locked Reservation Engine are the highest-risk technical components and must be verified with automated tests before UI polish.
3. **Deliver Operational Readiness (`M4`):** Complete the Reception Interface so staff can begin UAT while the public site finishes visual photography integration.
4. **Deliver Public Brand Experience & Menus (`M5` → `M6`):** Integrate the real Amadu Hotel logo, verified testimonials, real photography, and display-only Restaurant & Room-Service menus.
5. **Harden, Test & Launch (`M7`):** Execute concurrency tests, RBAC security tests, responsive QA, backup dry-run, cPanel deployment, HTTPS verification, and staff onboarding.

---

## 2. Critical Launch Path vs. Optional Improvements

| Category | Included Work | Gate |
| :--- | :--- | :--- |
| **Critical Launch Path (`P0`)** | Auth/RBAC/Audit (`Module H`), Room Categories (`B`), Physical Rooms (`C`), Reservation Engine with Locking (`D`), Reception Interface (`E`), Public Website + Reservation Form (`A`), Display-Only Digital Menus (`F`), Core CMS (`G`), cPanel Deployment + Backups + HTTPS | Required before Go-Live |
| **Optional V1 Polish (`P1`/`P2`)** | In-app downloadable QR code generator (`FR-036b` — canonical URLs `FR-036` remain `P0` and static QR PNGs work at launch), enhanced Framer Motion transitions, CSV export helpers | Defer if COP32 timeline tightens |

---

## 3. Recommended Parallel Tracks

To accelerate delivery once `M1` completes:
- **Track A (Backend):** Django models → services & locking → DRF endpoints → pytest concurrency/RBAC suite.
- **Track B (Frontend):** Design system (once logo received) → Public site shell → Reception UI → Admin UI → QR Menus.
- **Track C (Client Assets — Parallel!):** Domain/hosting purchase after verification, professional photography shoot, logo delivery, testimonial verification & permission sign-off, menu pricing/copy.

---

## 4. Effort Overview (Indicative Engineering Effort)

> [!NOTE]
> Calendar dates are intentionally **not invented** (`TBD` pending client confirmation). Effort below is estimated in **developer-days** assuming one full-stack senior engineer (or split backend/frontend pair running in parallel).

| Milestone | Focus | Estimated Effort (Dev-Days) | Priority |
| :--- | :--- | :---: | :---: |
| **M0** | Foundation & Documentation *(current baseline)* | Done | `P0` |
| **M1** | Project Scaffolding, Env Setup & Hosting Verification | 2–3 days | `P0` |
| **M2** | Auth, RBAC, Audit Logs, Room Categories & Physical Rooms | 5–6 days | `P0` |
| **M3** | Reservation Engine, Locking & Concurrency Tests | 6–7 days | `P0` |
| **M4** | Reception Operational Interface (UI + Integration) | 4–5 days | `P0` |
| **M5** | Content Management, Public Website & Reservation Form | 7–9 days | `P0` |
| **M6** | Digital Menus (Restaurant & Room Service) + Admin UI | 3–4 days | `P0` / `P1` |
| **M7** | Full QA, Security/UAT, cPanel Deployment & Handover | 4–5 days | `P0` |
| **Total** | **Full V1 Launch Scope** | **31–39 dev-days** *(~6–8 weeks solo / ~4–5 weeks pair)* | — |
