# Project Status & Foundation Baseline

| Field | Value |
| :--- | :--- |
| **Project** | Amadu Hotel Digital Platform |
| **Baseline Version** | `v1.0.1` (Second-Pass Audit Remediated) |
| **Current Phase** | Phase 0 — Foundation & Documentation |
| **Overall Status** | `V1.0.1 READY FOR CLIENT CONFIRMATION & UI/UX DESIGN` |
| **Target Launch Date** | `TBD` (Pending client confirmation; COP32 expectation noted) |
| **Application Code** | Not started (strictly gated on baseline approval) |
| **Last Updated** | `2026-12-25` |

---

## 1. Completed Foundation Deliverables

- Project Foundation (`PROJECT_CHARTER.md`, `PROJECT_SCOPE.md`, `STAKEHOLDERS.md`)
- Requirements Engineering (`SRS.md`, `FUNCTIONAL_REQUIREMENTS.md`, `NON_FUNCTIONAL_REQUIREMENTS.md`, `BUSINESS_RULES.md`)
- System & Software Architecture (`SYSTEM_ARCHITECTURE.md`, `ARCHITECTURE_DECISIONS.md`, `BACKEND_ARCHITECTURE.md`, `FRONTEND_ARCHITECTURE.md`)
- Database Design (`DATABASE_DESIGN.md`, `ENTITY_RELATIONSHIPS.md`, `DATA_DICTIONARY.md`)
- Implementation Planning (`IMPLEMENTATION_PLAN.md`, `DEVELOPMENT_MILESTONES.md`, `TASK_BREAKDOWN.md`, `DEPENDENCIES_AND_RISKS.md`)
- Quality Assurance (`QA_TEST_PLAN.md`, `ACCEPTANCE_CRITERIA.md`, `RELEASE_CHECKLIST.md`)
- Review & Audit (`SECOND_PASS_REVIEW.md`, `V1_0_1_CHANGELOG.md`, `V1_0_1_VALIDATION_REPORT.md`)
- Root [README.md](../README.md)

---

## 2. Pending Client Information (Required Before / During Implementation)

| ID | Missing Item | Needed By | Impact if Delayed | Status |
| :--- | :--- | :--- | :--- | :--- |
| **INFO-01** | Target launch deadline (COP32 readiness date) | Before Sprint 1 kickoff | Cannot commit delivery schedule | `PENDING CONFIRMATION` |
| **INFO-02** | Existing hotel logo (high-res PNG/SVG) & brand colors | M2 (Frontend Design System) | Blocks authentic boutique design | `PENDING CONFIRMATION` |
| **INFO-03** | Physical room list, room numbers, categories, capacities & nightly prices (currency) | M3 (Database Seed & UAT) | Blocks real data setup & launch | `PENDING CONFIRMATION` |
| **INFO-04** | Professional hotel, room, facility & food photography | M5/M7 (Before Launch) | Blocks public website visual quality | `PENDING CONFIRMATION` |
| **INFO-05** | Hotel story, address, phone, email, GPS coordinates/directions | M5 (Public Website CMS) | Placeholders remain until provided | `PENDING CONFIRMATION` |
| **INFO-06** | Verified guest testimonials + written publication permissions | M5 (Before Launch) | Cannot legally publish testimonials | `PENDING CONFIRMATION` |
| **INFO-07** | Restaurant & Room-Service menu categories, items, descriptions, prices | M6 (Digital Menu) | Blocks menu population | `PENDING CONFIRMATION` |
| **INFO-08** | Preferred domain name & cPanel hosting provider details | M1 (Before purchase) | Hosting compatibility must be verified first | `PENDING CONFIRMATION` |
| **INFO-09** | Operational policies (check-in/out times, max stay, cancellation window, overbooking policy, email notifications) | M3 (Reservation Engine) | Blocks finalization of `BR-013`–`BR-018` | `PENDING CONFIRMATION` |

---

## 3. Unresolved Architectural Decisions Requiring Confirmation

- `ADR-005` (`PROPOSED`): Staff authentication mechanism (Session/Cookie + CSRF vs. JWT with HTTP-only refresh cookie) — Session/Cookie is recommended for same-origin cPanel deployment.
- `ADR-008` (`PROPOSED`): Transactional guest email notifications (SMTP via cPanel mail vs. manual phone/email follow-up only in V1).
- `ADR-009` (`PROPOSED`): Static media serving & image optimization limits on cPanel shared hosting (Pillow resizing on upload vs. CDN/external object storage in future).
- `ADR-010` (`PROPOSED`): QR code generation strategy (in-app generator in Admin vs. high-res static QR files pointing to canonical menu routes).

---

## 4. Next Gate

**STOP.** Do not begin application implementation, dependency installation, or Django model creation until the client/sponsor reviews and approves:
1. This documentation baseline (`v1.0.0`).
2. Proposed architectural decisions (`ADR-005`, `ADR-008`, `ADR-009`, `ADR-010`).
3. Key operational business rules (`BR-013`–`BR-018`).
4. **Next Gate:** All 16 second-pass audit findings (`2 Critical`, `8 Major`, `6 Minor`) are resolved in `v1.0.1`. Do **not** begin M1 implementation until the client confirms `INFO-01`–`INFO-09`, `BR-013`–`BR-018`, `ADR-005` (Option A), `ADR-008`, and cPanel hosting compatibility (`NFR-018`).
