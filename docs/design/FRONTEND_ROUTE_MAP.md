# Frontend Route Map — Stitch Coverage (`M2.5`)

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-DES-003` |
| **Audit Date** | `2026-12-25` |
| **Total V1 Routes (from `SCREEN_INVENTORY.md`)** | **29 routes + 1 confirmation state = 30 screens** |
| **Covered by Stitch (`projects/3498805190591556043`)** | **14 distinct routes** (`19` screen frames) |
| **Missing in Stitch** | **16 routes/screens** (flagged below — *not generated*) |

---

## Complete Route-to-Stitch Coverage Matrix

| Route | Area | Role | Stitch Screen ID | Desktop | Mobile | Status |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| `/` | Public | Public | `node_14016326272332901909` + 5 mobile slices | Yes | Partial *(5 slices)* | Covered (Partial) |
| `/about` | Public | Public | — | No | No | **MISSING** |
| `/rooms` | Public | Public | `node_15034845640106064010` | Yes | No | Covered (Desktop only) |
| `/rooms/:slug` | Public | Public | `node_4671016159827694882` | Yes | No | Covered (Desktop only) |
| `/facilities` | Public | Public | — | No | No | **MISSING** |
| `/gallery` | Public | Public | — | No | No | **MISSING** |
| `/contact` | Public | Public | — | No | No | **MISSING** |
| `/*` (404) | Public | Public | — | No | No | **MISSING** |
| `/reserve` | Reservation | Public | `node_15722184785958366228` | Yes | No | Covered (Desktop only) |
| `/reserve` *(submitted)* | Reservation | Public | `node_10668788504838896830` | Yes | No | Covered (Desktop only) |
| `/menu/restaurant` | Digital Menu | Public | `node_5163182554249172470` | No | Yes | Covered (Mobile only) |
| `/menu/room-service` | Digital Menu | Public | `node_5828342376283478487` | No | Yes | Covered (Mobile only) |
| `/staff/login` | Auth | Staff | `node_1200229692007823127` | Yes | No | Covered (Desktop only) |
| `/403` | Auth | Staff | `node_4401612878885781669` | Yes | No | Covered (Desktop only) |
| `/reception` | Reception | `RECEP`/`ADMIN` | `node_1972903144788111154` | Yes | No | Covered (Desktop only) |
| `/reception/reservations` | Reception | `RECEP`/`ADMIN` | — | No | No | **MISSING** |
| `/reception/reservations/:id` | Reception | `RECEP`/`ADMIN` | `node_2591291679552275449` | Yes | No | Covered (Desktop only) |
| `/reception/reservations/new` *(or modal)* | Reception | `RECEP`/`ADMIN` | — | No | No | **MISSING** |
| `/reception/guests` | Reception | `RECEP`/`ADMIN` | — | No | No | **MISSING** |
| `/reception/rooms` | Reception | `RECEP`/`ADMIN` | — | No | No | **MISSING** |
| `/admin-portal` | Admin | `ADMIN` | — | No | No | **MISSING** |
| `/admin-portal/categories` | Admin | `ADMIN` | `node_14731330151601828063` | Yes | No | Covered (Desktop only) |
| `/admin-portal/rooms` | Admin | `ADMIN` | — | No | No | **MISSING** |
| `/admin-portal/menus` | Admin | `ADMIN` | `node_3764042030480358313` | Yes | No | Covered (Desktop only) |
| `/admin-portal/content` | Admin | `ADMIN` | — | No | No | **MISSING** |
| `/admin-portal/facilities` | Admin | `ADMIN` | — | No | No | **MISSING** |
| `/admin-portal/testimonials` | Admin | `ADMIN` | `node_11409487869824930036` | Yes | No | Covered (Desktop only) |
| `/admin-portal/gallery` | Admin | `ADMIN` | — | No | No | **MISSING** |
| `/admin-portal/staff` | Admin | `ADMIN` | — | No | No | **MISSING** |
| `/admin-portal/audit-logs` | Admin | `ADMIN` | — | No | No | **MISSING** |

*Note: All missing Reception & Admin screens can be implemented cleanly using the exact shared operational shell (`AppShell`, `DataTable`, `FilterToolbar`, `StatusBadge`, `Modal`/`Drawer`) established by the 5 designed operational screens.*
