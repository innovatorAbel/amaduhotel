# Amadu Hotel Digital Platform

**Document Status:** Phase 1 Technical Foundation (`M1`) — Scaffolding Complete (Verification Pending)  
**Last Updated:** 2026-12-25  
**Scope:** Django 5.2 LTS + React/TS/Vite/MySQL Foundation (No hotel business modules implemented yet)

---

## Phase 1 Quick Start

### Backend (`backend/` — Python 3.12 + Django 5.2 LTS + DRF + MySQL InnoDB)
```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env   # Fill in local MySQL credentials & SECRET_KEY
python manage.py check
python manage.py runserver
```

### Local MySQL Setup (`MySQL 8.4` / InnoDB / `utf8mb4`)
Run [scripts/setup_mysql.sql](scripts/setup_mysql.sql) as a MySQL admin user after replacing the password placeholder. **SQLite fallback is intentionally disabled.**

### Frontend (`frontend/` — React + TypeScript + Vite + Tailwind)
```powershell
cd frontend
npm install
Copy-Item .env.example .env.local   # Optional override; defaults to /api/v1 via Vite proxy
npm run dev
```

### Quality Checks
```powershell
# Backend
backend\.venv\Scripts\python.exe backend\manage.py test --testrunner=django.test.runner.DiscoverRunner tests
backend\.venv\Scripts\ruff.exe check backend

# Frontend
cd frontend
npm run typecheck
npm run lint
npm run build
```

---

## Overview

The **Amadu Hotel Digital Platform** is a modern, unified hospitality web platform designed to elevate Amadu Hotel's international online presence and digitize its room reservation operations ahead of COP32. Currently operating with paper-based reservation records, the hotel requires a reliable, secure, and distinctive digital platform combining:

1. **Public Hotel Website** — English-only, boutique international hospitality experience with room browsing, facilities, verified guest testimonials, gallery, contact/location info, direct reservation request submission, and QR-accessible digital menus.
2. **Reception Interface** — Focused operational console for the receptionist to manage reservation approvals/rejections, manual bookings, guest records, physical room assignments, check-in/check-out, and daily occupancy visibility.
3. **Administration Interface** — Secure management portal for hotel administrators to manage room categories & inventory, physical rooms, display-only Restaurant & Room-Service menus, website content, verified testimonials, gallery media, staff accounts, and audit logs.

> [!IMPORTANT]
> **Implementation Status:** This repository currently contains **requirements, architecture, database design, implementation planning, and QA documentation only**. No application code, dependencies, or database migrations have been created. Implementation must wait for explicit stakeholder approval of this baseline.

---

## Approved Technology Stack

| Layer | Technology | Status |
| :--- | :--- | :--- |
| **Frontend** | React, TypeScript, Vite, Tailwind CSS, Framer Motion, React Router, TanStack Query, React Hook Form, Zod | `APPROVED` |
| **Backend** | Django 5.2 LTS, Django REST Framework, Django ORM | `APPROVED` |
| **Database** | MySQL (InnoDB transactional storage engine) | `APPROVED` |
| **Architecture** | Modular monolithic backend, single React SPA, single centralized MySQL database, REST API | `APPROVED` |
| **Deployment** | cPanel Python application hosting, static React production build, MySQL database, HTTPS | `PENDING CONFIRMATION` (Verify host compatibility before purchase) |

---

## Explicitly Excluded from V1

- Booking.com or third-party OTA integrations & channel synchronization
- Online payment gateways
- Online food ordering or automated room-service ordering (menus are **display-only**)
- Multilingual website support (English only in V1)
- Native mobile applications
- Advanced hotel accounting & payroll management

---

## Documentation Directory

| Directory / File | Description |
| :--- | :--- |
| [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md) | Live project status, baseline summary, blockers, and pending client confirmations |
| **01 — Project Foundation** | |
| [PROJECT_CHARTER.md](docs/01-project-foundation/PROJECT_CHARTER.md) | Business purpose, objectives, COP32 context, success criteria, governance |
| [PROJECT_SCOPE.md](docs/01-project-foundation/PROJECT_SCOPE.md) | In-scope V1 modules (A–H), out-of-scope exclusions, change control |
| [STAKEHOLDERS.md](docs/01-project-foundation/STAKEHOLDERS.md) | Stakeholder matrix, roles, responsibilities, decision authorities |
| **02 — Requirements** | |
| [SRS.md](docs/02-requirements/SRS.md) | Software Requirements Specification overview & traceability matrix |
| [FUNCTIONAL_REQUIREMENTS.md](docs/02-requirements/FUNCTIONAL_REQUIREMENTS.md) | Detailed functional requirements (`FR-001` – `FR-045`) |
| [NON_FUNCTIONAL_REQUIREMENTS.md](docs/02-requirements/NON_FUNCTIONAL_REQUIREMENTS.md) | Security, performance, reliability, UX, maintainability (`NFR-001` – `NFR-018`) |
| [BUSINESS_RULES.md](docs/02-requirements/BUSINESS_RULES.md) | Core & unresolved operational business rules (`BR-001` – `BR-018`) |
| **03 — Architecture** | |
| [SYSTEM_ARCHITECTURE.md](docs/03-architecture/SYSTEM_ARCHITECTURE.md) | High-level system architecture, cPanel deployment topology, key flows |
| [ARCHITECTURE_DECISIONS.md](docs/03-architecture/ARCHITECTURE_DECISIONS.md) | Architecture Decision Records (`ADR-001` – `ADR-010`) |
| [BACKEND_ARCHITECTURE.md](docs/03-architecture/BACKEND_ARCHITECTURE.md) | Django 5.2 modular monolith structure, DRF conventions, locking & RBAC |
| [FRONTEND_ARCHITECTURE.md](docs/03-architecture/FRONTEND_ARCHITECTURE.md) | React + Vite SPA structure, routing, state, design system direction |
| **04 — Database** | |
| [DATABASE_DESIGN.md](docs/04-database/DATABASE_DESIGN.md) | MySQL InnoDB design, indexing, transactions, concurrency & archival policy |
| [ENTITY_RELATIONSHIPS.md](docs/04-database/ENTITY_RELATIONSHIPS.md) | Mermaid ER diagram and relationship cardinality matrix |
| [DATA_DICTIONARY.md](docs/04-database/DATA_DICTIONARY.md) | Table-by-table column specifications, keys, constraints, and enums |
| **05 — Implementation** | |
| [IMPLEMENTATION_PLAN.md](docs/05-implementation/IMPLEMENTATION_PLAN.md) | Phased delivery strategy, critical launch path, environment setup plan |
| [DEVELOPMENT_MILESTONES.md](docs/05-implementation/DEVELOPMENT_MILESTONES.md) | Milestones `M0` – `M7` with objectives, deliverables, criteria, effort |
| [TASK_BREAKDOWN.md](docs/05-implementation/TASK_BREAKDOWN.md) | Engineering work breakdown mapped to milestones and requirements |
| [DEPENDENCIES_AND_RISKS.md](docs/05-implementation/DEPENDENCIES_AND_RISKS.md) | Client/external dependencies and technical/operational risk register |
| **06 — Quality Assurance** | |
| [QA_TEST_PLAN.md](docs/06-quality-assurance/QA_TEST_PLAN.md) | QA strategy, test levels, concurrency testing, test cases (`QA-001` – `QA-034`) |
| [ACCEPTANCE_CRITERIA.md](docs/06-quality-assurance/ACCEPTANCE_CRITERIA.md) | Acceptance criteria mapped 1:1 to `FR-001` – `FR-045` (incl. `FR-036b`) |
| [RELEASE_CHECKLIST.md](docs/06-quality-assurance/RELEASE_CHECKLIST.md) | Go-live verification checklist for cPanel production launch |
| **07 — Review & Audit** | |
| [SECOND_PASS_REVIEW.md](docs/07-review/SECOND_PASS_REVIEW.md) | Independent second-pass architecture & QA audit report |
| [V1_0_1_CHANGELOG.md](docs/07-review/V1_0_1_CHANGELOG.md) | Complete changelog resolving all 16 audit findings |
| [V1_0_1_VALIDATION_REPORT.md](docs/07-review/V1_0_1_VALIDATION_REPORT.md) | Final `v1.0.1` validation & readiness report |
| [STITCH_PROMPT_PACK_V1_0_2_CHANGELOG.md](docs/07-review/STITCH_PROMPT_PACK_V1_0_2_CHANGELOG.md) | Changelog for `STITCH_PROMPT_PACK.md` `v1.0.2` (Direction B continuation) |
| **08 — UX Planning & Design Preparation** | |
| [UX_DESIGN_BRIEF.md](docs/08-ux-design/UX_DESIGN_BRIEF.md) | UX vision, audiences & 3 proposed visual directions for Stitch |
| [USER_JOURNEYS.md](docs/08-ux-design/USER_JOURNEYS.md) | End-to-end journeys for all 6 actor workflows & edge states |
| [SCREEN_INVENTORY.md](docs/08-ux-design/SCREEN_INVENTORY.md) | Complete 30-screen inventory mapped to FRs & acceptance criteria |
| [INFORMATION_ARCHITECTURE.md](docs/08-ux-design/INFORMATION_ARCHITECTURE.md) | Sitemap & navigation for Public, Menus, Reception & Admin |
| [INTERACTION_SPECIFICATION.md](docs/08-ux-design/INTERACTION_SPECIFICATION.md) | Workflows, validations, confirmations & destructive guardrails |
| [DESIGN_SYSTEM_PLAN.md](docs/08-ux-design/DESIGN_SYSTEM_PLAN.md) | Token structure, typography, breakpoints & component split |
| [STITCH_PROMPT_PACK.md](docs/08-ux-design/STITCH_PROMPT_PACK.md) | Stitch prompt pack (`v1.0.2`) — Direction B continuation & Prompts 2–7 |
| [UX_OPEN_QUESTIONS.md](docs/08-ux-design/UX_OPEN_QUESTIONS.md) | Pending brand, content & operational UX questions (`UXQ-01`–`UXQ-13`) |

---

## Status Legend

- `APPROVED` — Explicitly confirmed by project sponsor / brief.
- `PROPOSED` — Recommended by Architecture/BA team; requires stakeholder sign-off.
- `PENDING CONFIRMATION` — Awaiting missing client information or technical verification.
- `TBD` — Specific client data not yet provided (never invented).
