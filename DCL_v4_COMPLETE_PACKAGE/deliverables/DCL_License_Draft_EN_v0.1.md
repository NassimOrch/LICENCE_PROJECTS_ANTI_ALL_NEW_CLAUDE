---
title: "Dynamic Commons License — English Draft"
subtitle: "Conditional source-available license · Research draft 0.1"
date: "24 December 2026"
lang: en-US
---

\newpage


**Conditional source-available license with a graduated suspicion function**  
**Research draft — 24 December 2026 — Do not publish without legal review**

## Status notice

This draft does not claim to be an OSI-approved Open Source license. The function may restrict an enterprise's authorization based on a behavioural score and economic identity; its compatibility with the Open Source Definition is uncertain and requires formal review. This is a research contract draft, not legal advice.

## Preamble

The Software is made available to encourage creation, study, modification, distribution and commercial operation. This freedom depends on maintaining an accessible commons and preventing capture that would make alternatives, forks or project continuity impracticable.

This License establishes a public, versioned and deterministic function that changes an Enterprise's authorization according to the level of suspicion arising from predefined indicators. Low suspicion may trigger light restrictions; medium suspicion may trigger medium restrictions; high suspicion may move the Enterprise's authorization to a provisional paid state; and critical suspicion may freeze its further use. Suspicion may trigger provisional restrictions without waiting for a final decision on infringement or abuse. The Enterprise bears the contractual burden of producing material that rebuts the indicators and restores the free authorization.

## 1. Definitions

1.1 **Covered Software** means the source code, versions, binaries, technical documentation and components expressly identified in the `DCL-NOTICE` distributed with the release. Third-party dependencies are excluded unless expressly stated.

1.2 **Licensor** means the person or entity identified in the `DCL-NOTICE` that owns or administers the rights required to grant this authorization.

1.3 **Enterprise Licensee** means the legal entity accepting this License for professional, commercial, production, hosting, distribution or integration use of the Software.

1.4 **Controlled Group** means the Enterprise Licensee and entities it directly or indirectly controls, including through majority voting rights, power to appoint management or de facto control. A passive minority investment is not sufficient by itself.

1.5 **Indicator** means an event, artifact, document, observable conduct or report classified within one of the families in Schedule A. An Indicator is not a legal finding.

1.6 **Suspicion Index** means the numerical score calculated by the DCL Function from active indicators, their severity, traceability, recurrence, impact and age.

1.7 **DCL Function** means the public engine defined by policy `DCL-POLICY-0.1.1`, whose code, configuration, tests and hash are published with this version.

1.8 **License State** means the authorization level applied to the Enterprise Licensee and its Controlled Group: Free (zero score only), Light Restriction, Medium Restriction, Strong Restriction, Provisional Paid or Frozen.

1.9 **Accepted Rebuttal** means a determination under the published criteria that an Indicator is false, misattributed, incomplete, stale, justified by a proportionate technical necessity or cured. An Accepted Rebuttal removes the Indicator from the score.

1.10 **Independent Third Party** means a person or entity not controlled by the Licensor, the Enterprise Licensee or a competitor directly interested in the sanction.

## 2. Initial free authorization

2.1 Subject to this text, the Licensor grants the Enterprise Licensee, in initial state `FREE`, a worldwide, non-exclusive and royalty-free authorization to receive, run, copy, study, modify and distribute the Covered Software, subject to third-party rights and applicable notices.

2.2 The free authorization is subject from acceptance to the state transitions in the DCL Function. The Enterprise expressly acknowledges that its authorization may become restricted, provisionally paid or frozen when the Suspicion Index reaches the published thresholds.

2.3 This text grants no rights in the Licensor's trademarks, domain names, trade secrets, personal data or third-party components unless separately authorized.

## 3. Dynamic function and calculation

3.1 The DCL Function calculates a score from 0 to 100 using the seven Indicator families in Schedule A.

3.2 For each Indicator `i`, the signal is calculated as follows:

`signal_i = (severity_i / 5) × source_reliability_i × recurrence_i × impact_i × freshness_i`

`freshness_i = 2 ^ (-age_in_days / 180)`

`Score = sum_over_categories [ category_weight × min(1, sum_of_signals_in_category) ]`

3.3 Weights, coefficients, thresholds, states and consequences are listed in the attached public policy. An Indicator may affect the score before an infringement or abuse is finally proven. Indicator traceability is required; complete proof of an infringement is not a precondition to a provisional restriction.

3.4 The score is recalculated upon each new Indicator, Accepted Rebuttal, time update or missed response. The same policy version and the same inputs must produce the same result.

3.5 Size, revenue, valuation, profitability, headcount or commercial success are not standalone triggering Indicators.

## 4. Automatic states and transitions

| Score | State | Effect for Enterprise Licensee |
|---:|---|---|
| Exactly 0 | `FREE` | Full free authorization while no active indicator contributes to the score |
| 0.01–19.99 | `LIGHT_RESTRICTION` | Light, reversible restriction; preserve records; rebuttal dossier due within 15 calendar days |
| 20–39.99 | `MEDIUM_RESTRICTION` | Suspend new production deployments and new affiliate sublicensing; existing production temporarily continues; dossier due within 10 calendar days |
| 40–59.99 | `STRONG_RESTRICTION` | Pause all new deployments, customer onboarding and controlled-affiliate expansion; existing use only for continuity and security; dossier due within 5 business days |
| 60–79.99 | `PROVISIONAL_PAID` | Enterprise's free authorization switches to provisional paid status; published fee schedule applies; payment held in independent escrow; dossier due within 5 business days |
| 80–100 | `FROZEN` | Freeze new acts of copying, modification, deployment, distribution and updating by the Enterprise; emergency appeal within 48 hours and full dossier within 5 business days |

4.1 A state transition is triggered automatically when the score crosses a threshold. No final decision by a public authority or court is a precondition to this provisional contractual transition.

4.2 The Enterprise receives the score, affected categories, active Indicator list, accessible sources and response deadline.

4.3 A challenge does not automatically stay the transition. An Independent Third Party may stay a provisional measure if it finds identity error, log alteration, a manifestly falsified source or arithmetic error likely to change the state.

4.4 A paid or frozen state is not a finding of guilt, a competition-law decision or a copyright-infringement judgment. It is a provisional contractual state provided by this License.

## 5. Enterprise's contractual rebuttal burden

5.1 The Enterprise bears the burden of producing material that addresses the Indicators and restores the free state. The Licensor and community need not prove a final infringement before the DCL Function triggers a provisional restriction.

5.2 The Enterprise must respond to each relevant Indicator, including with the following where available: export logs, interoperability tests, contribution records, fork policies, API terms, migration architecture, governance documents, relevant contracts, multi-signature evidence and continuity plans.

5.3 The Enterprise may show that an Indicator is false, misattributed, incomplete, stale, explained by a proportionate technical necessity or cured. A general assertion of innocence is insufficient; the response must address the specific facts.

5.4 If the Enterprise does not provide required records by the deadline, the DCL Function adds a separate transparency-obstruction signal and recalculates the score. Non-response alone does not establish a competition infringement; it affects the contractual state under the accepted rule.

5.5 Trade-secret materials may be provided to an independent auditor bound by confidentiality. The Licensor receives a structured conclusion, not necessarily every raw document.

## 6. Provisional paid state

6.1 In state `PROVISIONAL_PAID`, the Enterprise may continue authorized use only under the published financial schedule in Schedule B applicable to the accepted policy version.

6.2 The schedule must be published before License acceptance, cannot be changed retroactively, and must specify the calculation base, periods, caps if any, verification methods and payment deadlines.

6.3 Provisional sums are paid into escrow administered by an Independent Third Party. The Licensor may not directly receive suspicion-triggered payments before the rebuttal process concludes.

6.4 If rebuttal is accepted and the score falls below the threshold, the Enterprise returns to the corresponding state; sums are refunded or credited under the published schedule, less reasonable audit costs expressly provided for.

6.5 Failure to pay after the due date may move the Enterprise to `FROZEN`.

## 7. Freeze and continuity

7.1 In state `FROZEN`, the Enterprise's authorization for new copyright-covered acts is suspended until restoration or execution of a separate commercial license.

7.2 The freeze applies to the Enterprise Licensee and its Controlled Group. It does not automatically revoke licenses already granted to independent third parties, rights of unaffiliated users or rights of an independent fork.

7.3 This License does not claim to technically disable copies already distributed and run outside a service controlled by the Licensor. The freeze creates the legal consequences specified for the Enterprise's new acts; it is not a remote-destruction mechanism.

7.4 The Enterprise must prepare a reasonable continuity plan protecting its customers, independent users and the ability to export data under its control.

## 8. Enterprise group and anti-evasion

8.1 Controlled entities are aggregated to prevent the state change from being neutralized through a subsidiary, nominee or shell company.

8.2 Aggregation is based on actual, published control criteria. A minority investment without control power is not sufficient.

8.3 The Enterprise must disclose entities using the Software on its behalf or under its direction. Changes in control must be notified.

8.4 Identification mechanisms must be proportionate and comply with applicable data-protection rules. Unnecessary personal data must not be collected.

## 9. Version-immutable policy, log and verification

9.1 Each policy version is identified, published, signed and accompanied by a SHA-256 hash, tests, calculation rules and change history.

9.2 No change to weights, thresholds or effects applies retroactively to an accepted version. Any new policy requires a new version, notice and acceptance as required by applicable law.

9.3 Events, transitions and rebuttal decisions are recorded in an append-only log accessible to the relevant parties. Attestations may use signatures and transparency logs; they do not turn a signed statement into irrefutable truth.

9.4 The function must be built, tested and verified by multiple independent parties. No single actor may silently alter the policy or rewrite history.

## 10. Appeal and independent review

10.1 The Enterprise may challenge identity, source, age, category, score, calculation, proportionality of a consequence or acceptance/rejection of a rebuttal.

10.2 The Independent Third Party verifies whether inputs comply with the published policy. It does not replace the function with a discretionary commercial-opportunity assessment.

10.3 Any material error results in score correction and restoration of the corresponding state. Financial consequences of error are handled under Schedule B.

10.4 Appeal procedures and costs must be accessible to an SME; they must not make contestation economically impossible.

## 11. Third-party and fork protection

11.1 Licenses already granted to independent recipients remain governed by their own terms and are not automatically terminated by a state change affecting the Enterprise.

11.2 An independent fork, reimplementation or competing product is not, by itself, an Indicator of suspicion.

11.3 Project trademarks, names and logos may be governed by a separate policy so forks can distinguish themselves without impersonating the original project.

## 12. Relationship with public law

12.1 DCL states are provisional contractual measures. They are not a competition-authority decision, judicial finding of abuse of dominance or criminal conclusion.

12.2 This License does not change mandatory rules on burden of proof, competition, personal data, consumer protection, sanctions or access to justice.

12.3 Where a mandatory applicable rule conflicts with this License, that rule prevails to the required extent. The affected clause is interpreted or adjusted without invalidating other provisions where law permits.

## 13. Data, confidentiality and security

13.1 Data collected must be limited to what is necessary to assess Indicators and apply states.

13.2 Trade secrets are handled by an independent auditor under a confidentiality and minimization procedure.

13.3 Personal data are processed under applicable law; rights of affected natural persons are preserved.

## 14. Term, versions and governing law

14.1 This License applies to the Software version and DCL policy identified in the `DCL-NOTICE`.

14.2 A state change applies from the date/time entered in the public log or notified to the Enterprise, as provided by policy. It does not create retroactive fees for periods before the state change.

14.3 Governing law: **[complete after jurisdiction selection and local legal review]**. Court or alternative dispute forum: **[complete]**.

## Schedule A — Indicator families and pilot weights

| Family | Weight |
|---|---:|
| Enclosure / lock-in | 22 |
| Fork / compatibility obstruction | 18 |
| Asymmetric extraction | 16 |
| Governance capture | 14 |
| Retaliation / exclusion | 12 |
| Transparency obstruction | 10 |
| Systemic dependency | 8 |

Source coefficients: public artifact 1.00; independent reproduction 0.90; corroborated report 0.70; single source 0.40; unverified tip 0.20. Time decay: 180-day half-life. State boundaries: exactly 0 (free only), any positive score (light restriction), 20 (medium), 40 (strong), 60 (provisional paid) and 80 (freeze).

## Schedule B — Mandatory financial schedule

**Must be published before operational adoption.** This draft sets no universal percentage. The schedule must specify at least: revenue or usage base; rate or fee bands; period; cap; accounting evidence required; verifier; treatment of provisional payments; refund/credit after accepted rebuttal; audit costs; independent escrow account; conflict-of-interest rules. If the schedule is not completed and published, the version must not be used to trigger a paid state.

## Schedule C — Pilot version parameters

- Policy: `DCL-POLICY-0.1.1`
- Reference code: `engine/dcl.py`
- Simulator: `engine/dcl_simulator.html`
- SHA-256 hash: **`eb3d9f597ca730092aeee08e5e79a105c99aacda4037fd9e8edf309cac539fc6`**
- States: FREE / LIGHT_RESTRICTION / MEDIUM_RESTRICTION / STRONG_RESTRICTION / PROVISIONAL_PAID / FROZEN
- Status: research draft; not court-validated; not OSI-approved; not calibrated on a real-world pilot.