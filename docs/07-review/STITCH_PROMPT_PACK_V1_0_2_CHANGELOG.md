# Stitch Prompt Pack `v1.0.2` Changelog

| Field | Value |
| :--- | :--- |
| **Document ID** | `DOC-REV-004` |
| **Target Document** | [STITCH_PROMPT_PACK.md](../08-ux-design/STITCH_PROMPT_PACK.md) (`DOC-UX-007`) |
| **Version Change** | `1.0.1` → `1.0.2` |
| **Date** | `2026-12-25` |
| **Status** | `COMPLETE — DOCUMENTATION ONLY` |

---

## 1. Reason for Update

The user selected **Direction B — Ethiopian Warmth, Reinterpreted** as the working creative direction, with an **approved homepage Hero** and an **already-prompted Amadu Philosophy section** existing inside Google Stitch. The prompt pack needed to transition from 3-way exploration (`1A`/`1B`/`1C`) into a continuous, section-by-section buildout inside the existing Stitch project without regenerating approved work or dropping any V1 functional requirements.

---

## 2. Key Changes Applied in `v1.0.2`

1. **Selected Working Creative Direction:**
   - Recorded **Ethiopian Warmth, Reinterpreted** working tokens: `#E9DDC9` (warm ivory / natural linen), `#754936` (coffee brown), `#BD805D` (muted terracotta), plus warm cream, natural beige, and restrained charcoal neutrals; editorial serif display headings + clean understated sans-serif body.
   - Explicitly noted these are **working design tokens**, not official final brand colors (awaiting real logo/guidelines `INFO-02`).
   - Noted athletic heritage as a subtle future storytelling influence only—no unverified claims.
2. **Stitch Execution Protocol Added:**
   - Documented 8-step protocol (one continuous project, hero as source of truth, one section/screen at a time, approve before continuing, no regeneration of approved sections, shared design system, archive approved screenshots, replaceable placeholders).
3. **Updated 9-Section Homepage Sequence:**
   - Replaced competing `1A`/`1B`/`1C` prompts with sequential continuation prompts (`HP-01` reference check, preserved Section 2 Hero & Section 3 Philosophy, new prompts `HP-04` through `HP-09`).
   - Explicitly reconciled `v1.0.1` **Facilities & Services** into **Section 6: The Amadu Experience** (showing verified facilities/services only; no invented feature grid).
4. **Updated Prompts 2–7:**
   - Public screens (`Prompts 2–4`) inherit **Ethiopian Warmth, Reinterpreted** and reuse the approved Header/Footer.
   - Internal screens (`Prompts 5–7`: Staff Login/403, Reception, Admin) explicitly use a **neutral, high-legibility operational design system** with restrained semantic status badges (not marketing aesthetics).
   - Preserved **100%** of functional requirements, routes, role boundaries, display-only menu constraints, testimonial/gallery permission gates, QR requirements, and room-category vs. physical-room inventory distinction.
5. **Version & Index Alignment:**
   - Preserved Document ID `DOC-UX-007`, bumped version to `1.0.2`, date `2026-12-25`, and added inline changelog.
   - Updated [README.md](../../README.md) documentation index to link this changelog.

---

## 3. Noted Cross-Document Alignment Observations (Not Rewritten Per Scope Boundary)

Because this task strictly limited edits to `STITCH_PROMPT_PACK.md`, its changelog, and the index link:
- [UX_DESIGN_BRIEF.md](../08-ux-design/UX_DESIGN_BRIEF.md) §4 and [DESIGN_SYSTEM_PLAN.md](../08-ux-design/DESIGN_SYSTEM_PLAN.md) §2 still list the 3 prior exploration directions (`Highland Jade`, `Coffee Terracotta`, `Highland Olive`) from `v1.0.1`. They should be aligned during the next general UX documentation update once the client supplies the official logo (`INFO-02`).
- [UX_OPEN_QUESTIONS.md](../08-ux-design/UX_OPEN_QUESTIONS.md) `UXQ-02` can be marked resolved (*Direction B selected*) once confirmed alongside `UXQ-01` (logo).

---

## 4. Final Consistency Audit Verification (`2026-12-25`, Version Unchanged: `1.0.2`)

Programmatic audit of [STITCH_PROMPT_PACK.md](../08-ux-design/STITCH_PROMPT_PACK.md) confirmed:

| Check | Result | Evidence |
| :--- | :---: | :--- |
| Direction B is the sole active public-facing design direction | **PASS** | `0` active mentions of `Highland Jade`, `Coffee Terracotta`, `Highland Olive`, `#1F4A42`, `#8E4B35`, or `#4E5B3E` |
| Prompts `1A`, `1B`, `1C` excluded from active execution flow | **PASS** | Present only in historical `v1.0.1` changelog line (`L371`) |
| Working tokens (`#E9DDC9`, `#754936`, `#BD805D`) uniform across public prompts | **PASS** | Identical across `HP-01`, `HP-04`–`HP-09`, and `Prompts 2–4`; marked working tokens, not official brand guidelines |
| No outdated palette blocks in `HP-05` or `HP-07` | **PASS** | Both use exclusively `#E9DDC9`, `#754936`, `#BD805D` + supporting neutrals |
| No duplicate or obsolete 8-section homepage instructions | **PASS** | Single 9-section sequence (`HP-01` → Section 2 Hero → Section 3 Philosophy → `HP-04`–`HP-09`) |
| Routes verified against baseline (`/` vs `/facilities`) | **PASS** | `/facilities` is confirmed by `SCR-PUB-05` (`SCREEN_INVENTORY.md`), `INFORMATION_ARCHITECTURE.md`, and `FRONTEND_ARCHITECTURE.md` (`FR-003`) |
| No unverified `COP32` marketing claims in active copy | **PASS** | `0` occurrences of `COP32` in active prompts |
| Prompts 2–7 preserve all V1 functional requirements & role boundaries | **PASS** | Booking approval flow, no online payments, display-only menus, QR URLs, permission gates, RBAC, and inventory reconciliation intact |
| No application code, packages, or database changes | **PASS** | `35` total files, `0` non-Markdown files |
