# Production Release Checklist — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-QA-003` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `TEMPLATE — COMPLETE BEFORE GO-LIVE` |

---

## 1. Hosting & Infrastructure Verification (`cPanel`)
- [ ] Domain DNS configured and resolving properly
- [ ] cPanel host verified for Python 3.11+ / 3.12+, Passenger WSGI, SSH access, and `mysqlclient`/`PyMySQL` (`NFR-018`)
- [ ] **MySQL 8.0.11+ or MariaDB 10.6+** (no MySQL 5.7) configured with **InnoDB** & `utf8mb4` on all 17 tables (`NFR-007`)
- [ ] Valid SSL/TLS certificate (AutoSSL / Let's Encrypt) active; HTTP redirects to HTTPS; `SECURE_PROXY_SSL_HEADER` & `USE_X_FORWARDED_HOST` verified (`NFR-001`)
- [ ] Authoritative hotel-local `TIME_ZONE` configured and verified against dashboard "Today's Arrivals/Departures" (`NFR-006`)
- [ ] `.htaccess` SPA fallback rules active for React Router routes without intercepting `/api/v1/` or `/media/`
- [ ] `/media/.htaccess` disables PHP/script execution and sets `X-Content-Type-Options: nosniff`
- [ ] `DEBUG = False`, strong random `SECRET_KEY`, explicit `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, and `CORS_ALLOWED_ORIGINS` configured (`NFR-006`)

## 2. Database, Backups & Seed Data
- [ ] All production migrations applied cleanly with zero warnings
- [ ] `roles` seeded (`ADMIN`, `RECEPTIONIST`)
- [ ] Initial production `ADMIN` & `RECEPTIONIST` accounts created with strong unique passwords (no default/test passwords!)
- [ ] Real room categories, prices, currency, `inventory_count`, and physical room numbers seeded (`INFO-03`)
- [ ] Daily automated backup configured for MySQL database + `/media/` folder (`NFR-010`)
- [ ] Dry-run backup restoration successfully tested

## 3. Content, Brand & Legal Verification
- [ ] Existing Amadu Hotel logo loaded sharply across header, footer, and favicon (`INFO-02`)
- [ ] Zero placeholder text, lorem ipsum, or fake hotel data anywhere on public pages
- [ ] Authentic hotel, room, facility, and food photography uploaded & optimized (`INFO-04`)
- [ ] Every published guest testimonial has verified `is_verified = True` and documented `permission_granted = True` (`INFO-06`)
- [ ] Real hotel story, address, phone, email, check-in/out times, and directions confirmed by Sponsor (`INFO-05`, `BR-014`)
- [ ] Real Restaurant & Room-Service menu items and prices confirmed (`INFO-07`)
- [ ] Physical QR codes scanned on iOS and Android devices and confirmed routing to correct live menu URLs (`FR-036`)

## 4. Quality & Security Sign-Off
- [ ] `QA-001` through `QA-034` executed; zero open `Critical` or `High` defects
- [ ] Multi-threaded concurrency test (`QA-015`, `QA-017`) passed on MySQL InnoDB
- [ ] RBAC matrix verified (`RECEPTIONIST` denied `403` on all `/admin/*` endpoints)
- [ ] Throttling confirmed active on `/auth/login/` and `POST /public/reservations/` (`NFR-004`)
- [ ] Lighthouse mobile audit completed on Homepage, Room Detail, and Menu pages (`NFR-011`)
- [ ] Receptionist completed live end-to-end UAT walkthrough (submit → approve → assign room → check in → check out → cancel)
- [ ] Admin & Reception quick-start handover guide delivered

## 5. Go-Live Approval Signatures
| Role | Name | Signature / Approval | Date |
| :--- | :--- | :--- | :--- |
| Technical Lead | `TBD` | Pending | `TBD` |
| QA Lead | `TBD` | Pending | `TBD` |
| Project Sponsor (Amadu Hotel) | `TBD` | Pending | `TBD` |
