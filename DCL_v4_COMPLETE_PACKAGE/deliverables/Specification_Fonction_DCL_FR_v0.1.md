---
title: "Spécification technique — Fonction DCL"
subtitle: "Calcul du soupçon, transitions et invariants"
date: "24 December 2026"
lang: fr-FR
---

\newpage


## 1. Mission

La fonction DCL transforme un ensemble d'indicateurs de soupçon en état d'autorisation pour une entreprise identifiée. Elle est conçue pour agir avant qu'une infraction soit prouvée définitivement : un indicateur traçable peut modifier le score ; le score modifie automatiquement l'état ; l'entreprise produit ensuite les éléments de réfutation.

La fonction n'est pas un moteur de jugement du droit de la concurrence. Elle calcule une conséquence contractuelle provisoire préalablement acceptée.

## 2. Entrées

Chaque indicateur comprend :
- identifiant unique ;
- famille d'indicateur ;
- gravité de 1 à 5 ;
- classe de source ;
- horodatage ISO-8601 ;
- nombre de répétitions (1 à 4) ;
- facteur d'impact (0,8 à 1,25) ;
- état de réfutation : pending / accepted / rejected / not_submitted ;
- référence publique ou empreinte du document.

Les données de chiffre d'affaires, taille, valorisation, nombre d'employés et réussite commerciale ne sont pas des entrées de score.

## 3. Familles et poids

| Clé | Famille | Poids |
|---|---|---:|
| enclosure_lock_in | Captation / verrouillage | 22 |
| anti_fork_compatibility | Obstruction aux forks / compatibilité | 18 |
| asymmetric_extraction | Extraction asymétrique | 16 |
| governance_capture | Capture de gouvernance | 14 |
| retaliation_exclusion | Représailles / exclusion | 12 |
| transparency_obstruction | Obstruction à la transparence | 10 |
| systemic_dependency | Dépendance systémique | 8 |

## 4. Classes de source

| Clé | Description | Coefficient |
|---|---|---:|
| public_artifact | Artefact public reproductible | 1,00 |
| independent_reproduction | Reproduction indépendante | 0,90 |
| corroborated_report | Rapport corroboré par éléments indépendants | 0,70 |
| single_source_report | Source unique identifiable | 0,40 |
| unverified_tip | Indice non vérifié | 0,20 |

Le coefficient mesure la traçabilité et la possibilité de vérification du signal, non la preuve juridique d'un abus.

## 5. Formule

`freshness = 2 ^ (-age_days / 180)`  
`recurrence = min(1.45, 1 + 0.15 * (recurrences - 1))`  
`signal_i = (severity / 5) * source_reliability * recurrence * impact_factor * freshness`  
`category_score = category_weight * min(1, sum(signal_i in category))`  
`score = min(100, sum(category_score))`

Un indicateur dont la réfutation est acceptée est retiré du score. Si l'entreprise ne répond pas après le délai contractuel, un signal additionnel d'obstruction à la transparence est ajouté. Les signaux vieillissent avec une demi-vie de 180 jours.

## 6. Machine à états

| Score | État | Action |
|---:|---|---|
| 0 exactement | FREE | Autorisation gratuite tant qu'aucun indicateur actif ne contribue au score |
| 0,01–19,99 | LIGHT_RESTRICTION | Restriction légère et réversible ; réponse sous 15 jours |
| 20–39,99 | MEDIUM_RESTRICTION | Pas de nouveaux déploiements de production ni de nouvelles sous-licences aux filiales ; usage existant maintenu temporairement ; réponse sous 10 jours |
| 40–59,99 | STRONG_RESTRICTION | Pause de tous nouveaux déploiements, nouveaux clients et extensions aux filiales ; continuité/sécurité seulement ; réponse sous 5 jours |
| 60–79,99 | PROVISIONAL_PAID | Bascule automatique en payant provisoire ; paiement selon barème versionné vers séquestre ; réponse sous 5 jours ouvrables |
| 80–100 | FROZEN | Gel des nouveaux actes de copie, modification, déploiement, distribution et mise à jour par l'entreprise visée ; appel d'urgence sous 48 h |

La transition est automatique une fois les indicateurs enregistrés selon le schéma. Un recours ne suspend pas automatiquement l'état ; un tiers indépendant peut suspendre seulement en cas d'erreur matérielle d'identité, d'altération, de falsification manifeste ou d'erreur de calcul susceptible de changer l'état.

## 7. Réfutation et charge contractuelle

L'entreprise doit répondre à chaque indicateur et fournir les documents qu'elle contrôle. Une réponse générale n'est pas suffisante. La réfutation acceptée retire l'indicateur et relance le calcul. L'absence de réponse à l'expiration du délai ajoute un signal de transparence. Cette règle ne transfère pas la charge légale de preuve dans les procédures de concurrence publiques.

## 8. Invariants

- Les mêmes entrées et la même version de politique donnent le même résultat.
- Les poids et seuils d'une version ne peuvent pas être modifiés silencieusement.
- Le hash de politique est calculé sur la configuration canonique.
- Le score vise une entreprise et son groupe contrôlé, pas tous les utilisateurs.
- Les licences de tiers indépendants ne sont pas automatiquement terminées.
- Un fork indépendant n'est pas, en soi, un indicateur.
- Les copies auto-hébergées déjà distribuées ne peuvent pas être désactivées à distance par la fonction seule.
- Le score est un état contractuel provisoire, pas une décision publique d'abus.

## 9. Intégrité et déploiement

Architecture recommandée pour un pilote :
1. Registre des indicateurs avec références publiques et empreintes de pièces ;
2. API de calcul déterministe ;
3. politique signée et versionnée ;
4. journal append-only ;
5. attestations signées par plusieurs validateurs indépendants ;
6. registre des entités contrôlées ;
7. portail de réfutation ;
8. compte séquestre administré indépendamment ;
9. interface d'appel ;
10. export de l'évaluation en JSON.

Sigstore et in-toto sont des briques possibles pour signer les artefacts et documenter des étapes de chaîne logicielle. Ils n'établissent pas la véracité d'une accusation. Une blockchain n'est pas nécessaire par défaut : un journal append-only signé, audité et répliqué peut suffire.

## 10. Limites du prototype livré

Le moteur Python et le simulateur HTML exécutent le calcul, les transitions et l'export JSON. Ils ne comprennent pas encore : registre d'identité des groupes, signatures multi-parties, journal append-only déployé, gestion de paiement, intégration GitHub, API de production, vérification juridique ou kill switch distribué. Le prototype ne peut pas désactiver les copies sources déjà distribuées. Les douze tests automatisés contrôlent le comportement de référence, pas le monde réel.

## 11. Critères d'acceptation du pilote

- 100 % des transitions reproductibles à partir du journal ;
- 0 changement rétroactif de politique ;
- 0 changement de score fondé seulement sur chiffre d'affaires ou taille ;
- taux de faux positifs mesuré et publié ;
- délai et coût de recours mesurés ;
- taux de réfutation accepté mesuré ;
- aucun paiement provisoire contrôlé directement par l'accusateur ;
- droits des tiers indépendants testés ;
- scénarios de contournement et d'attaque testés ;
- analyse de données personnelles et sécurité terminée avant production.