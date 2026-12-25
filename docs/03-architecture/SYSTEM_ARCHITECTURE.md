# System Architecture — Amadu Hotel Digital Platform

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-ARC-001` |
| **Version** | `1.0.1` |
| **Date** | `2026-12-25` |
| **Status** | `PROPOSED` (Aligned with Approved Technology Stack) |

---

## 1. Architectural Style

The Amadu Hotel Digital Platform uses a **Modular Monolith** architecture deployed on standard **cPanel Python Hosting**:
- **Single React + TypeScript + Vite SPA** serving three logical experiences: Public Website, Reception Interface, and Administration Interface.
- **Single Django 5.2 LTS + DRF backend** organized into cohesive domain apps (no microservices, no message brokers, no external cache clusters required for V1).
- **Single centralized MySQL (InnoDB) database** enforcing relational integrity, ACID transactions, and row-level locking.

---

## 2. High-Level System & Deployment Topology

```mermaid
flowchart TB
    subgraph Users["Users & Devices"]
        Guest["Public Guest (Desktop / Mobile / QR Scan)"]
        Recep["Receptionist (Front-Desk Browser)"]
        Admin["Administrator (Management Browser)"]
    end

    subgraph CPanel["cPanel Hosting Environment (HTTPS / TLS 1.2+)"]
        WebServer["Web Server (Apache / LiteSpeed)"]
        SPA["Static React Production Build (dist/)"]
        Media["Uploaded Media Storage (/media/)"]
        Static["Django Static Files (/static/)"]
        WSGI["Passenger WSGI — Django 5.2 LTS + DRF (/api/v1/)"]
        DB[("MySQL — InnoDB Database (utf8mb4)")]
    end

    Guest -->|"HTTPS"| WebServer
    Recep -->|"HTTPS"| WebServer
    Admin -->|"HTTPS"| WebServer

    WebServer -->|"Non-API routes (SPA fallback)"| SPA
    WebServer -->|"/api/v1/*"| WSGI
    WebServer -->|"/media/*"| Media
    WebServer -->|"/static/*"| Static

    WSGI -->|"Django ORM / Transactions"| DB
    WSGI -->|"Validated image writes"| Media
```

### Routing Coexistence on cPanel
1. `/api/v1/...` → routed to Django Passenger WSGI app.
2. `/media/...` → served directly by Apache/LiteSpeed with `X-Content-Type-Options: nosniff` and script execution disabled (`.htaccess`).
3. All other paths (`/`, `/rooms`, `/menu/restaurant`, `/reception/...`, `/admin-portal/...`) → served from React's static `dist/index.html` via `.htaccess` SPA fallback rules.

> [!IMPORTANT]
> **Pre-Purchase Hosting Verification (`NFR-018`):** Before purchasing cPanel hosting, confirm with the host provider that:
> 1. **Python 3.11+ or 3.12+** is available in "Setup Python App" (Passenger WSGI) — required by Django 5.2 LTS.
> 2. **MySQL 8.0.11+ or MariaDB 10.6+** with **InnoDB** enabled is included (**MySQL 5.7 is unsupported by Django 5.2 LTS**).
> 3. **SSH access** is enabled for migrations, `collectstatic`, and deployments, plus ability to install `mysqlclient` (or `PyMySQL` fallback).
> 4. **AutoSSL / Let's Encrypt HTTPS** is active on the domain with Apache/LiteSpeed `.htaccess` SPA fallback support.
> 5. Sufficient **disk space, inode quota**, **Pillow** image libraries (`JPEG`/`PNG`/`WebP`), and **daily backups** covering both MySQL DB and `/media/`.

---

## 3. Core Operational Flow: Concurrent Reservation Approval

```mermaid
sequenceDiagram
    actor R as Receptionist
    participant UI as React Reception UI
    participant API as Django REST API
    participant DB as MySQL (InnoDB)

    R->>UI: Click "Approve" on Reservation #AMD-2026-000104
    UI->>API: POST /api/v1/reception/reservations/{id}/approve/
    API->>DB: BEGIN TRANSACTION
    API->>DB: SELECT * FROM room_categories WHERE id = cat_id FOR UPDATE
    Note over DB: Row lock serializes concurrent approvals for the same category
    API->>DB: SELECT * FROM reservations WHERE id = res_id FOR UPDATE
    API->>DB: Verify status == PENDING & active overlapping count < inventory_count for every night
    alt Sufficient inventory
        API->>DB: UPDATE reservations SET status = 'APPROVED', approved_by_id = ..., approved_at = NOW()
        API->>DB: INSERT INTO reservation_status_history (...)
        API->>DB: INSERT INTO audit_logs (...)
        API->>DB: COMMIT
        API-->>UI: 200 OK (Updated Reservation)
        UI-->>R: Toast "Reservation Approved"
    else Insufficient inventory
        API->>DB: ROLLBACK
        API-->>UI: 409 Conflict ("No availability for selected dates")
        UI-->>R: Error banner with conflicting dates
    end
```

---

## 4. Security Architecture Overview

- **Transport:** HTTPS-only (redirect HTTP → HTTPS).
- **Authentication:** Same-origin session cookie authentication with CSRF protection (`PROPOSED` in `ADR-005`). Cookies marked `HttpOnly`, `Secure`, `SameSite=Lax`.
- **Authorization:** Deny-by-default DRF permission classes (`IsAuthenticated`, `IsReceptionistOrAdmin`, `IsAdminOnly`). Frontend route guards provide UX protection; **backend enforces actual security**.
- **Media Safety:** Upload validation (extension + MIME + Pillow image decode check + max size + UUID filename). `.htaccess` inside `/media/` disables PHP/script execution.
- **Auditability:** Append-only `audit_logs` and `reservation_status_history` tables.
