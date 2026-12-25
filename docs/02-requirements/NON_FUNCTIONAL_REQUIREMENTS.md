# Non-Functional Requirements (NFR)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-REQ-003` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` |

---

## 1. Security Requirements

| ID | Requirement | Target / Verification | Priority |
| :--- | :--- | :--- | :---: |
| **NFR-001** | All production traffic (public website, REST API, staff portals, media) must be served strictly over HTTPS (TLS 1.2+) with HTTP-to-HTTPS redirect, reverse-proxy SSL headers (`SECURE_PROXY_SSL_HEADER`, `USE_X_FORWARDED_HOST`), real client IP resolution for `audit_logs`, and secure cookie flags (`Secure`, `HttpOnly`, `SameSite=Lax`). | Verified on cPanel production SSL check | `P0` |
| **NFR-002** | Passwords must be hashed using Django's strong hashers (PBKDF2-SHA256 or Argon2). Plaintext credentials must never appear in code, logs, or API responses. | Code review + automated auth tests | `P0` |
| **NFR-003** | API endpoints must enforce deny-by-default RBAC, server-side input validation (DRF serializers), ORM parameterized queries (zero raw SQL string interpolation), and CORS restricted to approved origins. | Security QA + RBAC test matrix | `P0` |
| **NFR-004** | Public reservation submission and staff login endpoints must enforce rate limiting / throttling to deter spam and brute-force attacks. | DRF throttle tests | `P0` |
| **NFR-005** | Uploaded images (rooms, gallery, menus) must be validated by MIME type, file extension allowlist (`jpg`, `jpeg`, `png`, `webp`), and maximum file size (e.g., 5 MB `PROPOSED`), with randomized server-generated filenames. | Upload negative tests | `P0` |
| **NFR-006** | Production Django settings must enforce `DEBUG = False`, environment-based `SECRET_KEY`, explicit `ALLOWED_HOSTS`, explicit hotel-local `TIME_ZONE` (`TBD` pending client confirmation — governs "Today's Arrivals/Departures" and past-date checks), and non-verbose error responses (no stack traces exposed). | Pre-release checklist | `P0` |

---

## 2. Data Integrity, Concurrency & Reliability

| ID | Requirement | Target / Verification | Priority |
| :--- | :--- | :--- | :---: |
| **NFR-007** | All MySQL tables must use the **InnoDB** storage engine on **MySQL 8.0.11+** (or **MariaDB 10.6+**, MySQL 5.7 unsupported by Django 5.2 LTS) with `utf8mb4` character set and foreign key constraints enforced at the database layer. | Schema inspection on MySQL | `P0` |
| **NFR-008** | Reservation approvals, manual approved bookings, date/category edits, and room assignments must be atomic (`transaction.atomic()`) and concurrency-safe via row-level locking (`SELECT ... FOR UPDATE`), producing **zero** overbookings or overlapping room assignments under parallel load. | Automated multi-threaded concurrency test | `P0` |
| **NFR-009** | Historical reservation, guest, status history, and audit log records must not be hard-deleted through standard UI workflows (soft deactivation / archival policy). | Functional & DB tests | `P0` |
| **NFR-010** | Daily automated backups of the MySQL database and uploaded media directory must be configured on cPanel (or equivalent documented backup script) with a tested restoration procedure before go-live. | Release checklist dry-run restore | `P0` |

---

## 3. Performance & Scalability

| ID | Requirement | Target / Verification | Priority |
| :--- | :--- | :--- | :---: |
| **NFR-011** | Public website initial page load (LCP) should target ≤ 2.5 seconds on standard 4G mobile connections once images are optimized (`webp` / resized dimensions). | Lighthouse mobile audit (target ≥ 85) | `P1` |
| **NFR-012** | Standard REST API read endpoints (room categories, menus, reception dashboard) should respond in ≤ 500 ms at p95 under expected boutique hotel load (single receptionist, modest concurrent COP32 browsing). | API benchmark smoke test | `P1` |
| **NFR-013** | All list endpoints in Reception and Admin (reservations, guests, audit logs) must implement server-side pagination (default 20–25 items per page). | API response inspection | `P0` |

---

## 4. Usability, Accessibility & Responsiveness

| ID | Requirement | Target / Verification | Priority |
| :--- | :--- | :--- | :---: |
| **NFR-014** | Public website, digital menus, and reservation form must be fully responsive across mobile (360px+), tablet (768px+), and desktop (1280px–1920px+) viewports with no horizontal overflow. | Cross-viewport QA | `P0` |
| **NFR-015** | Reception interface must optimize for desktop/tablet clarity so the single receptionist can approve a request or assign a room in ≤ 3 clicks. | Reception UAT walkthrough | `P0` |
| **NFR-016** | Public website and digital menus must follow WCAG 2.1 Level AA fundamentals: sufficient color contrast, keyboard navigation, semantic headings, form labels, and image `alt` text. | Accessibility audit | `P1` |

---

## 5. Maintainability & Deployment Compatibility

| ID | Requirement | Target / Verification | Priority |
| :--- | :--- | :--- | :---: |
| **NFR-017** | The codebase must maintain a clean modular monolith structure (one Django project with cohesive domain apps; one React TypeScript SPA) with strict linting/type-checking (`tsc --noEmit`, ESLint, Ruff/Flake8) and `.env.example` documentation. | CI / pre-release checks | `P0` |
| **NFR-018** | Deployment configuration must be compatible with cPanel Python Application hosting (Python 3.11+/3.12+, Passenger WSGI, verified `mysqlclient` or `PyMySQL` driver, SSH access) with **MySQL 8.0.11+ / MariaDB 10.6+ InnoDB** and static React build **without requiring Docker, Redis, Celery, or microservices**. | Hosting verification before purchase | `P0` |
