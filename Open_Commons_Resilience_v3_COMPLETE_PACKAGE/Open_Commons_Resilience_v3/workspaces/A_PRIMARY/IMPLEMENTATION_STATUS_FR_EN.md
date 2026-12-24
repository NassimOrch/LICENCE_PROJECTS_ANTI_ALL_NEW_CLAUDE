# Implementation status / État d'implémentation

## Français

OCRF v0.1 est un prototype de référence exécutable. Il démontre la séparation des décisions et des voies d'escalade. Il ne constitue ni une licence, ni un contrat intelligent déployé, ni une certification juridique, ni une autorité de concurrence. Neuf tests automatisés passent.

Non implémenté en production : signatures cryptographiques distribuées, ancrage externe des journaux, gouvernance d'oracles indépendante, identité d'entreprise vérifiée, audits tiers, mécanisme juridictionnel de recours, contrat intelligent déployé, intégration GitHub/GitLab/cloud. Ces éléments sont des exigences pour une phase pilote réelle, pas des fonctions que le prototype prétend déjà assurer.

La fonction n'est pas « inviolable ». Elle doit être résistante à la falsification, transparente, versionnée, auditable, répliquable et forkable. Toute modification de politique doit être signée, publiée avec un diff, approuvée selon un quorum multi-parties, non rétroactive et susceptible d'appel. La communauté doit toujours pouvoir remplacer ou forker le moteur.

## English

OCRF v0.1 is an executable reference prototype. It demonstrates separation of decisions and escalation tracks. It is not a license, a deployed smart contract, a legal certification, or a competition authority. Nine automated tests pass.

Not implemented for production: distributed cryptographic signatures, external anchoring of logs, independent oracle governance, verified corporate identity, third-party audits, jurisdictional appeal procedures, deployed smart contracts, or GitHub/GitLab/cloud integrations. These are requirements for a real-world pilot, not capabilities the prototype claims to provide.

The function is not “inviolable”. It should be tamper-evident, transparent, versioned, auditable, reproducible and forkable. Policy changes should be signed, published with a diff, approved under a multi-stakeholder quorum, non-retroactive and appealable. The community must always be able to replace or fork the engine.
