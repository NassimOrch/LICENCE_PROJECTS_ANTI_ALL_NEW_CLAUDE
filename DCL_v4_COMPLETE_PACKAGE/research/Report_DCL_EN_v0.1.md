---
title: "Research Report — Dynamic Commons License"
subtitle: "Graduated suspicion-responsive function · Full English report"
date: "24 December 2026"
lang: en-US
---

\newpage


**Graduated suspicion-responsive license · Research version 0.1 · 24 December 2026**  
**Purpose:** examine a license whose public function dynamically changes an enterprise's permission state as suspicion rises, from free use to restrictions, then provisional paid status or freeze.

> **One-sentence conclusion.** The proposal justifies a new license because common licenses primarily govern rights to use, modify and redistribute software, or impose fixed use conditions; they do not define a graduated function that converts a growing set of capture indicators into an immediate, entity-specific change of an enterprise's license state while placing the contractual burden of rebuttal on that enterprise.

## Executive summary

This study assesses the proposal directly rather than replacing it with a conventional audit process. The central mechanism is a dynamic function: suspicion indicators feed a public, versioned score; the score changes the license state of the targeted enterprise. Low suspicion produces light restrictions, medium suspicion produces medium restrictions, high suspicion moves the enterprise's authorization to a provisional paid state, and critical suspicion may freeze its further use. The community does not have to prove a final infringement before the provisional state changes. The enterprise must produce affirmative evidence to rebut the indicators and regain the free state.

The proposal addresses a real gap between existing models. A permissive license does not address economic capture; copyleft requires sharing certain modifications but does not solve every form of commercial lock-in; source-available licenses such as the Business Source License (BSL), Elastic License 2.0 and Commons Clause impose predetermined use restrictions, but their published texts do not use a dynamic suspicion index to change an enterprise's rights as events unfold.

The report recommends formalizing the approach as the **Dynamic Commons License (DCL)**. Its engine has six states: `FREE`, `LIGHT_RESTRICTION`, `MEDIUM_RESTRICTION`, `STRONG_RESTRICTION`, `PROVISIONAL_PAID` and `FROZEN`. Indicators fall into seven families: enclosure/lock-in, fork obstruction, asymmetric extraction, governance capture, retaliation/exclusion, transparency obstruction and systemic dependency. Revenue, size and commercial success are not standalone triggers.

The proposal must nevertheless be honest about its limits. A suspicion score is not a finding of guilt. Under EU competition law, Regulation 1/2003, Article 2, places the burden of proving an infringement of Articles 101/102 on the party or authority alleging it. A private license may create a contractual presumption of risk and require the enterprise to produce records to retain a contractual benefit; it cannot change the burden of proof in public proceedings or legally declare an abuse of dominance. The mechanism must therefore call its results “provisional contractual states”, not “convictions”.

The reference prototype computes a 0–100 index, applies a 180-day freshness decay, considers source traceability and recurrence, removes an indicator when its rebuttal is accepted, and adds a separate signal when the enterprise misses a response deadline. Twelve automated tests pass, including exact boundary tests for all six states. This validates the internal operation of the calculation, not its social or legal effectiveness. The weights and thresholds are pilot parameters, not proven values.

## 1. Why look for a new license?

### 1.1 The problem

A project may publish its code, permit forks and allow commercial use, yet become economically dependent on a company that gradually controls the means of operation: trademark, official repositories, signing keys, distribution, hosting, data, formats, APIs, maintainer hiring or funding. The company may remain formally compliant with a permissive license while making alternatives costly, invisible or technically difficult. A code license cannot by itself control data centres, capital, chips, exclusivity contracts or distribution channels.

The question is therefore not only: “Is the source code visible?” It is also: “Who can keep building, distributing, operating, evolving and replacing it without asking the dominant actor for permission?”

### 1.2 The gap in common licenses

Permissive licenses (MIT, BSD, Apache-2.0) favour adoption and reuse, but generally do not force a remote service to publish its modifications. Copyleft licenses (GPL, AGPL) impose reciprocity duties in circumstances defined by their text, but do not, as such, sanction economic concentration, governance capture or refusal of interoperability when those actions do not violate a license condition. GPLv3 provides for termination when its conditions are violated, with reinstatement mechanisms; it does not provide a graduated suspicion score that turns market conduct into a changed license state.

Source-available licenses address other needs. BSL 1.1 permits an Additional Use Grant, a Change Date and a future license; use outside the stated grant requires a commercial license or cessation. Elastic License 2.0 fixes, among other things, a restriction against providing the software as a hosted or managed service. Commons Clause removes the right to “Sell” the software as defined in the clause. These mechanisms are fixed or time-based; they do not modulate rights according to a growing set of suspicion indicators about a particular enterprise.

### 1.3 What the new license is intended to add

The DCL adds three elements that do not appear together in the models examined:

1. **A public, deterministic score function:** indicators, weights, time decay, thresholds and consequences are published and versioned.
2. **Graduated rights states:** the enterprise's license dynamically moves from free, to light restrictions, medium restrictions, provisional paid status and finally freeze.
3. **A contractual rebuttal burden:** the community need not prove a final infringement before a provisional state changes; the enterprise must supply the records and affirmative evidence it controls to respond to the indicators.

The DCL is therefore not merely a “stricter license”. It is a conditional, dynamic authorization model designed to address the risk of commons capture.

## 2. Reconsidering OSI without caricature

The Open Source Definition (OSD) and the OSI process are not a complete theory of economic justice. They define a software-freedom framework: redistribution, access to source, derived works, non-discrimination against persons or groups, and non-discrimination by field of endeavour. Their value is making user rights predictable and equal.

Their limitation for this project is different: these rules do not, by themselves, measure concentration of power, maintainer compensation, infrastructure dependence, trademark capture, fork survivability, or the gap between value extracted and value returned to the community. That limitation does not prove that the OSI “caused” the open-source crisis. It shows that the scope of a license definition is not an industrial policy, competition law or funding model.

The DCL therefore accepts a tension. By giving the function authority to restrict an enterprise's rights based on a suspicion score, it risks failing the OSD, particularly its non-discrimination principles. This point requires formal review; the report does not claim that the DCL can be OSI-approved. The project should be described honestly as a **conditional source-available / dynamic commons license**, and should not claim the “OSI-approved Open Source” label before a formal decision by the relevant body.

This does not mean that the OSI is the ultimate judge of justice. It means that “Open Source” is already associated with a specific definition and certification. A license may be defensible on moral or policy grounds while belonging to a different legal and market category.

## 3. The ship and the commons model

The sea represents the technical and social commons: code, contributions, documentation, tests, standards, compatibility, users, maintainers, ecosystem and trust. The ship represents the enterprise using that commons to provide a product or service. The ship may grow, hire, invest, sell, profit and become important. Success is not the problem.

The ship begins to sink the commons when it turns its position into a closure mechanism: it uses common code but makes exits impossible; imposes proprietary formats or APIs without migration paths; blocks forks; captures signing keys and trademarks; withdraws useful improvements from the shared project; uses contracts or retaliation to prevent competition; or makes maintainers dependent on a single employer without succession planning.

The DCL function therefore measures the accumulation of “weight” through behavioural indicators, not gross revenue. An enterprise earning $10 billion from a software project can remain free if it maintains compatibility, funds maintenance, respects forks and preserves exit routes. A much smaller company may be restricted if it accumulates serious signals of capture.

## 4. Structured comparison of existing mechanisms

| Model | Main trigger | Consequence | What is missing compared with DCL |
|---|---|---|---|
| MIT / BSD | License terms and copyright | Very broad permissions | No reciprocity or behavioural suspicion mechanism |
| Apache-2.0 | License terms, notices, patents | Broad permissions with patent clauses | No enterprise score or dynamic switch |
| GPLv3 | Breach of GPL conditions | Termination of rights, reinstatement after cure in specified cases | Trigger is a license breach, not an unproven risk of capture |
| AGPLv3 | Network use of a modified version and AGPL conditions | Source offer for corresponding code in covered cases | Does not solve every form of lock-in or concentration |
| BSL 1.1 | Use outside the Additional Use Grant and the Change Date | Commercial license or cessation; fixed-date license change | No evolving score based on suspected abuse |
| Elastic License 2.0 | Specifically prohibited use, including hosted service | Use unauthorized under fixed limits | No graduated scale or rebuttal burden based on suspicion |
| Commons Clause | Sale under the clause's definition | Sale prohibited | Fixed restriction; no suspicion function |
| **Proposed DCL** | Indicator score updated as events occur | Free → light restrictions → medium restrictions → provisional paid → freeze | Requires legal and empirical validation; real-world effectiveness is not yet demonstrated |

The DCL therefore differs in its **trigger**, **graduated nature**, **enterprise-specific scope**, and **contractual shift in the burden of producing rebuttal evidence**.

## 5. Indicator definitions

The score must not equate commercial success with abuse. Seven signal families are proposed:

| Family | Pilot weight | Examples of observable signals | What is not enough by itself |
|---|---:|---|---|
| Enclosure / lock-in | 22 | Artificially blocked data export; forced dependence on a proprietary service; undocumented format preventing migration | A proprietary API alone, without lock-in or exclusionary effect |
| Fork / compatibility obstruction | 18 | Deliberate incompatibility without technical justification; compatibility break targeting forks; removal of means needed for independent builds | Legitimate API evolution or a lower-quality fork |
| Asymmetric extraction | 16 | Significant value extracted from the commons combined with closure of improvements, systematic non-return and obstruction of reuse | High profit or low contribution in isolation |
| Governance capture | 14 | Concentrated control of repositories, keys, approvals, trademarks or roadmap without checks or succession | Employing maintainers or being the main funder, alone |
| Retaliation / exclusion | 12 | Contractual threats against forks; exclusion of contributors to protect a competing product; documented retaliation | Technical disagreement or justified moderation |
| Transparency obstruction | 10 | Refusal to provide contractually required logs or records; inconsistent attestations; destruction of records | Refusal to disclose trade secrets without offering a confidential audit |
| Systemic dependency | 8 | Critical dependence on one company for builds, keys, distribution, data or maintenance without continuity options | Project popularity or high adoption |

These examples are risk indicators, not final legal classifications. Signals must be dated, described and linked to an artifact or traceable source. An unverified allegation may contribute a small amount of suspicion; it should not, on its own, produce a freeze.

## 6. Dynamic function and suspicion calculation

### 6.1 Reference equation

For each event *i*:

`signal_i = (severity_i / 5) × source_reliability_i × recurrence_i × impact_i × freshness_i`

`freshness_i = 2 ^ (-age_in_days / 180)`

`Score = sum_over_categories [ category_weight × min(1, sum_of_signals_in_category) ]`

The score is capped between 0 and 100. Category weights total 100. The recurrence factor is capped at 1.45; the impact factor is limited to 0.8–1.25. Older signals progressively lose weight unless a new event renews them.

### 6.2 Source reliability

| Class | Pilot coefficient | Meaning |
|---|---:|---|
| Public artifact | 1.00 | Repository, release, documentation, public contract, reproducible behaviour |
| Independent reproduction | 0.90 | Result reproduced by an independent third party |
| Corroborated report | 0.70 | Report supported by multiple independent elements |
| Single source | 0.40 | Identifiable but uncorroborated report |
| Unverified tip | 0.20 | Weak lead, useful only as a small signal |

Reliability measures traceability of the indicator, not final proof of abuse. A signed source may still be false; a signature establishes origin or document integrity, not the truth of its contents.

### 6.3 States and consequences

| Score | State | Contractual consequence for targeted enterprise | Rebuttal deadline |
|---:|---|---|---|
| Exactly 0 | Free | Full free authorization while no active indicator contributes to the score | None |
| 0.01–19.99 | Light restriction | Pause expansion to new controlled affiliates or new high-impact deployments; preserve logs; submit a rebuttal dossier | 15 calendar days |
| 20–39.99 | Medium restriction | No new production deployment or new sublicensing to affiliates; existing operation temporarily continues; portability, compatibility and contribution audit | 10 calendar days |
| 40–59.99 | Strong restriction | Pause all new deployments, customer onboarding and controlled-affiliate expansion; existing operation continues only for continuity and security; provide a corrective and portability plan | 5 business days |
| 60–79.99 | Provisional paid | Enterprise's free authorization becomes provisionally paid; published fee schedule applies; funds held by an independent escrow pending rebuttal | 5 business days |
| 80–100 | Freeze | Freeze new acts of copying, modification, deployment, distribution and updating by the targeted enterprise; continuity and exit plan | Emergency appeal within 48 hours; full dossier within 5 business days |

A zero score is the only fully free state: any positive score, however small, triggers a light restriction. The fee schedule must not be invented at the moment of sanction. It must be published before license acceptance, attached to the policy version and administered by an independent fund. The exact rate cannot be honestly determined without usage, cost and pilot data. This report therefore does not set a universal percentage.

### 6.4 The enterprise's rebuttal burden

The function does not wait for a conviction or even complete proof of abuse before provisionally changing the state. Once indicators cross a threshold, the transition applies. The enterprise receives the indicator details and must supply records primarily under its control: export logs, compatibility tests, contribution policies, service terms, relevant contracts, migration architecture, governance attestations, change registers and proof that independent access has been preserved.

Rebuttal does not mean proving “universal innocence”. It means answering each concrete indicator: showing it is false, incomplete, misattributed, stale, justified by a proportionate technical constraint, or already cured. If the enterprise does not provide required records by the deadline, the function adds a non-cooperation signal and may increase the state. If rebuttal is accepted, the indicator is removed from the score and the state is recalculated.

### 6.5 Why the function is dynamic but versioned

The score and state change as events unfold; the code and calculation rules must not change silently. Each policy release has an identifier and SHA-256 hash. Changing weights or thresholds requires a new version, public history, notice period and non-retroactivity rule. “Fixed” means that, for one version, the same inputs produce the same output. It does not mean that no future version may ever be published.

## 7. Exact scope of the switch

The paid switch or freeze applies to the identified enterprise and entities it actually controls, under a published control definition (voting rights, power to appoint management or de facto control). Revenue and size are not triggers.

Independent users, forks, customers and downstream recipients should not automatically lose their rights because of one enterprise's score. GPLv3 provides an important example: section 8 states that termination of a recipient's rights does not terminate licenses of parties that received copies or rights downstream under that license. DCL should expressly protect licenses already granted to uncontrolled third parties.

This limitation does not evade the proposal. It defines which party is the “ship” at issue. Charging or freezing everyone who uses the same commons because of suspicion about one company would punish the entire sea for one ship's conduct.

## 8. Legal stress test and limits of burden shifting

### 8.1 Copyright and licensing

A license can define the conditions under which a rights holder authorizes acts covered by copyright. DCL must be accepted before use covered by the dynamic condition and must specify the relevant acts, deadlines, consequences and restoration. An automatic switch can be stated as a contractual mechanism; its validity depends on applicable law, contract formation, clarity, proportionality, good faith and mandatory rules.

Public distribution without clear identification and assent makes enforcement harder. A function dependent on an enterprise registry, account, key or authorization service is not equivalent to a traditional open-source license under which permissions follow copies without prior registration.

### 8.2 Competition law

The proposal wants the enterprise to prove its innocence. As a contractual rule for retaining a license state, this allocation can be proposed and negotiated. But it cannot automatically shift the burden of proof imposed on public authorities or courts. In the EU, Article 2 of Regulation 1/2003 states that the burden of proving an infringement of Articles 101 or 102 rests on the party or authority alleging it. DCL therefore cannot decide that a company is legally guilty of abuse of dominance; it provisionally decides that the company's contractual authorization moves to another state.

### 8.3 Personal data and automated decisions

GDPR Article 22 concerns solely automated individual decisions with legal or similarly significant effects on a data subject. A corporation as a legal person is not, by itself, a GDPR data subject; however, data relating to representatives, employees, sole traders or directors may fall within data-protection law. DCL should minimize personal data, restrict access and provide human intervention and contestation where a natural person is directly affected.

The AI Act includes a prohibition on certain social-scoring practices applied to natural persons. A contractual score of a company should not be casually equated with prohibited social scoring. However, if the mechanism evaluates natural persons or creates consequences for them, legal and impact analysis is necessary.

### 8.4 Contract and procedural fairness

The contractual shift in the burden of producing evidence may be challenged if vague, disproportionate, unilaterally changeable, impossible to satisfy or selectively applied. The license must publish indicators, calculation, deadlines and admissible materials. It must offer independent appeal and refund rules. Appeal does not replace automatic scoring; it verifies input validity and correct application of the rule.

## 9. Technical architecture: fixed function, verifiable inputs

An absolutely “inviolable” function does not exist. A program can be copied, modified, forked or run outside a server. The reasonable target is an **tamper-resistant function** for a given version: public code, signed policy, immutable version, hash, append-only log, public tests, signed attestations, multi-party verification and reproducible builds.

Sigstore can sign artifacts and record events in a tamper-resistant public log; in-toto can document and verify certain software-supply-chain steps. These technologies attest integrity or provenance, not the truth of an accusation or the abusive nature of a practice. They are trust building blocks, not arbiters.

Automatic enforcement is possible when an enterprise uses a license registry, hosted service, key-distribution system or commercial account. However, source code already downloaded and run on private infrastructure cannot be remotely disabled by magic. The license can change the enterprise's legal permissions from the state-change date; it cannot guarantee technical shutdown of every copy. A lockout mechanism embedded in source code can itself be removed in a fork, depending on rights and applicable law.

## 10. Adversarial scenarios

| Scenario | Risk to function | Intended response |
|---|---|---|
| Large company grows but stays compatible, funds maintainers and respects forks | False positive based on size | Size/revenue are not inputs; low score |
| Competitor makes a malicious accusation | Abusive trigger | Single source has low weight; corroboration; appeal; contractual consequences for knowingly false reports where lawful |
| Subsidiary used as shell company | Identity evasion | Control group / beneficial ownership, with false-positive review |
| Company refuses logs only it holds | Information asymmetry | Separate non-cooperation signal after deadline |
| API changes for security reasons | Legitimate evolution mistaken for lock-in | Necessity, proportionality, alternatives and documentation test |
| One person controls the release key | Infrastructure capture | Dependency indicator and succession/multi-signature requirement |
| Company stops maintaining project | Inaction mistaken for abuse | No automatic penalty without other signals; community continuity plan |
| Independent fork uses the code | Fork confused with unfair competition | Fork is protected; brand identity remains distinct |
| Score secretly modified | Engine capture | Version, hash, public log, multiple signatures, non-retroactivity |

## 11. Risks specific to suspicion-based licensing

The main risk is false positives. A company may be sanctioned on incomplete indicators, chilling legitimate commercial use and investment. The second risk is strategic accusation: competitors may try to raise a rival's score. The third is engine capture: if the licensor alone controls criteria, it can use the function against competitors. The fourth is gaming: public rules can be optimized around just below the thresholds. The fifth is truth: signed logs can be incomplete or misleadingly contextualized.

Safeguards are therefore integral to the function: source weighting; category caps; time decay; defined indicators; enterprise rebuttal; independent verification; appeals; escrow; refunds after successful rebuttal; multi-party governance; external audits; transparent state transitions; third-party protection. These safeguards do not remove the function's power; they make its inputs and consequences controllable.

## 12. Economics of provisional paid status

The paid switch should not automatically enrich the person who triggers the score. Otherwise, the publisher has a direct financial incentive to inflate indicators. Provisional payments should go into escrow managed by an independent third party, then be allocated to project maintenance or refunded if rebuttal succeeds.

The fee schedule must be fixed by version, public before acceptance, limited in scope and predictable. It may be linked to software usage, deployment count or value of the covered service, but no pricing model can be recommended without pilot data. An arbitrary tariff would turn the license into a commercial threat rather than a commons-protection mechanism.

## 13. Real-world validation plan

Before operational release, run a 6–12 month pilot across 3–5 projects of different sizes (library, server tool, infrastructure platform). The pilot should include independent maintainers, small businesses, commercial users and at least one larger group. Participants must sign a test agreement expressly authorizing provisional states, dossier submission and appeal.

Measure: false-positive rate; time from signal to restriction; percentage of signals rebutted; appeal processing time; share of reversible state changes; detected evasion; administrative cost; impact on contributions; impact on commercial adoption; fork continuity; payment distribution; personal-data incidents.

The 0 / 0.01 / 20 / 40 / 60 / 80 boundaries and engine weights are initial design parameters. They must not be presented as scientifically calibrated before a pilot. The pilot should compare multiple weight sets, publish results and change the model if false positives are too high.

## 14. Final recommendation

DCL addresses a gap not treated in the same way by existing licenses: a suspicion function that dynamically adjusts an enterprise's license state and places the contractual burden of rebutting signals on that enterprise. That is the reason to explore a new license.

The recommendation is to proceed with a **DCL v0.1 conditional source-available license project**, with a public engine and enterprise-specific license state. The model must be tested on real data before being described as effective. It must not claim to be proven, must not claim to be OSI-approved Open Source, and must not claim a program can shut down every distributed copy.

The final formula is simple: **suspicion triggers the provisional state; the enterprise supplies the evidence needed to regain free status; the function applies the published rule; independent users' rights are not confiscated because of a third party's score.**

## References

- [S1] GNU GPLv3, §§ 2, 8, 9, 10 — https://www.gnu.org/licenses/gpl-3.0.en.html ; OSI copy https://opensource.org/license/GPL-3.0
- [S2] GNU AGPLv3, § 13 — https://www.gnu.org/licenses/agpl-3.0.en.html
- [S3] Business Source License 1.1 — https://mariadb.com/bsl11/
- [S4] MariaDB BSL FAQ — https://mariadb.com/bsl-faq-adopting
- [S5] Elastic License 2.0 — https://www.elastic.co/licensing/elastic-license/
- [S6] Commons Clause v1.0 — https://commonsclause.com/
- [S7] Open Source Definition (annotated) — https://opensource.org/definition-annotated
- [S8] OSI FAQ — https://opensource.org/faq
- [S9] OSI License Review Process — https://opensource.org/review-process
- [S10] Regulation (EC) No 1/2003, Art. 2 — https://eur-lex.europa.eu/eli/reg/2003/1/oj/eng
- [S11] Article 102 TFEU — https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:12016E102
- [S12] CJEU, Servizio Elettrico Nazionale, C-377/20 — https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=ecli:ECLI:EU:C:2022:379
- [S13] EU Data Act, Regulation (EU) 2023/2854 — https://eur-lex.europa.eu/eli/reg/2023/2854/oj/eng
- [S14] GDPR, Regulation (EU) 2016/679, Art. 22 — https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng
- [S15] EU AI Act, Regulation (EU) 2024/1689, Art. 5 — https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng
- [S16] Sigstore documentation — https://docs.sigstore.dev/
- [S17] in-toto documentation — https://in-toto.io/docs/getting-started/

**Research limitations:** the texts above were consulted on 24 December 2026. The report does not claim to cover every court decision, license or national statute. No judicial validation or field test of DCL is claimed.