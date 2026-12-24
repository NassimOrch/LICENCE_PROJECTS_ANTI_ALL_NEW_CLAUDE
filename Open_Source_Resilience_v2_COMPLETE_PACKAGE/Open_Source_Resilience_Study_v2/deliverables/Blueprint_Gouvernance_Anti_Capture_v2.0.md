# BLUEPRINT DE GOUVERNANCE ANTI-CAPTURE
## Charte de référence pour un projet Open Source durable

**Open Source Resilience — v2.0 — 24 décembre 2026**

> Objectif : rendre la capture unilatérale juridiquement, techniquement et institutionnellement difficile, sans retirer le droit à chacun d'utiliser, de modifier et de redistribuer le logiciel.

## 1. Principes constitutionnels

1. **Même licence pour tous.** Aucun droit d'utiliser le code ne varie selon le chiffre d'affaires, la taille, le nombre d'utilisateurs ou le secteur d'activité lorsque le projet se réclame de l'Open Source.
2. **Pas de contrôle unilatéral.** Aucun fondateur, sponsor, employeur ou titulaire de marque ne peut modifier seul la licence, la charte, la gouvernance ou la disponibilité des versions publiées.
3. **Droit de fork effectif.** Un fork de bonne foi doit pouvoir être construit et distribué à partir des sources publiques, sous réserve de la licence et des droits de tiers.
4. **Séparation des actifs.** Le code, les droits d'auteur, les brevets, les marques, les noms de domaine, les dépôts de paquets, la documentation et les infrastructures doivent être cartographiés séparément.
5. **Transparence des décisions.** Les règles de vote, financements, conflits d'intérêts et décisions de roadmap sont publics.
6. **Financement non capturant.** La contribution financière n'achète pas un veto technique ou une exclusivité de gouvernance.
7. **Portabilité comme critère produit.** L'utilisateur doit pouvoir exporter ses données et déployer le logiciel dans un environnement indépendant.

## 2. Structure recommandée

### Phase de démarrage

- Comité de mainteneurs de 3 à 7 personnes.
- Charte publiée dans le dépôt.
- DCO pour toutes les contributions, avec procédure corporate spécifique.
- Deux personnes au minimum pour administrer les comptes sensibles.
- Dépôts miroirs signés et releases reproductibles.

### Phase de maturité

- Fondation ou stewardship indépendant pour la marque, les fonds, les domaines et les règles de gouvernance.
- Conseil de 5 à 11 sièges avec limitation des sièges liés à un même employeur.
- Comité technique élu par les mainteneurs et contributeurs actifs.
- Comité de sécurité séparé avec procédure de divulgation responsable.
- Trésorier/administrateur des fonds avec rapport annuel.

### Règles de vote proposées

- Décisions courantes de maintenance : majorité simple du comité technique.
- Changements de roadmap structurants : majorité qualifiée de 2/3, RFC publique et délai minimum de commentaire.
- Changement de licence, de marque, de politique de contribution ou de statut juridique : majorité de 3/4 du conseil, majorité du comité technique et période d'opposition publique de 60 jours.
- Aucun vote ne peut rétroactivement retirer les droits accordés aux destinataires des versions déjà publiées, dans la mesure prévue par la licence et le droit applicable.

Ces seuils sont des propositions de gouvernance, non des exigences universelles. Les statuts doivent être rédigés et adaptés par un juriste au pays d'incorporation.

## 3. Politique de contribution et de propriété intellectuelle

### DCO / inbound = outbound

Le contributeur atteste qu'il peut proposer la contribution sous la licence affichée. Le DCO est léger et ne constitue ni une cession de copyright ni, à lui seul, un contrat avec le projet. Il peut limiter la capacité du projet à relicencier les contributions par rapport à un CLA plus large [R22].

### Contributions d'entreprises

- Exiger une attestation de l'employeur lorsque la contribution peut appartenir à l'entreprise.
- Préciser si l'employeur accorde les mêmes droits que la licence publique, ou des droits additionnels limités.
- Refuser une clause donnant au seul sponsor une faculté générale de relicence sans explication, vote et consentement clair.
- Conserver les contrats et autorisations dans un registre d'accès restreint, sans publier de données personnelles non nécessaires.

### Audit périodique

- Identifier les fichiers et contributions dont les droits sont détenus par une seule entité.
- Analyser les dépendances et les incompatibilités.
- Conserver une attribution par fichier et les identifiants SPDX.
- Vérifier les droits des fournisseurs, sous-traitants et employés.

## 4. Politique de marque

La marque sert à signaler la provenance et la conformité d'une distribution ; elle ne doit pas être utilisée pour interdire les forks de code. Le steward de marque doit :
- publier des règles de compatibilité et d'usage ;
- autoriser les forks à utiliser leur propre nom ;
- éviter de réserver le nom à un fournisseur commercial unique ;
- mettre en place un processus d'approbation et d'appel ;
- auditer les risques de confusion sans exiger que les forks contribuent au projet original.

Le droit d'utiliser le code sous une licence Open Source n'implique pas un droit d'utiliser la marque du projet [R23].

## 5. Financement et prévention de l'influence dominante

- Publier chaque année les revenus et dépenses du projet.
- Publier les principaux sponsors et leur part du budget.
- Limiter la part d'un seul sponsor dans le financement de base lorsque c'est possible ; cible initiale proposée : aucun sponsor ne couvre plus de 35 % des dépenses récurrentes sans plan de diversification sur 12 mois.
- Séparer le financement de la sécurité du pouvoir d'approuver les fonctionnalités.
- Financer explicitement documentation, triage, tests, CI, releases, mainteneurs et gestion de vulnérabilités.
- Maintenir au moins trois canaux de financement, dont un non-commercial lorsque possible.

La cible de 35 % est un indicateur de gouvernance proposé pour le pilote, non une norme empirique universelle.

## 6. Résilience technique et test de fork

Un audit annuel doit permettre à une équipe indépendante de :
1. récupérer les sources et les artefacts ;
2. vérifier les signatures et l'intégrité ;
3. construire le projet sans secrets privés ;
4. lancer les tests ;
5. produire une version distribuable ;
6. déployer sur un fournisseur cloud différent et sur site ;
7. migrer les données dans un format documenté ;
8. publier une version forkée sans autorisation du sponsor initial.

Échec à l'une de ces étapes = risque de dépendance à traiter, pas seulement une anomalie documentaire.

## 7. Interopérabilité et sortie

- API versionnées, documentées et testées.
- Formats d'export documentés et sans frais cachés.
- Migrations testées et non exclusivement accessibles par le service du fournisseur.
- Déploiement local ou multi-cloud documenté, lorsque réaliste.
- Liste publique des services externes non substituables.
- Indicateurs de temps et de coût de migration suivis semestriellement.

## 8. Indicateurs de suivi

| Indicateur | Seuil d'alerte pilote | Action |
|---|---:|---|
| Part des commits du premier employeur | >50 % sur 2 trimestres | Recruter/financer d'autres mainteneurs |
| Part du budget du premier sponsor | >35 % | Plan de diversification |
| Bus factor d'un module critique | 1 personne | Documentation et binôme |
| Test de fork | Échec | Corriger l'infrastructure et les dépendances propriétaires |
| Test de migration | Export incomplet | Ouvrir le format/API et retester |
| Releases sans SBOM/notice | >0 | Bloquer la release jusqu'à correction |
| Vote de licence dominé par un employeur | Toute domination | Revoir la composition du conseil et les statuts |

Les seuils sont des alertes de gouvernance proposées, à adapter après mesure de la base réelle.

## 9. Ce que cette charte ne prétend pas faire

La charte ne rend pas impossible toute relicence d'œuvres dont une société détient seule le copyright. Elle n'interdit pas à une entreprise d'offrir un service basé sur du code libre, ne crée pas de droit automatique à rémunération et ne remplace ni le droit des marques, ni le droit de la concurrence, ni le droit du travail. Elle donne des garde-fous vérifiables et rend la capture plus coûteuse et visible.

## 10. Références

- OSI, Open Source Definition : https://opensource.org/definition-annotated
- Linux Foundation, DCO guidance : https://bestpractices.linuxfoundation.org/ip/contribution-mechanisms-dco.html
- Apache Foundation, Contributor Agreements : https://www.apache.org/licenses/contributor-agreements.html
- Linux Foundation, Foundations and license integrity : https://www.linuxfoundation.org/blog/how-open-source-foundations-protect-the-licensing-integrity-of-open-source-projects
- Linux Foundation, Trademark usage : https://www.linuxfoundation.org/legal/tm-usage
- OpenSSF Best Practices Badge : https://openssf.org/projects/best-practices-badge/
- Open Source Collective : https://oscollective.org/projects/

*Document modèle. À adapter et faire valider juridiquement avant adoption.*
