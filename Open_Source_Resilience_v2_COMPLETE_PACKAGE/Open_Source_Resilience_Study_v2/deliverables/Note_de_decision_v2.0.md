# NOTE DE DÉCISION
## Quelle stratégie protège le mieux l'Open Source contre la capture économique ?

**Open Source Resilience — version 2.0 — 24 décembre 2026**

## Décision en une phrase

Ne pas placer de seuil de chiffre d'affaires dans la licence d'un logiciel que l'on souhaite qualifier d'Open Source ; utiliser une licence OSI adaptée à chaque composant et protéger la résilience par la gouvernance indépendante, la chaîne de droits, les marques communautaires, l'interopérabilité, le financement des mainteneurs et l'application du droit de la concurrence.

## Pourquoi cette décision

L'Open Source Definition exige la non-discrimination et ne permet pas de réserver un domaine d'utilisation aux petites entreprises ou aux particuliers. Un seuil de revenu est donc incompatible avec le label OSI pour le logiciel concerné [R1-R3]. Il peut être utilisé dans une stratégie source-available, mais il faut alors le dire clairement.

L'AGPL-3.0 est le candidat le plus pertinent lorsque le risque précis est qu'un acteur modifie le cœur d'un logiciel serveur et l'exploite à distance sans partager ces modifications avec les utilisateurs du service. La section 13 impose alors une offre d'accès au code source correspondant de la version modifiée. Elle ne force pas la publication de l'ensemble de l'infrastructure d'hébergement et ne crée pas de redevance pour un service qui utilise le code inchangé [R4].

Les cas Redis/Valkey et Terraform/OpenTofu montrent que les forks peuvent préserver une base ouverte après un changement de licence, mais qu'ils ont besoin de mainteneurs, d'un financement et d'une gouvernance crédible [R18-R20].

L'économie de l'IA dépasse le code. L'OCDE relève des risques de concentration dans le cloud, les GPU, les centres de données, l'énergie, les données et l'intégration verticale ; Synergy estime que les trois premiers fournisseurs de cloud représentent ensemble 61 % des dépenses mondiales d'infrastructure cloud au T3 2026 [R14-R15]. Une licence ne peut pas redistribuer seule ces actifs.

## Solution recommandée : Open Source Resilience Stack

| Pilier | Mécanisme recommandé | Indicateur de succès |
|---|---|---|
| 1. Liberté juridique | Apache-2.0 pour SDK/libs ; AGPL-3.0 pour noyau serveur modifié à distance ; GPL-3.0/MPL-2.0 selon usage | Licences claires, compatibilité vérifiée, obligations source exécutées |
| 2. Anti-relicence unilatérale | DCO inbound=outbound, contribution sans cession générale par défaut, chaîne de droits vérifiée | Pas de droit de relicence discrétionnaire détenu par un sponsor unique |
| 3. Gouvernance | Fondation/steward neutre, conseil pluraliste, décisions publiques, procédure renforcée de changement de licence | Aucun employeur ne contrôle seul conseil, marque et roadmap |
| 4. Marque | Marque communautaire et politique de compatibilité transparente | Forks reconnaissables et utilisateurs protégés contre la confusion |
| 5. Interopérabilité | API et formats ouverts, exports complets, outils de migration, déploiement multi-cloud | Exercice annuel de sortie et de fork réussi |
| 6. Financement | Support, maintenance contractuelle, adhésions, dons, subventions, fonds de sécurité | Au moins trois sources de financement ; concentration des sponsors publiée |
| 7. Politique publique | DMA, Data Act, concurrence, commande publique et standards ouverts | Coûts de sortie réduits et obstacles documentés/traités |

## Choix de licence par défaut

- Bibliothèques, SDK et interfaces : Apache-2.0 si l'adoption et la compatibilité priment.
- Serveur dont le risque principal est la modification exploitée à distance : AGPL-3.0.
- Applications distribuées où le partage des versions distribuées est essentiel : GPL-3.0.
- Modules isolables qui nécessitent une réciprocité par fichier : MPL-2.0.
- FSL/BUSL/SSPL ou licence à seuil : seulement si le producteur accepte un régime source-available/non-OSI et explique cette décision sans employer abusivement le label Open Source.

## Pourquoi aucun seuil n'est proposé

Le chiffre d'affaires ne mesure pas précisément la valeur extraite, la puissance de marché, les contributions ou le coût de maintenance. Les filiales, groupes, coentreprises, revenus groupés, activités à pertes et revenus indirects rendent le mécanisme coûteux et contestable. Les exemples Mistral (20 M$ mensuels pour certains modèles) et Meta (700 M d'utilisateurs actifs mensuels pour certaines versions de Llama) montrent des déclencheurs commerciaux distincts, pas un seuil universel prouvé [R10, R13].

## Ce que la solution ne promet pas

Elle ne garantit pas qu'un hyperscaler paiera les mainteneurs, ne supprime pas les économies d'échelle, ne rend pas les GPU ou le cloud concurrentiels et ne bannit pas tous les services commerciaux. Elle réduit plutôt la dépendance, préserve les forks, rend certaines modifications réciproques et crée des voies de financement et de recours.

## Décisions à prendre avant publication

1. Cartographier les composants et leur mode d'exploitation.
2. Choisir les licences par composant et auditer les dépendances.
3. Décider qui détient les droits sur le code initial et les contributions futures.
4. Adopter une charte de gouvernance empêchant un sponsor de changer seul licence, marque ou roadmap.
5. Mettre en place le test de fork, le test de migration cloud et un financement minimum de maintenance.
6. Faire valider le texte final par un avocat spécialisé en propriété intellectuelle, droit des logiciels et concurrence dans les pays ciblés.

## Critère de vérité

La stratégie sera considérée comme utile uniquement si une équipe indépendante peut forker, construire, maintenir, distribuer et déployer le projet sans permission ni accès privilégié de l'entreprise fondatrice, et si un utilisateur peut changer de fournisseur sans perdre ses données ni sa capacité d'exploitation.

*La note synthétise le rapport complet. Elle ne constitue pas un avis juridique.*

## Références essentielles

[R1] https://opensource.org/definition-annotated  
[R2] https://opensource.org/osd  
[R3] https://opensource.org/faq  
[R4] https://opensource.org/license/AGPL-3.0  
[R10] https://help.mistral.ai/en/articles/347393-under-which-license-are-mistral-s-open-models-available  
[R13] https://dev.meta.ai/llama/llama4/license  
[R14] https://www.oecd.org/en/publications/artificial-intelligence-markets_d531d73f-en/full-report.html  
[R15] https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion  
[R18] https://redis.io/blog/agplv3/  
[R19] https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community  
[R20] https://www.linuxfoundation.org/press/announcing-opentofu
