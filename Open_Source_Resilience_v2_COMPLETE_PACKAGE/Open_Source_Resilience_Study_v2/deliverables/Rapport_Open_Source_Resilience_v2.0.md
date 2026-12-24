# OPEN SOURCE RESILIENCE
## Protéger les libertés, réduire la capture économique et préserver la capacité de fork

**Rapport de recherche, étude comparative et recommandation stratégique**  
Version 2.0 — 24 décembre 2026  
Périmètre : logiciels, infrastructures numériques et systèmes d'intelligence artificielle  
Statut : étude stratégique documentée — ne constitue pas un avis juridique

---

> **Conclusion centrale**  
> Aucune licence unique, aucun seuil de chiffre d'affaires et aucune clause anti-monopole ne peuvent garantir à eux seuls un marché ouvert. Une licence Open Source doit rester non discriminatoire. La protection durable exige un ensemble cohérent : licence adaptée au risque technique, gouvernance indépendante, droits de contribution non capturables, marques communautaires, interopérabilité, financement des mainteneurs et application du droit de la concurrence.

## Sommaire
1. Résumé exécutif
2. Mandat, méthode et limites
3. Définir le problème correctement
4. Étude de marché : où se concentre le pouvoir dans l'IA
5. Vérification des prémisses historiques
6. Ce qu'une licence peut et ne peut pas faire
7. Comparaison des familles de licences
8. Le test du seuil économique
9. Cas empiriques : Redis, Terraform, Elastic, Mistral et Meta
10. Matrice de décision par usage
11. Architecture recommandée : Open Source Resilience Stack
12. Architecture spécifique aux systèmes d'IA
13. Gouvernance anti-capture et protection contre la relicence unilatérale
14. Financement et rémunération des contributeurs
15. Interopérabilité, droit de la concurrence et politiques publiques
16. Tests de résistance et scénarios
17. Risques, effets secondaires et objections
18. Plan de mise en œuvre
19. Verdict final
20. Annexes opérationnelles
21. Références

# 1. Résumé exécutif

## 1.1 Décision recommandée

Ne pas créer une licence générale qui interdit ou conditionne l'usage commercial au-delà d'un chiffre d'affaires donné si l'objectif est de préserver le statut Open Source. Un seuil de 1 M$, 20 M$, 100 M$ ou 1 Md$ ne résout pas le problème de principe : dès que la permission d'utiliser le logiciel dépend de la taille ou du profil de l'utilisateur, la licence cesse de satisfaire les critères centraux de l'Open Source Definition (OSD), en particulier la non-discrimination et l'absence de restriction des domaines d'activité [R1-R3].

La recommandation est une **architecture de protection à plusieurs couches**, et non une licence miracle :

1. **Licencier chaque composant en fonction de son mode d'exploitation.** Apache-2.0 pour les bibliothèques, SDK et interfaces où l'adoption maximale et la compatibilité priment ; AGPL-3.0 pour le cœur serveur lorsqu'il est raisonnable d'exiger que les modifications exploitées à distance soient proposées à leurs utilisateurs ; GPL-3.0 pour les programmes distribués où la réciprocité au moment de la distribution est pertinente ; MPL-2.0 peut être envisagée pour un copyleft au niveau du fichier.
2. **Déplacer la protection contre la capture vers la gouvernance et la propriété intellectuelle.** Employer une gouvernance communautaire ou une fondation indépendante, une politique de contribution claire, des droits de re-licence limités, une politique de marque neutre et une procédure publique de modification des règles.
3. **Réduire les coûts de sortie et les effets de verrouillage.** Protocoles ouverts, formats exportables, API documentées, outils de migration, tests de compatibilité, déploiements multi-cloud et documentation indépendante.
4. **Financer les personnes et l'infrastructure.** Contrats de support, maintenance financée, adhésions de membres, subventions, programmes publics, fonds de sécurité et financement mutualisé. Une licence ne paie pas automatiquement les mainteneurs.
5. **Traiter les abus de marché par le droit de la concurrence et la commande publique.** Lutte contre l'exclusivité, les ventes liées, l'auto-préférence et les obstacles à la portabilité ; exigences d'interopérabilité et de réversibilité dans les achats et marchés publics.
6. **Pour l'IA, traiter séparément code, poids, données, informations de provenance, outils d'entraînement, marques et services.** Une licence de code GitHub ne suffit pas à qualifier un modèle de véritablement Open Source AI.

## 1.2 Pourquoi cette combinaison est préférable

Elle préserve une définition stable du terme Open Source, évite d'imposer aux petites structures une licence privée à clauses fluctuantes et rend plus difficile la prise de contrôle institutionnelle du projet. Elle ne promet pas que les géants du cloud financeront automatiquement chaque projet ni qu'un concurrent ne pourra jamais devenir dominant. Elle agit plutôt sur plusieurs causes distinctes : appropriation des améliorations, contrôle du nom et de la feuille de route, dépendance technique, sous-financement et concentration des intrants.

## 1.3 Ce qui n'est pas démontré

Aucune preuve ne permet d'affirmer qu'AGPL, BUSL, FSL, une licence à seuil ou une fondation, utilisée isolément, empêche les monopoles. L'AGPL améliore la réciprocité pour certaines modifications de logiciels réseau, mais ne force pas le fournisseur d'un service à publier une pile entière s'il utilise un logiciel inchangé. Une fondation peut réduire la capture de gouvernance, mais ne redistribue ni GPU, ni énergie, ni capital. La présente architecture est une recommandation étayée par des mécanismes existants et des cas documentés ; son efficacité globale doit être mesurée par des pilotes, et non présumée.

# 2. Mandat, méthode et limites

## 2.1 Question de recherche

Quel dispositif juridique, économique et institutionnel permet de réduire l'extraction de valeur et les risques de verrouillage associés à l'exploitation de logiciels et de modèles ouverts par des acteurs très capitalisés, sans retirer aux utilisateurs la liberté d'utiliser, de modifier et de redistribuer le logiciel ?

## 2.2 Méthode

L'analyse combine :
- examen de la définition et des licences publiées par l'Open Source Initiative (OSI), la Free Software Foundation (FSF), Apache, MariaDB, MongoDB et Fair.io ;
- étude de cas documentés par les entreprises concernées et par des fondations ;
- données de marché récentes provenant de Synergy Research Group, de l'OCDE et du Stanford AI Index ;
- examen des instruments publics de l'Union européenne, notamment le Digital Markets Act (DMA), le Data Act et le règlement sur l'IA ;
- tests de scénarios pour startups, PME, grandes entreprises, fournisseurs cloud, universités, associations et projets communautaires.

Les sources de première partie (par exemple une entreprise qui explique sa propre licence) sont clairement présentées comme telles. Les sources institutionnelles et les données de marché ne sont pas confondues avec une décision judiciaire ou une preuve d'abus. Les pourcentages de la matrice sont des jugements de conception, pas des mesures statistiques.

## 2.3 Périmètre et limites

Le rapport se concentre sur les licences de logiciels et les mécanismes de résilience des projets. Il ne remplace pas un avis juridique propre à une juridiction, une analyse d'un codebase donné ou une étude économétrique d'un marché pertinent. Le droit d'auteur sur les logiciels, le droit des brevets, les marques, la concurrence, les règles de données, le droit du travail et le droit des contrats peuvent s'appliquer simultanément. L'application transfrontière peut varier.

Les données du marché cloud sont des données de dépenses d'infrastructure cloud, pas une mesure de l'ensemble du marché de l'IA. Les estimations sur les GPU dépendent des segments et méthodes retenus. Une concentration élevée n'est pas automatiquement une infraction : il faut examiner la définition du marché, le pouvoir de marché, les barrières à l'entrée et les comportements.

# 3. Définir le problème correctement

## 3.1 Cinq phénomènes souvent confondus

**Concentration** : une part importante de l'activité ou des capacités se trouve chez un petit nombre d'acteurs. Elle peut résulter d'économies d'échelle ou de qualité, et n'est pas à elle seule illégale.

**Position dominante** : capacité économique à agir dans une mesure appréciable indépendamment des concurrents, clients ou fournisseurs, selon le droit et le marché pertinent applicables.

**Abus** : comportement d'un acteur dominant qui fausse la concurrence, par exemple certaines ventes liées, discriminations, pratiques d'éviction ou restrictions d'accès. Une licence de logiciel n'est pas l'outil général qui établit et sanctionne ces comportements.

**Verrouillage (lock-in)** : coûts techniques, contractuels, organisationnels ou de données qui rendent un changement de fournisseur difficile. La portabilité et l'interopérabilité sont alors cruciales.

**Sous-financement des communs** : le logiciel est utilisé à grande échelle, mais les personnes qui assurent maintenance, documentation, sécurité et gouvernance ne reçoivent pas des ressources proportionnées. Ce problème est distinct de l'usage commercial autorisé par l'Open Source.

## 3.2 La chaîne de valeur de l'IA

Le pouvoir économique peut être situé à plusieurs niveaux :

| Couche | Ressources / contrôle | Risque concurrentiel typique | Réponse utile |
|---|---|---|---|
| Puces et fabrication | Accélérateurs, fonderies, mémoire, interconnexion | Goulot d'étranglement matériel | Concurrence industrielle, standards, diversification |
| Centres de données et énergie | Sites, puissance électrique, refroidissement, réseau | Barrières de capital et d'accès | Investissement public/privé, accès équitable, efficacité |
| Cloud et orchestration | Infrastructure, crédits, services managés, identité | Bundling, dépendance, coûts de sortie | Portabilité, réversibilité, API ouvertes, DMA/Data Act |
| Données et pipelines | Corpus, licences, annotation, accès | Avantage d'échelle, opacité, droits | Gouvernance des données, provenance, accès licite |
| Modèles et outils | Poids, code d'entraînement, API, évaluation | Dépendance au modèle ou à l'API | OSAID, formats ouverts, reproductibilité |
| Distribution et applications | OS, magasins, suites bureautiques, plateformes | Auto-préférence, préinstallation, effets de réseau | Interopérabilité, droit de la concurrence |
| Maintien de l'open source | Mainteneurs, sécurité, marques, fondations | Captation de la feuille de route | Gouvernance neutre, financement, politiques IP |

**Conséquence :** une licence placée sur une seule couche ne peut pas traiter directement les autres couches. Elle peut préserver des droits sur le code, pas créer des capacités électriques, des fabs, un marché GPU concurrent ou un accès équitable à l'inférence.

## 3.3 L'objectif doit être formulé en résultats observables

Le projet ne devrait pas promettre « zéro monopole ». Les résultats vérifiables sont plutôt :
- les utilisateurs peuvent déployer le logiciel chez un fournisseur différent ou sur site ;
- les données et configurations peuvent être exportées dans des formats documentés ;
- une communauté peut maintenir un fork avec une provenance légale sûre ;
- aucune société ne détient seule la marque, la feuille de route et le droit de modifier la licence ;
- les modifications couvertes par le copyleft sont effectivement publiées lorsqu'une obligation s'applique ;
- les mainteneurs critiques disposent de ressources et de remplaçants ;
- plusieurs fournisseurs indépendants proposent des implémentations et services compatibles.

# 4. Étude de marché : où se concentre le pouvoir dans l'IA

## 4.1 Le cloud, un marché concentré et en croissance rapide

Selon Synergy Research Group, les dépenses mondiales d'infrastructure cloud au troisième trimestre 2026 atteignaient 168 milliards de dollars, en hausse de 55 % sur un an. Amazon détenait 26 % du marché, Microsoft 19 % et Google 16 %, soit 61 % à eux trois. Synergy estimait que les services spécifiquement liés à l'IA représentaient environ un tiers du marché cloud considéré [R15].

Ces chiffres ne signifient pas que les trois entreprises contrôlent 61 % de toute l'IA. Ils indiquent que les infrastructures cloud constituent un point de concentration majeur, dans un marché dont les revenus augmentent rapidement. Le cloud fournit aussi les outils d'orchestration, les bases de données managées, les identités, la distribution et les crédits qui peuvent accroître les coûts de changement.

## 4.2 Les goulets d'étranglement matériels et énergétiques

L'OCDE décrit les marchés des GPU spécialisés et du cloud comme des marchés structurellement concentrés, avec coûts fixes élevés, économies d'échelle et de gamme, avantages du premier entrant et délais de développement importants. Elle relève aussi les risques liés aux centres de données, à l'électricité, aux raccordements au réseau et à l'intégration verticale [R14-R16]. Ces observations sont économiques et structurelles ; elles ne constituent pas, en elles-mêmes, une décision que tel acteur a commis un abus.

Le Stanford AI Index 2026 constate une hausse historique des investissements privés en IA et un leadership marqué des États-Unis dans les investissements privés mondiaux [R34]. La conséquence pertinente pour ce rapport est que l'accès à la puissance de calcul et au financement peut peser autant, voire davantage, que l'accès au code source.

## 4.3 Effets de réseau et intégration verticale

Un acteur présent dans plusieurs couches peut regrouper cloud, modèle, API, données, logiciels de productivité et distribution. Il peut alors proposer des prix attractifs, des crédits ou des intégrations pratiques qui renforcent la dépendance. Le risque n'est pas automatiquement abusif ; il devient préoccupant si l'acteur peut empêcher des concurrents de joindre les clients, dégrader l'interopérabilité, utiliser des données non publiques de clients professionnels ou imposer des conditions d'exclusivité ou de migration coûteuses.

L'OCDE insiste sur le fait que la compétition dans l'IA doit être examinée à travers toute la chaîne de valeur, et non uniquement à travers les fournisseurs de modèles [R14].

## 4.4 Ce que l'étude de marché ne prouve pas

Les parts de marché ne suffisent pas à conclure qu'un monopole est illégal. Il faut déterminer le marché géographique et produit pertinent, les alternatives possibles, les barrières d'entrée, les coûts de changement et les effets sur l'innovation et les prix. Les chiffres cités servent à repérer des risques structurels et à orienter les réponses, pas à prononcer une condamnation.

# 5. Vérification des prémisses historiques

## 5.1 « Les grands acteurs de l'IA ont tous commencé open source » : affirmation trop large

OpenAI a été annoncée le 11 décembre 2015 comme organisation de recherche à but non lucratif. L'annonce exprimait une ambition de bénéfice public et de distribution large des bénéfices de l'IA, mais ne décrivait pas OpenAI comme un projet dont le produit principal aurait été publié sous une licence Open Source [R11]. OpenAI a ensuite créé une filiale à but lucratif en 2019 ; sa structure a encore évolué en 2025 selon sa propre description [R12]. L'histoire est donc une évolution de structure et de modèle économique, pas la preuve qu'un logiciel OSI a été fermé.

Meta a publié Llama avec des conditions dites « Community License ». Les versions consultées comportent notamment un seuil de 700 millions d'utilisateurs actifs mensuels au-delà duquel le licencié doit demander une autorisation commerciale à Meta, et la licence de Llama 3 comporte une restriction concernant l'utilisation des matériels Llama pour améliorer d'autres grands modèles de langage [R13]. Ce modèle est publiquement accessible, mais ne doit pas être assimilé sans nuance à une licence OSI approuvée.

Mistral indique que la plupart de ses modèles ouverts sont sous Apache-2.0, mais que certains modèles utilisent une Modified MIT exigeant des sociétés dépassant 20 millions de dollars de revenu mensuel soit une licence commerciale soit l'utilisation de Mistral Studio [R10]. C'est un précédent concret d'un seuil économique, pas un précédent qui valide l'Open Source strict.

## 5.2 Formulation historique plus défendable

Une formulation soutenable est : « Plusieurs acteurs de l'IA ont bénéficié de recherche ouverte, d'outils, de frameworks, de bibliothèques, de données et d'écosystèmes de développeurs ; parallèlement, certaines entreprises ont publié des modèles ou composants sous des conditions qui ne correspondent pas à l'Open Source strict, et plusieurs modèles commerciaux majeurs restent accessibles via des services propriétaires. » Cette formulation distingue contribution à l'écosystème, structure d'entreprise, diffusion de modèles et licence logicielle.

## 5.3 Pourquoi cette correction est importante

Une politique robuste doit s'appuyer sur des faits vérifiés. Une généralisation erronée affaiblirait l'argumentaire et donnerait à un adversaire une objection facile. Elle pourrait aussi conduire à choisir une licence en réponse à une histoire simplifiée, plutôt qu'au problème réel : la combinaison de concentration des intrants, de dépendance aux plateformes et de sous-financement des communs.

# 6. Ce qu'une licence peut et ne peut pas faire

## 6.1 Ce qu'elle peut faire

Une licence peut définir les permissions de copie, modification, distribution et, dans certains cas, mise à disposition à distance. Le copyleft peut conditionner la distribution de versions modifiées à la mise à disposition du code source correspondant sous les mêmes termes. L'AGPL ajoute une obligation de proposer le code source correspondant aux utilisateurs qui interagissent à distance avec une version modifiée, lorsque ses conditions sont remplies [R4].

Une licence peut également accorder des droits de brevet explicites (Apache-2.0, GPLv3, AGPLv3), imposer la conservation de notices et prévoir des règles de compatibilité ou de contribution.

## 6.2 Ce qu'elle ne peut pas garantir

Une licence ne garantit pas :
- qu'un géant du cloud paiera le mainteneur ;
- qu'une entreprise contribuera au projet si elle peut utiliser la version non modifiée ;
- que le code sera la principale source de pouvoir de marché ;
- qu'un marché GPU deviendra concurrentiel ;
- qu'un fournisseur publiera ses données clients, son système opérationnel entier ou ses programmes indépendants ;
- que le projet ne changera jamais de licence si un titulaire de droits conserve la capacité juridique de le faire pour ses propres contributions ;
- que les marques, la gouvernance ou les infrastructures seront neutres.

## 6.3 Le paradoxe de l'anti-monopole par licence

Si l'on interdit aux entreprises dépassant un seuil d'utiliser le code, le texte peut réduire l'usage direct d'un grand acteur, mais il réduit aussi les possibilités de contribuer, d'intégrer, d'auditer et d'améliorer le logiciel. Il crée une barrière d'entrée pour toute entreprise ayant grandi au-delà du seuil, sans vérifier si elle a un pouvoir de marché ou si elle est en concurrence avec le projet. Il peut aussi encourager les entreprises à répartir artificiellement leurs activités entre filiales ou à structurer leurs revenus différemment.

Une restriction peut être cohérente avec une stratégie commerciale source-available ; elle n'est pas cohérente avec l'objectif de maintenir le même droit d'usage pour tous.

# 7. Comparaison des familles de licences

## 7.1 Licences permissives : MIT, BSD, Apache-2.0

Elles permettent généralement l'utilisation, la modification et la redistribution, y compris dans des produits propriétaires. Leur valeur est l'adoption, l'interopérabilité juridique et le faible coût d'intégration. Elles ne contraignent pas un acteur à publier ses modifications privées ou à contribuer en amont. Apache-2.0 ajoute des dispositions de brevets et de résiliation en cas de litige de brevet, ce qui est utile pour les projets industriels [R5].

**À retenir :** excellentes pour les bibliothèques, SDK, formats, outils d'interopérabilité et composants dont l'objectif premier est de devenir un standard commun ; insuffisantes, seules, si l'objectif est la réciprocité sur les modifications.

## 7.2 Copyleft fort : GPL-3.0

La GPL-3.0 exige notamment que les versions distribuées couvertes restent sous les mêmes libertés et que le code source correspondant soit fourni selon ses conditions [R6]. Elle réduit la possibilité de redistribuer une version dérivée comme logiciel propriétaire. En revanche, l'usage interne ou l'exploitation d'un programme sur un serveur sans distribution ne déclenche pas à lui seul l'obligation de publier du code au public.

**À retenir :** utile pour les programmes distribués, applications installables, outils système ou composants dont l'intégrité du partage lors de la redistribution est prioritaire.

## 7.3 Copyleft réseau : AGPL-3.0

L'AGPL est conçue pour les logiciels serveur. Lorsque l'opérateur modifie le programme et que des utilisateurs interagissent avec cette version à distance, la section 13 exige que ces utilisateurs puissent obtenir le code source correspondant de la version modifiée, via une méthode réseau courante [R4]. C'est une réponse open source à une lacune pratique de la GPL pour les services réseau.

**Limite cruciale :** l'AGPL n'exige pas la publication de toute la pile d'hébergement. Elle ne transforme pas automatiquement les systèmes de déploiement, le stockage, la surveillance, les interfaces indépendantes, les données de clients ou les services séparés en code correspondant. Elle ne crée pas une redevance pour l'utilisation d'une version inchangée.

**À retenir :** meilleur premier choix OSI à évaluer pour le cœur d'un service réseau lorsqu'on veut que les modifications du cœur restent visibles aux utilisateurs du service. Ce n'est pas une taxe sur le cloud et pas un remède général au pouvoir de marché.

## 7.4 Copyleft faible : MPL-2.0

La MPL-2.0 applique principalement le copyleft au niveau des fichiers couverts. Elle peut permettre à un projet d'être incorporé à une application plus large avec des modules distincts sous d'autres licences, tout en exigeant que les modifications des fichiers MPL restent sous la MPL. Elle est un compromis utile lorsque l'on veut partager les améliorations de certains fichiers sans imposer la même licence à toute une combinaison logicielle.

**À retenir :** adaptée à des composants embarqués ou à des intégrations mixtes ; moins forte que GPL/AGPL pour une réciprocité globale.

## 7.5 SSPL : réciprocité de service très large, mais pas Open Source OSI

La Server Side Public License de MongoDB ajoute une exigence très large pour les entreprises fournissant le logiciel comme service : elle vise aussi le logiciel utilisé pour rendre le service, comme des outils de gestion, interfaces, API, automatisation, supervision, sauvegarde, stockage et hébergement. MongoDB confirme que la SSPL n'est pas approuvée par l'OSI [R9].

Cette logique peut être attractive pour empêcher certains fournisseurs d'offrir un service concurrent sans publier une partie très importante de leur pile. Mais elle augmente considérablement le périmètre de conformité, complique les dépendances et n'est pas équivalente à l'Open Source strict.

**À retenir :** option source-available/réciprocité commerciale à examiner seulement lorsque l'auteur accepte explicitement la perte du label Open Source strict et qu'un conseil juridique a défini la portée de la « pile de service ».

## 7.6 BUSL / BSL : ouverture différée

La BUSL accorde des droits déterminés pendant une période, souvent avec des restrictions de production ou d'usage concurrentiel, puis fait basculer une version sous une licence Open Source choisie à la date de changement. La licence MariaDB précise elle-même qu'elle n'est pas une licence Open Source, même si le logiciel passe ensuite sous une telle licence [R7].

Avantage : la société planifie une fenêtre commerciale et la communauté sait qu'une version donnée deviendra libre à une date définie. Risques : versions récentes non libres, paramètres spécifiques à chaque produit, analyse juridique plus coûteuse et possibilité de perdre les utilisateurs qui refusent une licence variable.

**À retenir :** modèle temporel de financement commercial, pas moyen de conserver une liberté Open Source immédiate.

## 7.7 FSL / Fair Source

Fair.io décrit Fair Source comme un modèle où le code est publiquement consultable, utilisable, modifiable et redistribuable avec des restrictions minimales destinées à protéger le producteur, puis publié sous licence Open Source après un délai planifié. La Functional Source License (FSL) est présentée comme une licence non-compete avec conversion après deux ans [R8].

Avantage : modèle plus simple à expliquer qu'une licence personnalisée au cas par cas et conversion planifiée. Limite : pendant la période de restriction, les permissions ne sont pas celles de l'Open Source strict. Les utilisateurs doivent évaluer les risques de dépendance au calendrier et au texte adopté.

## 7.8 Commons Clause et clauses non commerciales

La Commons Clause exclut le droit de vendre le logiciel ou un produit/service dont la valeur dérive entièrement ou substantiellement de ses fonctionnalités. C'est une restriction de commercialisation et de domaine d'activité qui transforme la licence en régime source-available, pas en licence OSI [R31, R35]. Les clauses « noncommercial », éthiques, anti-IA ou par secteur sont généralement incompatibles avec l'OSD si elles restreignent des usages ou catégories d'utilisateurs [R2-R3, R31].

## 7.9 Double licence et Open Core

La double licence permet d'offrir le même code sous une licence libre et une licence commerciale différente, par exemple pour des clients qui souhaitent intégrer le logiciel dans un produit fermé sans satisfaire le copyleft. Elle exige cependant que le titulaire possède les droits nécessaires ou ait obtenu des droits suffisamment larges des contributeurs. Une simple équipe de mainteneurs n'a pas automatiquement le pouvoir de re-licencier toutes les contributions d'autrui.

Open Core conserve un noyau sous licence ouverte et vend des modules, fonctions ou services supplémentaires propriétaires. Cela peut financer une équipe, mais le périmètre du noyau doit rester utile et la feuille de route ne doit pas être captive de la société commerciale.

# 8. Le test du seuil économique

## 8.1 Pourquoi il n'existe pas de seuil universel démontrable

Un seuil de chiffre d'affaires répond à la question « à partir de quel volume de revenus une entité doit-elle obtenir des droits supplémentaires ? ». Il ne répond pas aux questions qui déterminent l'abus ou l'extraction :
- quelle part du revenu est réellement due au projet ?
- l'entreprise modifie-t-elle le code ou l'utilise-t-elle tel quel ?
- apporte-t-elle des correctifs, de la sécurité, des tests ou des ressources ?
- exerce-t-elle une puissance de marché ou est-elle une petite filiale d'un groupe ?
- a-t-elle des marges, des pertes, un financement externe, ou des contraintes sectorielles ?
- utilise-t-elle le code en interne, dans un produit distribué ou dans un service concurrent ?

Le chiffre d'affaires total est une mesure de taille, pas une mesure directe de valeur captée ni d'abus. Le bénéfice net n'est pas mieux adapté : il peut être nul du fait de l'investissement ou d'une structuration comptable, alors que le pouvoir de marché demeure élevé. Le nombre d'utilisateurs est encore plus éloigné du coût et de la valeur créée.

## 8.2 Comparaison des déclencheurs

| Déclencheur | Atout apparent | Défaut / contournement | Évaluation |
|---|---|---|---|
| CA mondial consolidé annuel | Difficile de fragmenter entre filiales | Exclut mal les entités peu liées au projet ; audit privé ; seuil brutal | Non recommandé dans une licence OSI |
| CA du produit concerné | Plus proche de la valeur du logiciel | Attribution, bundles, publicité et cross-subsidies difficiles | Mesure difficile à vérifier |
| Bénéfice net | Tient compte de la rentabilité | Comptabilité, pertes d'investissement, prix de transfert | Mauvais proxy |
| Nombre d'utilisateurs actifs | Suit la portée du service | Distorsions géographiques et multi-produits ; ne mesure pas le revenu | Très mauvais proxy de contribution |
| Volume d'utilisation / requêtes | Proche de l'intensité | Mesure technique, confidentialité, coûts de comptage, self-hosting | Utile pour tarifer un service, pas pour la liberté de logiciel |
| Offre commerciale concurrente | Cible l'exploitation comme produit | Frontière « concurrent » incertaine, effet d'entrée, disputes | Non OSI ; peut être utile dans un contrat commercial précisément défini |
| Période de conversion | Simple à connaître par version | Utilisateurs retardés, fragmentation des versions, délai non libre | Fair Source / BUSL, pas Open Source immédiat |

## 8.3 Exemple des seuils existants : ne pas copier sans analyser

Mistral indique un seuil de 20 millions de dollars de chiffre d'affaires mensuel pour certains modèles sous Modified MIT [R10]. Meta a utilisé un seuil de 700 millions d'utilisateurs actifs mensuels pour certaines versions de Llama [R13]. Ces seuils montrent que des producteurs choisissent des critères différents selon leur marché et leur stratégie. Ils ne démontrent pas qu'un seuil est efficient, équitable ou juridiquement approprié à un projet logiciel indépendant.

Le seuil de Mistral ne peut pas être converti mécaniquement en « seuil annuel recommandé » : la licence, le périmètre d'entités, l'objet du droit et les options offertes sont différents. Le seuil Meta compte des utilisateurs, non des revenus.

## 8.4 Décision sur le seuil

**Recommandation : aucun seuil de revenu dans la licence du composant présenté comme Open Source.**

Si le projet choisit un modèle source-available, il peut faire une étude de sensibilité sur plusieurs seuils et publier les raisons de son choix. Mais il doit alors déclarer clairement que la licence n'est pas Open Source OSI pendant la période concernée. Le seuil devra être testé auprès des profils d'utilisateurs, revu périodiquement, défini sur le chiffre d'affaires consolidé mondial avec traitement des filiales et coentreprises, et assorti d'un mécanisme de contestation. Même ainsi, il ne sera pas une preuve d'équité ou de prévention du monopole.

# 9. Cas empiriques

## 9.1 Redis : SSPL, forks et retour à une licence OSI

Redis indique que son passage à SSPL en mars 2024 visait à répondre à l'offre de services cloud utilisant son logiciel ; la société affirme que ce changement a conduit AWS et Google à maintenir leurs propres forks, mais a aussi détérioré la relation avec la communauté. Redis a ensuite annoncé le 1er mai 2025 que Redis 8 proposerait AGPLv3 comme option approuvée par l'OSI [R18].

La Linux Foundation a annoncé Valkey le 28 mars 2024 comme alternative open source issue de Redis 7.2.4, sous BSD-3-Clause, avec soutien de mainteneurs, d'entreprises et de plusieurs fournisseurs cloud [R19].

**Ce que le cas permet de dire :** un changement de licence peut provoquer une rupture communautaire et rendre nécessaire un fork ; des concurrents peuvent s'unir pour financer une base ouverte ; l'AGPL peut redevenir une voie de réciprocité tout en conservant le statut OSI.

**Ce qu'il ne prouve pas :** que l'AGPL force tous les cloud providers à contribuer ; que Valkey élimine la position de Redis ; que la SSPL a été la seule cause des forks ; que l'AGPL règle à elle seule la concentration du cloud.

## 9.2 Terraform / OpenTofu : un fork exige des ressources et une gouvernance

HashiCorp a annoncé le passage de Terraform de MPL-2.0 à BUSL-1.1. La Linux Foundation a annoncé OpenTofu le 20 septembre 2023 comme alternative open source gouvernée par la communauté. Elle a rapporté plus de 140 organisations et 600 individus engagés, ainsi qu'un engagement de départ d'au moins 18 développeurs à plein temps pendant cinq ans [R20].

**Leçon :** la possibilité juridique de forker n'est pas suffisante. Un fork viable exige des mainteneurs, de la compatibilité, des tests, des fonds et une structure neutre. Une fondation peut transformer une réaction défensive en projet durable, mais cette capacité n'est pas disponible à tous les petits projets.

## 9.3 Elastic / Elasticsearch : la restriction crée une bifurcation du marché

Elastic a déplacé en 2021 Elasticsearch et Kibana d'Apache-2.0 vers SSPL et Elastic License, et a ensuite ajouté AGPLv3 comme option pour certaines versions à partir de 2024, tout en expliquant que ses distributions peuvent rester sous Elastic License [R21]. Ce cas montre qu'un producteur peut changer les conditions de son code futur, mais que l'écosystème peut aussi se fragmenter entre distributions, forks et identités différentes.

## 9.4 Mistral et Meta : les seuils ciblent la taille, pas le risque d'abus

Les conditions Mistral et Meta citées plus haut montrent qu'un seuil peut être calibré autour du chiffre d'affaires mensuel ou du nombre d'utilisateurs. Elles confirment aussi le coût conceptuel : un utilisateur dépassant le seuil doit négocier avec le producteur. Pour Meta, l'autorisation reste discrétionnaire selon le texte de licence. Ce n'est pas un mécanisme communautaire neutre et ce n'est pas l'équivalent d'une licence OSI.

## 9.5 Bilan empirique

| Cas | Mécanisme | Résultat documenté | Leçon prudente |
|---|---|---|---|
| Redis / Valkey | SSPL, fork BSD, puis option AGPL | Fork communautaire et option AGPL | Les forks sont possibles mais coûteux ; l'AGPL préserve mieux le label OSI |
| Terraform / OpenTofu | BUSL et fork sous licence ouverte | Coalition multi-entreprises et gouvernance LF | La gouvernance et le financement comptent autant que le texte |
| Elastic | SSPL / ELv2 / AGPL optionnelle | Bifurcation de licence et de distributions | Les utilisateurs ont besoin d'une clarté par version et par édition |
| Mistral | Apache ou Modified MIT à seuil | Régimes distincts selon les modèles | Le seuil est un instrument commercial, pas une règle universelle |
| Meta Llama | Licence communautaire avec seuil MAU | Permission conditionnelle au-delà d'un seuil | « Poids accessibles » ne signifie pas automatiquement Open Source AI |

# 10. Matrice de décision par usage

## 10.1 Matrice synthétique

| Besoin dominant | Licence / mécanisme à examiner en premier | Pourquoi | Limite à accepter |
|---|---|---|---|
| Bibliothèque, SDK, protocole, standard | Apache-2.0 | Adoption et intégration, brevets explicites | Pas de publication obligatoire des modifications privées |
| Application distribuée | GPL-3.0 | Copyleft au moment de la distribution | Ne couvre pas l'usage serveur non distribué |
| Logiciel serveur modifié proposé en service | AGPL-3.0 | Source de la version modifiée accessible aux utilisateurs réseau | Pas de publication de toute la pile de service ; pas de taxe cloud |
| Module intégré à des systèmes variés | MPL-2.0 | Réciprocité ciblée par fichier | Risque de séparation en fichiers/modules |
| Service commercial propriétaire avec conversion à date fixe | FSL ou BUSL | Fenêtre commerciale et ouverture différée | Non Open Source durant la période restreinte |
| Empêcher une offre cloud concurrente en imposant la pile entière | SSPL ou licence personnalisée | Périmètre plus large du service | Non OSI, incertitudes de portée et coûts de conformité |
| Monétisation de droits propriétaires | Double licence / Open Core | Vente de droits commerciaux ou modules complémentaires | Nécessite maîtrise des droits et gouvernance claire |
| Empêcher une entreprise riche d'utiliser le code | Licence à seuil | Cible économique apparente | Non OSI et proxy insuffisant du pouvoir de marché |

## 10.2 Le choix ne doit pas être uniforme pour tout un dépôt

Les répertoires d'un projet ne jouent pas le même rôle. Le noyau serveur, les SDK, les outils de migration, les connecteurs, les tests, la documentation, les exemples, les jeux de données et les poids d'un modèle peuvent nécessiter des licences différentes. Le dépôt doit contenir une table de licences par composant et une vérification automatique des dépendances.

## 10.3 Recommandation par défaut pour un projet logiciel qui veut rester pleinement Open Source

- **Apache-2.0** pour SDK, API clients, bibliothèques de compatibilité, formats, schémas et outils d'intégration.
- **AGPL-3.0** pour le service serveur central si le principal risque est qu'un acteur modifie le cœur puis le propose à distance sans partager ses modifications.
- **GPL-3.0** pour les applications distribuées qui nécessitent une réciprocité forte sans usage réseau comme vecteur principal.
- **MPL-2.0** si une obligation de partage par fichier correspond mieux à l'architecture logicielle et à la stratégie d'intégration.

Il faut vérifier la compatibilité de chaque combinaison, y compris les dépendances et les SDK embarqués, avant de publier. Ce choix est une règle de départ, pas un automatisme : une bibliothèque universelle sous AGPL peut réduire fortement l'adoption et créer des incompatibilités que son auteur ne souhaite pas.

# 11. Architecture recommandée : Open Source Resilience Stack

## 11.1 Vue d'ensemble

L'architecture combine sept couches complémentaires. Aucun élément n'est suffisant seul.

### Couche A — Licence de liberté et de réciprocité

Choisir la licence OSI par composant selon son usage. Pour un service réseau dont le risque est la modification non publiée, évaluer AGPLv3. N'ajouter aucune clause de revenu, de secteur, de taille, de nombre d'utilisateurs, d'éthique ou de restriction d'IA si le projet veut conserver le label Open Source.

### Couche B — Gouvernance indépendante

Créer, à maturité suffisante, une fondation ou une structure de stewardship distincte du fournisseur commercial. Le conseil doit inclure des mainteneurs élus, des utilisateurs, des contributeurs individuels et des représentants institutionnels ; aucune entreprise ne doit disposer d'un contrôle unilatéral. Les règles d'admission, de vote, de conflits d'intérêts, de sécurité et de changement de licence sont publiées.

### Couche C — Droits de contribution et stabilité de licence

Utiliser un mécanisme de contribution transparent. Le DCO peut constituer une approche légère « inbound = outbound » : le contributeur atteste qu'il a le droit de proposer le code sous la licence indiquée. La guidance Linux Foundation précise que le DCO n'est ni un contrat ni une licence et que ce modèle peut limiter la capacité de relicence future [R22].

Éviter d'exiger par défaut une cession intégrale des droits d'auteur ou un CLA qui accorderait une faculté large de relicence commerciale au seul sponsor. Si un CLA est nécessaire, publier ses droits exacts et interdire la re-licence unilatérale par le sponsor dans la charte. Les contributions réalisées par des salariés ou sous contrats d'entreprise exigent une vérification des droits de l'employeur.

**Limite juridique :** une politique interne ne rend pas impossible toute évolution de licence. Si une seule société détient l'essentiel du copyright, elle peut avoir une capacité de relicence sur les versions futures de ses propres œuvres. Une gouvernance solide, une chaîne de droits distribuée et une base déjà publiée sous licence libre offrent une protection plus robuste, mais pas une garantie absolue contre toutes les modifications de stratégie.

### Couche D — Marque et identité communautaires

Séparer les droits sur le code des droits sur le nom et le logo. Une fondation ou un steward neutre peut administrer une marque avec des critères publics de compatibilité et de qualité. Un fork peut reprendre le code sous sa licence, mais doit pouvoir utiliser son propre nom sans être confondu avec l'original. Une politique de marque protège l'identité sans interdire les forks légitimes [R23].

### Couche E — Interopérabilité et réversibilité

Maintenir des spécifications d'API publiques, des formats d'export ouverts, des scripts de migration, des tests multi-fournisseurs et un guide d'auto-hébergement. Définir des objectifs de sortie mesurables : export complet des données, temps de migration, parité fonctionnelle, dépendances propriétaires identifiées, et déploiement sur au moins deux infrastructures indépendantes lorsque c'est réaliste.

### Couche F — Financement et rémunération

Financer les mainteneurs via un portefeuille mixte : support et SLA, contrats de maintenance, formation/certification, adhésions de membres, dons récurrents, sponsoring, subventions publiques et fonds de sécurité. Des structures comme Open Source Collective apportent un hébergement fiscal et une infrastructure administrative aux projets [R25] ; le Sovereign Tech Fund finance des technologies numériques ouvertes déjà établies selon ses critères [R26] ; OpenSSF et Alpha-Omega illustrent des financements ciblés sur la sécurité [R27].

### Couche G — Droit de la concurrence et commande publique

Documenter les blocages d'interopérabilité, conditions exclusives, ventes liées, discriminations d'API et frais de sortie. Les faire examiner par les autorités ou conseils compétents lorsque les faits le justifient. Les acheteurs publics et grands donneurs d'ordre peuvent exiger des standards ouverts, des exports documentés, une documentation d'API, une réversibilité testée et des clauses interdisant certaines dépendances exclusives.

## 11.2 Pourquoi cette architecture est préférable à un seuil

Un seuil tente de neutraliser une entreprise par sa taille. L'architecture vise les comportements et les actifs qui créent la dépendance : modifications non partagées lorsqu'AGPL s'applique, contrôle unilatéral de la feuille de route, exclusivité de la marque, formats propriétaires, absence d'export, sous-financement et obstacles au changement de fournisseur. Elle accepte que des entreprises grandes utilisent le logiciel, mais cherche à éviter qu'elles puissent transformer l'écosystème en dépendance exclusive.

# 12. Architecture spécifique aux systèmes d'IA

## 12.1 Un modèle n'est pas seulement son dépôt de code

L'Open Source AI Definition 1.0 de l'OSI décrit le système et les éléments constitutifs : informations sur les données, code et paramètres/poids. Les informations relatives aux données doivent décrire la provenance, le périmètre, les caractéristiques, la collecte, la sélection, l'étiquetage et le traitement ; le code doit permettre de comprendre les traitements et l'entraînement ; les paramètres doivent être accessibles sous des termes appropriés [R16].

Un projet qui publie uniquement des poids et une API ne doit pas automatiquement être présenté comme Open Source AI. Il peut être décrit comme « open weights » ou « poids accessibles », avec des restrictions détaillées.

## 12.2 Licences séparées par artefact

| Artefact | Contrôle recommandé |
|---|---|
| Code d'inférence et d'entraînement | Licence OSI adaptée (Apache-2.0, GPL/AGPL selon fonction) |
| Poids / checkpoints | Conditions explicites sur accès, modification et redistribution ; vérifier compatibilité OSAID et droit applicable |
| Informations de données | Provenance, source, périmètre, droits, filtrage, sélection, annotation et limites documentés |
| Corpus de données | Licence et base juridique propres à chaque corpus ; ne pas supposer que le code autorise la redistribution des données |
| Tokenizers, évaluations et outils | Licence par composant, versions et dépendances claires |
| Marque et nom du modèle | Politique de marque séparée du droit de modifier les poids |
| API hébergée | Contrat de service, portabilité, sécurité, disponibilité, export et conditions commerciales distincts |

## 12.3 AI Act européen : ne pas confondre open source et exemption totale

La Commission européenne indique que certains fournisseurs de modèles d'IA à usage général publiés sous licence libre et open source peuvent être exemptés de certaines obligations de documentation et de représentant autorisé, sous réserve notamment de la publication des paramètres, poids, architecture et informations d'utilisation et de l'absence de risque systémique. Les fournisseurs de modèles à risque systémique ne bénéficient pas de ces exemptions ; les obligations relatives à la politique de droit d'auteur et au résumé des données d'entraînement subsistent [R17].

Une licence à seuil commercial pourrait donc rendre plus complexe l'invocation d'une exemption qui exige une licence autorisant l'accès, l'utilisation, la modification et la distribution sans monétisation, selon la FAQ de la Commission. Une analyse spécialisée est indispensable avant toute promesse de conformité.

## 12.4 Restrictions d'entraînement sur d'autres modèles

Une clause interdisant d'utiliser les poids ou sorties pour améliorer d'autres grands modèles peut protéger un fournisseur contre certains usages concurrents, mais elle restreint la liberté d'utilisation et de recherche. Il faut alors être transparent : il s'agit d'un modèle à accès ouvert sous conditions, pas d'un système Open Source AI au sens strict. Il faut aussi différencier l'entraînement de modèles dérivés, l'évaluation, la distillation, l'analyse de sécurité, l'usage d'outils d'assistance au développement et l'utilisation d'un modèle comme composant d'un produit.

# 13. Gouvernance anti-capture et protection contre la relicence unilatérale

## 13.1 Structure recommandée

À l'échelle d'un projet individuel, commencer avec une charte communautaire publique et un comité de gouvernance. Si le projet devient une infrastructure critique, transférer le stewardship de la marque et des actifs communs à une fondation indépendante ou à un hôte fiscal/administratif. La fondation n'a pas nécessairement besoin de posséder tous les droits d'auteur : elle peut administrer la marque, les domaines, les fonds et les processus de gouvernance.

## 13.2 Règles minimales de gouvernance

- Mandats de mainteneurs limités et renouvelables ; règles de succession publiées.
- Conseil pluraliste, plafonnement des sièges par employeur et publication des conflits d'intérêts.
- RFC publique et période de commentaire pour les changements majeurs.
- Aucun sponsor, fondateur ou entreprise ne peut modifier seul la licence, la marque ou la charte.
- Changement de licence soumis à une majorité qualifiée des mainteneurs et à l'approbation d'une majorité indépendante des contributeurs/parties prenantes ; avis public et impact assessment obligatoires.
- Historique des votes, décisions, contributions et financements publiquement vérifiable.
- Politique de sécurité et divulgation coordonnée des vulnérabilités.

## 13.3 DCO, CLA et droits d'auteur : distinction nécessaire

Le DCO est une attestation individuelle et légère, pas une cession de droits. Les CLAs peuvent accorder des droits plus larges au projet ou à la fondation. L'Apache Software Foundation explique que ses contributeurs conservent les droits d'utilisation de leurs contributions pour d'autres usages tout en accordant à l'ASF et à ses projets le droit de distribuer et de développer les contributions [R24]. Les politiques varient : aucun mécanisme n'est intrinsèquement parfait.

Pour réduire le risque de relicence, la règle doit être publiée avant l'arrivée des contributions : contribution sous la même licence publique et sans transfert général de copyright ni pouvoir de relicence discrétionnaire à un acteur commercial. Mais une telle règle augmente la complexité de la gestion des droits des contributions d'employeurs ; il faut donc traiter les contributions corporate explicitement.

## 13.4 Protection contre un changement de licence décidé par l'entreprise fondatrice

- Publier dès la première version sous une licence OSI et conserver une archive immuable des tags.
- Conserver les notices SPDX et les métadonnées par fichier.
- Demander une chaîne de droits vérifiable pour chaque contribution.
- Ne pas demander aux contributeurs de renoncer à leurs droits sauf nécessité justifiée.
- Prévoir une gouvernance de marque indépendante et une procédure de fork.
- Stocker les versions signées, sources, artefacts reproductibles et documents de build dans plusieurs dépôts miroirs.
- Publier des tests qui permettent à une communauté de vérifier la compatibilité d'un fork.

Un titulaire de droits peut toujours choisir une autre licence pour ses propres contributions futures si aucun contrat ne l'en empêche ; en revanche, il ne peut pas retirer rétroactivement aux destinataires les droits déjà accordés sur les versions qu'ils ont reçues sous une licence perpétuelle, sous réserve des conditions et du droit applicable. Les futurs ajouts peuvent être différents ; c'est pourquoi le miroir des versions et la continuité communautaire sont vitaux.

# 14. Financement et rémunération des contributeurs

## 14.1 L'Open Source n'est pas une obligation de travail gratuit

Une licence libre autorise l'usage du code ; elle n'interdit pas au développeur d'être rémunéré. Les développeurs peuvent être salariés, consultants, mainteneurs sous contrat, bénéficiaires de subventions ou responsables d'une entreprise de services. Le problème est l'absence de modèle économique durable, pas le fait qu'un logiciel puisse être utilisé commercialement.

## 14.2 Portefeuille de financement recommandé

| Source | Ce qu'elle finance | Risque à gérer |
|---|---|---|
| Contrats de support/SLA | Réponse, intégration, disponibilité, expertise | Dépendance à quelques clients |
| Maintenance sponsorisée | Correctifs, sécurité, roadmap convenue | Influence disproportionnée du sponsor |
| Formation et certification | Compétences, intégration | Certification capturée par le fournisseur |
| Membres institutionnels | Gouvernance, infrastructure commune | Pay-to-play dans la gouvernance |
| Dons récurrents / fiscal hosting | Mainteneurs, dépenses opérationnelles | Volatilité des dons |
| Subventions publiques | Sécurité, documentation, interopérabilité | Cycles d'appel à projets |
| Fonds mutualisés de sécurité | Audits, CI, réponse aux vulnérabilités | Priorisation des projets déjà visibles |
| Dual licence / modules premium | Financement commercial | Contrôle centralisé des droits et segmentation du produit |

## 14.3 Règles d'équité

Publier le budget annuel, la rémunération des mainteneurs financés sur fonds communs, les principaux sponsors, les conflits d'intérêts et les conditions d'achat. Aucune contribution financière ne doit donner automatiquement le droit de bloquer un fork, de fermer une fonctionnalité de base ou de modifier la licence. Créer une politique de succession et un fonds de sécurité afin qu'un projet ne s'arrête pas lorsque son fondateur quitte le projet.

# 15. Interopérabilité, droit de la concurrence et politiques publiques

## 15.1 Digital Markets Act

Le DMA prévoit des obligations pour certains contrôleurs d'accès désignés. La Commission décrit notamment l'interopérabilité de certains éléments matériels et logiciels d'un système d'exploitation et les droits de portabilité des données utilisateur. Ces obligations visent à améliorer la contestabilité et l'équité, sous conditions et avec des garanties de sécurité [R28-R29]. Elles ne s'appliquent pas à toutes les entreprises ni à tous les marchés ; il faut vérifier le statut de gatekeeper et le service concerné.

## 15.2 Data Act et changement de fournisseur cloud

Le Data Act (règlement UE 2023/2854) impose des mesures pour réduire les obstacles au changement de fournisseur de services de traitement de données. L'article 29 prévoit qu'à compter du 12 janvier 2027, les fournisseurs ne peuvent plus facturer des frais de changement de fournisseur ; jusqu'à cette date, des frais réduits peuvent subsister dans les limites du texte [R30]. Cette date est proche de la date du présent rapport et doit être vérifiée lors de la mise en œuvre.

Cela illustre une réponse complémentaire à la licence : réduire les coûts techniques, contractuels et commerciaux de sortie du cloud. Le Data Act ne règle pas les restrictions de propriété intellectuelle du code, ne supprime pas toutes les dépendances et n'est pas une garantie de concurrence parfaite.

## 15.3 Droit de la concurrence

Les autorités de concurrence peuvent examiner des comportements tels que ventes liées, exclusivités, refus d'accès, discrimination, auto-préférence ou acquisitions problématiques, lorsque les critères juridiques sont réunis. Un projet open source doit documenter les faits : conditions d'accès aux API, changements contractuels, frais de migration, données de performance, pratiques de bundling et effets sur les utilisateurs.

## 15.4 Commande publique et grands acheteurs

Les contrats peuvent exiger des interfaces documentées, formats ouverts, exports automatisés, droits d'audit, capacités d'auto-hébergement, tests de sortie et réversibilité. Ils peuvent aussi financer la maintenance des dépendances critiques et privilégier des solutions interopérables. Le pouvoir d'achat collectif est un levier plus direct pour financer les communs que l'imposition d'une redevance par licence Open Source.

# 16. Tests de résistance et scénarios

| Scénario | Licence seule | Architecture recommandée | Résultat attendu / limite |
|---|---|---|---|
| PME utilisant le logiciel en interne | Apache/GPL/AGPL permet l'usage selon les termes | Docs, builds reproductibles, support facultatif | Pas de barrière arbitraire au développement |
| Startup sous un seuil mais en croissance | Seuil peut créer une falaise au dépassement | Même licence publique, offres commerciales facultatives | Prévisibilité et pas d'effet de seuil |
| Hyperscaler hébergeant une version AGPL modifiée | AGPL exige l'accès au code correspondant de la version modifiée aux utilisateurs réseau | Tests de conformité, suivi versions, soutien communautaire | Réciprocité ciblée ; pas de publication automatique de toute la pile |
| Hyperscaler exploitant la version AGPL non modifiée | AGPL n'impose pas de publier un diff inexistant ni de payer | Consortium, support, marché public, concurrence, API portables | L'utilisation reste libre ; rémunération non garantie |
| Grande entreprise modifiant GPL et distribuant un binaire | Copyleft s'applique si les conditions sont réunies | Contrôle de conformité et distribution source | Réciprocité au moment de la distribution |
| Filiale d'un groupe dépassant le seuil | Seuil de groupe peut pénaliser une équipe autonome | Pas de seuil pour la liberté du code | Pas d'exception artificielle par organisation |
| Petite entreprise contrôlée par un groupe opaque | Seuil de filiale peut être contourné | La licence ne juge pas la structure financière ; concurrence surveille le comportement | Besoin d'autres leviers |
| Projet open source acquis par une société | Risque de changement des versions futures | DCO, copyright distribué, gouvernance, fondation et marque | Fork légal et continuité facilités, pas garantie absolue |
| Fournisseur SaaS revend une offre basée sur le code | AGPL ne bloque pas le SaaS par nature | Différenciation par marque, certification, support, interopérabilité | L'offre commerciale peut exister ; pas d'exclusivité garantie |
| Modèle de poids seulement disponible | Licence de poids peut être restrictive | OSAID: infos données, code et paramètres ; qualification honnête | Transparence accrue sans fausse revendication |
| Modèle systémique dans l'UE | Licence ouverte ne supprime pas les obligations | Conformité AI Act complète selon le statut | Pas d'exemption générale |
| Association / université | Seuil revenu peut être inadapté | Licence neutre et financement par subventions | Accès et recherche facilités |

## 16.1 Contournements à considérer

Un dispositif à seuil doit traiter les filiales, sociétés contrôlées, coentreprises, prestataires, revendeurs, groupements et revenus consolidés, mais chaque définition crée des coûts et litiges. Un dispositif AGPL doit vérifier la notion de modification et la correspondance des sources, pas supposer que tout programme connecté devient automatiquement dérivé. Une gouvernance de fondation doit empêcher la majorité de sièges d'être acquise par un seul employeur. Une politique de marque doit rendre le fork reconnaissable sans lui permettre de tromper les utilisateurs. Une exigence d'interopérabilité doit être testée réellement, pas seulement annoncée.

# 17. Risques, effets secondaires et objections

## 17.1 AGPL peut réduire l'adoption

Des entreprises et fondations peuvent éviter l'AGPL pour des raisons de compatibilité, de politique interne ou de risque de conformité. Si l'objectif premier est une large réutilisation dans tous les types de produits, Apache-2.0 peut produire plus d'adoption et davantage de contributeurs indirects. Il faut donc appliquer AGPL au bon composant, pas en faire une religion.

## 17.2 Le copyleft peut créer une charge de conformité

La fourniture du code source correspondant, les notices et la documentation de construction exigent un processus technique. Un projet bien conçu peut automatiser la génération des notices, les SBOM, les sources correspondantes et les builds. Il doit cependant proposer des instructions claires aux utilisateurs et aux intégrateurs.

## 17.3 Une fondation peut être capturée elle aussi

Une fondation peut devenir dépendante d'un grand sponsor, contrôler les sièges, les marques ou les fonds, et imposer des coûts d'entrée. Les statuts doivent donc plafonner la concentration des sièges et protéger le droit de fork. La neutralité n'est pas un statut juridique magique : elle doit être vérifiée dans les statuts, la pratique et les budgets.

## 17.4 Le financement peut être instable

Les dons et subventions sont volatils, tandis que les contrats de support peuvent rendre le projet dépendant de quelques clients. La diversification des revenus est nécessaire. Les projets critiques doivent publier un coût minimum annuel de maintenance, sécurité et continuité.

## 17.5 L'open source ne fait pas disparaître les avantages d'échelle

Les données, les équipes, l'électricité, les GPU, les accords cloud et la distribution peuvent maintenir une forte concentration même si le code est ouvert. Il faut donc éviter de promettre qu'un dépôt libre suffit à égaliser les chances.

## 17.6 Les restrictions « éthiques » ou « anti-IA » peuvent être contre-productives

Une interdiction de réutilisation par secteur ou de l'entraînement de modèles peut sembler protéger le projet, mais elle réduit la liberté d'usage, complique la preuve et peut être incompatible avec la définition Open Source. Les comportements illégaux ou abusifs doivent être traités par des lois applicables, des politiques de service et des mesures techniques appropriées, pas dissimulés dans une licence présentée comme open source.

# 18. Plan de mise en œuvre

## Phase 0 — Cadrage (0-30 jours)

- Inventorier les composants : code serveur, SDK, bibliothèques, API, docs, données, poids et modèles.
- Cartographier les titulaires de droits, contrats salariés, contributions tierces et dépendances.
- Définir le risque prioritaire : modification serveur non partagée, redistribution propriétaire, revente de services, verrouillage cloud, contrôle de la marque ou sous-financement.
- Sélectionner 2-3 licences candidates et réaliser une analyse de compatibilité.
- Créer une charte provisoire de gouvernance et un registre des décisions.

## Phase 1 — Prototype de gouvernance et pilote (30-90 jours)

- Tester Apache-2.0 et AGPL-3.0 sur des composants séparés dans un prototype technique.
- Construire un exemple de service modifié et vérifier l'obligation de source correspondante AGPL avec un juriste.
- Mettre en place DCO, politique de contribution et chaîne de droits pour contributions d'entreprise.
- Définir le transfert éventuel de marque à un steward indépendant.
- Publier les formats d'export, la documentation d'API et un test de déploiement hors fournisseur principal.
- Faire relire le projet par des mainteneurs externes, utilisateurs, PME et intégrateurs.

## Phase 2 — Mise en production (3-6 mois)

- Publier les licences par répertoire et les notices SPDX.
- Automatiser SBOM, scanning de licences, sources correspondantes, signatures et builds reproductibles.
- Établir le budget de maintenance et une campagne de sponsors/membres diversifiée.
- Publier les règles de gouvernance, le code de conduite, la politique de marque et la procédure de changement de licence.
- Effectuer un audit juridique de la compatibilité et de la conformité.

## Phase 3 — Résilience (6-12 mois)

- Organiser un exercice de fork : un mainteneur indépendant doit pouvoir cloner, compiler, publier et maintenir le projet sans accès privilégié aux systèmes de l'entreprise fondatrice.
- Tester une migration entre deux fournisseurs cloud et vers une installation sur site.
- Vérifier que le conseil, les mainteneurs et les fonds ne dépendent pas d'un seul sponsor.
- Mesurer la concentration des contributions et de la gouvernance par employeur.
- Revoir les décisions sur licences et financement à partir des résultats, non d'hypothèses.

# 19. Verdict final

## 19.1 Réponse à la question « quelle licence sauvera l'open source ? »

Aucune. Le problème est systémique. Une licence peut protéger certains droits ; elle ne peut pas à elle seule prévenir la concentration de capital, de puces, de données, de cloud, d'énergie ou de distribution.

## 19.2 Le meilleur choix juridique par défaut

Pour un cœur serveur et un projet qui veut rester véritablement Open Source tout en imposant une forme de réciprocité sur les modifications accessibles à distance, **AGPL-3.0 est le premier candidat à étudier**. Pour les SDK, bibliothèques et interfaces, **Apache-2.0** peut préserver une adoption plus large. Le choix final doit être effectué composant par composant après audit des dépendances et des droits.

## 19.3 Le meilleur dispositif anti-capture

Le paquet recommandé est : **AGPL/Apache selon composant + DCO inbound=outbound + gouvernance indépendante + marque communautaire + standards ouverts + financement mutualisé + exercices de fork et de migration + application du droit de la concurrence**.

Ce paquet réduit plusieurs vecteurs de capture en même temps. Il ne peut pas garantir l'absence de monopole et ne force pas un géant à rémunérer tous les mainteneurs. Pour cette dernière question, il faut un mécanisme de financement, des contrats, une commande publique ou une intervention réglementaire.

## 19.4 Quand choisir une licence à seuil ?

Seulement si l'objectif prioritaire est d'empêcher certains grands utilisateurs de faire certains usages commerciaux, et si le projet accepte explicitement d'être source-available plutôt qu'Open Source OSI. Le seuil doit alors être justifié par des données propres au produit, pas par une intuition universelle. Il faut publier les définitions de groupe, les exemptions, les procédures d'audit, la résolution de litige et la stratégie de migration. Aucun montant n'est recommandé dans cette étude.

## 19.5 Le principe à préserver

La communauté ne doit pas acheter sa liberté en excluant les grands utilisateurs ; elle doit construire des institutions, des droits, des standards et des capacités qui empêchent un utilisateur puissant de rendre les autres dépendants. La liberté de réutiliser le code est une force ; la résilience exige de protéger la gouvernance et la possibilité réelle de sortie.

# 20. Annexes opérationnelles

## Annexe A — Checklist de choix de licence

- [ ] Le composant est-il une bibliothèque, une application distribuée, un serveur ou un modèle IA ?
- [ ] Le risque principal est-il la distribution propriétaire, le SaaS modifié, le verrouillage ou l'insuffisance de financement ?
- [ ] L'objectif nécessite-t-il le label Open Source OSI ?
- [ ] Les dépendances sont-elles compatibles ?
- [ ] Les droits d'auteur et brevets des contributeurs sont-ils identifiés ?
- [ ] L'AGPL déclenche-t-elle réellement le mécanisme voulu dans le modèle de déploiement envisagé ?
- [ ] L'équipe peut-elle assurer le suivi des obligations de source correspondante ?
- [ ] La marque est-elle contrôlée indépendamment ?
- [ ] Les versions, dépôts miroirs, builds et données de release sont-ils sauvegardés ?
- [ ] Les utilisateurs peuvent-ils sortir du cloud sans perdre leurs données ?

## Annexe B — Indicateurs de résilience à suivre

| Indicateur | Définition | Fréquence cible |
|---|---|---|
| Concentration des contributions | Part des commits/reviewers du plus grand employeur | Trimestrielle |
| Concentration du financement | Part du budget apportée par le plus grand sponsor | Trimestrielle |
| Bus factor | Nombre de personnes capables de maintenir chaque composant critique | Trimestrielle |
| Délai de correction critique | Temps entre disclosure et release corrective | À chaque incident |
| Couverture de migration | Part des données/configurations exportables via formats documentés | Semestrielle |
| Test de fork | Temps nécessaire à une équipe indépendante pour construire un fork | Annuelle |
| Déploiements portables | Nombre de fournisseurs / environnements validés | Semestrielle |
| Conformité licence | Part des releases avec notices, SBOM et sources correspondantes vérifiés | À chaque release |
| Diversité du conseil | Part des sièges et droits de vote liés à un employeur unique | Annuelle |
| Financement des mainteneurs | Part du budget de maintenance couverte par engagements prévisibles | Semestrielle |

## Annexe C — Position éditoriale recommandée

Utiliser les mots avec précision :
- « Open Source » seulement pour un logiciel publié sous une licence approuvée par l'OSI et satisfaisant les conditions applicables.
- « Source-available » pour le code consultable avec restrictions d'usage.
- « Open weights » lorsque les poids sont accessibles mais que le reste du système ne satisfait pas les critères d'ouverture complète.
- « Open Source AI » seulement lorsque les éléments de la définition applicable sont fournis sous des conditions conformes.
- « Communauté gouvernée » seulement si les statuts, votes et droits de décision le prouvent.
- « Anti-monopole » comme objectif de politique publique, pas comme effet garanti d'une licence.

# 21. Références

Les sources ci-dessous ont été consultées le 24 décembre 2026. La date de publication est indiquée lorsqu'elle est explicitement connue. Les sources primaires et institutionnelles sont privilégiées ; les déclarations d'entreprises sont identifiées comme telles.

**[R1]** Open Source Initiative, *The Open Source Definition (Annotated)*. https://opensource.org/definition-annotated

**[R2]** Open Source Initiative, *The Open Source Definition*. https://opensource.org/osd

**[R3]** Open Source Initiative, *Frequently Asked Questions*. https://opensource.org/faq

**[R4]** Open Source Initiative / Free Software Foundation, *GNU Affero General Public License v3.0*. https://opensource.org/license/AGPL-3.0

**[R5]** Apache Software Foundation, *Apache License, Version 2.0*. https://www.apache.org/licenses/LICENSE-2.0.html

**[R6]** Free Software Foundation / Open Source Initiative, *GNU General Public License v3.0*. https://opensource.org/license/GPL-3.0

**[R7]** MariaDB, *Business Source License 1.1*. https://mariadb.com/bsl11

**[R8]** Fair.io, *About Fair Source* et *Fair Source Licenses*. https://fair.io/about/ ; https://fair.io/licenses/

**[R9]** MongoDB, *Server Side Public License FAQ*. https://www.mongodb.com/legal/licensing/server-side-public-license/faq

**[R10]** Mistral AI Help Center, *Under which license are Mistral's open models available?*, 12 août 2026. https://help.mistral.ai/en/articles/347393-under-which-license-are-mistral-s-open-models-available

**[R11]** OpenAI, *Introducing OpenAI*, 11 décembre 2015. https://openai.com/index/introducing-openai/

**[R12]** OpenAI, *Our Structure* (structure annoncée le 28 octobre 2025, selon la page). https://openai.com/our-structure/

**[R13]** Meta, *Llama 4 Community License Agreement* ; voir aussi Llama 2 Community License Agreement. https://dev.meta.ai/llama/llama4/license ; https://ai.meta.com/llama/license

**[R14]** OECD, *Artificial Intelligence Markets*, rapport 2026. https://www.oecd.org/en/publications/artificial-intelligence-markets_d531d73f-en/full-report.html

**[R15]** Synergy Research Group, *Cloud Market Growth Rate Surges to Well Over 50% per Year; Q3 Revenues Reach $168 Billion*, 29 octobre 2026. https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion

**[R16]** Open Source Initiative, *The Open Source AI Definition 1.0*. https://opensource.org/ai/open-source-ai-definition

**[R17]** Commission européenne, AI Act Service Desk, *How does the AI Act apply to general-purpose AI models released as open-source?*. https://ai-act-service-desk.ec.europa.eu/en/ai-act/faq/how-does-ai-act-apply-general-purpose-ai-models-released-open-source

**[R18]** Redis, Rowan Trollope, *Redis is now available under the AGPLv3 open source license*, 1 mai 2025. https://redis.io/blog/agplv3/

**[R19]** Linux Foundation, *Linux Foundation Launches Open Source Valkey Community*, 28 mars 2024. https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community

**[R20]** Linux Foundation, *Linux Foundation Launches OpenTofu: A New Open Source Alternative to Terraform*, 20 septembre 2023. https://www.linuxfoundation.org/press/announcing-opentofu

**[R21]** Elastic, *Software Licensing FAQ* et *Elastic License Update*, 2021-2024. https://www.elastic.co/pricing/faq/licensing ; https://www.elastic.co/blog/elastic-license-update

**[R22]** Linux Foundation Best Practices, *Developer Certificate of Origin (DCO) Guidance*. https://bestpractices.linuxfoundation.org/ip/contribution-mechanisms-dco.html

**[R23]** Linux Foundation, *Open Source Communities and Trademarks: A Reprise*, 8 juillet 2020 ; *Trademark Usage*. https://www.linuxfoundation.org/blog/blog/open-source-communities-and-trademarks-a-reprise ; https://www.linuxfoundation.org/legal/tm-usage

**[R24]** Apache Software Foundation, *Contributor Agreements*. https://www.apache.org/licenses/contributor-agreements.html

**[R25]** Open Source Collective, *For Projects*. https://oscollective.org/projects/

**[R26]** Sovereign Tech Agency, *Sovereign Tech Fund*. https://www.sovereign.tech/programs/fund

**[R27]** OpenSSF, *Alpha-Omega* et *Best Practices Badge Program*. https://openssf.org/press-release/2022/02/01/openssf-announces-the-alpha-omega-project-to-improve-the-security-posture-of-open-source-software-for-10000-projects/ ; https://openssf.org/projects/best-practices-badge/

**[R28]** Commission européenne, *Digital Markets Act - Interoperability*. https://digital-markets-act.ec.europa.eu/businesses-portal/interoperability_en

**[R29]** Commission européenne, *Digital Markets Act - End user data portability*. https://digital-markets-act.ec.europa.eu/businesses-portal/end-user-data-portability_en

**[R30]** Union européenne, Règlement (UE) 2023/2854 (*Data Act*), notamment articles 23-30 et 29. https://eur-lex.europa.eu/eli/reg/2023/2854/oj/eng

**[R31]** Open Source Initiative, *License Review Process* et *Common Reasons for Rejection of Licenses*. https://opensource.org/licenses/review-process ; https://opensource.org/licenses/common-reasons-for-rejection-of-licenses

**[R32]** Software Freedom Conservancy, *Copyleft Compliance Projects*. https://sfconservancy.org/copyleft-compliance/

**[R33]** OECD, *Competition in Artificial Intelligence Infrastructure*. https://www.oecd.org/en/publications/competition-in-artificial-intelligence-infrastructure_623d1874-en/full-report/component-5.html

**[R34]** Stanford Institute for Human-Centered AI, *AI Index Report 2026 - Economy*. https://hai.stanford.edu/ai-index/2026-ai-index-report/economy

**[R35]** Commons Clause, *Commons Clause License Condition v1.0*. https://commonsclause.com/

---

*Fin du rapport. Toute licence finale, charte de gouvernance, politique de marque ou structure de fondation doit faire l'objet d'un examen juridique dans les juridictions et contextes de déploiement concernés.*
