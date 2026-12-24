# Stage 02 — Dynamic function and prototype

Date: 24 December 2026

## Prototype: Open Commons Resilience Function (OCRF)

The prototype is deliberately not a self-executing license and not a private court. It is a deterministic, public, forkable reference engine with three separated tracks:

1. **LCE — License Compliance Engine**: records license evidence and the recipient-specific legal state. It requires a human-reviewed legal determination before it records effective termination. It follows the governing license, its cure provisions and applicable law.
2. **CRE — Commons Resilience Engine**: detects continuity/capture risks such as concentrated merge/release authority, low Contributor Absence Factor, lack of independent release paths, missing reproducible builds, failed export tests, concentrated control of trademarks/keys/repositories and missing succession plans. It triggers WATCH/AUDIT/CONTINGENCY measures, never a copyright sanction.
3. **MCR — Market Conduct Review**: records indicators such as refusal of interoperability, tying, discriminatory access, data lock-in, exclusionary terms, acquisition of nascent rivals, control of scarce inputs and retaliation. It produces a human competition-law review file, never an automatic monopoly or abuse verdict.

## Key design decision

The ship does not sink because it is large, successful or profitable. It takes on water when the evidence shows that it is closing exit routes, capturing essential community assets, blocking interoperability, or using dependencies to make the commons unusable by others. The function measures those risks separately and applies proportionate remedies.

## Dynamic sanctions and safeguards

- Technical and governance signals are observable and testable; they trigger remediation and continuity mechanisms.
- Copyright-license termination is recipient-specific and only where the license and applicable law make it effective.
- GPLv3 section 8 is an existing example of automatic termination and cure/reinstatement mechanics; it also protects licenses of downstream recipients from being terminated solely because an upstream recipient lost its rights.
- A global automatic switch that makes all past copies paid or revokes all recipients' rights is rejected as legally and technically unsafe.
- Competition-law findings require jurisdiction, market definition, power, conduct, effects, justifications and due process.

## Why “inviolable” is not an honest technical claim

A public deterministic function can still be affected by its inputs, identity attestations, keys, software supply chain, governance that approves new policy versions, and the ability to fork the implementation. Facts like corporate control, economic dependence, relevant markets and exclusionary effects are not all machine-verifiable. The target is therefore **tamper-evident, versioned, signed and contestable**, not absolutely inviolable. A central operator with unilateral power to update or block the function would itself become a capture point.

## Implementation status

- Python reference implementation: `engine/ocrf.py`.
- Nine automated tests pass: clean project; large company not automatically sanctioned; no independent release path; export failure; unreviewed allegation; reviewed recipient-specific termination; cure/reinstatement; market-review-only indicators; invalid input rejection.
- Spreadsheet simulator: `deliverables/OCRF_Dynamic_Resilience_Simulator_v3.0.xlsx`.
- The simulator and engine are pilot/reference artifacts. They do not include production cryptographic signatures, independent oracle governance, a decentralized deployment, external audit attestation, court integration or legal enforcement infrastructure.
- Numeric thresholds are provisional governance triggers, not scientifically proven universal constants.
