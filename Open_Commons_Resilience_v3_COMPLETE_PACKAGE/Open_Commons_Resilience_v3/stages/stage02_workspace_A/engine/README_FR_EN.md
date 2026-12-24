# OCRF Reference Engine / Moteur de référence OCRF

## What it is / Nature
A transparent pilot reference implementation of a three-track resilience process: license compliance, commons resilience, and competition-law evidence review. It is not a license, legal interpreter, audit opinion, or regulator.

Une implémentation de référence transparente d'une procédure à trois voies : conformité de licence, résilience du commun et revue de faits de concurrence. Ce n'est ni une licence, ni un interprète juridique, ni un avis d'audit, ni une autorité.

## Run / Exécution
```bash
cd engine
python -m unittest discover -s tests -v
python - <<'PY'
import json
from ocrf import evaluate_dict
with open('example_snapshot.json', encoding='utf-8') as f:
    print(json.dumps(evaluate_dict(json.load(f)), indent=2, ensure_ascii=False))
PY
```

## Critical guardrails / Garde-fous essentiels
- No revenue or company-size test.
- No automatic license termination from risk metrics.
- License status requires human-reviewed legal facts.
- Downstream rights are not globally revoked.
- Market conduct indicators trigger human review only.
- Numeric policy triggers are pilot settings, not scientific or legal constants.
- The engine must be forkable and must not phone home.

- Aucun test de chiffre d'affaires ou de taille d'entreprise.
- Aucune terminaison automatique à partir d'indicateurs de risque.
- Le statut de licence exige des faits juridiques revus par une personne habilitée.
- Les droits en aval ne sont pas révoqués globalement.
- Les indices de conduite de marché déclenchent uniquement une revue humaine.
- Les seuils numériques sont des paramètres de pilote, pas des constantes scientifiques ou juridiques.
- Le moteur doit être forkable et ne doit pas appeler un serveur central pour fonctionner.
