# Dynamic Commons License (DCL) v0.1 — Project pack / Dossier projet

**Date / Date:** 24 December 2026  
**Status / Statut:** research prototype and contract draft; not production-ready; not legally validated; not OSI-approved.

## FR — Ce que contient ce dossier

La **Dynamic Commons License (DCL)** est une proposition de licence conditionnelle à états dynamiques. Sa fonction publique calcule un score de soupçon à partir d'indicateurs définis et versionnés. L'état de l'entreprise évolue automatiquement : gratuit (uniquement si score nul) → restriction légère (tout score positif) → restriction moyenne → restriction forte → payant provisoire → gel. Il n'est pas nécessaire d'attendre une condamnation définitive pour une transition contractuelle provisoire ; l'entreprise doit répondre aux indicateurs et produire les éléments permettant de revenir au régime gratuit.

Le rapport explique pourquoi une nouvelle licence est étudiée : les licences permissives et copyleft actuelles règlent principalement les permissions et obligations sur le code ; les licences source-available connues imposent plutôt des restrictions d'usage fixes ou une conversion à date fixe. Les modèles examinés ne réunissent pas, dans leurs textes publiés, le score public de soupçon, les états gradués, la bascule ciblée entreprise et la charge contractuelle de réfutation proposés par DCL.

### Livrables

- `deliverables/Rapport_DCL_FR_v0.1.pdf` et `.docx` — étude complète en français.
- `deliverables/Report_DCL_EN_v0.1.pdf` et `.docx` — full English report.
- `deliverables/DCL_License_Draft_FR_v0.1.pdf` et `.docx` — projet de licence en français.
- `deliverables/DCL_License_Draft_EN_v0.1.pdf` et `.docx` — English draft license.
- `deliverables/Specification_Fonction_DCL_FR_v0.1.pdf` et `.docx` — spécification technique.
- `deliverables/DCL_Function_Spec_EN_v0.1.pdf` et `.docx` — English function specification.
- `deliverables/Design_System_DCL_FR_EN_v0.1.pdf` et `.docx` — charte graphique bilingue.
- `deliverables/DCL_Risk_State_Simulator_v0.1.xlsx` — simulateur formule/états, scénarios, politique, frais et sources.
- `engine/dcl.py` — moteur de référence Python.
- `engine/dcl_simulator.html` — simulateur HTML hors ligne.
- `engine/tests/test_dcl.py` — suite de tests automatisés.
- `engine/policy/dcl_policy_v0.1.1.json` — politique pilote publiée et versionnée.
- `engine/DCL_RELEASE_MANIFEST.json` — empreintes SHA-256 du moteur, du simulateur, de la politique et du classeur.

### États du prototype

| Score | État | Effet pour l'entreprise ciblée |
|---|---|---|
| 0 exactement | FREE | Gratuit tant que le score est nul |
| 0,01–19,99 | LIGHT_RESTRICTION | Toute suspicion positive déclenche une restriction légère |
| 20–39,99 | MEDIUM_RESTRICTION | Restrictions moyennes |
| 40–59,99 | STRONG_RESTRICTION | Restrictions fortes ; nouveaux déploiements suspendus |
| 60–79,99 | PROVISIONAL_PAID | Bascule automatique vers le payant provisoire |
| 80–100 | FROZEN | Gel des nouveaux actes couverts par l'entreprise |

Le score est déclenché par des indicateurs de captation/verrouillage, obstruction aux forks, extraction asymétrique, capture de gouvernance, représailles/exclusion, obstruction à la transparence et dépendance systémique. La taille, le chiffre d'affaires et la réussite ne sont pas des entrées directes.

### Limites non négociables

- Le score est un état contractuel provisoire, pas une preuve de culpabilité ni une décision de droit de la concurrence.
- Les poids (22/18/16/14/12/10/8), coefficients de source, décroissance de 180 jours et bornes 0/0,01/20/40/60/80 sont des paramètres de pilote, non des valeurs empiriquement validées.
- La charge de réfutation est contractuelle : l'entreprise doit documenter sa réponse ; cela ne change pas les règles impératives de preuve dans une procédure publique.
- Le passage `PROVISIONAL_PAID` exige un barème publié avant adoption, une assiette claire, un tiers séquestre, des règles de remboursement et un audit indépendant. Le barème reste volontairement incomplet dans cette version : ne pas déployer en production.
- Le gel ne peut pas effacer à distance toutes les copies déjà distribuées. Les droits des utilisateurs indépendants et destinataires en aval ne sont pas automatiquement supprimés par l'état d'une entreprise.
- Le prototype ne comprend pas encore l'annuaire réel des groupes, les signatures multi-parties, le journal append-only déployé, les paiements, l'intégration GitHub, une API de production ni un contrôle technique des copies hors ligne.
- Les douze tests valident des comportements logiciels, pas l'efficacité réelle, la validité juridique ou la qualité du score dans le monde réel.

## EN — What this pack contains

The **Dynamic Commons License (DCL)** is a proposed conditional, state-based license. A public, versioned function scores suspicion indicators and automatically changes the targeted enterprise's license state: free (zero score only) → light restriction (any positive score) → medium restriction → strong restriction → provisional paid → freeze. It does not wait for a final legal finding before a provisional contractual transition; the enterprise must address the indicators and provide material to regain free status.

The reports explain why a new license is being explored: existing permissive and copyleft licenses primarily govern code permissions and obligations; known source-available models generally use fixed use restrictions or a fixed-date conversion. The examined published texts do not combine DCL's public suspicion score, graduated state changes, enterprise-specific switching and contractual rebuttal burden.

### Important limits

The score is not a legal finding. All weights and thresholds are pilot parameters, not empirically validated. The enterprise's response burden is contractual and cannot rewrite public competition-law burdens of proof. The paid state must not be activated in production until a published tariff and independent escrow/refund/audit arrangements exist. The freeze cannot remotely disable already distributed offline copies or automatically terminate independent downstream users' rights. This is a research prototype, not a production service or legal opinion.

## Quick run / Exécution rapide

From `engine/`:

```bash
python -m unittest discover -s tests -v
```

Open `engine/dcl_simulator.html` in a modern browser to use the offline interactive simulator. It transmits no data.

## Research and source checking

See `sources/SOURCE_REGISTER_FR_EN.md` and `research/RESEARCH_BASELINE_FR_EN.md`. URLs are listed for independent verification. Legal review is required in each target jurisdiction.

## Versioned policy hash

`DCL-POLICY-0.1.1` SHA-256: `eb3d9f597ca730092aeee08e5e79a105c99aacda4037fd9e8edf309cac539fc6`.

The policy hash is calculated over the reference engine's canonical policy payload. The separate release manifest also records SHA-256 digests of the Python engine, HTML simulator, JSON policy and workbook. Hashes detect byte changes when checked against an independently retained copy; they are not digital signatures, proof that source indicators are true, or a substitute for a deployed multi-party signing and transparency system.
