# OPEN SOURCE → OPEN COMMONS → DYNAMIC COMMONS
# README GLOBAL / GLOBAL PROJECT README

**MASTER ARCHIVE OF THE FOUR RESEARCH AND DESIGN ARCHIVES**  

**Index général des quatre archives de recherche et de conception**

**Reference date / Date de référence:** December 24, 2026 / 24 décembre 2026

**Languages / Langues:** English / Français

**Overall status / Statut global:** Research, prototypes, and draft licenses — no legal validation or real-world testing is claimed.  
Recherche, prototypes et projets de licence — aucune validation juridique ni expérimentation sur le terrain n’est revendiquée.

**Repository license / Licence du dépôt:** [Dynamic Commons License v0.1](LICENSE), with all repository files covered by [DCL-NOTICE](DCL-NOTICE.md). This is an experimental, conditional source-available license, not an OSI-approved Open Source license. Third-party components remain subject to their own notices and licenses.

**Licence du dépôt :** [Dynamic Commons License v0.1](LICENSE), tous les fichiers du dépôt étant couverts par [DCL-NOTICE](DCL-NOTICE.md). Il s’agit d’une licence expérimentale conditionnelle de type source-available, et non d’une licence Open Source approuvée par l’OSI. Les composants tiers restent soumis à leurs propres licences et notices.

---

# PART I — ENGLISH GLOBAL GUIDE

## 1. Purpose of this master README

This file is the common entry point for the following four archives:

1. `LSPR1M_Complete_Package.zip`
2. `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip`
3. `Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip`
4. `DCL_v4_COMPLETE_PACKAGE.zip`

It explains their context, development order, research questions, changing conclusions, deliverables, file trees, prototypes, quality checks and remaining limitations.

**These are not four releases of one already-stable software product.** They are four intellectual and documentary iterations in a research process that moved from a revenue-threshold license proposal, to a broad open-source resilience study, to an ecosystem-resilience function, and finally to a dynamic license whose permissions for an enterprise change according to a graduated suspicion score.

The `v4` label in `DCL_v4_COMPLETE_PACKAGE.zip` identifies the fourth major project iteration. **It does not mean that the legal text is License Version 4.0.** The draft license is `DCL v0.1`; its calculation policy is `DCL-POLICY-0.1.1`.

## 2. Archive inventory

| Archive | Role in the research | Main contents | ZIP file entries | Approx. compressed size |
|---|---|---|---:|---:|
| `LSPR1M_Complete_Package.zip` | Initial revenue-threshold hypothesis | Study, LSPR-1M draft, comparison workbook, design charter | 13 | 0.54 MB |
| `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip` | Re-examination of the underlying problem | Strategic report, decision note, anti-capture governance blueprint, workbook, sources and QA | 28 | 3.3 MB |
| `Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip` | Ecosystem-resilience function exploration (OCRF) | FR/EN reports, specifications, Python engine, XLSX simulator, workspaces and snapshots | 292 | 26 MB |
| `DCL_v4_COMPLETE_PACKAGE.zip` | Dynamic suspicion-based license formalization | FR/EN reports, FR/EN license drafts, specifications, engine, HTML/XLSX simulators, policy and QA | 43 | 0.86 MB |

File counts refer to file entries in the inspected archives on 24 December 2026. Compressed sizes are approximate.

## 3. Shared context and research problem

An open project can provide an enterprise with code, contributions, tools, libraries, formats and an ecosystem. The enterprise may then become commercially successful. The problem is not success itself; it is whether collective dependence can be converted into exclusionary control: user lock-in, incompatibility, access restrictions, governance capture, obstruction of forks, control over community assets or asymmetric value extraction.

The ship metaphor became a guiding idea: the open ecosystem is the sea, and enterprises are ships that may grow and prosper. The risk is not size by itself. The risk is that an enterprise fills its hold with dependencies and barriers until the commons becomes less free, less portable or less viable for everyone else.

The research question consequently became more specific: **can an enterprise's free-use authorization depend on its conduct, and can that authorization change automatically as suspicion indicators appear or are rebutted?** This is the central question of DCL v0.1. Earlier packages document the hypotheses and models that led to it.

## 4. Development chronology

> This chronology describes the logical order of the research iterations and project stages. All four archive families carry the reference date 24 December 2026; changelogs and snapshots preserve milestone order, but they are not a second-by-second timestamped audit trail.

### Iteration 1 — LSPR-1M: the initial revenue-threshold hypothesis

**Archive:** `LSPR1M_Complete_Package.zip`  
**Internal folder:** `LSPR1M_Project/`  
**Question:** can a license allow free commercial use below a revenue threshold and require a separate commercial license above it?

The USD 1 million threshold was an initial proposal, not a research finding. The report treated it as a hypothesis to compare with alternatives and to test against corporate groups, startups, subsidiaries and avoidance risks.

**Conclusion:** a revenue-based restriction may be a commercial contract mechanism, but it should not be presented as a recognized Open Source license without addressing user-discrimination requirements. No evidence established USD 1 million as the optimal threshold. The initial study therefore did not endorse that amount as an economic truth.

**Contribution:** framing of economic capture, initial legal/commercial analysis, a threshold-license draft, a comparison workbook and the collection's editorial identity.

### Iteration 2 — Open Source Resilience v2.0: start from the problem, not the threshold

**Archive:** `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip`  
**Internal folder:** `Open_Source_Resilience_Study_v2/`  
**Question:** what combination of licenses, governance and market mechanisms best reduces capture without assuming that a financial threshold is the right answer?

This iteration removes USD 1 million as a premise. It compares permissive licenses, copyleft, source-available models, independent governance, trademarks, portability, maintainer funding and competition-law limits.

**Conclusion:** no license or revenue threshold can prevent monopoly by itself. The report recommends a layered resilience architecture, choosing licenses per component (for example Apache-2.0, GPL-3.0, AGPL-3.0 or MPL-2.0 depending on the use case), and adding governance, interoperability, funding and forkability. This is a risk-reduction framework, not a proven guarantee against monopoly.

**Contribution:** broader license and market study, decision note, anti-capture governance blueprint, editorial design system and decision matrix.

### Iteration 3 — Open Commons Resilience v3.0: explore a public ecosystem-resilience function

**Archive:** `Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip`  
**Internal folder:** `Open_Commons_Resilience_v3/`  
**Prototype:** Open Commons Resilience Function (OCRF)  
**Question:** can a public, deterministic and auditable function track license compliance, commons capture and potentially anticompetitive conduct?

This iteration explored three separate tracks:

- **LCE — License Compliance Engine:** license obligations and recipient-specific compliance status;
- **CRE — Commons Resilience Engine:** project continuity, concentration of keys and repositories, portability, forks and dependencies;
- **MCR — Market Conduct Review:** indicators referred to human competition-law review.

**Important historical clarification:** OCRF v3 did not implement the suspicion-score-based automatic switch from free authorization to paid or frozen status for a specific enterprise. It separated the three issues into distinct tracks. This was a more cautious resilience exploration, but it did not yet implement the exact mechanism later reaffirmed by the user. This divergence is preserved here rather than hidden.

**Conclusion:** a function cannot honestly be called inviolable: its inputs, identities, keys, sources, upgrades and governance can be captured. The proposed target was a verifiable, versioned, signed and contestable function. The documented OCRF v3 prototype passed nine automated tests.

**Contribution:** bilingual reports, decision briefs, function specifications, design systems, Python OCRF engine, XLSX simulator, three workspaces, progress snapshots and extensive visual QA renders.

### Iteration 4 — Dynamic Commons License v0.1: formalize the exact switching mechanism

**Archive:** `DCL_v4_COMPLETE_PACKAGE.zip`  
**Project:** Dynamic Commons License (DCL)  
**Policy:** `DCL-POLICY-0.1.1`  
**Question:** can a public function calculate a suspicion level and automatically change an enterprise's authorization from free use to graduated restrictions, then provisional paid status or freeze, requiring the enterprise to rebut the indicators to regain free use?

This iteration makes the dynamic switching mechanism the central subject. It does not silently replace that mechanism with ordinary auditing, a foundation, a conventional compliance process or competition law alone.

**Provisional conclusion:** DCL v0.1 specifies a conditional state-based license. The score is a provisional contractual trigger, not a finding of guilt. The model, weights, thresholds and procedures remain experimental and require legal review, calibration and a real pilot.

**Contribution:** full French and English reports, French and English draft licenses, function specifications, Python engine, offline HTML simulator, XLSX workbook, versioned JSON policy, hash manifest, automated tests and QA reports.

## 5. Comparison of the four iterations

| Dimension | LSPR-1M | Open Source Resilience v2 | Open Commons Resilience v3 / OCRF | DCL v4 / DCL v0.1 |
|---|---|---|---|---|
| Main subject | Commercial restriction above a revenue threshold | Overall resilience of open software | Ecosystem-resilience function and review | Dynamic change of an enterprise's permissions |
| Trigger | Proposed revenue threshold | Architecture and governance measures | Separate compliance, resilience or market indicators | Evolving suspicion score |
| License effect | Commercial license above the proposed threshold | No universal automatic switch proposed | No OCRF suspicion-score-based paid switch | Graduated restrictions, provisional paid or freeze |
| Enterprise-specific | Primarily economic category | No single switching mechanism | Separate tracks | Yes, for the scored enterprise/group |
| Response burden | Revenue definitions and declarations | Audit and governance recommendations | Track-specific procedures | Contractual rebuttal burden for indicators |
| Software prototype | Scenario workbook | Decision matrix | OCRF Python + XLSX | DCL Python + HTML + XLSX |
| Status | Analyzed hypothesis | Strategic recommendation | Resilience prototype | Experimental dynamic license draft |

## 6. Archive contents and file trees

### 6.1 `LSPR1M_Complete_Package.zip`

**Internal root:** `LSPR1M_Project/`  
**Nature:** compact initial research dossier.  
**ZIP contents:** 13 files.

```text
LSPR1M_Complete_Package.zip
└── LSPR1M_Project/
    ├── README.md
    ├── CHANGELOG.md
    ├── build_report.py
    ├── build_design_guide.py
    ├── sources/registre_sources.md
    └── deliverables/
        ├── Charte_Graphique_Editoriale_LSPR1M_v1.0.pdf
        ├── Charte_Graphique_Editoriale_LSPR1M_v1.0.docx
        ├── Etude_Licence_Seuil_1M_USD_v1.0.pdf
        ├── Etude_Licence_Seuil_1M_USD_v1.0.docx
        ├── Projet_Licence_LSPR-1M_v0.1_FR.pdf
        ├── Projet_Licence_LSPR-1M_v0.1_FR.docx
        ├── Projet_Licence_LSPR-1M_v0.1_FR.md
        └── Comparatif_Licences_Scenarios_LSPR1M.xlsx
```

**Start here:** `LSPR1M_Project/README.md`, then the study PDF and comparison workbook.

**Deliverable roles:** the report evaluates the threshold idea; the LSPR-1M v0.1 text is a discussion draft, not a validated license; the workbook compares licenses and scenarios; the design charter defines the editorial identity; the source register records research references.

**Package limit:** this complete ZIP does not include the three LSPR workspace backup archives. Those were delivered separately and are not inside `LSPR1M_Project/` in this package.

### 6.2 `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip`

**Internal root:** `Open_Source_Resilience_Study_v2/`  
**Nature:** strategic study rebuilt from the underlying problem.  
**ZIP contents:** 28 files.

```text
Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip
└── Open_Source_Resilience_Study_v2/
    ├── README.md
    ├── CHANGELOG.md
    ├── MANIFEST_SHA256.md
    ├── build_documents.py
    ├── deliverables/
    │   ├── Rapport_Open_Source_Resilience_v2.0.pdf/.docx/.md
    │   ├── Note_de_decision_v2.0.pdf/.docx/.md
    │   ├── Blueprint_Gouvernance_Anti_Capture_v2.0.pdf/.docx/.md
    │   ├── Design_System_Open_Source_Resilience_v2.0.pdf/.docx/.md
    │   └── Matrice_Decision_Open_Source_Resilience_v2.0.xlsx
    ├── research/verified_evidence.md
    ├── analysis/decision_logic.md
    ├── design/
    │   ├── Design_System_Open_Source_Resilience_v2.0.md
    │   └── reference_style.docx
    └── qa/deliverable_contacts/ (visual QA contact sheets)
```

**Start here:** `README.md`, then the main report PDF, decision note and decision matrix.

**Deliverable roles:** the report compares options and recommends an architecture; the note summarizes decisions; the blueprint addresses anti-capture governance; the design system defines editorial rules; the matrix supports comparisons and scenarios; `verified_evidence.md` and `decision_logic.md` document the evidence and decision logic; `qa/` contains visual review previews.

**Package limit:** v2 A/B/C workspace backup archives were emitted separately and are not embedded in this 28-file complete ZIP.

### 6.3 `Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip`

**Internal root:** `Open_Commons_Resilience_v3/`  
**Nature:** bilingual study and OCRF prototype.  
**ZIP contents:** 292 file entries, including PNG previews, QA renders, snapshots and workspace copies. The larger size mainly reflects retained visual QA and history, not just reading deliverables.

```text
Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip
└── Open_Commons_Resilience_v3/
    ├── README_FR_EN.md
    ├── PROJECT_CHARTER.md
    ├── CHANGELOG.md
    ├── IMPLEMENTATION_STATUS_FR_EN.md
    ├── MANIFEST_SHA256.md
    ├── build_documents.py
    ├── build_design_en.py
    ├── stages/
    │   ├── STAGE_00_CHARTER.md
    │   ├── STAGE_01_RESEARCH.md
    │   ├── STAGE_02_FUNCTION_PROTOTYPE.md
    │   ├── STAGE_03_FINAL_QA.md
    │   └── stage02_workspace_A/ ... stage02_workspace_C/
    ├── deliverables/
    │   ├── Rapport_Open_Commons_Resilience_FR_v3.0.pdf/.docx
    │   ├── Report_Open_Commons_Resilience_EN_v3.0.pdf/.docx
    │   ├── Note_Decision_OCRF_FR_v3.0.pdf/.docx
    │   ├── Decision_Brief_OCRF_EN_v3.0.pdf/.docx
    │   ├── Specification_OCRF_FR_v3.0.pdf/.docx
    │   ├── Specification_OCRF_EN_v3.0.pdf/.docx
    │   ├── Design_System_Open_Commons_Resilience_v3.0.pdf/.docx
    │   ├── Design_System_Open_Commons_Resilience_EN_v3.0.pdf/.docx
    │   └── OCRF_Dynamic_Resilience_Simulator_v3.0.xlsx
    ├── engine/
    │   ├── ocrf.py
    │   ├── policy/ocrf_policy_v0.1.0.json
    │   ├── example_snapshot.json
    │   ├── README_FR_EN.md
    │   └── tests/test_ocrf.py
    ├── research/SOURCE_REGISTER.md
    ├── workspaces/
    │   ├── A_PRIMARY/
    │   ├── B_MIRROR/
    │   └── C_ARCHIVE/
    ├── backups/progress/ (Stage 00, 01 and 02 snapshots for A/B/C)
    └── qa/ (PDF/DOCX renders, contact sheets and simulator previews)
```

**Start here:** `README_FR_EN.md`, `stages/STAGE_00_CHARTER.md`, `stages/STAGE_01_RESEARCH.md`, and the French/English reports.

**Workspace roles:** `A_PRIMARY`, `B_MIRROR` and `C_ARCHIVE` contain the corresponding working copies. `backups/progress/` holds earlier stage snapshots. `stage02_workspace_A/B/C` are working copies associated with the Stage 02 prototype.

**Package limit:** OCRF is not DCL. It does not switch an enterprise's license from free to paid or frozen on a suspicion score. It separates LCE, CRE and MCR tracks. It is an important intermediate exploration, but not the DCL v4 mechanism.

### 6.4 `DCL_v4_COMPLETE_PACKAGE.zip`

**Internal structure:** project files at ZIP root, without one enclosing project folder.  
**Nature:** bilingual dynamic-license proposal and suspicion-function prototype.  
**ZIP contents:** 43 files.

```text
DCL_v4_COMPLETE_PACKAGE.zip
├── README_FR_EN.md
├── PROJECT_CHARTER_FR_EN.md
├── CHANGELOG.md
├── IMPLEMENTATION_STATUS_FR_EN.md
├── MANIFEST_SHA256.md
├── build_docs.py
├── make_reference_doc.py
├── reference.docx
├── deliverables/
│   ├── Rapport_DCL_FR_v0.1.pdf/.docx
│   ├── Report_DCL_EN_v0.1.pdf/.docx
│   ├── DCL_License_Draft_FR_v0.1.pdf/.docx/.md
│   ├── DCL_License_Draft_EN_v0.1.pdf/.docx/.md
│   ├── Specification_Fonction_DCL_FR_v0.1.pdf/.docx/.md
│   ├── DCL_Function_Spec_EN_v0.1.pdf/.docx/.md
│   ├── Design_System_DCL_FR_EN_v0.1.pdf/.docx/.md
│   └── DCL_Risk_State_Simulator_v0.1.xlsx
├── engine/
│   ├── dcl.py
│   ├── dcl_simulator.html
│   ├── README_FR_EN.md
│   ├── DCL_RELEASE_MANIFEST.json
│   ├── policy/dcl_policy_v0.1.1.json
│   └── tests/test_dcl.py
├── research/
│   ├── RESEARCH_BASELINE_FR_EN.md
│   ├── Rapport_DCL_FR_v0.1.md
│   └── Report_DCL_EN_v0.1.md
├── sources/SOURCE_REGISTER_FR_EN.md
└── qa/release/
    ├── FINAL_QUALITY_REPORT_FR_EN.md
    ├── PDF_A4_CHECK.txt
    ├── UNIT_TESTS.txt
    ├── XLSX_ARCHIVE_CHECK.txt
    └── DCL_RELEASE_MANIFEST.json
```

**Start here:** `README_FR_EN.md`, `PROJECT_CHARTER_FR_EN.md`, both main reports, both license drafts and `engine/README_FR_EN.md`.

**DCL v0.1.1 reference states:**

| Score | State | Reference effect |
|---:|---|---|
| Exactly 0 | `FREE` | Free use |
| > 0 to < 20 | `LIGHT_RESTRICTION` | Light restriction for any positive suspicion |
| 20 to < 40 | `MEDIUM_RESTRICTION` | Medium restriction |
| 40 to < 60 | `STRONG_RESTRICTION` | Strong restriction |
| 60 to < 80 | `PROVISIONAL_PAID` | Provisional paid authorization |
| 80 to 100 | `FROZEN` | Freeze of future covered acts by the targeted enterprise |

The policy contains seven indicator families with provisional weights: enclosure/lock-in (22), anti-fork/compatibility obstruction (18), asymmetric extraction (16), governance capture (14), retaliation/exclusion (12), transparency obstruction (10), and systemic dependency (8). Source reliability, freshness (180-day half-life), recurrence and impact modify the signal. Company size, revenue and success are not direct inputs. One unverified allegation alone cannot trigger paid or frozen status. An accepted rebuttal removes the relevant indicator; failure to respond within the contractual period adds a separate transparency-obstruction signal.

**Package limit:** DCL v0.1 and policy DCL-POLICY-0.1.1 are experimental. A complete commercial tariff, financial escrow, refunds, real corporate-group identity registry, multi-party signatures, deployed append-only public log, independent oracle service and production integrations are not implemented. Final A/B/C workspaces and progressive snapshots were delivered as separate companion archives, not inside the 43-file Complete Package; see Section 10.

## 7. What actually changed between OCRF v3 and DCL v4

These two prototypes must not be merged under one name:

- **OCRF v3** is a three-track ecosystem-resilience engine. It classifies signals, triggers reviews or continuity measures, and does not let an algorithm alone make a monopoly finding or terminate copyright rights. It does not grant an enterprise paid or frozen status based on a suspicion score.
- **DCL v4** was built specifically to formalize that switching mechanism. The suspicion score is the contractual trigger; states are graduated; the transition to `PROVISIONAL_PAID` or `FROZEN` is designed not to wait for a final legal judgment; the enterprise bears a contractual rebuttal burden to regain free use.

DCL does not eliminate the difficulties identified in OCRF. It carries them forward as limitations, safeguards and implementation work: source quality, identity errors, false positives, strategic reporting, capture of the function, downstream rights, privacy, competition law, proportionality and jurisdictional enforcement.

## 8. Legal, conceptual and technical distinctions

1. **Open Source and economic justice are not synonyms.** OSI criteria define a license category; they are not, by themselves, a complete theory of economic justice. Conversely, a conditional license can be a commercial or contractual choice without being a recognized Open Source license.
2. **Contractual suspicion is not judicial proof.** DCL provides provisional contractual consequences before a final finding. The score is not proof of antitrust infringement or a legal verdict of guilt.
3. **A contractual rebuttal burden does not rewrite public law.** An enterprise may have to provide evidence to retain free authorization, but a license cannot change mandatory evidentiary burdens that apply to a public authority or court.
4. **Paid status must be fully specified before deployment.** A calculation base, tariff, possible caps, effective date, escrow, refunds and audit rules are required. The current version is not ready to receive payments.
5. **A freeze does not erase distributed copies.** It concerns future covered acts by the identified enterprise, within the applicable text and law. It does not automatically erase independent downstream recipients' rights.
6. **A hash is not inviolability.** SHA-256 detects a change if the reference digest is retained independently. It does not prove indicator truth, protect a signing key by itself or replace a multi-party public log.
7. **A software test does not validate the social model.** Tests verify that code applies configured rules; they do not establish that weights are fair, the score predicts abuse, or the license is enforceable in every jurisdiction.

## 9. Shared editorial identity

The project iterations use the same institutional editorial direction, adapted slightly to content:

| Color | HEX | Role |
|---|---|---|
| Midnight Navy | `#12243A` | Structure, expertise, headings |
| Digital Teal | `#0B817B` | Institutional accent and structural cues |
| Soft Mint | `#E3F1EE` | Explanatory and secondary surfaces |
| Alert Coral | `#D96557` | Alerts and critical items |
| Signal Amber | `#E9B75C` | Caution and review states |
| Paper White | `#F5F6F7` | Main background and reading comfort |

Deliverables use an A4 editorial format, generous margins, restrained typographic hierarchy, reusable components and functional rather than decorative callouts. OCRF and DCL documents are provided in French and English.

## 10. Backups, workspaces and history

The `*_COMPLETE_PACKAGE.zip` files are the main deliverable packages. Workspace and progress archives are separate companions, except where some snapshots are already embedded in v3.

### LSPR-1M

`LSPR1M_Backup_WORKSPACE_A_PRIMARY.zip`, `...B_MIRROR.zip` and `...C_ARCHIVE.zip` were delivered separately. They are not inside `LSPR1M_Complete_Package.zip`.

### Open Source Resilience v2

A/B/C workspace archives and Stage 00/01 snapshots were delivered separately. They are not inside `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip`.

### Open Commons Resilience v3

The Complete Package includes `workspaces/A_PRIMARY`, `B_MIRROR`, `C_ARCHIVE` and `backups/progress/` snapshots for the documented stages. Separate workspace archives and a progress-history package were also delivered.

### DCL v4

Separate final archives `DCL_v4_FINAL_WORKSPACE_A_PRIMARY.zip`, `DCL_v4_FINAL_WORKSPACE_B_MIRROR.zip` and `DCL_v4_FINAL_WORKSPACE_C_ARCHIVE.zip`, plus `DCL_v4_PROGRESS_HISTORY.zip`, were delivered. Stage 00, 01, 02 and 03 snapshots were retained.

**Shared caveat:** separate workspace directories and archives inside the same storage environment are not geographically or administratively independent backups. For genuine resilience, move one copy to a user-controlled repository, another to an independent remote storage provider, and keep one offline copy.

## 11. Validation and verification status

### Archive checks

The four complete archives named in this README were tested with `unzip -t` on 24 December 2026. No ZIP integrity error was detected. SHA-256 hashes are provided to identify the exact copies inspected.

| Archive | SHA-256 |
|---|---|
| `DCL_v4_COMPLETE_PACKAGE.zip` | `f7e16d1de7fbdf024c109307294765c9e342b0e0abae544e3363bf810425fdd2` |
| `LSPR1M_Complete_Package.zip` | `c29ce588a85e998170543a9c74738999e7bfa92bbf03fb18845be241847ebc87` |
| `Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip` | `459d858e67819fb9f27d373ec1219f7e843e285a0849ef01b0fef8c6b1037265` |
| `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip` | `c60ba6a0f0fa7a0c1eb02e37a2fb29ded672f366efaf80fadd49be1c94306062` |

These hashes identify the exact archive bytes inspected. Repacking or modifying an archive may change its digest.

### Project-specific checks reported in the packages

- **LSPR-1M:** PDF/DOCX renders were checked; comparison workbook and documents are included. No field pilot or proven optimal threshold.
- **v2:** PDF/DOCX renders and tables were inspected; SHA-256 manifest included. Workbook scenarios are hypothetical, not empirically calibrated values.
- **OCRF v3:** nine automated tests are reported for that version; workbook and visual renders were checked. No production service or real-world pilot.
- **DCL v0.1.1:** twelve automated tests are reported; common XLSX formula errors were scanned and not found in the final check; A4 PDFs were checked; the engine, policy, simulator and workbook are recorded in the release manifest.

### What has not been proven

None of the four archives provides empirical proof that the model prevents monopolies in the real world. No multi-enterprise field pilot, measured false-positive rate, validating court decision, definitive local legal opinion or independent calibration of the weights is claimed. DCL is not ready for legal or commercial deployment without further work.

## 12. How to use the packages

### Recommended reading path

1. Read this global README to understand the chronology.
2. Read the internal README of the selected archive.
3. Read that iteration's main report.
4. Read the decision note, governance blueprint or function specification relevant to the question.
5. Inspect the workbook for numerical assumptions and scenarios.
6. Check primary sources under `sources/` or `research/`.
7. For DCL, read the draft license and function specification before running the engine.

### Running the DCL prototype

Prerequisite: Python 3. From the extracted DCL `engine/` directory:

```bash
python -m unittest discover -s tests -v
```

Open `engine/dcl_simulator.html` in a modern browser to use the offline simulator. Depending on the environment, some workbook features require Excel or another application compatible with XLSX formulas.

**Do not connect this prototype to payment processing, a live code repository or an actual rights-revocation mechanism.** It is a reference engine and demonstration, not an operational licensing authority.

## 13. Research and development priorities after DCL v0.1.1

1. **Historical calibration:** reconstruct documented, anonymized cases and measure false positives, false negatives, source bias and freshness effects.
2. **Adversarial red-team:** test coordinated reports, multi-subsidiary enterprises, outsourcing, fake mirrors, captured governance, misleading evidence and key attacks.
3. **Enterprise identity:** define enterprise groups, control, subsidiaries, joint ventures and changes of control without arbitrarily penalizing independent entities.
4. **Tariff and escrow:** define the base, amount, caps, period, refunds, appeals and audits before enabling paid status.
5. **Freeze and downstream rights:** define exactly which future covered acts are frozen, how independent recipients are protected, and which copies or forks remain authorized.
6. **Cryptographic governance:** multi-party signatures, append-only publication, policy version control, recovery keys, fork procedure and engine availability.
7. **Data and privacy:** minimization, retention, correction, evidence access, trade-secret protection and reporting-publication rules.
8. **Multi-jurisdiction legal review:** intellectual property, contract law, competition, data protection, commercial law and mandatory statutory rules.
9. **External pilot:** maintainers, small businesses, large enterprises, independent experts and user representatives; publish methodology and results.

## 14. Glossary

- **Open Source / OSD:** license category defined by the Open Source Definition; not synonymous with every publication of source code.
- **OSI:** Open Source Initiative, the organization maintaining the Open Source Definition and administering approval of licenses that meet its criteria.
- **Source-available:** source code can be inspected under terms that may be more restrictive than a recognized Open Source license.
- **Copyleft:** license mechanism requiring certain reciprocal obligations on redistribution or, for AGPL, certain network uses.
- **LSPR-1M:** initial hypothesis for a license whose free-use rights depend on a revenue threshold.
- **OCRF:** Open Commons Resilience Function, the v3 prototype divided into LCE, CRE and MCR.
- **DCL:** Dynamic Commons License, a proposed license whose authorization for an enterprise changes according to a graduated suspicion score.
- **Suspicion score:** contractual score calculated from documented and versioned indicators; not judicial proof or an official competition finding.
- **Rebuttal burden:** proposed contractual obligation for the enterprise to provide evidence responding to indicators to regain a less restrictive or free state; it does not automatically change legal evidentiary burdens in public proceedings.
- **Provisional paid:** DCL state not ready for practical activation until tariff, escrow, refund and audit provisions are fully defined.
- **Freeze:** prospective restriction on covered acts by the targeted enterprise under the applicable text and law; not technical deletion of all previously distributed copies.

## 15. Overall status

The four archives document an evolving research and design process. The latest proposal is DCL v0.1 with policy DCL-POLICY-0.1.1. It formalizes the requested suspicion-based dynamic switching mechanism, but remains experimental.

**None of the versions should be represented as a legally validated license, a proven monopoly-prevention solution or an inviolable revocation system.** The next step is independent empirical and legal validation, while preserving the actual history of all four iterations.

---

## Archive verification note / Note de vérification des archives

This master README describes the four ZIP files by the exact filenames and SHA-256 digests listed above. If any archive is replaced, updated or recompressed, regenerate the hashes and review the file tree before reusing this README. / Ce README maître décrit les quatre ZIP selon leurs noms exacts et les empreintes SHA-256 indiquées ci-dessus. Si une archive est remplacée, mise à jour ou recompressée, recalculer les empreintes et vérifier l'arbre de fichiers avant de réutiliser ce README.

---

# PARTIE I — GUIDE EN FRANÇAIS

## 1. Objet de ce README global

Ce fichier est le point d'entrée commun aux quatre archives suivantes :

1. `LSPR1M_Complete_Package.zip`
2. `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip`
3. `Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip`
4. `DCL_v4_COMPLETE_PACKAGE.zip`

Il explique leur contexte, leur ordre de développement, les questions auxquelles chaque itération a tenté de répondre, les conclusions qui ont changé, les livrables contenus dans chaque archive, les arbres de fichiers, les prototypes, les contrôles réalisés et les limites qui restent ouvertes.

**Ces quatre archives ne sont pas quatre versions successives d'un même logiciel déjà stabilisé.** Elles constituent quatre étapes intellectuelles et documentaires d'une recherche qui a progressivement déplacé son centre de gravité :

- d'une licence commerciale avec seuil de chiffre d'affaires ;
- vers une étude générale de la résilience de l'Open Source ;
- puis vers une fonction publique de résilience de l'écosystème ;
- enfin vers une licence dynamique qui fait évoluer les droits d'une entreprise selon un score de soupçon gradué.

Le numéro `v4` dans le nom de l'archive DCL désigne la quatrième grande itération du dossier dans cette chronologie. **Il ne signifie pas que le texte juridique est une licence version 4.0.** Le projet de licence est `DCL v0.1` et sa politique de calcul est `DCL-POLICY-0.1.1`.

## 2. Inventaire des quatre archives

| Archive | Rôle dans la recherche | Contenu principal | Fichiers dans le ZIP | Taille compressée approximative |
|---|---|---|---:|---:|
| `LSPR1M_Complete_Package.zip` | Première hypothèse : licence à seuil de revenu | Étude, projet LSPR-1M, comparatif XLSX, charte graphique | 13 | 0,54 Mo |
| `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip` | Reprise indépendante du problème | Rapport stratégique, note de décision, blueprint anti-capture, matrice, sources et QA | 28 | 3,3 Mo |
| `Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip` | Exploration d'une fonction de résilience de l'écosystème (OCRF) | Rapports FR/EN, spécifications, moteur Python, simulateur XLSX, workspaces et snapshots | 292 | 26 Mo |
| `DCL_v4_COMPLETE_PACKAGE.zip` | Formalisation de la licence dynamique à score de soupçon | Rapports FR/EN, textes de licence FR/EN, spécifications, moteur, simulateur HTML/XLSX, politique et QA | 43 | 0,86 Mo |

Les nombres de fichiers correspondent aux entrées de fichiers présentes dans chaque archive inspectée le 24 décembre 2026. Les tailles varient légèrement selon l'outil d'archivage et le système de fichiers.

## 3. Contexte général et problème étudié

Le problème de départ est le suivant : un projet ouvert peut fournir à une entreprise une base technique, des contributions, des outils, des bibliothèques, des formats et un écosystème. Une entreprise peut ensuite réussir commercialement. La question n'est pas de punir sa réussite, mais de comprendre dans quelles conditions elle peut transformer cette dépendance collective en pouvoir de fermeture : verrouillage des utilisateurs, incompatibilité, restrictions d'accès, capture de gouvernance, obstruction aux forks, contrôle d'éléments communautaires ou extraction asymétrique de valeur.

La métaphore du navire a servi de fil directeur : l'écosystème ouvert est la mer ; les entreprises sont des navires qui peuvent grandir et prospérer. Le danger n'est pas leur taille en elle-même, mais le fait qu'elles puissent remplir leurs cales de dépendances et de barrières jusqu'à rendre le commun moins libre, moins portable ou moins viable pour les autres.

Au fil des itérations, la question est devenue plus précise : **peut-on faire dépendre l'autorisation gratuite d'une entreprise de son comportement, et faire évoluer automatiquement cette autorisation à mesure que des indicateurs de soupçon apparaissent ou sont réfutés ?**

Cette question est au cœur de DCL v0.1. Les versions précédentes documentent les hypothèses et les modèles qui ont conduit à cette formulation.

## 4. Chronologie de développement

> La chronologie ci-dessous décrit l'ordre logique des itérations et des stages. Les quatre archives portent la date de référence du 24 décembre 2026 ; les journaux de versions et snapshots permettent de retracer les jalons, mais ne constituent pas un historique horodaté à la seconde.

### Étape 1 — LSPR-1M : l'hypothèse initiale du seuil de revenu

**Archive :** `LSPR1M_Complete_Package.zip`  
**Dossier interne :** `LSPR1M_Project/`  
**Question :** une licence peut-elle autoriser gratuitement l'usage commercial sous un certain chiffre d'affaires et imposer une licence commerciale au-delà ?

Le seuil de 1 million USD était une proposition de départ, pas un résultat d'étude. Le rapport l'a traité comme une hypothèse à confronter à des seuils alternatifs, aux structures de groupes, aux startups, aux filiales et aux risques de contournement.

**Conclusion de cette étape :** une restriction fondée sur le chiffre d'affaires peut être un mécanisme contractuel commercial, mais elle ne doit pas être présentée comme une licence Open Source reconnue sans résoudre le problème de discrimination entre utilisateurs. Aucun élément ne démontrait que 1 M USD était le seuil optimal. La première version ne recommandait donc pas ce montant comme vérité économique.

**Ce que cette étape apporte :** le problème de la captation économique, une première analyse juridique et commerciale, un premier projet de licence à seuil, un classeur comparatif et l'identité éditoriale de la collection.

### Étape 2 — Open Source Resilience v2.0 : repartir du problème plutôt que du seuil

**Archive :** `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip`  
**Dossier interne :** `Open_Source_Resilience_Study_v2/`  
**Question :** quelle combinaison de licences, de gouvernance et de mécanismes de marché réduit le mieux les risques de capture, sans supposer qu'un seuil financier soit nécessairement la bonne réponse ?

Cette itération retire le seuil de 1 M USD du statut de prémisse. Elle compare les licences permissives, le copyleft, les licences source-available, la gouvernance indépendante, les marques, la portabilité, le financement des mainteneurs et les limites du droit de la concurrence.

**Conclusion de cette étape :** aucune licence ni aucun seuil de chiffre d'affaires ne peut empêcher seul un monopole. Le rapport recommande une architecture de résilience multicouche, avec choix de licence par composant (par exemple Apache-2.0, GPL-3.0, AGPL-3.0 ou MPL-2.0 selon le besoin), gouvernance, interopérabilité, financement et capacité de fork. Cette conclusion est un cadre de réduction des risques, pas une garantie prouvée contre les monopoles.

**Ce que cette étape apporte :** une étude de marché et de licences plus large, une note de décision, un blueprint de gouvernance anti-capture, un système éditorial et une matrice de décision.

### Étape 3 — Open Commons Resilience v3.0 : explorer une fonction publique de résilience

**Archive :** `Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip`  
**Dossier interne :** `Open_Commons_Resilience_v3/`  
**Nom du prototype :** Open Commons Resilience Function (OCRF)  
**Question :** une fonction publique, déterministe et auditable peut-elle mesurer les risques de non-conformité, de capture du commun et de conduite anticoncurrentielle ?

Cette itération a construit trois pistes séparées :

- **LCE — License Compliance Engine :** suivi des obligations de licence et des situations de conformité ;
- **CRE — Commons Resilience Engine :** continuité du projet, concentration des clés et des dépôts, portabilité, forks et dépendances ;
- **MCR — Market Conduct Review :** indicateurs à transmettre à une revue humaine du comportement de marché.

**Point historique important :** OCRF v3 a délibérément séparé ces sujets et n'a pas implémenté la bascule automatique de l'autorisation gratuite vers le payant ou le gel à partir d'un score de soupçon propre à une entreprise. Il s'agissait donc d'une exploration de résilience plus prudente, mais elle ne correspondait pas encore au mécanisme exact ensuite réaffirmé par l'utilisateur. Cette divergence est conservée dans l'historique au lieu d'être masquée.

**Conclusion de cette étape :** une fonction ne peut pas être honnêtement qualifiée d'inviolable ; ses données, identités, clés, sources, mises à jour et règles de gouvernance peuvent être capturées. L'objectif proposé était une fonction vérifiable, versionnée, signée et contestable. Le prototype OCRF a neuf tests automatisés dans son état v3.0 documenté.

**Ce que cette étape apporte :** deux rapports complets FR/EN, notes de décision, spécifications fonctionnelles, design systems, moteur Python OCRF, classeur XLSX, workspaces A/B/C, snapshots de progression et nombreuses planches de QA visuelle.

### Étape 4 — Dynamic Commons License v0.1 : formaliser le mécanisme exact de bascule

**Archive :** `DCL_v4_COMPLETE_PACKAGE.zip`  
**Projet :** Dynamic Commons License (DCL)  
**Politique :** `DCL-POLICY-0.1.1`  
**Question :** une fonction publique peut-elle calculer un niveau de soupçon et faire évoluer automatiquement l'autorisation d'une entreprise, de gratuit à restrictions graduées, puis payant provisoire ou gel, l'entreprise devant réfuter les indicateurs pour retrouver le gratuit ?

Cette itération prend le mécanisme dynamique comme objet central, sans le remplacer par un simple audit, une fondation, un mécanisme de conformité ordinaire ou le seul droit de la concurrence.

**Conclusion provisoire :** DCL v0.1 formalise une licence conditionnelle à états. Le score est un déclencheur contractuel provisoire, pas un jugement de culpabilité. Le modèle, les poids, les seuils et les procédures restent expérimentaux et nécessitent validation juridique, calibration et pilote réel.

**Ce que cette étape apporte :** rapports complets français et anglais, projets de licence français et anglais, spécifications de fonction, moteur Python, simulateur HTML hors ligne, classeur XLSX, politique JSON versionnée, manifeste de hashes, tests automatisés et rapports QA.

## 5. Comparaison synthétique des quatre itérations

| Dimension | LSPR-1M | Open Source Resilience v2 | Open Commons Resilience v3 / OCRF | DCL v4 / DCL v0.1 |
|---|---|---|---|---|
| Objet principal | Restriction commerciale au-delà d'un revenu | Résilience globale du logiciel ouvert | Fonction de résilience et d'examen | Bascule dynamique des droits d'une entreprise |
| Déclencheur | Franchissement d'un seuil de revenu proposé | Choix d'architecture et mesures de gouvernance | Événements de conformité, fragilité ou indices de marché séparés | Score évolutif de soupçon |
| Effet licence | Licence commerciale au-dessus du seuil proposé | Pas de bascule universelle proposée | Pas de bascule payante automatique issue du score OCRF | Restrictions graduées, payant provisoire ou gel |
| Entreprise ciblée individuellement | Principalement selon catégorie économique | Pas de mécanisme unique | Pistes séparées selon le sujet | Oui, selon le score et l'identité du groupe concerné |
| Charge de réponse | Définitions et déclarations autour du revenu | Audit et gouvernance recommandés | Procédures par moteur | Charge contractuelle de réfutation des indicateurs |
| Prototype logiciel | Classeur de scénarios | Matrice de décision | OCRF Python + XLSX | DCL Python + HTML + XLSX |
| Statut | Hypothèse analysée | Recommandation stratégique | Prototype de résilience | Projet de licence dynamique expérimental |

## 6. Détail des archives et arbres de fichiers

### 6.1 `LSPR1M_Complete_Package.zip`

**Racine interne :** `LSPR1M_Project/`  
**Nature :** dossier compact de recherche initiale.  
**Contenu ZIP :** 13 fichiers.

```text
LSPR1M_Complete_Package.zip
└── LSPR1M_Project/
    ├── README.md
    ├── CHANGELOG.md
    ├── build_report.py
    ├── build_design_guide.py
    ├── sources/
    │   └── registre_sources.md
    └── deliverables/
        ├── Charte_Graphique_Editoriale_LSPR1M_v1.0.pdf
        ├── Charte_Graphique_Editoriale_LSPR1M_v1.0.docx
        ├── Etude_Licence_Seuil_1M_USD_v1.0.pdf
        ├── Etude_Licence_Seuil_1M_USD_v1.0.docx
        ├── Projet_Licence_LSPR-1M_v0.1_FR.pdf
        ├── Projet_Licence_LSPR-1M_v0.1_FR.docx
        ├── Projet_Licence_LSPR-1M_v0.1_FR.md
        └── Comparatif_Licences_Scenarios_LSPR1M.xlsx
```

**À ouvrir en premier :** `LSPR1M_Project/README.md`, puis l'étude PDF et le classeur comparatif.

**Rôle des livrables :**
- le rapport analyse la pertinence et les risques d'une licence à seuil ;
- le projet LSPR-1M v0.1 est une rédaction de discussion, non une licence validée ;
- le classeur compare des licences et des scénarios ;
- la charte définit l'identité éditoriale commune ;
- le registre contient les sources utilisées.

**Limite du paquet :** ce ZIP complet ne contient pas les trois archives de sauvegarde LSPR. Des archives A/B/C ont été créées séparément lors de la livraison initiale ; elles ne sont pas incluses sous `LSPR1M_Project/` dans ce package.

### 6.2 `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip`

**Racine interne :** `Open_Source_Resilience_Study_v2/`  
**Nature :** étude stratégique reconstruite depuis le problème.  
**Contenu ZIP :** 28 fichiers.

```text
Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip
└── Open_Source_Resilience_Study_v2/
    ├── README.md
    ├── CHANGELOG.md
    ├── MANIFEST_SHA256.md
    ├── build_documents.py
    ├── deliverables/
    │   ├── Rapport_Open_Source_Resilience_v2.0.pdf
    │   ├── Rapport_Open_Source_Resilience_v2.0.docx
    │   ├── Rapport_Open_Source_Resilience_v2.0.md
    │   ├── Note_de_decision_v2.0.pdf
    │   ├── Note_de_decision_v2.0.docx
    │   ├── Note_de_decision_v2.0.md
    │   ├── Blueprint_Gouvernance_Anti_Capture_v2.0.pdf
    │   ├── Blueprint_Gouvernance_Anti_Capture_v2.0.docx
    │   ├── Blueprint_Gouvernance_Anti_Capture_v2.0.md
    │   ├── Design_System_Open_Source_Resilience_v2.0.pdf
    │   ├── Design_System_Open_Source_Resilience_v2.0.docx
    │   ├── Design_System_Open_Source_Resilience_v2.0.md
    │   └── Matrice_Decision_Open_Source_Resilience_v2.0.xlsx
    ├── research/
    │   └── verified_evidence.md
    ├── analysis/
    │   └── decision_logic.md
    ├── design/
    │   ├── Design_System_Open_Source_Resilience_v2.0.md
    │   └── reference_style.docx
    └── qa/
        └── deliverable_contacts/ (planches de contrôle visuel)
```

**À ouvrir en premier :** `README.md`, puis `Rapport_Open_Source_Resilience_v2.0.pdf`, `Note_de_decision_v2.0.pdf` et `Matrice_Decision_Open_Source_Resilience_v2.0.xlsx`.

**Rôle des livrables :**
- rapport principal : comparaison des options et architecture recommandée ;
- note : synthèse des décisions ;
- blueprint : propositions de gouvernance anti-capture ;
- design system : normes éditoriales ;
- matrice : comparaison et scénarios ;
- `verified_evidence.md` et `decision_logic.md` : fondement de l'analyse et logique de choix ;
- `qa/` : aperçus utilisés pour le contrôle de rendu.

**Limite du paquet :** les archives A/B/C de sauvegarde de v2 ont été émises séparément. Elles ne sont pas intégrées à ce ZIP complet de 28 fichiers.

### 6.3 `Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip`

**Racine interne :** `Open_Commons_Resilience_v3/`  
**Nature :** étude bilingue et prototype OCRF.  
**Contenu ZIP :** 292 entrées de fichiers, dont de nombreux aperçus PNG, fichiers de QA, snapshots et copies de workspace. Le volume élevé vient surtout de la conservation des rendus et de l'historique, pas uniquement des livrables de lecture.

```text
Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip
└── Open_Commons_Resilience_v3/
    ├── README_FR_EN.md
    ├── PROJECT_CHARTER.md
    ├── CHANGELOG.md
    ├── IMPLEMENTATION_STATUS_FR_EN.md
    ├── MANIFEST_SHA256.md
    ├── build_documents.py
    ├── build_design_en.py
    ├── stages/
    │   ├── STAGE_00_CHARTER.md
    │   ├── STAGE_01_RESEARCH.md
    │   ├── STAGE_02_FUNCTION_PROTOTYPE.md
    │   ├── STAGE_03_FINAL_QA.md
    │   └── stage02_workspace_A/ ... stage02_workspace_C/
    ├── deliverables/
    │   ├── Rapport_Open_Commons_Resilience_FR_v3.0.pdf/.docx
    │   ├── Report_Open_Commons_Resilience_EN_v3.0.pdf/.docx
    │   ├── Note_Decision_OCRF_FR_v3.0.pdf/.docx
    │   ├── Decision_Brief_OCRF_EN_v3.0.pdf/.docx
    │   ├── Specification_OCRF_FR_v3.0.pdf/.docx
    │   ├── Specification_OCRF_EN_v3.0.pdf/.docx
    │   ├── Design_System_Open_Commons_Resilience_v3.0.pdf/.docx
    │   ├── Design_System_Open_Commons_Resilience_EN_v3.0.pdf/.docx
    │   └── OCRF_Dynamic_Resilience_Simulator_v3.0.xlsx
    ├── engine/
    │   ├── ocrf.py
    │   ├── ocrf_policy_v0.1.0.json
    │   ├── example_snapshot.json
    │   ├── README_FR_EN.md
    │   └── tests/test_ocrf.py
    ├── research/
    │   └── SOURCE_REGISTER.md
    ├── workspaces/
    │   ├── A_PRIMARY/
    │   ├── B_MIRROR/
    │   └── C_ARCHIVE/
    ├── backups/
    │   └── progress/ (snapshots Stage 00, 01 et 02 pour A/B/C)
    └── qa/
        ├── rendus PDF et DOCX
        ├── planches de contacts
        └── aperçus du simulateur et des scénarios
```

**À ouvrir en premier :** `README_FR_EN.md`, `stages/STAGE_00_CHARTER.md`, `stages/STAGE_01_RESEARCH.md`, puis les rapports FR/EN.

**Rôle des workspaces :** les copies `A_PRIMARY`, `B_MIRROR` et `C_ARCHIVE` contiennent les dossiers de travail correspondants. Les snapshots dans `backups/progress/` conservent les étapes antérieures. Les dossiers `stage02_workspace_A/B/C` sont des copies de travail liées au prototype de la Stage 02.

**Limite du paquet :** le moteur OCRF n'est pas la DCL. Il n'effectue pas la bascule de licence fondée sur le score de soupçon et les états FREE → restrictions → payant → gel. Il sépare les pistes LCE, CRE et MCR ; c'est une exploration intermédiaire et historiquement importante, mais non le mécanisme DCL de v4.

### 6.4 `DCL_v4_COMPLETE_PACKAGE.zip`

**Structure interne :** fichiers de projet à la racine, sans dossier enveloppe unique.  
**Nature :** projet bilingue de licence dynamique et prototype de la fonction de soupçon.  
**Contenu ZIP :** 43 fichiers.

```text
DCL_v4_COMPLETE_PACKAGE.zip
├── README_FR_EN.md
├── PROJECT_CHARTER_FR_EN.md
├── CHANGELOG.md
├── IMPLEMENTATION_STATUS_FR_EN.md
├── MANIFEST_SHA256.md
├── build_docs.py
├── make_reference_doc.py
├── reference.docx
├── deliverables/
│   ├── Rapport_DCL_FR_v0.1.pdf/.docx
│   ├── Report_DCL_EN_v0.1.pdf/.docx
│   ├── DCL_License_Draft_FR_v0.1.pdf/.docx/.md
│   ├── DCL_License_Draft_EN_v0.1.pdf/.docx/.md
│   ├── Specification_Fonction_DCL_FR_v0.1.pdf/.docx/.md
│   ├── DCL_Function_Spec_EN_v0.1.pdf/.docx/.md
│   ├── Design_System_DCL_FR_EN_v0.1.pdf/.docx/.md
│   └── DCL_Risk_State_Simulator_v0.1.xlsx
├── engine/
│   ├── dcl.py
│   ├── dcl_simulator.html
│   ├── README_FR_EN.md
│   ├── DCL_RELEASE_MANIFEST.json
│   ├── policy/dcl_policy_v0.1.1.json
│   └── tests/test_dcl.py
├── research/
│   ├── RESEARCH_BASELINE_FR_EN.md
│   ├── Rapport_DCL_FR_v0.1.md
│   └── Report_DCL_EN_v0.1.md
├── sources/
│   └── SOURCE_REGISTER_FR_EN.md
└── qa/release/
    ├── FINAL_QUALITY_REPORT_FR_EN.md
    ├── PDF_A4_CHECK.txt
    ├── UNIT_TESTS.txt
    ├── XLSX_ARCHIVE_CHECK.txt
    └── DCL_RELEASE_MANIFEST.json
```

**À ouvrir en premier :** `README_FR_EN.md`, puis `PROJECT_CHARTER_FR_EN.md`, `deliverables/Rapport_DCL_FR_v0.1.pdf`, `deliverables/Report_DCL_EN_v0.1.pdf`, les deux projets de licence et `engine/README_FR_EN.md`.

**Fonctionnement documenté dans DCL v0.1.1 :**

| Score | État | Conséquence de référence |
|---:|---|---|
| 0 exactement | `FREE` | Usage gratuit |
| > 0 à < 20 | `LIGHT_RESTRICTION` | Restriction légère pour tout soupçon positif |
| 20 à < 40 | `MEDIUM_RESTRICTION` | Restriction moyenne |
| 40 à < 60 | `STRONG_RESTRICTION` | Restriction forte |
| 60 à < 80 | `PROVISIONAL_PAID` | Autorisation payante provisoire |
| 80 à 100 | `FROZEN` | Gel des nouveaux actes couverts pour l'entreprise ciblée |

La politique contient sept familles de signaux, avec des pondérations provisoires : captation/verrouillage (22), obstruction aux forks/compatibilité (18), extraction asymétrique (16), capture de gouvernance (14), représailles/exclusion (12), obstruction à la transparence (10) et dépendance systémique (8). La fiabilité de la source, la fraîcheur (demi-vie de 180 jours), la récurrence et l'impact modulent le signal. La taille, le chiffre d'affaires et le succès ne sont pas des entrées directes. Une accusation isolée non vérifiée ne peut pas, à elle seule, déclencher le payant ou le gel. Une réfutation acceptée retire l'indicateur correspondant ; une non-réponse dans le délai contractuel ajoute un signal distinct d'obstruction à la transparence.

**Limite du paquet :** le projet DCL v0.1 et la politique DCL-POLICY-0.1.1 sont expérimentaux. Le barème commercial complet, l'entiercement financier, les remboursements, l'identification réelle des groupes, les signatures multi-parties, le journal public append-only, le service d'oracle indépendant et l'intégration de production ne sont pas implémentés. Les espaces A/B/C et les snapshots progressifs DCL sont livrés séparément des 43 fichiers du Complete Package ; voir la section 10.

## 7. Ce qui change réellement entre OCRF v3 et DCL v4

Il est important de ne pas fusionner ces deux prototypes sous un même nom :

- **OCRF v3** est un moteur de résilience en trois voies. Il classe les signaux, déclenche des revues ou mesures de continuité, et refuse qu'un algorithme prononce seul un constat de monopole ou une terminaison de copyright. Il ne donne pas à une entreprise un statut payant ou gelé à partir d'un score de soupçon.
- **DCL v4** a précisément été construit pour formaliser cette bascule. Le score de soupçon est le déclencheur contractuel ; les états sont gradués ; le passage vers `PROVISIONAL_PAID` ou `FROZEN` est prévu sans attendre une condamnation définitive ; l'entreprise supporte une charge contractuelle de réfutation pour retrouver le gratuit.

DCL n'efface pas les difficultés identifiées dans OCRF. Elle les place dans les limites, garanties et travaux d'implémentation : qualité des sources, erreurs d'identification, faux positifs, abus de signalement, capture de la fonction, droits en aval, données personnelles, concurrence, proportionnalité et exécution juridictionnelle.

## 8. Principes juridiques, conceptuels et techniques à ne pas confondre

1. **Open Source et justice économique ne sont pas des synonymes.** Les critères de l'OSI définissent une catégorie de licences ; ils ne constituent pas à eux seuls une théorie complète de la justice économique. Inversement, une licence conditionnelle peut être un choix commercial ou contractuel sans être une licence Open Source reconnue.
2. **Le soupçon contractuel n'est pas une preuve judiciaire.** DCL prévoit des conséquences provisoires contractuelles avant une décision définitive. Cela ne transforme pas le score en preuve d'une infraction de concurrence ou en jugement de culpabilité.
3. **La charge contractuelle de réponse ne réécrit pas le droit public.** L'entreprise peut devoir produire des éléments pour conserver une autorisation gratuite, mais la licence ne peut pas modifier la charge de preuve d'une autorité ou d'un tribunal lorsque la loi impérative la fixe.
4. **Le statut payant doit être défini avant tout déploiement.** Il faut une assiette de calcul, un tarif, des plafonds éventuels, une date d'effet, des règles de séquestre, de remboursement et d'audit. La version actuelle n'est pas prête à encaisser des paiements.
5. **Un gel ne supprime pas les copies déjà distribuées.** Il vise les actes futurs couverts de l'entreprise identifiée, dans les limites du texte applicable. Il ne doit pas effacer automatiquement les droits indépendants des destinataires en aval.
6. **Un hash n'est pas une inviolabilité.** SHA-256 permet de détecter une modification si l'empreinte de référence est conservée indépendamment. Il ne prouve pas la vérité des indicateurs, ne protège pas à lui seul la clé de signature et ne remplace pas un registre public multi-parties.
7. **Un test logiciel n'est pas une validation du modèle social.** Les tests vérifient que le code applique les règles configurées ; ils ne démontrent ni que les poids sont justes, ni que le score prédit correctement les abus, ni que la licence est exécutoire dans tous les pays.

## 9. Identité visuelle commune

Les dossiers successifs utilisent la même direction artistique institutionnelle, avec une adaptation légère selon le contenu :

| Couleur | HEX | Rôle |
|---|---|---|
| Midnight Navy | `#12243A` | Structure, expertise, titres |
| Digital Teal | `#0B817B` | Accent institutionnel, repères structurants |
| Soft Mint | `#E3F1EE` | Surfaces explicatives et secondaires |
| Alert Coral | `#D96557` | Alertes et éléments critiques |
| Signal Amber | `#E9B75C` | Vigilance et états à examiner |
| Paper White | `#F5F6F7` | Fond principal et confort de lecture |

Les livrables privilégient un format éditorial A4, des marges généreuses, une hiérarchie typographique sobre, des composants réutilisables et des encadrés fonctionnels plutôt que décoratifs. Les documents DCL et OCRF sont publiés en français et en anglais.

## 10. Sauvegardes, workspaces et historiques

Les archives `*_COMPLETE_PACKAGE.zip` sont les paquets principaux. Les archives de workspace et de progression sont des fichiers compagnons distincts, sauf lorsque certains snapshots sont déjà intégrés dans le paquet v3.

### LSPR-1M

Des sauvegardes `LSPR1M_Backup_WORKSPACE_A_PRIMARY.zip`, `...B_MIRROR.zip` et `...C_ARCHIVE.zip` ont été émises séparément. Elles ne sont pas intégrées dans `LSPR1M_Complete_Package.zip`.

### Open Source Resilience v2

Des archives A/B/C et des snapshots Stage 00/01 ont été émises séparément. Elles ne sont pas intégrées dans `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip`.

### Open Commons Resilience v3

Le Complete Package comprend les dossiers `workspaces/A_PRIMARY`, `B_MIRROR`, `C_ARCHIVE` et des snapshots `backups/progress/` pour les étapes documentées. Des archives de workspace et un historique de progression ont aussi été livrés séparément.

### DCL v4

Des archives finales distinctes `DCL_v4_FINAL_WORKSPACE_A_PRIMARY.zip`, `DCL_v4_FINAL_WORKSPACE_B_MIRROR.zip` et `DCL_v4_FINAL_WORKSPACE_C_ARCHIVE.zip`, ainsi que `DCL_v4_PROGRESS_HISTORY.zip`, ont été livrées séparément. Des snapshots Stage 00, 01, 02 et 03 ont été conservés.

**Réserve commune :** des workspaces séparés et des archives différentes dans le même espace de stockage ne sont pas trois sauvegardes géographiquement ou administrativement indépendantes. Pour une vraie résilience, transférer une copie vers un dépôt contrôlé par l'utilisateur, une autre vers un stockage distant indépendant et conserver une copie hors ligne.

## 11. Contrôles réalisés et limites de validation

### Contrôles de fichiers

Les quatre archives complètes nommées dans ce README ont été testées avec `unzip -t` le 24 décembre 2026. Aucun défaut d'intégrité ZIP n'a été détecté lors de ce contrôle. Les empreintes SHA-256 des ZIP sont inscrites ci-dessous pour identifier précisément les copies inspectées.

| Archive | SHA-256 |
|---|---|
| `DCL_v4_COMPLETE_PACKAGE.zip` | `f7e16d1de7fbdf024c109307294765c9e342b0e0abae544e3363bf810425fdd2` |
| `LSPR1M_Complete_Package.zip` | `c29ce588a85e998170543a9c74738999e7bfa92bbf03fb18845be241847ebc87` |
| `Open_Commons_Resilience_v3_COMPLETE_PACKAGE.zip` | `459d858e67819fb9f27d373ec1219f7e843e285a0849ef01b0fef8c6b1037265` |
| `Open_Source_Resilience_v2_COMPLETE_PACKAGE.zip` | `c60ba6a0f0fa7a0c1eb02e37a2fb29ded672f366efaf80fadd49be1c94306062` |

Ces hashes s'appliquent aux archives exactes présentes au moment de leur inspection. Toute réédition, recompression ou modification d'un fichier change potentiellement l'empreinte.

### Contrôles spécifiques déclarés par chaque projet

- **LSPR-1M :** rendus PDF/DOCX contrôlés ; le classeur comparatif et les documents sont fournis. Pas de pilote terrain ni de seuil optimal démontré.
- **v2 :** rendus PDF/DOCX et tableaux inspectés ; manifeste SHA-256 fourni. La matrice contient des scénarios hypothétiques, pas des valeurs empiriquement calibrées.
- **OCRF v3 :** neuf tests automatisés déclarés dans la documentation de cette version ; classeur et rendus visuels contrôlés. Aucun service de production ni pilote réel.
- **DCL v0.1.1 :** douze tests automatisés déclarés ; erreurs usuelles de formule XLSX recherchées et absentes au contrôle final ; exports PDF A4 contrôlés ; moteur, politique, simulateur et classeur référencés par manifeste.

### Ce qui n'a pas été prouvé

Aucune des quatre archives ne fournit une démonstration empirique que le modèle empêche les monopoles dans le monde réel. Aucun pilote multi-entreprises, taux de faux positifs mesuré, jugement de validation, avis juridique local définitif ou validation indépendante des pondérations n'est revendiqué. DCL n'est pas prête pour un déploiement commercial ou juridique sans travail supplémentaire.

## 12. Comment utiliser les paquets

### Parcours de lecture recommandé

1. Lire ce README global pour comprendre la chronologie.
2. Lire le README interne de l'archive concernée.
3. Lire le rapport principal de cette itération.
4. Lire la note de décision ou le blueprint/spécification selon la question.
5. Examiner le classeur pour les hypothèses chiffrées et scénarios.
6. Consulter les sources primaires dans `sources/` ou `research/`.
7. Pour DCL, lire le projet de licence et la spécification avant d'exécuter le moteur.

### Exécution du prototype DCL

Prérequis : Python 3 installé. Depuis le dossier `engine/` extrait du paquet DCL :

```bash
python -m unittest discover -s tests -v
```

Le simulateur sans serveur se lance en ouvrant `engine/dcl_simulator.html` dans un navigateur moderne. Selon l'environnement, certaines fonctions du classeur nécessitent Excel ou un logiciel compatible avec les formules XLSX.

**Ne pas connecter ce prototype à un processus de paiement, à un dépôt de code ou à un mécanisme de révocation réel.** Il s'agit d'un moteur de référence et d'un démonstrateur, pas d'une autorité de licence opérationnelle.

## 13. Priorités de recherche et de développement après DCL v0.1.1

1. **Calibration historique :** reconstruire des cas connus, anonymisés et documentés ; mesurer les faux positifs, faux négatifs, biais de source et effets de récence.
2. **Red-team adversarial :** tester signalements coordonnés, entreprises multi-filiales, sous-traitance, faux miroirs, gouvernance capturée, preuves trompeuses et attaques sur les clés.
3. **Identité de l'entreprise :** définir l'entreprise, le groupe contrôlant, les filiales, coentreprises et changements de contrôle sans pénaliser arbitrairement des entités indépendantes.
4. **Tarif et séquestre :** définir l'assiette, le montant, les plafonds, la période, les remboursements, la contestation et l'audit avant toute activation du payant.
5. **Gel et droits en aval :** déterminer exactement quels actes futurs sont gelés, comment protéger les destinataires indépendants et quelles copies ou forks restent autorisés.
6. **Gouvernance cryptographique :** signatures multi-parties, publication append-only, contrôle des versions de politique, clés de secours, procédure de fork et disponibilité du moteur.
7. **Données et vie privée :** minimisation, conservation, rectification, accès aux preuves, protection des secrets commerciaux et règles de publication des signalements.
8. **Revue juridique multi-juridictionnelle :** propriété intellectuelle, droit des contrats, concurrence, protection des données, droit commercial et éventuelles règles impératives.
9. **Pilote externe :** mainteneurs, petites entreprises, grandes entreprises, experts indépendants et représentants d'utilisateurs ; publier la méthodologie et les résultats.

## 14. Terminologie

- **Open Source / OSD :** catégorie de licences définie par l'Open Source Definition ; ce n'est pas synonyme de toute publication de code source.
- **OSI :** Open Source Initiative, organisme qui maintient l'Open Source Definition et gère l'approbation des licences conformes à ses critères.
- **Source-available :** code consultable avec des droits qui peuvent être plus restrictifs que ceux d'une licence Open Source reconnue.
- **Copyleft :** mécanisme de licence qui impose certaines obligations de réciprocité lors de la redistribution ou, pour l'AGPL, dans certains usages réseau.
- **LSPR-1M :** première hypothèse de licence dont les droits gratuits dépendent d'un seuil de chiffre d'affaires.
- **OCRF :** Open Commons Resilience Function, prototype v3 structuré en LCE, CRE et MCR.
- **DCL :** Dynamic Commons License, proposition de licence dont l'autorisation d'une entreprise évolue selon un score gradué de soupçon.
- **Score de soupçon :** score contractuel calculé à partir d'indicateurs documentés et versionnés ; ce n'est ni une preuve judiciaire ni une décision officielle de concurrence.
- **Charge de réfutation :** obligation contractuelle proposée à l'entreprise de produire des éléments répondant aux indicateurs pour retrouver un état moins restrictif ; elle ne modifie pas automatiquement les règles légales de preuve dans les procédures publiques.
- **Payant provisoire :** état proposé par DCL ; il n'est pas activable en pratique sans barème, mécanisme de séquestre, remboursement et audit correctement définis.
- **Gel :** restriction prospective des nouveaux actes couverts de l'entreprise ciblée, selon le texte et le droit applicables ; ce n'est pas une suppression technique de toutes les copies déjà distribuées.

## 15. Statut final du dossier global

Les quatre archives documentent une progression de recherche et de conception. La proposition la plus récente est DCL v0.1 avec la politique DCL-POLICY-0.1.1. Elle formalise le mécanisme dynamique de soupçon et de bascule demandé, mais elle reste un projet expérimental.

**Aucune version ne doit être présentée comme une licence juridiquement validée, une solution prouvée contre les monopoles ou un système de révocation inviolable.** La prochaine étape doit être une validation empirique et juridique indépendante, sans réécrire rétroactivement l'histoire des quatre itérations.


