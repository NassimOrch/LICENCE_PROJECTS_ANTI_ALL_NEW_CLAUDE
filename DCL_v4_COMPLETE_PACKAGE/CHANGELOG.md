# Changelog / Journal des versions

## 2026-12-24 — v0.1 research package

### Stage 00 — Project initialization
- Created a clean DCL project directory and three separate workspace folders A, B and C.
- Recorded the user's direct mechanism as non-negotiable research scope: suspicion-triggered, graduated, enterprise-specific license switching; provisional paid/freeze; enterprise carries contractual rebuttal burden.
- Created initial Stage 00 snapshots for all three workspaces.

### Stage 01 — Research and model definition
- Compared permissive, copyleft and source-available licenses.
- Reviewed OSI/Open Source Definition as a particular licensing definition, not a universal standard of economic justice.
- Examined GPLv3 termination/reinstatement, AGPL network provision, BSL fixed change date, Elastic fixed use restriction and Commons Clause sales restriction.
- Added EU competition, GDPR, AI Act and Data Act scope notes.
- Created seven indicator families, source reliability classes, freshness/recurrence model, thresholds and provisional state consequences.
- Created Stage 01 snapshots for A/B/C.

### Stage 02 — Dynamic function prototype
- Implemented `engine/dcl.py`, JSON policy and offline HTML simulator.
- Implemented six states: FREE (zero score only), LIGHT_RESTRICTION (any positive low score), MEDIUM_RESTRICTION, STRONG_RESTRICTION, PROVISIONAL_PAID and FROZEN.
- Implemented accepted rebuttal removal and non-response signal.
- Wrote twelve automated unit tests; all pass.
- Created formula-driven workbook and Stage 02 snapshots for A/B/C.

### Stage 03 — Bilingual publication and QA
- Produced full French and English research reports, draft license texts and function specifications.
- Produced bilingual editorial design system.
- Rendered Word/PDF outputs, corrected A4 page geometry, removed duplicate automatic section numbering and replaced poorly rendered table blocks with clear labelled editorial records; the workbook remains the matrix/simulation format.
- Rebuilt the workbook's active Fee Schedule sheet; archived the imported legacy sheet under `Legacy Fee Schedule (do not use)`.
- Corrected policy hash threshold metadata; published DCL policy SHA-256.
- Ran final automated test suite (12/12 passed), workbook formula-error scan (0 matches) and visual checks of representative PDF pages and workbook dashboard/scenario/fee schedule.
- Updated all three workspaces and generated final Stage 03 backup archives.

## Caveat

This release is a research draft and reference prototype. It is not a legally validated, empirically calibrated or production-deployed license system. The fee schedule is incomplete by design and the paid state must not be activated in production until all commercial and escrow terms are fixed and reviewed.

- Refined the first tier so every positive suspicion score triggers a light restriction; zero alone remains free. Added STRONG_RESTRICTION between medium restriction and provisional paid.

- Refined tier semantics: exactly zero remains free; any positive suspicion starts a light restriction; added a strong-restriction tier before provisional paid and freeze.

### Stage 03 release correction — DCL-POLICY-0.1.1
- Locked the state boundary to the requested rule: only an exact score of zero is FREE; every active positive suspicion triggers at least LIGHT_RESTRICTION.
- Added a minimum positive display floor of 0.01 so rounding and floating-point underflow cannot restore FREE while a non-rebutted indicator remains active.
- Added a dedicated underflow regression test; the final suite now passes 12/12.
- Updated the JSON policy, Python engine, offline HTML simulator, Excel formula and bilingual license schedules to the same policy version/hash.
- Rebuilt A4 Word/PDF exports and all three workspace snapshots from the same final release payload.
