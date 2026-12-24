# DCL reference engine / Moteur de référence DCL

## Run / Exécution
From this folder:

```bash
python -m unittest discover -s tests -v
```

Open `dcl_simulator.html` in a modern browser for the offline interactive score simulator. It sends no data to a server.

## What the engine does / Fonctionnement
- Computes a weighted suspicion score from seven indicator categories.
- Applies source-traceability weights, recurrence, impact and 180-day freshness decay.
- Removes indicators whose rebuttal has been accepted.
- Adds a separate transparency-obstruction signal when a contractual response deadline passes without a response.
- Maps the score to six entity-specific license states: FREE (zero score only), LIGHT_RESTRICTION, MEDIUM_RESTRICTION, STRONG_RESTRICTION, PROVISIONAL_PAID and FROZEN.
- Publishes a stable policy hash for the exact policy version.

## What it does not do / Limites
- It does not determine legal guilt or establish an abuse of dominance.
- It does not independently verify whether a source is truthful; validators must authenticate the signal record.
- It does not implement cryptographic multi-signature validation, a public append-only log, a production identity registry, payment processing, or a kill switch.
- It cannot disable copies of source code already distributed to self-hosted users.
- It has not been validated in a real enterprise pilot. Thresholds and weights are provisional.

## Burden shift / Renversement de la charge contractuelle
A signal can affect the score before a final legal finding. The enterprise is required by the proposed contract to produce evidence addressing each indicator. Accepted rebuttals remove the signal. A missed deadline creates a separate transparency signal. This is a contractual mechanism only; it does not reverse statutory burdens of proof in public competition proceedings.
