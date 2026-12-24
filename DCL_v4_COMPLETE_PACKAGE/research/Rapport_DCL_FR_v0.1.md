---
title: "Étude de recherche — Dynamic Commons License"
subtitle: "Fonction dynamique à soupçon gradué · Rapport complet en français"
date: "24 December 2026"
lang: fr-FR
---

\newpage


**Licence dynamique à soupçon gradué · Version de recherche 0.1 · 24 décembre 2026**  
**Objet :** examiner une licence dont la fonction publique fait évoluer automatiquement les droits d'une entreprise selon un niveau de soupçon, de l'usage gratuit aux restrictions, puis au régime payant ou au gel.

> **Conclusion en une phrase.** La proposition mérite une nouvelle licence parce que les licences courantes traitent surtout les droits d'utilisation, de modification et de redistribution, ou des conditions d'usage fixes, mais ne définissent pas de fonction graduée qui transforme un faisceau d'indicateurs de captation en changement immédiat et ciblé du statut de licence d'une entreprise, avec charge contractuelle de réfutation supportée par celle-ci.

## Résumé exécutif

Cette étude reprend la proposition sans la remplacer par une procédure classique d'audit. Le mécanisme central est une fonction dynamique : des indicateurs de soupçon alimentent un score public et versionné ; le score change l'état de licence de l'entreprise visée. Un soupçon faible produit une restriction faible, un soupçon moyen une restriction moyenne, un soupçon élevé fait passer l'autorisation de l'entreprise en régime payant, et un soupçon critique peut geler ses nouveaux usages. La communauté n'a pas à démontrer préalablement une infraction définitive. L'entreprise doit produire des éléments positifs pour réfuter les indicateurs et retrouver le régime gratuit.

La proposition répond à un angle mort réel des modèles actuels : une licence permissive ne traite pas la captation économique ; le copyleft oblige à partager certaines modifications mais ne règle pas toutes les formes de verrouillage commercial ; les licences source-available comme la Business Source License (BSL), l'Elastic License 2.0 ou la Commons Clause imposent des limites d'usage prédéfinies, mais n'utilisent pas, dans leurs textes publiés, un indice dynamique de soupçon pour faire évoluer les droits d'une entreprise au fil des événements.

Le rapport recommande de formaliser cette approche sous le nom **Dynamic Commons License (DCL)**. Son moteur comporte six états : `FREE`, `LIGHT_RESTRICTION`, `MEDIUM_RESTRICTION`, `STRONG_RESTRICTION`, `PROVISIONAL_PAID` et `FROZEN`. Les indicateurs sont répartis en sept familles : verrouillage/captation, obstruction aux forks, extraction asymétrique, capture de gouvernance, représailles/exclusion, obstruction à la transparence et dépendance systémique. Le revenu, la taille et la réussite commerciale ne constituent pas des déclencheurs autonomes.

La proposition doit néanmoins être honnête sur ses limites. Un score de soupçon n'est pas un jugement de culpabilité. En droit de la concurrence de l'Union européenne, le règlement 1/2003, article 2, place la charge de prouver une infraction aux articles 101/102 sur la partie ou l'autorité qui l'allègue. Une licence privée peut créer une présomption contractuelle de risque et imposer à l'entreprise une charge de production de documents pour conserver un avantage contractuel ; elle ne peut pas modifier la charge de preuve dans une procédure publique ni déclarer juridiquement un abus de position dominante. Le dispositif doit donc nommer ses conséquences « états contractuels provisoires », et non « condamnations ».

Le prototype de référence calcule un indice 0–100, applique un délai de fraîcheur de 180 jours, tient compte de la traçabilité de la source et de la répétition, retire un indicateur dont la réfutation a été acceptée, et ajoute un signal distinct en cas de non-réponse après délai. Douze tests automatisés passent, y compris les frontières exactes des six états. Cela valide le fonctionnement interne du calcul, non son efficacité sociale ou juridique. Les poids et seuils sont des paramètres pilotes, pas des valeurs prouvées.

## 1. Pourquoi rechercher une nouvelle licence ?

### 1.1 Le problème à résoudre

Un projet peut publier son code, permettre les forks et autoriser les usages commerciaux, puis devenir économiquement dépendant d'une entreprise qui contrôle progressivement les moyens d'exploitation : marque, dépôts officiels, clés de signature, distribution, hébergement, données, formats, API, recrutement des mainteneurs ou financement. L'entreprise peut rester formellement conforme à une licence permissive tout en rendant les alternatives coûteuses, invisibles ou techniquement difficiles. Une licence de code ne peut pas, à elle seule, contrôler les centres de données, le capital, les puces, les contrats d'exclusivité ou la distribution.

La question n'est donc pas seulement : « Le code source est-il visible ? » Elle est aussi : « Qui peut continuer à le construire, le distribuer, l'exploiter, le faire évoluer et le remplacer sans demander la permission à l'acteur dominant ? »

### 1.2 La lacune des licences usuelles

Les licences permissives (MIT, BSD, Apache-2.0) favorisent l'adoption et la réutilisation, mais ne forcent généralement pas un service distant à publier ses modifications. Les licences copyleft (GPL, AGPL) imposent des obligations de réciprocité dans des circonstances définies par leur texte, mais ne sanctionnent pas, en tant que telles, la concentration économique, la capture de la gouvernance ou un refus d'interopérabilité qui ne viole pas une condition de licence. La GPLv3 prévoit une terminaison en cas de violation de ses conditions, avec des mécanismes de rétablissement ; elle ne prévoit pas un score de soupçon gradué qui transforme un comportement de marché en changement de statut de licence.

Les licences source-available répondent à d'autres besoins. La BSL 1.1 permet de définir une utilisation additionnelle, une date de changement et une licence future ; la non-conformité à la restriction d'usage prévue appelle l'achat d'une licence commerciale ou l'arrêt de l'usage. L'Elastic License 2.0 fixe notamment une restriction contre la fourniture du logiciel en service hébergé ou géré. La Commons Clause retire le droit de « vendre » le logiciel selon sa définition. Ces mécanismes sont fixes ou temporels ; ils ne modulent pas les droits en fonction d'un faisceau d'indicateurs de soupçon propres à une entreprise.

### 1.3 Ce que la nouvelle licence cherche précisément à ajouter

La DCL ajoute trois éléments qui n'existent pas ensemble dans les modèles examinés :

1. **Une fonction de score publique et déterministe** : les indicateurs, les poids, la décroissance temporelle, les seuils et les conséquences sont publiés et versionnés.
2. **Des états de droits gradués** : la licence de l'entreprise évolue automatiquement du gratuit aux restrictions légères, aux restrictions moyennes, au payant provisoire, puis au gel.
3. **Une charge contractuelle de réfutation** : la communauté n'a pas à prouver une infraction définitive avant le changement provisoire d'état ; l'entreprise doit apporter les preuves et documents qu'elle détient pour répondre aux indicateurs.

La DCL n'est donc pas une simple « licence plus stricte ». C'est une licence à autorisation conditionnelle et dynamique, fondée sur le risque de captation du commun.

## 2. Remettre l'OSI en question sans caricature

L'Open Source Definition (OSD) et le processus de l'OSI ne constituent pas une théorie complète de la justice économique. Ils définissent un cadre de libertés de logiciel : redistribution, accès au code source, œuvres dérivées, absence de discrimination envers les personnes ou groupes, absence de discrimination selon les domaines d'activité. Leur valeur est de rendre les droits des utilisateurs prévisibles et égaux.

Leur limite, dans le cadre de ce projet, est différente : ces règles ne mesurent pas à elles seules la concentration du pouvoir, la rémunération des mainteneurs, la dépendance aux infrastructures, la capture de la marque, la capacité d'un fork à survivre, ni l'écart entre valeur économique extraite et valeur rendue à la communauté. Cette limite ne prouve pas que l'OSI a « causé » la crise de l'open source. Elle montre que le périmètre d'une définition de licence n'est pas une politique industrielle, un droit de la concurrence ou un modèle de financement.

La DCL assume donc une tension. En donnant à la fonction le pouvoir de restreindre les droits d'une entreprise sur la base d'un score de soupçon, elle risque de ne pas satisfaire l'OSD, notamment les principes de non-discrimination. Ce point doit être soumis à un examen formel ; le rapport ne prétend pas que la DCL peut être approuvée par l'OSI. Le projet doit être décrit honnêtement comme **licence source-available conditionnelle / dynamic commons license**, sans employer le label « OSI-approved Open Source » avant décision de l'organisme compétent.

Ce choix ne signifie pas que l'OSI est l'arbitre absolu de la justice. Il signifie simplement que le terme « Open Source » est déjà associé à une définition précise et à une certification. Une licence peut être défendable sur le plan moral ou politique tout en appartenant à une autre catégorie juridique et commerciale.

## 3. Le modèle du navire et du commun

La mer représente le commun technique et social : code, contributions, documentation, tests, normes, compatibilité, utilisateurs, mainteneurs, écosystème et confiance. Le navire représente l'entreprise qui utilise ce commun pour fournir un produit ou un service. Le navire peut grandir, embaucher, investir, vendre, réaliser des bénéfices et devenir important. La réussite n'est pas le problème.

Le navire commence à faire couler le commun lorsqu'il transforme sa position en mécanisme de fermeture : il utilise le code commun mais rend les sorties impossibles ; il impose des formats ou API propriétaires sans voie de migration ; il bloque les forks ; il capture les clés et la marque ; il retire les modifications utiles du projet commun ; il utilise des contrats ou des représailles pour empêcher la concurrence ; il rend les mainteneurs dépendants d'un seul employeur sans plan de succession.

La fonction DCL mesure donc l'accumulation de « poids » par des indicateurs de comportement, et non par le chiffre d'affaires brut. Une entreprise qui gagne 10 milliards grâce à un logiciel, maintient la compatibilité, finance la maintenance, respecte les forks et conserve les voies de sortie peut rester en état gratuit. Une entreprise beaucoup plus petite peut être restreinte si elle accumule des signaux graves de captation.

## 4. Comparaison structurée des mécanismes existants

| Modèle | Déclencheur principal | Conséquence | Ce qui manque par rapport à la DCL |
|---|---|---|---|
| MIT / BSD | Conditions de licence et droit d'auteur | Autorisations très larges | Pas de mécanisme de réciprocité ou de soupçon comportemental |
| Apache-2.0 | Conditions de licence, notices, brevets | Permissions larges avec clauses de brevets | Pas de score d'entreprise ni de bascule dynamique |
| GPLv3 | Violation de conditions GPL | Terminaison des droits, rétablissement après correction dans les cas prévus | Déclencheur lié à une violation de licence, pas à un risque de captation non encore établi |
| AGPLv3 | Utilisation réseau d'une version modifiée et conditions AGPL | Offre du code source correspondant dans les cas prévus | Ne règle pas toutes les formes de verrouillage ou de concentration |
| BSL 1.1 | Utilisation non couverte par l'Additional Use Grant et date de changement | Licence commerciale ou arrêt ; changement de licence à date fixe | Pas de score évolutif fondé sur des indicateurs d'abus |
| Elastic License 2.0 | Usage interdit spécifiquement, notamment service hébergé/managed | Usage non autorisé selon les limites fixes | Pas d'échelle graduée ni de charge de réfutation fondée sur suspicion |
| Commons Clause | Vente selon la définition de la clause | Vente interdite | Limitation fixe, pas de fonction de suspicion |
| **DCL proposée** | Score d'indicateurs, mise à jour au fil des événements | Gratuit → restrictions légères → restrictions moyennes → payant provisoire → gel | À valider juridiquement et empiriquement ; aucune efficacité réelle encore démontrée |

La DCL se distingue donc par son **déclencheur**, son **caractère gradué**, son **ciblage sur l'entreprise**, et son **renversement contractuel de la charge de production des éléments**.

## 5. Définition des indicateurs

Le score ne doit pas assimiler le succès commercial à un abus. Sept familles de signaux sont retenues :

| Famille | Poids pilote | Exemples de signaux observables | Ce qui ne suffit pas |
|---|---:|---|---|
| Captation / verrouillage | 22 | Export de données artificiellement bloqué ; dépendance imposée à un service propriétaire ; format non documenté qui empêche la migration | Une API propriétaire, à elle seule, sans verrouillage ni effet d'exclusion |
| Obstruction aux forks / compatibilité | 18 | Incompatibilité délibérée introduite sans justification technique ; rupture de compatibilité visant les forks ; retrait des moyens nécessaires à une construction indépendante | Une évolution légitime d'API ou un fork de qualité inférieure |
| Extraction asymétrique | 16 | Valeur importante tirée du commun combinée à une fermeture des améliorations, à l'absence systématique de retour et à l'obstruction de la réutilisation | Un profit élevé ou une contribution faible pris isolément |
| Capture de gouvernance | 14 | Contrôle concentré des dépôts, clés, approbations, marque ou feuille de route sans contre-pouvoir ni succession | L'emploi de mainteneurs ou le financement principal par une société, seuls |
| Représailles / exclusion | 12 | Menaces contractuelles contre des forks ; exclusion de contributeurs pour protéger un produit concurrent ; représailles documentées | Un désaccord technique ou une modération justifiée |
| Obstruction à la transparence | 10 | Refus de produire les journaux ou documents contractuellement exigés ; attestations incohérentes ; destruction de traces | Le refus de divulguer des secrets sans proposer d'audit confidentiel |
| Dépendance systémique | 8 | Dépendance critique à une seule entreprise pour les builds, clés, distribution, données ou maintenance, sans solution de continuité | La popularité ou l'adoption élevée du projet |

Les exemples sont des indicateurs de risque, non des qualifications juridiques définitives. Les signaux doivent être datés, décrits et reliés à un artefact ou à une source traçable. Une allégation non vérifiée peut contribuer faiblement au soupçon ; elle ne doit pas produire à elle seule un gel.

## 6. Fonction dynamique et calcul du soupçon

### 6.1 Équation de référence

Pour chaque événement *i* :

`signal_i = (gravité_i / 5) × fiabilité_source_i × récurrence_i × impact_i × fraîcheur_i`

`fraîcheur_i = 2 ^ (-âge_en_jours / 180)`

`Score = somme_catégories [ poids_catégorie × min(1, somme_des_signaux_de_la_catégorie) ]`

Le score est borné entre 0 et 100. La pondération des catégories totalise 100. Le facteur de récurrence est plafonné à 1,45 ; le facteur d'impact est limité à 0,8–1,25. Les signaux anciens perdent progressivement du poids, sauf si un nouvel événement les renouvelle.

### 6.2 Fiabilité de la source

| Classe | Coefficient pilote | Sens |
|---|---:|---|
| Artefact public | 1,00 | Dépôt, version, documentation, contrat public, comportement reproductible |
| Reproduction indépendante | 0,90 | Résultat reproduit par un tiers indépendant |
| Signalement corroboré | 0,70 | Rapport appuyé par plusieurs éléments indépendants |
| Source unique | 0,40 | Signalement identifiable mais non corroboré |
| Indice non vérifié | 0,20 | Piste faible, utile seulement comme petit signal |

La fiabilité mesure la traçabilité de l'indice, pas la preuve finale d'un abus. Une source signée peut encore être mensongère ; la signature établit l'origine ou l'intégrité du document, pas la vérité de son contenu.

### 6.3 États et conséquences

| Score | État | Conséquence contractuelle pour l'entreprise visée | Délai de réfutation |
|---:|---|---|---|
| 0 exactement | Gratuit | Autorisation gratuite complète tant qu'aucun indicateur actif ne contribue au score | Aucun |
| 0,01–19,99 | Restriction légère | Pause d'expansion vers de nouvelles filiales contrôlées ou nouveaux déploiements à fort impact ; conservation des journaux ; dossier de réfutation | 15 jours calendaires |
| 20–39,99 | Restriction moyenne | Pas de nouveau déploiement de production ni de nouvelle sous-licence à des filiales ; exploitation existante maintenue temporairement ; audit de portabilité, compatibilité et contributions | 10 jours calendaires |
| 40–59,99 | Restriction forte | Pause de tous nouveaux déploiements, nouveaux clients et extensions aux filiales ; exploitation existante maintenue uniquement pour continuité et sécurité ; plan correctif et de portabilité | 5 jours ouvrables |
| 60–79,99 | Payant provisoire | L'autorisation gratuite de l'entreprise devient provisoirement payante ; application d'un barème publié ; sommes placées sous séquestre indépendant jusqu'à l'examen de la réfutation | 5 jours ouvrables |
| 80–100 | Gel | Gel des nouveaux actes de copie, modification, déploiement, distribution et mise à jour par l'entreprise visée ; plan de continuité et de sortie | Appel d'urgence sous 48 h ; dossier complet sous 5 jours ouvrables |

Le score nul est le seul état pleinement gratuit : tout score positif, même faible, déclenche une restriction légère. Le barème financier ne doit pas être inventé au moment de la sanction. Il doit être publié avant l'acceptation de la licence, attaché à la version de la politique et administré par un fonds indépendant. Le taux exact ne peut pas être déterminé honnêtement sans données de coûts, d'usage et de pilotage. Le présent dossier ne fixe donc pas de pourcentage universel.

### 6.4 La charge de réfutation de l'entreprise

La fonction n'attend pas une condamnation, ni même une preuve complète d'abus, pour faire évoluer provisoirement l'état. Dès que les indicateurs franchissent un seuil, la transition s'applique. L'entreprise reçoit le détail des indicateurs et doit fournir les pièces qui se trouvent principalement sous son contrôle : journaux d'export, tests de compatibilité, politiques de contribution, conditions de service, contrats pertinents, architecture de migration, attestations de gouvernance, registre des modifications et preuve de conservation des accès indépendants.

La réfutation ne consiste pas à « prouver une innocence universelle ». Elle doit répondre à chaque indicateur concret : démontrer que le signal est faux, incomplet, mal attribué, périmé, justifié par une contrainte technique proportionnée ou déjà corrigé. Si l'entreprise ne produit pas les pièces exigées dans le délai, la fonction ajoute un signal de non-coopération et peut augmenter l'état. Si la réfutation est acceptée, l'indicateur est retiré du score et l'état est recalculé.

### 6.5 Pourquoi la fonction est dynamique mais versionnée

Le score et l'état changent au fil des événements ; le code et les règles de calcul ne doivent pas changer silencieusement. Chaque publication de politique possède un identifiant et un hash SHA-256. Une modification des poids ou des seuils exige une nouvelle version, un historique public, un délai de préavis et une règle de non-rétroactivité. Le caractère « fixé » signifie que, pour une version donnée, les mêmes données produisent le même résultat. Il ne signifie pas qu'aucune future version ne peut être publiée.

## 7. Périmètre exact du basculement

La bascule payante ou le gel visent l'entreprise identifiée et les entités qu'elle contrôle effectivement, selon une définition publiée du contrôle (droits de vote, pouvoir de nommer la direction ou contrôle de fait). Le chiffre d'affaires et la taille ne sont pas le déclencheur.

Les utilisateurs indépendants, forks, clients et destinataires en aval ne doivent pas perdre automatiquement leurs droits à cause du score d'une entreprise. La GPLv3 fournit un exemple important : sa section 8 indique que la terminaison des droits du destinataire ne termine pas les licences des parties qui ont reçu des copies ou des droits en aval sous cette licence. La DCL doit protéger explicitement les licences déjà accordées à des tiers non contrôlés.

Cette limitation n'est pas un contournement de la proposition : elle définit qui est le « navire » concerné. Faire payer ou geler toutes les personnes qui utilisent le même commun à cause du soupçon porté sur une seule entreprise punirait la mer entière pour le comportement d'un navire.

## 8. Test juridique et limites de la charge inversée

### 8.1 Droit d'auteur et licences

Une licence peut définir les conditions auxquelles un titulaire autorise certains actes relevant du droit d'auteur. La DCL doit être acceptée avant l'usage couvert par la condition dynamique et doit préciser les actes concernés, les délais, les conséquences et la restauration. Une bascule automatique peut être stipulée comme mécanisme contractuel ; sa validité dépend du droit applicable, de la formation du contrat, de la précision des conditions, de la proportionnalité, de la bonne foi et des règles impératives.

Une distribution publique sans identification ni assentiment clair rend l'exécution plus délicate. Une fonction qui dépend d'un registre d'entreprises, d'un compte, de clés ou d'un service d'autorisation n'est pas équivalente à une licence open source traditionnelle où les permissions suivent les copies sans inscription préalable.

### 8.2 Droit de la concurrence

La proposition veut que l'entreprise apporte les preuves de son innocence. Comme règle contractuelle de maintien d'un état de licence, cette allocation peut être proposée et négociée. Mais elle ne peut pas déplacer automatiquement la charge de preuve des autorités ou juridictions publiques. Dans l'Union européenne, l'article 2 du règlement 1/2003 dispose que la charge de prouver une infraction aux articles 101 ou 102 incombe à la partie ou à l'autorité qui l'allègue. La DCL ne peut donc pas décider qu'une entreprise est juridiquement coupable d'abus de position dominante ; elle décide provisoirement que son autorisation contractuelle passe à un autre état.

### 8.3 Données personnelles et décisions automatisées

Le RGPD, article 22, vise les décisions individuelles automatisées produisant des effets juridiques ou affectant significativement une personne concernée. Une société en tant que personne morale n'est pas, en elle-même, une personne concernée au sens du RGPD ; cependant les données des représentants, employés, entrepreneurs individuels ou dirigeants peuvent relever du droit des données. La DCL doit réduire les données personnelles, limiter les accès et prévoir une intervention humaine et une contestation lorsqu'une personne physique est directement concernée.

L'AI Act contient notamment une interdiction de certaines pratiques de scoring social appliquées à des personnes physiques. Il ne faut pas assimiler sans analyse le score contractuel d'une entreprise au scoring social interdit. En revanche, si le mécanisme évalue des personnes physiques ou produit des conséquences sur elles, une analyse juridique et d'impact est nécessaire.

### 8.4 Contrat et équité procédurale

Le renversement contractuel de la charge de production peut être contesté s'il est vague, disproportionné, unilatéralement modifiable, impossible à satisfaire ou appliqué de manière sélective. La licence doit publier les indicateurs, le calcul, les délais et les pièces admissibles. Elle doit offrir un appel indépendant et des règles de remboursement. Le recours ne remplace pas le score automatique ; il vérifie la validité des données d'entrée et l'application correcte de la règle.

## 9. Architecture technique : fonction fixe, données vérifiables

Une fonction « inviolable » au sens absolu n'existe pas. Un programme peut être copié, modifié, forké ou exécuté hors d'un serveur. La cible raisonnable est une fonction **résistante à l'altération** pour une version donnée : code public, politique signée, version immuable, hash, journal append-only, tests publics, attestations signées, vérification multi-parties et builds reproductibles.

Sigstore peut signer des artefacts et inscrire les événements dans un journal public résistant à l'altération ; in-toto permet de documenter et vérifier certaines étapes d'une chaîne d'approvisionnement logicielle. Ces technologies attestent l'intégrité ou la provenance, pas la véracité d'une accusation ni le caractère abusif d'une pratique. Elles sont des briques de confiance, pas des arbitres.

L'exécution automatique est possible quand l'entreprise utilise un registre de licence, un service hébergé, un système de distribution de clés ou un compte commercial. En revanche, une copie source déjà téléchargée et exécutée sur une infrastructure privée ne peut pas être désactivée à distance par magie. La licence peut changer les droits juridiques de l'entreprise à compter du changement d'état ; elle ne peut pas garantir l'arrêt technique de toutes les copies. Un mécanisme de verrouillage dans le code source peut lui-même être supprimé dans un fork, selon les droits et le droit applicable.

## 10. Scénarios adversariaux

| Scénario | Risque pour la fonction | Réponse prévue |
|---|---|---|
| Une grande entreprise grandit mais reste compatible, finance les mainteneurs et respecte les forks | Faux positif basé sur la taille | Aucune entrée de taille/revenu ; score bas |
| Un concurrent publie une accusation malveillante | Déclenchement abusif | Source unique faiblement pondérée ; corroboration ; appel ; pénalité contractuelle pour déclaration frauduleuse si applicable |
| Une filiale sert de société-écran | Contournement de l'identité | Groupe de contrôle / bénéficiaire effectif, avec revue anti-faux positifs |
| L'entreprise refuse les journaux qu'elle seule détient | Asymétrie d'information | Signal de non-coopération supplémentaire après délai |
| Une API change pour des raisons de sécurité | Confusion entre évolution légitime et verrouillage | Test de nécessité, proportionnalité, alternatives et documentation |
| Une seule personne contrôle la clé de publication | Capture de l'infrastructure | Indicateur de dépendance et exigence de succession/multi-signature |
| L'entreprise cesse de maintenir le projet | Inaction assimilée à un abus | Pas de sanction automatique sans autre indicateur ; plan de continuité communautaire |
| Un fork indépendant utilise le code | Fork confondu avec concurrence déloyale | Le fork est protégé ; l'identité de marque demeure distincte |
| Le score est modifié secrètement | Capture du moteur | Version, hash, journal public, signatures multiples, non-rétroactivité |

## 11. Risques propres au modèle de soupçon

Le principal risque est le faux positif. Une entreprise peut être sanctionnée sur des indices incomplets, ce qui peut décourager les usages commerciaux légitimes et les investissements. Le deuxième risque est l'accusation stratégique : des concurrents peuvent essayer de faire monter le score d'un rival. Le troisième est la capture du moteur : si le titulaire contrôle seul les critères, il peut utiliser la fonction contre ses concurrents. Le quatrième est l'optimisation opportuniste : une règle publique peut être contournée par une entreprise qui reste juste sous les seuils. Le cinquième est la difficulté de vérité : des journaux signés peuvent être incomplets ou contextualisés de manière trompeuse.

Les garde-fous sont donc partie intégrante de la fonction : pondération des sources ; limitation par catégorie ; décroissance temporelle ; indicateurs définis ; réponse contradictoire de l'entreprise ; vérification indépendante ; appels ; fonds sous séquestre ; restitution en cas de réfutation ; gouvernance multi-parties ; audits externes ; transparence des transitions ; protection des tiers. Ces garde-fous ne retirent pas le pouvoir de la fonction : ils rendent ses entrées et ses effets contrôlables.

## 12. Économie du payant provisoire

Le passage au payant ne doit pas enrichir automatiquement la personne qui déclenche le score. Sinon, l'éditeur aurait un intérêt financier direct à gonfler les indices. Le paiement provisoire doit aller dans un séquestre administré par un tiers indépendant, puis être affecté au maintien du projet ou remboursé si la réfutation réussit.

Le barème doit être fixé par version, rendu public avant l'acceptation, limité dans son objet et calculé de façon prévisible. Il peut être lié à l'usage du logiciel, au nombre de déploiements ou à la valeur du service couvert, mais aucun modèle de prix ne peut être recommandé sans données de pilote. Un tarif arbitraire ferait de la licence une menace commerciale plutôt qu'un mécanisme de protection du commun.

## 13. Plan de validation en conditions réelles

Avant publication opérationnelle, mener un pilote de 6 à 12 mois sur 3 à 5 projets de tailles différentes (bibliothèque, outil serveur, plateforme d'infrastructure). Le pilote doit inclure des mainteneurs indépendants, petites entreprises, utilisateurs commerciaux et au moins un groupe plus important. Les participants doivent signer un accord de test qui autorise explicitement les états provisoires, le dépôt de dossiers et le recours.

Mesurer : taux de faux positifs ; temps entre signal et restriction ; part des signaux réfutés ; temps de traitement des recours ; proportion de changements d'état réversibles ; contournements détectés ; coût administratif ; effet sur les contributions ; effet sur l'adoption commerciale ; continuité des forks ; répartition des paiements ; incidents de données personnelles.

Les bornes 0 / 0,01 / 20 / 40 / 60 / 80 et les poids du moteur sont des paramètres initiaux de conception. Ils ne doivent pas être présentés comme scientifiquement calibrés avant le pilote. Le pilote doit comparer plusieurs jeux de poids, publier les résultats et accepter de modifier le modèle si les faux positifs sont trop élevés.

## 14. Recommandation finale

La DCL répond à une lacune que les licences existantes ne traitent pas de la même manière : une fonction de soupçon qui ajuste dynamiquement le statut de licence d'une entreprise et lui fait porter la charge contractuelle de réfuter les indices. C'est la raison de rechercher une nouvelle licence.

La recommandation est de poursuivre un **projet DCL v0.1 à licence conditionnelle source-available**, avec un moteur public et un état de licence ciblé sur l'entreprise. Le modèle doit être testé sur des données réelles avant d'être présenté comme efficace. Il ne faut ni prétendre qu'il est déjà prouvé, ni prétendre qu'il est une licence OSI-approved Open Source, ni prétendre qu'un programme peut couper toutes les copies distribuées.

La formule finale est simple : **le soupçon déclenche l'état provisoire ; l'entreprise apporte les éléments pour retrouver la gratuité ; la fonction applique la règle publiée ; les droits des utilisateurs indépendants ne sont pas confisqués par le score d'un tiers.**

## Références

- [S1] GNU GPLv3, §§ 2, 8, 9, 10 — https://www.gnu.org/licenses/gpl-3.0.en.html ; copie OSI https://opensource.org/license/GPL-3.0
- [S2] GNU AGPLv3, § 13 — https://www.gnu.org/licenses/agpl-3.0.en.html
- [S3] Business Source License 1.1 — https://mariadb.com/bsl11/
- [S4] MariaDB BSL FAQ — https://mariadb.com/bsl-faq-adopting
- [S5] Elastic License 2.0 — https://www.elastic.co/licensing/elastic-license/
- [S6] Commons Clause v1.0 — https://commonsclause.com/
- [S7] Open Source Definition (annotated) — https://opensource.org/definition-annotated
- [S8] OSI FAQ — https://opensource.org/faq
- [S9] OSI License Review Process — https://opensource.org/review-process
- [S10] Regulation (EC) No 1/2003, Art. 2 — https://eur-lex.europa.eu/eli/reg/2003/1/oj/eng
- [S11] Article 102 TFEU — https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:12016E102
- [S12] CJEU, Servizio Elettrico Nazionale, C-377/20 — https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=ecli:ECLI:EU:C:2022:379
- [S13] EU Data Act, Regulation (EU) 2023/2854 — https://eur-lex.europa.eu/eli/reg/2023/2854/oj/eng
- [S14] GDPR, Regulation (EU) 2016/679, Art. 22 — https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng
- [S15] EU AI Act, Regulation (EU) 2024/1689, Art. 5 — https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng
- [S16] Sigstore documentation — https://docs.sigstore.dev/
- [S17] in-toto documentation — https://in-toto.io/docs/getting-started/

**Limites documentaires :** les textes ci-dessus ont été consultés le 24 décembre 2026. Le rapport ne prétend pas avoir recensé toutes les décisions judiciaires, licences ou législations nationales. Aucune validation judiciaire ou expérimentation de terrain de la DCL n'est revendiquée.