---
title: "Dynamic Commons License — Projet français"
subtitle: "Licence conditionnelle source-available · Version de recherche 0.1"
date: "24 December 2026"
lang: fr-FR
---

\newpage


**Projet de licence conditionnelle source-available à fonction de soupçon gradué**  
**Version de recherche — 24 décembre 2026 — Ne pas publier sans revue juridique**

## Avis de qualification

Ce projet ne revendique pas le statut de licence Open Source approuvée par l'OSI. La fonction peut restreindre les autorisations d'une entreprise en fonction d'un score comportemental et de son identité économique ; sa compatibilité avec l'Open Source Definition est incertaine et doit faire l'objet d'un examen formel. Le présent texte est un projet contractuel de recherche, pas un avis juridique.

## Préambule

Le Logiciel est mis à disposition pour favoriser la création, l'étude, la modification, la distribution et l'exploitation commerciale. Cette liberté repose sur le maintien d'un commun accessible et sur l'absence de captation qui rendrait les alternatives, les forks ou la continuité du projet impraticables.

La présente licence institue une fonction publique, versionnée et déterministe qui fait évoluer l'autorisation d'une Entreprise selon le niveau de soupçon résultant d'indicateurs prédéfinis. Un soupçon peut déclencher des restrictions provisoires sans attendre une décision définitive sur une violation ou un abus. L'Entreprise supporte la charge contractuelle de produire les éléments permettant de réfuter les indicateurs et de retrouver l'autorisation gratuite.

## 1. Définitions

1.1 **Logiciel couvert** : le code source, les versions, binaires, documentation technique et composants expressément identifiés dans le fichier `DCL-NOTICE` joint à la distribution. Les dépendances tierces ne sont pas incluses sauf mention expresse.

1.2 **Titulaire** : la personne ou entité identifiée dans le fichier `DCL-NOTICE` qui possède ou administre les droits nécessaires à la concession de la présente autorisation.

1.3 **Entreprise licenciée** : la personne morale qui accepte la présente licence pour un usage professionnel, commercial, de production, d'hébergement, de distribution ou d'intégration du Logiciel.

1.4 **Groupe contrôlé** : l'Entreprise licenciée et les entités sur lesquelles elle exerce directement ou indirectement un contrôle, notamment par la majorité des droits de vote, le pouvoir de nommer la direction ou un contrôle de fait. Le seul investissement minoritaire passif ne suffit pas.

1.5 **Indicateur** : un événement, artefact, document, comportement observable ou signalement classé dans l'une des familles de l'Annexe A. Un indicateur n'est pas une conclusion juridique.

1.6 **Indice de soupçon** : le score numérique calculé par la Fonction DCL à partir des indicateurs actifs, de leur gravité, traçabilité, répétition, impact et ancienneté.

1.7 **Fonction DCL** : le moteur public défini par la politique `DCL-POLICY-0.1.1`, dont le code, la configuration, les tests et le hash sont publiés avec cette version.

1.8 **État de licence** : le niveau d'autorisation appliqué à l'Entreprise licenciée et à son Groupe contrôlé : Gratuit (score nul uniquement), Restriction légère, Restriction moyenne, Restriction forte, Payant provisoire ou Gelé.

1.9 **Réfutation acceptée** : la reconnaissance, selon les critères publiés, qu'un indicateur est faux, mal attribué, incomplet, périmé, proportionné à une nécessité technique ou corrigé. La réfutation acceptée retire l'indicateur du calcul.

1.10 **Tiers indépendant** : une personne ou entité qui n'est pas contrôlée par le Titulaire, l'Entreprise licenciée ou un concurrent directement intéressé à la sanction.

## 2. Autorisation initiale gratuite

2.1 Sous réserve du présent texte, le Titulaire concède à l'Entreprise licenciée, à l'état initial `FREE`, une autorisation mondiale, non exclusive et sans redevance de recevoir, exécuter, copier, étudier, modifier et distribuer le Logiciel couvert, sous réserve des droits de tiers et des notices applicables.

2.2 L'autorisation gratuite est soumise dès son acceptation aux transitions d'état prévues par la Fonction DCL. L'Entreprise reconnaît expressément que son autorisation peut devenir restreinte, provisoirement payante ou gelée lorsque l'Indice de soupçon atteint les seuils publiés.

2.3 Le présent texte n'accorde aucun droit sur les marques, noms de domaine, secrets d'affaires, données personnelles ou composants tiers du Titulaire, sauf autorisation distincte.

## 3. Fonction dynamique et calcul

3.1 La Fonction DCL calcule un score de 0 à 100 à partir des sept familles d'indicateurs de l'Annexe A.

3.2 Pour chaque indicateur `i`, le signal est calculé comme suit :

`signal_i = (gravité_i / 5) × fiabilité_source_i × récurrence_i × impact_i × fraîcheur_i`

`fraîcheur_i = 2 ^ (-âge_en_jours / 180)`

`Score = somme_catégories [ poids_catégorie × min(1, somme_des_signaux_de_la_catégorie) ]`

3.3 Les poids, coefficients, seuils, états et conséquences figurent dans la politique publique jointe. Un indicateur peut influencer le score avant qu'une infraction ou un abus soit définitivement prouvé. La traçabilité de l'indicateur est exigée ; la preuve complète d'une infraction ne l'est pas comme condition préalable à une restriction provisoire.

3.4 Le score est recalculé à chaque nouvel indicateur, réfutation acceptée, mise à jour temporelle ou constat de non-réponse. La même version de politique et les mêmes entrées doivent produire le même résultat.

3.5 La taille, le chiffre d'affaires, la valorisation, la rentabilité, le nombre d'employés ou la réussite commerciale ne constituent pas, seuls, des indicateurs déclencheurs.

## 4. États et transitions automatiques

| Score | État | Effet pour l'Entreprise licenciée |
|---:|---|---|
| 0 exactement | `FREE` | Autorisation gratuite tant qu'aucun indicateur actif ne contribue au score |
| 0,01–19,99 | `LIGHT_RESTRICTION` | Pause d'expansion vers de nouvelles filiales contrôlées ou nouveaux déploiements à fort impact ; conservation des journaux et dossier de réfutation sous 15 jours calendaires |
| 20–39,99 | `MEDIUM_RESTRICTION` | Suspension des nouveaux déploiements de production et des nouvelles sous-licences aux filiales ; usages de production existants maintenus temporairement ; dossier sous 10 jours calendaires |
| 40–59,99 | `STRONG_RESTRICTION` | Pause de tous nouveaux déploiements, nouveaux clients et extensions aux filiales ; exploitation existante seulement pour continuité et sécurité ; plan correctif et de portabilité sous 5 jours ouvrables |
| 60–79,99 | `PROVISIONAL_PAID` | Basculement de l'autorisation de l'Entreprise en régime payant provisoire ; barème publié applicable ; versement en séquestre indépendant ; dossier sous 5 jours ouvrables |
| 80–100 | `FROZEN` | Gel des nouveaux actes de copie, modification, déploiement, distribution et mise à jour par l'Entreprise ; appel d'urgence sous 48 heures et dossier complet sous 5 jours ouvrables |

4.1 La transition d'état est déclenchée automatiquement dès que le score franchit un seuil. Aucune décision définitive d'une autorité publique ou d'un tribunal n'est une condition préalable à cette transition contractuelle provisoire.

4.2 L'Entreprise reçoit le score, les catégories concernées, la liste des indicateurs actifs, les sources accessibles et le délai de réponse.

4.3 Une contestation ne suspend pas automatiquement la transition. Le tiers indépendant peut toutefois suspendre une mesure provisoire lorsqu'il constate une erreur d'identité, une altération du journal, une source manifestement falsifiée ou une erreur arithmétique susceptible de changer l'état.

4.4 Le passage au régime payant ou au gel ne constitue pas une conclusion de culpabilité, une décision de concurrence ou une condamnation pour violation du droit d'auteur. Il constitue un état contractuel provisoire prévu par la présente licence.

## 5. Charge contractuelle de réfutation de l'Entreprise

5.1 L'Entreprise supporte la charge de produire les éléments permettant de répondre aux indicateurs et de retrouver l'état gratuit. Le Titulaire et la communauté n'ont pas à démontrer une infraction définitive avant que la Fonction DCL ne déclenche une restriction provisoire.

5.2 L'Entreprise doit répondre à chaque indicateur pertinent, notamment par les éléments suivants lorsqu'ils existent : journaux d'export, tests d'interopérabilité, registres de contribution, politiques de fork, conditions d'API, architecture de migration, documents de gouvernance, contrats pertinents, preuves de multi-signature et plans de continuité.

5.3 L'Entreprise peut démontrer qu'un indicateur est faux, mal attribué, incomplet, périmé, expliqué par une nécessité technique proportionnée, ou corrigé. Une simple affirmation générale d'innocence ne suffit pas ; la réponse doit traiter les faits particuliers.

5.4 Si l'Entreprise ne fournit pas les pièces requises dans le délai, la Fonction DCL ajoute un signal distinct d'obstruction à la transparence et recalcule le score. L'absence de réponse n'établit pas à elle seule un abus de concurrence ; elle affecte l'état contractuel selon la règle acceptée.

5.5 Les pièces protégées par le secret d'affaires peuvent être transmises à un auditeur indépendant tenu à la confidentialité. Le Titulaire reçoit une conclusion structurée, et non nécessairement chaque pièce brute.

## 6. Régime payant provisoire

6.1 En état `PROVISIONAL_PAID`, l'Entreprise peut continuer les usages autorisés uniquement selon le barème financier publié dans l'Annexe B applicable à la version de politique acceptée.

6.2 Le barème doit être publié avant l'acceptation de la licence, ne peut être modifié rétroactivement et doit préciser l'assiette, les périodes, les plafonds éventuels, les méthodes de vérification et les délais de paiement.

6.3 Les sommes provisoires sont versées à un séquestre administré par un tiers indépendant. Le Titulaire ne peut pas recevoir directement les paiements de suspicion avant l'issue du processus de réfutation.

6.4 Si la réfutation est acceptée et que le score repasse sous le seuil, l'Entreprise retrouve l'état correspondant ; les sommes sont remboursées ou créditées selon le barème publié, hors frais d'audit raisonnables expressément prévus.

6.5 Le défaut de paiement après échéance peut faire passer l'Entreprise à l'état `FROZEN`.

## 7. Gel et continuité

7.1 En état `FROZEN`, l'autorisation de l'Entreprise pour les nouveaux actes couverts par le droit d'auteur est suspendue jusqu'à rétablissement ou signature d'une licence commerciale distincte.

7.2 Le gel vise l'Entreprise licenciée et son Groupe contrôlé. Il ne révoque pas automatiquement les licences déjà accordées à des tiers indépendants, les droits des utilisateurs non affiliés ou les droits d'un fork indépendant.

7.3 La licence ne prétend pas désactiver techniquement les copies déjà distribuées et exécutées hors d'un service contrôlé par le Titulaire. Le gel produit les conséquences juridiques prévues pour les nouveaux actes de l'Entreprise ; il n'est pas un dispositif de destruction à distance.

7.4 L'Entreprise doit préparer un plan de continuité raisonnable protégeant ses clients, les utilisateurs indépendants et la possibilité d'exporter les données dont elle a le contrôle.

## 8. Groupe d'entreprises et anti-contournement

8.1 Les entités contrôlées sont agrégées pour éviter que le changement d'état soit neutralisé par une filiale, un prête-nom ou une société-écran.

8.2 L'agrégation se fonde sur des éléments de contrôle réels et publiés. Une participation minoritaire sans pouvoir de contrôle ne suffit pas.

8.3 L'Entreprise doit déclarer les entités qui utilisent le Logiciel pour son compte ou sous sa direction. Les changements de contrôle doivent être notifiés.

8.4 Les mécanismes d'identification doivent être proportionnés et respecter les règles applicables de protection des données. Les données personnelles non nécessaires ne doivent pas être collectées.

## 9. Politique immuable par version, journal et vérification

9.1 Chaque version de politique est identifiée, publiée, signée et accompagnée d'un hash SHA-256, des tests, des règles de calcul et d'un historique des changements.

9.2 Aucun changement de poids, de seuil ou d'effet ne s'applique rétroactivement à une version acceptée. Toute nouvelle politique exige une nouvelle version, un préavis et une acceptation dans les conditions prévues par le droit applicable.

9.3 Les événements, transitions et décisions de réfutation sont consignés dans un journal append-only accessible aux parties concernées. Les attestations peuvent utiliser des signatures et des journaux de transparence ; elles ne transforment pas une déclaration signée en vérité irréfutable.

9.4 La fonction doit être construite, testée et vérifiée par plusieurs parties indépendantes. Aucun acteur unique ne peut modifier silencieusement la politique ou réécrire l'historique.

## 10. Recours et contrôle indépendant

10.1 L'Entreprise peut contester l'identité, la source, l'âge, la catégorie, le score, le calcul, la proportionnalité d'une conséquence ou l'acceptation/refus d'une réfutation.

10.2 Le tiers indépendant vérifie la conformité des entrées à la politique publiée. Il ne remplace pas la fonction par une appréciation discrétionnaire de l'opportunité commerciale.

10.3 Toute erreur matérielle conduit à une correction du score et à une restauration de l'état correspondant. Les conséquences financières d'une erreur sont traitées selon l'Annexe B.

10.4 Les procédures de recours et les coûts doivent être accessibles à une PME ; ils ne doivent pas rendre la contestation économiquement impossible.

## 11. Protection des tiers et des forks

11.1 Les licences déjà accordées à des destinataires indépendants demeurent régies par leurs propres conditions et ne sont pas automatiquement terminées par le changement d'état de l'Entreprise.

11.2 Un fork indépendant, une réimplémentation ou un produit concurrent ne constitue pas à lui seul un indicateur de soupçon.

11.3 Les marques, noms et logos du projet peuvent être soumis à une politique distincte afin que les forks puissent se différencier sans usurper l'identité du projet d'origine.

## 12. Relation avec le droit public

12.1 Les états DCL sont des mesures contractuelles provisoires. Ils ne constituent pas une décision d'une autorité de concurrence, un constat judiciaire d'abus de position dominante ou une conclusion pénale.

12.2 La présente licence ne modifie pas les règles impératives sur la charge de preuve, la concurrence, les données personnelles, la protection des consommateurs, les sanctions ou l'accès à la justice.

12.3 En cas de conflit avec une règle impérative applicable, cette règle prévaut dans la mesure requise. La clause concernée est interprétée ou adaptée sans rendre les autres dispositions nulles lorsque la loi le permet.

## 13. Données, confidentialité et sécurité

13.1 Les données collectées doivent être limitées aux éléments nécessaires à l'évaluation des indicateurs et à l'application des états.

13.2 Les secrets d'affaires sont traités par un auditeur indépendant selon une procédure de confidentialité et de minimisation.

13.3 Les données personnelles sont traitées conformément aux textes applicables ; les droits des personnes physiques concernées sont préservés.

## 14. Durée, versions et droit applicable

14.1 La présente licence s'applique à la version du Logiciel et à la politique DCL identifiées dans le `DCL-NOTICE`.

14.2 Le changement d'état s'applique à compter de la date/heure inscrite dans le journal public ou notifiée à l'Entreprise, selon la méthode prévue par la politique. Il ne crée pas de redevances rétroactives pour les périodes antérieures au changement d'état.

14.3 Droit applicable : **[à compléter après choix de la juridiction et analyse locale]**. Tribunal compétent ou mode alternatif de règlement : **[à compléter]**.

## Annexe A — Familles d'indicateurs et poids pilotes

| Famille | Poids |
|---|---:|
| Captation / verrouillage | 22 |
| Obstruction aux forks / compatibilité | 18 |
| Extraction asymétrique | 16 |
| Capture de gouvernance | 14 |
| Représailles / exclusion | 12 |
| Obstruction à la transparence | 10 |
| Dépendance systémique | 8 |

Les coefficients de source sont : artefact public 1,00 ; reproduction indépendante 0,90 ; rapport corroboré 0,70 ; source unique 0,40 ; indice non vérifié 0,20. Décroissance temporelle : demi-vie de 180 jours. Les seuils de transition sont 0 (gratuit uniquement), 0,01 (restriction légère), 20 (moyenne), 40 (forte), 60 (payant provisoire) et 80 (gel).

## Annexe B — Barème financier obligatoire

**À publier avant toute adoption opérationnelle.** Le présent projet ne fixe aucun pourcentage universel. Le barème doit préciser au minimum : assiette de revenus ou d'usage ; taux ou forfaits ; période ; plafond ; preuve comptable requise ; vérificateur ; traitement des paiements provisoires ; remboursement/crédit après réfutation acceptée ; frais d'audit ; compte de séquestre indépendant ; règles de conflit d'intérêts. En l'absence de barème complété et publié, la version ne doit pas être utilisée pour déclencher un état payant.

## Annexe C — Paramètres de la version pilote

- Politique : `DCL-POLICY-0.1.1`
- Code de référence : `engine/dcl.py`
- Simulateur : `engine/dcl_simulator.html`
- Hash SHA-256 : **`eb3d9f597ca730092aeee08e5e79a105c99aacda4037fd9e8edf309cac539fc6`**
- États : FREE / LIGHT_RESTRICTION / MEDIUM_RESTRICTION / STRONG_RESTRICTION / PROVISIONAL_PAID / FROZEN
- Statut : projet de recherche ; non validé par un tribunal ; non validé par l'OSI ; non calibré sur un pilote réel.