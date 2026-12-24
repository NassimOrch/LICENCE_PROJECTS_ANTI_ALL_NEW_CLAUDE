---
title: "Technical Specification — DCL Function"
subtitle: "Suspicion scoring, state transitions and invariants"
date: "24 December 2026"
lang: en-US
---

\newpage


## 1. Mission

The DCL function turns a set of suspicion indicators into an authorization state for an identified enterprise. It is designed to act before an infringement is finally proven: a traceable indicator can change the score; the score changes the state automatically; the enterprise then supplies rebuttal material.

The function is not a competition-law adjudication engine. It calculates a provisional contractual consequence accepted in advance.

## 2. Inputs

Each Indicator includes:
- unique identifier;
- indicator family;
- severity from 1 to 5;
- source class;
- ISO-8601 timestamp;
- recurrence count (1 to 4);
- impact factor (0.8 to 1.25);
- rebuttal state: pending / accepted / rejected / not_submitted;
- public reference or document digest.

Revenue, company size, valuation, employee count and commercial success are not score inputs.

## 3. Families and weights

| Key | Family | Weight |
|---|---|---:|
| enclosure_lock_in | Enclosure / lock-in | 22 |
| anti_fork_compatibility | Fork / compatibility obstruction | 18 |
| asymmetric_extraction | Asymmetric extraction | 16 |
| governance_capture | Governance capture | 14 |
| retaliation_exclusion | Retaliation / exclusion | 12 |
| transparency_obstruction | Transparency obstruction | 10 |
| systemic_dependency | Systemic dependency | 8 |

## 4. Source classes

| Key | Description | Coefficient |
|---|---|---:|
| public_artifact | Reproducible public artifact | 1.00 |
| independent_reproduction | Independent reproduction | 0.90 |
| corroborated_report | Report corroborated by independent elements | 0.70 |
| single_source_report | Identifiable single source | 0.40 |
| unverified_tip | Unverified lead | 0.20 |

The coefficient measures traceability and ability to verify the signal, not legal proof of abuse.

## 5. Formula

`freshness = 2 ^ (-age_days / 180)`  
`recurrence = min(1.45, 1 + 0.15 * (recurrences - 1))`  
`signal_i = (severity / 5) * source_reliability * recurrence * impact_factor * freshness`  
`category_score = category_weight * min(1, sum(signal_i in category))`  
`score = min(100, sum(category_score))`

An Indicator with an accepted rebuttal is removed from the score. If the enterprise does not respond by the contractual deadline, a separate transparency-obstruction signal is added. Signals age with a 180-day half-life.

## 6. State machine

| Score | State | Action |
|---:|---|---|
| Exactly 0 | FREE | Full free authorization while no active indicator contributes to the score |
| 0.01–19.99 | LIGHT_RESTRICTION | Light, reversible restriction; response due in 15 days |
| 20–39.99 | MEDIUM_RESTRICTION | No new production deployments or affiliate sublicensing; existing use temporarily continues; response due in 10 days |
| 40–59.99 | STRONG_RESTRICTION | Pause all new deployments, customer onboarding and affiliate expansion; continuity/security only; response due in 5 days |
| 60–79.99 | PROVISIONAL_PAID | Automatic switch to provisional paid; payment under versioned schedule into escrow; response due in 5 business days |
| 80–100 | FROZEN | Freeze new copying, modification, deployment, distribution and updating by the targeted enterprise; emergency appeal within 48 hours |

The transition is automatic once indicators are recorded under the schema. An appeal does not automatically stay the state; an independent third party may stay it only for material identity error, tampering, manifest falsification or calculation error likely to change the state.

## 7. Rebuttal and contractual burden

The enterprise must answer each indicator and provide records under its control. A general answer is insufficient. Accepted rebuttal removes the indicator and reruns the calculation. Failure to respond after the deadline adds a transparency signal. This rule does not transfer the statutory burden of proof in public competition proceedings.

## 8. Invariants

- Same inputs and same policy version produce same result.
- Weights and thresholds for a version cannot be silently changed.
- Policy hash is computed from canonical configuration.
- Score applies to an enterprise and its Controlled Group, not all users.
- Independent third-party licenses are not automatically terminated.
- An independent fork is not, by itself, an Indicator.
- Already distributed self-hosted source copies cannot be remotely disabled by the function alone.
- Score is a provisional contractual state, not a public finding of abuse.

## 9. Integrity and deployment

Recommended pilot architecture:
1. Indicator registry with public references and evidence digests;
2. deterministic calculation API;
3. signed, versioned policy;
4. append-only log;
5. attestations signed by multiple independent validators;
6. Controlled Group registry;
7. rebuttal portal;
8. independently administered escrow account;
9. appeal interface;
10. JSON assessment export.

Sigstore and in-toto are possible building blocks for signing artifacts and documenting software-supply-chain steps. They do not establish the truth of an accusation. Blockchain is not required by default: a signed, audited and replicated append-only log may be sufficient.

## 10. Limits of the delivered prototype

The Python engine and HTML simulator implement calculation, state transitions and JSON export. They do not yet include: enterprise-group identity registry, multi-party signatures, deployed append-only log, payment processing, GitHub integration, production API, legal verification or a distributed kill switch. The prototype cannot disable already distributed source copies. The twelve automated tests check reference behaviour, not the real world.

## 11. Pilot acceptance criteria

- 100% reproducible state transitions from the log;
- 0 retroactive policy changes;
- 0 score changes based only on revenue or size;
- measured and published false-positive rate;
- measured appeal time and cost;
- measured accepted-rebuttal rate;
- no provisional payment controlled directly by the accuser;
- independent third-party rights tested;
- evasion and attack scenarios tested;
- data-protection and security review completed before production.