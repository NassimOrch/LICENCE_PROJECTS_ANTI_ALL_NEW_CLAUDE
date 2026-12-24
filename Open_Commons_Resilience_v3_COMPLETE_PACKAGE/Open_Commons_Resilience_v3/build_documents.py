from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from pathlib import Path
import re, os

ROOT = Path('/mnt/data/Open_Commons_Resilience_v3')
OUT = ROOT/'deliverables'
OUT.mkdir(parents=True, exist_ok=True)
NAVY='12243A'; TEAL='0B817B'; MINT='E3F1EE'; CORAL='D96557'; AMBER='E9B75C'; PAPER='F5F6F7'; WHITE='FFFFFF'; GRAY='5B6570'; LIGHT='E6EAEE'

SOURCES = [
('S01','Open Source Definition (annotated), Open Source Initiative; last modified 16 February 2024','OSD criteria on source, derivatives, no discrimination by person or field, and royalty-free redistribution.','https://opensource.org/definition-annotated'),
('S02','Common Reasons for Rejection of Licenses, Open Source Initiative','OSI position on non-commercial clauses, conditional licensing, phone-home provisions and similar restrictions.','https://opensource.org/licenses/common-reasons-for-rejection-of-licenses'),
('S03','License Review Process, Open Source Initiative; last modified 13 March 2024','Public process and additional standards for new licenses.','https://opensource.org/licenses/review-process'),
('S04','GNU General Public License version 3.0; OSI record approved 5 September 2007','Sections 8 and 10: termination, cure/reinstatement, and the downstream license rule.','https://opensource.org/license/GPL-3.0'),
('S05','GNU Affero General Public License version 3.0; OSI record approved 3 March 2008','Section 13: source offer for modified programs interacting remotely over a network.','https://opensource.org/license/AGPL-3.0'),
('S06','Apache License 2.0, Apache Software Foundation; January 2004','Permissive rights, contributor patent grant, and patent-litigation termination clause.','https://www.apache.org/licenses/LICENSE-2.0'),
('S07','Business Source License 1.1, MariaDB','Public source, additional use grant, change date and eventual change to a GPL-compatible license; expressly not open source while restricted.','https://mariadb.com/bsl11'),
('S08','Fair Source, Fair.io; page checked 24 December 2026','Source-readable, limited restrictions and delayed open-source publication model.','https://fair.io/about/'),
('S09','Contributor Absence Factor, CHAOSS','Operational metric for contributor concentration / bus-factor risk.','https://www.chaoss.community/kb/metric-contributor-absence-factor/'),
('S10','Open Source Communities and Trademarks: A Reprise, Linux Foundation; 8 July 2020','Neutral trademark control as a governance safeguard.','https://www.linuxfoundation.org/blog/blog/open-source-communities-and-trademarks-a-reprise'),
('S11','World of Open Source: Open Source as Europe’s Strategic Advantage, Linux Foundation Research et al.; August 2025','Survey: 28% of surveyed companies employed full-time OSS maintainers; 81% of those saw high/very high value; sample scope is stated in the report.','https://www.linuxfoundation.org/hubfs/Research%20Reports/WorldofOS_EUSpotlight_2025_081525.pdf'),
('S12','Artificial Intelligence markets: Recent developments and competition issues, OECD; 10 July 2026','AI value-chain concentration, cloud and compute bottlenecks, competition issues.','https://www.oecd.org/en/publications/artificial-intelligence-markets_d531d73f-en/full-report.html'),
('S13','Competition in Artificial Intelligence Infrastructure, OECD; 14 November 2025','Competition risks around chips, cloud, data centres and AI infrastructure inputs.','https://www.oecd.org/en/publications/competition-in-artificial-intelligence-infrastructure_623d1874-en/full-report.html'),
('S14','Data Act explained, European Commission; and Regulation (EU) 2023/2854','Data portability, cloud switching and unfair contractual barriers in the EU.','https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained'),
('S15','Digital Markets Act interoperability page, European Commission; checked 24 December 2026','Interoperability obligations for designated gatekeepers and specification proceedings.','https://digital-markets-act.ec.europa.eu/businesses-portal/interoperability_en'),
('S16','The Open Source AI Definition 1.0, Open Source Initiative','AI system freedoms and preferred-form elements: data information, code and parameters.','https://opensource.org/ai/open-source-ai-definition'),
('S17','ATO 2026: The State of Open Source AI, Open Source Initiative; 1 December 2026','OSI presentation reports a Mozilla analysis finding 0/60 prominent open-weight models meeting the OSI AI Definition, principally due to missing training-data information.','https://opensource.org/blog/ato-2026-the-state-of-open-source-ai'),
('S18','Why “open” AI systems are actually closed, and why this matters, Nature; 2024','Scholarly analysis that openness alone does not remove AI concentration; considers models, data, labor, frameworks and compute.','https://www.nature.com/articles/s41586-024-08141-1'),
('S19','Smart contracts, UK Law Commission; advice published 25 November 2021','Legal framework for smart legal contracts in England and Wales; automation can be partial and context-specific.','https://lawcom.gov.uk/project/smart-contracts/'),
('S20','Jacobsen v. Katzer, 535 F.3d 1373 (Fed. Cir. 2008)','US appellate example that public software license conditions may be enforced through copyright law on the facts.','https://openjurist.org/535/f3d/1373/jacobsen-v-katzer'),
('S21','About the Open Source Initiative, OSI; page last modified 15 April 2026','OSI’s stated role as standards body, educator and advocate.','https://opensource.org/about'),
('S22','Leading Tech Coalition Invests $12.5M Through OpenSSF and Alpha-Omega; OpenSSF; 17 March 2026','Example of collective security and maintainer-resilience funding.','https://openssf.org/blog/2026/03/17/leading-tech-coalition-invests-12-5-million-through-openssf-and-alpha-omega-to-strengthen-open-source-security/'),
]

FR = {
 'title':'OPEN COMMONS RESILIENCE', 'subtitle':'La fonction dynamique qui protège le commun sans confisquer les libertés', 'edition':'ÉTUDE DE CONCEPTION · VERSION 3.0 · 24 DÉCEMBRE 2026',
 'executive':[
  ('Conclusion centrale','La meilleure solution n’est pas une licence qui ferait automatiquement passer tout le logiciel de « gratuit » à « payant » lorsque son créateur estime qu’une entreprise a abusé. Une telle bascule serait difficile à définir, difficile à vérifier, vulnérable aux erreurs et susceptible de punir les utilisateurs honnêtes, les forks et les contributeurs. Elle pourrait aussi contredire les droits déjà accordés aux destinataires en aval.'),
  ('Ce qui fonctionne déjà','La GPLv3 prévoit une terminaison automatique des droits du destinataire qui propage ou modifie un programme couvert en dehors des permissions, et organise leur rétablissement après cessation ou correction dans les conditions prévues. Elle précise que la terminaison du contrevenant ne termine pas les licences des personnes qui ont reçu des copies ou des droits de sa part. C’est un mécanisme dynamique réel, limité à la conformité de licence. L’AGPLv3 ajoute une obligation de proposer le code source correspondant d’une version modifiée qui permet l’interaction à distance sur réseau. [S04–S05]'),
  ('La solution proposée','Construire l’Open Commons Resilience Function (OCRF), un moteur public et déterministe à trois voies : (1) conformité de licence et procédure de notification/correction ; (2) résilience du commun, mesurant la capacité de fork, la portabilité, la concentration de gouvernance et la continuité des mainteneurs ; (3) signalement de conduite potentiellement anticoncurrentielle vers un examen humain et, si nécessaire, une autorité compétente. Ces voies ne doivent jamais être fusionnées en un score unique qui déciderait seul du sort juridique d’une entreprise.'),
  ('La limite fondamentale','Une fonction peut vérifier des événements techniques reproductibles et déclencher des mesures de protection prévues à l’avance. Elle ne peut pas, à elle seule, prouver qu’une entreprise est un monopole, déterminer le marché pertinent, établir une intention d’éviction, vérifier toutes les entités liées, ou trancher une question de droit dans plusieurs pays. Les faits économiques externes exigent des sources, des audits, un contradictoire et parfois une décision judiciaire ou réglementaire. [S12–S15, S19]'),
  ('Le verdict','Ne pas inventer une nouvelle licence universelle à bascule. Pour un cœur serveur modifié exploité en réseau, évaluer AGPL-3.0-or-later ; pour bibliothèques et SDK, Apache-2.0 ; pour applications distribuées où la réciprocité est souhaitée, GPL-3.0-or-later. Ajouter une constitution de gouvernance indépendante, des marques neutres, des miroirs, des builds reproductibles, des tests de portabilité, un plan de succession et un financement diversifié. Pour les usages propriétaires qui ont besoin d’une exception au copyleft, proposer une licence commerciale parallèle uniquement si les droits des contributeurs le permettent.'),
 ],
 'chapters':[
  ('1. Le problème exact à résoudre',[
   'Le problème n’est pas simplement qu’une entreprise gagne beaucoup d’argent avec du code public. C’est qu’un acteur puisse convertir un bien commun technique en dépendance asymétrique : il utilise le code, les idées, les contributions et les standards d’une communauté, puis contrôle les canaux indispensables d’accès, de distribution, d’évolution ou de sortie. Il peut alors rendre le projet difficile à remplacer, fragmenter les utilisateurs, fermer une extension critique ou capturer la marque et la gouvernance.',
   'Il faut distinguer au moins cinq phénomènes : (a) réutilisation commerciale licite ; (b) non-respect d’une obligation de licence ; (c) capture de la gouvernance du projet ; (d) verrouillage technique ou contractuel ; (e) abus de position dominante au sens du droit de la concurrence. Les confondre conduit à des sanctions mal ciblées. Une entreprise peut être très grande sans violer une licence ; une petite entreprise peut violer une licence ; une société peut respecter la licence tout en créant un verrouillage anticoncurrentiel ; un projet peut être juridiquement ouvert et mourir faute de mainteneurs.'
  ]),
  ('2. Réinterpréter la métaphore du navire',[
   'La mer représente le commun : code, interfaces, connaissances, documentation, outils, mainteneurs et standards. Le navire représente l’entreprise et son produit. La coque est constituée par la possibilité de comprendre, reconstruire, modifier, remplacer et forker le système. Les amarres sont les dépendances techniques, les API, les formats de données et les règles de gouvernance. Les bouées de secours sont les miroirs indépendants, les clés de signature, la documentation, les tests reproductibles et les fonds de continuité.',
   'Le navire ne coule pas parce qu’il grandit, transporte des marchandises ou fait du profit. Dans une économie libre, le profit peut financer l’ingénierie et la maintenance. Il prend l’eau lorsqu’il rend la mer impraticable pour les autres : fermer les modifications couvertes par une obligation copyleft, empêcher la portabilité, contrôler seul le nom et les clés, retirer l’accès à des interfaces essentielles ou transformer une dépendance collective en péage exclusif. Le « poids » pertinent est donc la capture et le verrouillage, pas la richesse en tant que telle.',
   'La métaphore a cependant une limite : les entreprises ne sont pas des navires passifs et les communautés ne sont pas une mer homogène. Les contributeurs ont des droits, des intérêts divergents et des contraintes de financement. Il faut donc une procédure de preuve et de recours, pas une fonction punitive qui interpréterait seule la métaphore.'
  ]),
  ('3. Remettre l’OSI et l’OSD en question sans caricature',[
   'L’OSI n’est ni un tribunal mondial, ni une autorité de concurrence, ni un organisme chargé de garantir un salaire aux mainteneurs. Sa propre description la présente comme une organisation de standardisation, d’éducation et de plaidoyer. L’Open Source Definition est un seuil de qualification d’une licence et d’un modèle de redistribution, pas une constitution complète de justice économique. [S21]',
   'L’OSD apporte des garanties essentielles : source disponible sous une forme modifiable, droit aux œuvres dérivées, non-discrimination entre personnes et domaines d’activité, et liberté de redistribuer sans redevance imposée par la licence. Ces règles rendent possible une réutilisation large et évitent qu’un propriétaire puisse choisir les utilisateurs autorisés. Mais elles ne garantissent pas le financement des mainteneurs, une gouvernance neutre, une répartition équitable de la valeur, l’interopérabilité d’un service hébergé, l’accès au calcul ou la possibilité économique de maintenir un fork. [S01]',
   'La faiblesse apparaît quand on demande à l’OSD de résoudre un problème qu’il ne prétend pas résoudre. La liberté d’utiliser pour tout usage peut permettre à une entreprise de capter la valeur de couches de service tout en restant dans les termes de la licence. Le copyleft corrige certaines formes de fermeture du code couvert, mais ne redistribue pas automatiquement le revenu et ne neutralise pas les avantages de cloud, de données, de capital, de marque ou d’effets de réseau. Ce n’est pas la preuve que l’OSD a causé la crise ; c’est la preuve qu’il est insuffisant comme politique de justice et de concurrence.',
   'La critique doit donc viser l’usage doctrinal trop large de l’OSD : lorsqu’on le traite comme une certification générale de comportement équitable, on lui attribue une fonction qu’il n’a pas. La bonne question n’est pas « l’OSI est-elle parfaite ? », mais « quelles institutions et obligations manquent au-delà du minimum de liberté qu’une licence garantit ? »'
  ]),
  ('4. Ce que les licences savent réellement faire',[
   'Une licence de droit d’auteur peut définir les permissions accordées sur le code, les conditions de copie, de modification et de redistribution, les obligations de fournir le code source correspondant, les avis de licence, les dispositions de brevets et les conséquences contractuelles ou liées au copyright d’une violation. Elle agit sur les actes couverts par le droit applicable. La décision américaine Jacobsen v. Katzer illustre que des conditions d’une licence publique peuvent être juridiquement importantes, mais la portée de cette décision dépend de son contexte américain et de ses faits. [S20]',
   'Une licence ne contrôle pas automatiquement les prix d’un service séparé, la propriété des GPU, les acquisitions, les données propriétaires, les contrats cloud, l’embauche des mainteneurs, les effets de réseau, la disponibilité énergétique ou la structure d’un marché. Elle ne peut pas non plus imposer un paiement de « contribution juste » tout en garantissant que tous puissent redistribuer le programme sans redevance. Il faut donc relier la licence à des outils qui ont compétence sur ces autres objets.'
  ]),
  ('5. La fonction dynamique : trois moteurs, pas un juge algorithmique',[
   'OCRF sépare trois décisions indépendantes. Le moteur LCE (License Compliance Engine) suit la conformité de licence du destinataire : droit en vigueur, avis, délai de correction, fin des droits du destinataire si les conditions juridiques sont remplies, puis rétablissement lorsque le texte applicable le prévoit. Les états sont horodatés, documentés et liés à une version précise du code et de la licence.',
   'Le moteur CRE (Commons Resilience Engine) évalue l’état de santé du projet : concentration des mainteneurs et des droits de fusion, nombre de voies de publication indépendantes, succès des builds depuis un miroir, reproductibilité, portabilité des données, neutralité de la marque, partage des clés de release, transparence des financements et plan de succession. Il émet des signaux de risque et des actions de résilience ; il ne déclare pas qu’une entreprise a commis un abus.',
   'Le moteur MCR (Market Conduct Review) rassemble des faits pouvant justifier une analyse concurrentielle : refus d’interopérabilité, discrimination d’accès, couplage, verrouillage des données, acquisitions de concurrents émergents, contrôle d’intrants rares ou restrictions imposées aux partenaires. Il prépare un dossier de preuve et demande un examen par des personnes qualifiées. Il ne prononce jamais automatiquement le mot « monopole » ni une sanction.'
  ]),
  ('6. Définition formelle de l’OCRF',[
   'La fonction publique est définie comme OCRF(snapshot, events, policy_version) → {license_state, resilience_alerts, governance_action, market_review}. Elle est déterministe pour une même entrée, un même journal d’événements et une même version de politique. Elle doit produire les raisons de chaque sortie, les données utilisées, la date, l’identité de l’évaluateur lorsque l’entrée est humaine, et un identifiant cryptographique du rapport.',
   'Le moteur n’agrège pas tous les signaux dans un score moyen. Une excellente contribution financière ne doit pas neutraliser un échec de portabilité ; un faible nombre de commits ne doit pas suffire à qualifier une entreprise d’abusive ; une faible diversité de mainteneurs peut révéler une fragilité mais pas une faute. Les signaux restent séparés et accompagnés de leur domaine de validité.',
   'Les seuils du prototype (par exemple une part d’employeur supérieure ou égale à 50 %, un bus factor de deux, ou moins de deux chemins de publication indépendants) sont des paramètres de pilote, non des constantes scientifiques ou juridiques. Ils servent à déclencher un examen, jamais à prouver un monopole ou à retirer des droits. Le classeur permet de les modifier et de tester la sensibilité.'
  ]),
  ('7. La machine d’états juridiques',[
   'État A — RIGHTS_IN_FORCE : aucun manquement confirmé n’a été établi selon la procédure applicable. État B — NOTICE_AND_CURE : des éléments précis sont notifiés au destinataire ; la clause exacte, le fichier ou l’œuvre couverte, la version, les faits et la correction attendue sont fournis. État C — RIGHTS_TERMINATED_FOR_RECIPIENT : seulement si la licence et le droit applicable prévoient cette conséquence et si les conditions de procédure ont été remplies. État D — REINSTATED : lorsque la correction ou le rétablissement prévu par la licence est acquis.',
   'Cette logique s’inspire de la section 8 de GPLv3, qui prévoit la terminaison automatique en cas de propagation ou modification non autorisée, ainsi que des mécanismes de rétablissement et de cure. Surtout, le texte précise que la terminaison des droits du contrevenant ne termine pas les licences des personnes ayant reçu des copies ou des droits sous la licence. Ce principe évite qu’une faute individuelle transforme tout le commun en produit payant. [S04]',
   'Une fonction ne doit pas prononcer la terminaison sur la seule base d’un score de risque, d’un chiffre d’affaires, d’une rumeur ou d’un événement GitHub ambigu. Une preuve machine peut déclencher un signal, mais la confirmation doit être faite par le titulaire des droits, un mécanisme de résolution des litiges prévu à l’avance ou un tribunal lorsque nécessaire.'
  ]),
  ('8. Ce qui peut être automatisé et ce qui ne le peut pas',[
   'Automatisable avec bonne fiabilité : vérification de la présence d’un fichier LICENSE ; correspondance entre hash et version ; existence d’une offre de code source dans une release ; succès d’un build reproductible ; publication sur des miroirs ; export et import de données de test ; répartition des droits de fusion déclarés dans les dépôts ; horodatage et journalisation des avis ; calcul d’un indicateur CHAOSS à partir de données publiques. Les tests doivent être reproductibles, contestables et documentés.',
   'Partiellement automatisable : affiliation économique des contributeurs, contrôle effectif des clés, valeur d’une contribution upstream, caractère raisonnable d’un format d’export, importance d’une API, dépendance économique d’un client, contrôle indirect d’une filiale, ou mesure de l’exclusion d’un concurrent. Ces cas nécessitent des attestations, des audits, des contrats et des éléments hors chaîne.',
   'Non automatisable en tant que décision finale : définition du marché pertinent, pouvoir de marché, abus, justification objective, effets concurrentiels, intention, proportionnalité d’une mesure et responsabilité. Le code peut classer un dossier « à examiner », pas remplacer une autorité indépendante. La Commission européenne décrit elle-même les obligations d’interopérabilité du DMA comme un régime ciblé sur des gatekeepers désignés et des services précis, et distingue une décision de spécification d’une décision de non-conformité. [S15]'
  ]),
  ('9. Pourquoi une fonction inviolable n’existe pas au sens absolu',[
   'Un programme peut être déterministe et son code publié, mais son résultat dépend des données qu’il reçoit, des identités qu’il reconnaît, des clés qui signent les événements, de la configuration chargée et du processus qui autorise une nouvelle version. Si les faits sont externes (revenu consolidé, contrôle d’une filiale, accès cloud, marché pertinent), le moteur dépend d’oracles ou d’attestations humaines. Il faut protéger ces entrées contre la fraude, les erreurs, les collusions et les conflits d’intérêts.',
   'Un contrat intelligent peut exécuter automatiquement des obligations définies et le droit peut reconnaître un contrat partiellement automatisé. La Law Commission d’Angleterre et du pays de Galles conclut que le droit existant peut soutenir les smart legal contracts dans sa juridiction. Cela ne signifie pas que le code peut décider seul tous les faits réels ou remplacer le droit applicable dans les autres pays. [S19]',
   'La bonne cible est donc la résistance à la falsification, non l’inviolabilité absolue : code source public ; versions signées ; configurations immuables pour chaque cycle ; journaux append-only ; double contrôle des clés ; procédure de mise à jour multi-collèges ; publication des audits ; droit d’appel ; possibilité de fork de l’OCRF lui-même. Toute « autorité centrale » capable de changer silencieusement le seuil ou de bloquer l’exécution deviendrait un nouveau point de capture.'
  ]),
  ('10. Comparaison des familles de licences',[
   'MIT et BSD maximisent la simplicité et la réutilisation, mais n’imposent pas une réciprocité générale des modifications. Apache-2.0 ajoute une licence de brevets des contributeurs et une clause de terminaison de cette licence de brevets en cas de certains procès en contrefaçon ; elle reste permissive. [S06]',
   'GPLv3 impose une réciprocité sur la distribution des œuvres couvertes. AGPLv3 ajoute le cas de l’interaction réseau d’une version modifiée. MPL-2.0 est un copyleft au niveau du fichier. Ces licences ne redistribuent pas automatiquement les profits, ne contrôlent pas les marques et ne garantissent pas la diversité des mainteneurs. Leur efficacité dépend de la frontière juridique entre œuvres couvertes, modules séparés, services et données.',
   'BSL et Fair Source permettent de publier le code sous des conditions commerciales limitées puis de le libérer selon une licence open source à une date ou période prévue. MariaDB précise que la BSL n’est pas une licence Open Source pendant la période où les restrictions s’appliquent. La logique est un délai, non une sanction dynamique déclenchée par un comportement abusif. Les clauses conditionnelles sont aussi explicitement traitées par l’OSI comme problématiques pour l’approbation, notamment lorsque toutes les applications possibles ne satisfont pas l’OSD. [S02, S07–S08]'
  ]),
  ('11. Le mécanisme économique : prospérité sans capture',[
   'Le modèle doit permettre à l’entreprise de prospérer tout en empêchant qu’elle privatise les conditions de sortie du commun. Il faut monétiser les services, le support, l’hébergement managé, la certification, la formation, la maintenance garantie, l’intégration et les licences commerciales d’exception, sans vendre une autorisation de base que les destinataires ont déjà reçue sous une licence libre valide.',
   'Pour le code copyleft, un modèle de double licence peut vendre une exception de copyright à des clients qui ne souhaitent pas respecter les obligations de réciprocité. Ce modèle exige toutefois une chaîne de droits claire : le détenteur doit disposer des droits nécessaires sur toutes les contributions concernées, ou avoir obtenu des permissions contractuelles suffisantes. Le DCO seul n’accorde pas automatiquement un pouvoir illimité de relicencier les contributions d’autrui. Un CLA peut le faire, mais il doit être transparent, non abusif et accepté en connaissance de cause.',
   'Le financement du commun doit être diversifié : emplois de mainteneurs, contrats de support, subventions, fondation, adhésions, fonds de sécurité, sponsoring et contributions des entreprises qui dépendent fortement du projet. Dans le World of Open Source européen 2025, 28 % des organisations interrogées déclaraient employer des mainteneurs ou contributeurs à plein temps ; parmi celles qui le faisaient, 81 % percevaient une forte ou très forte valeur. L’échantillon et le périmètre sont ceux du rapport ; ce n’est pas une statistique universelle. [S11]',
   'Un paiement obligatoire en fonction du chiffre d’affaires ou de l’usage pour pouvoir redistribuer le logiciel sortirait du cadre de l’OSD. Il peut être un modèle commercial source-available ou un contrat de service distinct, mais il ne faut pas le présenter comme une licence open source classique. Le financement peut être rendu visible et mesuré sans transformer le paiement en condition de la liberté d’utiliser le code.'
  ]),
  ('12. Gouvernance anti-capture',[
   'La licence ne suffit pas si une seule société contrôle le nom, les comptes d’organisation, les dépôts, les domaines, les clés de release, les pipelines CI, la documentation de référence et les décisions de roadmap. La neutralité des marques est importante : la Linux Foundation souligne que le contrôle d’une marque par une seule entreprise au sein d’une communauté crée un déséquilibre incompatible avec une gouvernance réellement ouverte. [S10]',
   'La constitution recommandée sépare le rôle du fondateur, du conseil de gouvernance, des mainteneurs techniques, des utilisateurs et des sponsors. Aucun employeur ne devrait posséder seul les droits de veto sur la marque, la release, la licence et l’infrastructure. Les règles de nomination, conflits d’intérêts, révocation, audit, transfert des clés et succession doivent être publiques. Les sièges et les votes doivent refléter plusieurs catégories de parties prenantes ; les seuils précis sont à définir dans les statuts de la fondation et selon le droit applicable.',
   'L’accès à la gouvernance ne doit pas s’acheter par un montant de sponsoring. Les sponsors financent le projet mais ne peuvent pas obtenir automatiquement le contrôle de la roadmap. Les mainteneurs conservent l’autorité technique définie par une procédure de review, tandis que les décisions structurelles nécessitent une représentation multi-parties.'
  ]),
  ('13. Portabilité, interopérabilité et capacité de fork',[
   'La capacité de fork est la soupape de sécurité du commun. Elle exige plus qu’un bouton Fork : un miroir complet, une chaîne de build reproductible, des versions signées, une documentation opérationnelle, des données exportables, une suite de tests, une procédure de transfert de domaines et des clés de publication accessibles selon une gouvernance distribuée. Le projet doit réaliser un exercice annuel de restauration depuis un miroir indépendant.',
   'La portabilité des utilisateurs est distincte de la portabilité du code. Un client peut posséder le code tout en étant prisonnier de données, de formats fermés, d’API non documentées ou de coûts d’extraction. Dans l’Union européenne, le Data Act prévoit notamment des obligations visant à lever les obstacles au changement de fournisseur de services de traitement de données ; la Commission explique que les coûts, procédures et difficultés d’interopérabilité peuvent freiner ce changement. Le champ d’application est juridique et géographique ; il ne s’applique pas automatiquement à tous les services du monde. [S14]',
   'Le fork ne doit pas être traité comme une sanction contre l’entreprise d’origine. Il s’agit d’une option de continuité que chacun peut exercer lorsque la gouvernance ou le service se dégrade. Le projet peut protéger une marque officielle indépendante et distinguer clairement les forks sans empêcher leur existence.'
  ]),
  ('14. IA : code, poids, données et calcul sont des objets différents',[
   'Dans l’IA, publier le code d’inférence ou les poids n’équivaut pas à publier la forme préférée pour modifier et reproduire le système. La définition OSI de l’Open Source AI 1.0 demande notamment des informations suffisantes sur les données d’entraînement, le code complet de traitement/entraînement/exécution et les paramètres. [S16]',
   'Au 1er décembre 2026, une présentation OSI sur l’état de l’Open Source AI rapporte une analyse Mozilla où aucun des 60 modèles open-weight les plus en vue n’aurait rempli la définition OSI, principalement à cause de l’absence d’informations sur les données. Cette observation concerne l’échantillon et la méthodologie de cette analyse ; elle ne doit pas être extrapolée à tous les modèles. [S17]',
   'Même une IA réellement ouverte ne donne pas automatiquement accès aux GPU, à l’énergie, aux centres de données, aux données privées ou aux talents. L’OCDE documente les risques de concentration tout au long de la chaîne de valeur de l’IA. Un mécanisme de licence doit donc être complété par des politiques de calcul partagé, des infrastructures publiques ou mutualisées, l’interopérabilité, l’accès équitable aux données lorsque la loi le permet et le contrôle des partenariats verticaux. [S12–S13, S18]'
  ]),
  ('15. Droit de la concurrence : un autre instrument, indispensable',[
   'Une concentration élevée n’est pas en soi la preuve d’un abus. L’analyse exige une juridiction, un marché pertinent, les parts et contraintes concurrentielles, les barrières à l’entrée, la conduite, les effets, les justifications et les preuves. L’OCRF peut préserver les éléments, identifier des symptômes et préparer un signalement, mais il ne peut pas créer un tribunal privé.',
   'Les règles de concurrence et les réglementations numériques peuvent traiter des comportements qu’une licence ne peut pas atteindre. Le DMA européen impose des obligations ciblées à certains gatekeepers désignés, notamment en matière d’interopérabilité de certaines fonctionnalités. La Commission distingue les décisions de spécification et les décisions de non-conformité. Ce régime est spécifique à l’Union européenne et aux services désignés. [S15]',
   'L’OCDE, dans ses travaux sur les marchés de l’IA en 2026 et l’infrastructure de l’IA en 2025, souligne les goulets d’étranglement possibles dans le cloud, les puces spécialisées, les centres de données et les autres intrants. Ces analyses justifient une surveillance de la chaîne de valeur, pas la conclusion automatique qu’une entreprise donnée est coupable. [S12–S13]'
  ]),
  ('16. Menaces, contournements et défenses',[
   'Contournement par filiales : une entreprise peut isoler le service dans une filiale pour masquer le contrôle économique. Défense : définir clairement le périmètre de contrôle pour les audits de gouvernance ou de contrat, exiger des déclarations pertinentes dans les instruments commerciaux, mais ne pas inventer une règle de chiffre d’affaires dans une licence prétendument universelle.',
   'Contournement par prestataires : le propriétaire peut externaliser l’exploitation à un cloud ou à un sous-traitant. Défense : analyser qui contrôle le service, qui modifie le programme, qui reçoit les contributions et qui fixe les conditions d’accès ; utiliser les obligations AGPL lorsqu’elles s’appliquent et des contrats d’interopérabilité adaptés.',
   'Capture des clés et dépôts : une seule entité peut verrouiller les releases. Défense : signatures multi-parties, dépôts miroirs, coffre de clés, procédure de récupération, builds reproductibles et exercice de fork. Fausse contribution : commits mécaniques ou changements peu utiles. Défense : mesurer les rôles (code, review, documentation, triage, sécurité) et publier les limites du proxy. Pression financière : un sponsor majeur menace de partir. Défense : plafonner les droits de gouvernance liés au financement, diversifier les revenus et préserver la réserve de continuité.',
   'Faux positif : un indicateur de concentration peut viser une petite équipe où les personnes d’une même entreprise sont les seules capables de maintenir un composant critique. Défense : un signal déclenche une succession et un élargissement de la communauté, jamais une accusation automatique. Mauvaise foi de l’auditeur : déclarer une violation pour exclure un concurrent. Défense : droit de réponse, motifs écrits, séparation des fonctions, appel et audit indépendant.'
  ]),
  ('17. Scénarios de validation',[
   'Scénario A — petite startup rentable, contributions upstream régulières, données exportables, gouvernance neutre : aucun seuil économique ne la pénalise ; l’OCRF observe les risques techniques normaux. Scénario B — grande entreprise, forte croissance, finance plusieurs mainteneurs, permet les forks et respecte AGPL : elle ne doit pas être « coulée » par sa taille. Scénario C — fournisseur SaaS modifie un cœur AGPL et ne fournit pas le code correspondant : signal LCE, notification précise, correction attendue, puis procédure de terminaison pour ce destinataire si les conditions sont remplies.',
   'Scénario D — entreprise respecte AGPL mais enferme les données clients avec des formats ou frais d’export : signal de portabilité et examen contractuel/concurrentiel, pas automatiquement violation AGPL. Scénario E — entreprise contrôle seule la marque, les clés et le dépôt, menace de fermer le projet : CRE déclenche une contingence de gouvernance et de fork, mais les copies déjà sous licence restent soumises aux droits accordés. Scénario F — société atteint 80 % d’un marché mais fournit un produit meilleur sans conduite abusive démontrée : aucun verdict OCRF de monopole ; examen concurrentiel humain uniquement si des indices de conduite sont présents.'
  ]),
  ('18. Mise en œuvre en quatre phases',[
   'Phase 1 — 0 à 90 jours : choisir un projet pilote ; cartographier les composants, les droits d’auteur, les dépendances et la chaîne de release ; sélectionner les licences par composant ; définir le statut des contributions et les droits de relicensing ; publier les métriques et leurs limites. Ne pas imposer de seuil d’entreprise.',
   'Phase 2 — 3 à 6 mois : établir les miroirs, les builds reproductibles, la procédure de portabilité, les clés multi-parties, les règles de marque et les mécanismes d’appel. Déployer l’OCRF en mode observation sans sanction pendant le pilote ; publier les faux positifs et les écarts.',
   'Phase 3 — 6 à 12 mois : activer les notices de conformité lorsque les faits sont documentés ; effectuer un exercice de fork indépendant ; mesurer la diversité des mainteneurs, la réponse aux patches, la pérennité des financements et l’expérience d’export ; audit externe des paramètres.',
   'Phase 4 — après 12 mois : réviser les paramètres à partir de données historiques et d’un examen multi-parties ; rendre les changements non rétroactifs ; publier un rapport d’impact. Toute extension de l’OCRF vers des décisions juridiques doit passer par une revue dans les juridictions concernées.'
  ]),
  ('19. Décision finale et conditions de réussite',[
   'La solution est un système, pas une phrase de licence : une licence copyleft adaptée aux surfaces de fermeture ; une procédure dynamique de conformité avec cure et terminaison du seul destinataire fautif ; un moteur de résilience transparent ; une gouvernance neutre ; des possibilités de fork et de sortie réelles ; un financement durable ; et un recours au droit de la concurrence pour les abus de marché.',
   'La fonction doit rester publique, déterministe, versionnée, auditable et forkable. Ses paramètres sont des règles de gouvernance, non des vérités scientifiques. Aucune décision sur les droits ne doit être déclenchée uniquement par un score. Aucun droit valide d’un destinataire en aval ne doit être effacé par une bascule globale. Les comportements non couverts par la licence doivent être traités par les contrats, la gouvernance ou les autorités compétentes.',
   'La réussite se mesure par des tests : un fork peut-il être reconstruit en autonomie ? Un client peut-il sortir avec ses données ? Une entreprise peut-elle financer le projet sans contrôler son conseil ? Un utilisateur peut-il vérifier le code correspondant à un service modifié ? Un mainteneur peut-il être rémunéré sans rendre la liberté de base payante ? Une entreprise puissante peut-elle respecter les mêmes règles qu’une startup ? Si la réponse est oui, le navire peut grandir sans prendre l’eau.'
  ]),
 ],
 'formula':[
  ('Fonction de référence','OCRF(snapshot, events, policy_version) → {license_state, resilience_alerts, governance_action, market_review}.'),
  ('Principe de décision','Les alertes ne se compensent pas par une moyenne. Une faiblesse critique reste visible même si d’autres indicateurs sont bons.'),
  ('Moteur licence','RIGHTS_IN_FORCE → NOTICE_AND_CURE → RIGHTS_TERMINATED_FOR_RECIPIENT ou REINSTATED, selon le texte de licence, les faits vérifiés et le droit applicable.'),
  ('Moteur résilience','WATCH → AUDIT → CONTINGENCY sur signaux vérifiables : concentration, bus factor, builds indépendants, export, neutralité des actifs, succession.'),
  ('Moteur concurrence','NO_REFERRAL → EVIDENCE_REVIEW → HUMAN/REGULATORY_REFERRAL. Jamais de verdict automatique de monopole.'),
 ],
 'closing':'La fonction ne doit pas couler un navire parce qu’il est grand. Elle doit empêcher qu’un navire perce la coque du commun, tout en laissant les autres navires naviguer, grandir et bâtir des routes nouvelles.'
}

EN = {
 'title':'OPEN COMMONS RESILIENCE', 'subtitle':'A dynamic function that protects the commons without confiscating freedom', 'edition':'DESIGN STUDY · VERSION 3.0 · 24 DECEMBER 2026',
 'executive':[
  ('Core conclusion','The best solution is not a license that automatically turns an entire codebase from “free” to “paid” when its creator believes a company has abused it. Such a switch is difficult to define, difficult to verify, vulnerable to error, and likely to punish honest users, forks, and contributors. It may also conflict with rights already granted to downstream recipients.'),
  ('What already works','GPLv3 provides for automatic termination of a recipient’s rights when that recipient propagates or modifies a covered program outside the permissions, and it sets out reinstatement after cessation or cure under specified conditions. It expressly states that termination of the violator’s rights does not terminate licenses held by people who received copies or rights from that violator. This is a real dynamic mechanism, but it is limited to license compliance. AGPLv3 adds a requirement to offer corresponding source for a modified version that supports remote network interaction. [S04–S05]'),
  ('Proposed solution','Build the Open Commons Resilience Function (OCRF), a public and deterministic engine with three separate tracks: (1) license compliance and notice/cure procedure; (2) commons resilience, measuring forkability, portability, governance concentration and maintainer continuity; and (3) referral of potentially anticompetitive conduct for human review and, where appropriate, a competent authority. These tracks must not be collapsed into one score that alone decides a company’s legal status.'),
  ('The hard limit','A function can verify reproducible technical events and trigger predefined safeguards. It cannot by itself prove that a company is a monopoly, define the relevant market, establish exclusionary intent, verify every related entity, or decide legal questions across jurisdictions. External economic facts require evidence, audits, adversarial process and sometimes a court or regulator. [S12–S15, S19]'),
  ('Verdict','Do not invent a universal switch-to-paid license. For a modified server core offered over a network, evaluate AGPL-3.0-or-later; for libraries and SDKs, Apache-2.0; for distributed applications where reciprocity is desired, GPL-3.0-or-later. Add independent governance, neutral trademarks, mirrors, reproducible builds, portability tests, succession planning and diversified funding. For proprietary uses that need a copyleft exception, offer a parallel commercial license only where contributor rights allow it.'),
 ],
 'chapters':[
  ('1. The exact problem to solve',[
   'The problem is not simply that a company makes a lot of money from public code. The problem is that an actor can turn a shared technical asset into asymmetric dependency: it uses code, ideas, contributions and standards from a community, then controls essential channels of access, distribution, evolution or exit. It may make the project difficult to replace, split users, close a critical extension, or capture the brand and governance.',
   'At least five phenomena must be separated: (a) lawful commercial reuse; (b) failure to meet a license obligation; (c) capture of project governance; (d) technical or contractual lock-in; and (e) abuse of market dominance under competition law. Conflating them produces badly targeted sanctions. A company may be large without violating a license; a small company may violate one; a company may comply with the license while creating anticompetitive lock-in; and a legally open project may die because maintainers are not funded.'
  ]),
  ('2. Reinterpreting the ship metaphor',[
   'The sea is the commons: code, interfaces, knowledge, documentation, tools, maintainers and standards. The ship is the company and its product. The hull is the ability to understand, rebuild, modify, replace and fork the system. Moorings are technical dependencies, APIs, data formats and governance rules. Lifebuoys are independent mirrors, signing keys, documentation, reproducible tests and continuity funds.',
   'A ship does not sink because it grows, carries cargo or makes a profit. In a free economy, profit can finance engineering and maintenance. It takes on water when it makes the sea impracticable for others: closing modifications covered by a copyleft duty, blocking portability, controlling the name and keys alone, withdrawing essential interfaces, or turning a collective dependency into an exclusive tollgate. The relevant “weight” is capture and lock-in, not wealth itself.',
   'The metaphor has limits: companies are not passive ships, and communities are not a uniform sea. Contributors have rights, different interests and funding constraints. The response therefore needs evidence and appeal, not a punitive function that interprets the metaphor on its own.'
  ]),
  ('3. Questioning OSI and the OSD without caricature',[
   'OSI is not a world court, a competition authority, or a body tasked with guaranteeing maintainer salaries. Its own description presents it as a standards, education and advocacy organization. The Open Source Definition is a qualification threshold for a license and redistribution model, not a complete constitution for economic justice. [S21]',
   'The OSD provides essential guarantees: source in a modifiable form, permission for derived works, non-discrimination among people and fields of endeavor, and redistribution without a license-imposed royalty. These rules enable broad reuse and prevent a proprietor from choosing which users are authorized. But they do not guarantee maintainer funding, neutral governance, equitable value distribution, interoperability of a hosted service, access to compute, or the economic ability to sustain a fork. [S01]',
   'The weakness appears when the OSD is asked to solve a problem it does not claim to solve. Freedom to use software for any purpose may allow a company to capture value in service layers while staying within the license. Copyleft corrects some forms of closing covered code, but it does not automatically redistribute revenue or neutralize advantages in cloud, data, capital, branding or network effects. This does not prove the OSD caused the crisis; it shows that the OSD is insufficient as a policy for justice and competition.',
   'The critique should therefore target an overbroad doctrinal use of the OSD: when it is treated as a general certification of fair behavior, it is being assigned a function it does not have. The right question is not “Is OSI perfect?” but “Which institutions and obligations are missing beyond the minimum freedom that a license guarantees?”'
  ]),
  ('4. What licenses can actually do',[
   'A copyright license can define permissions over code, conditions for copying, modification and redistribution, obligations to provide corresponding source, license notices, patent provisions, and contractual or copyright-related consequences of breach. It operates on acts covered by applicable law. The US decision Jacobsen v. Katzer illustrates that conditions in a public software license can have legal significance, but the reach of that decision depends on its US context and facts. [S20]',
   'A license does not automatically control the price of a separate service, ownership of GPUs, acquisitions, proprietary data, cloud contracts, maintainer hiring, network effects, energy availability or market structure. Nor can it require a “fair share” payment for redistribution while guaranteeing that everyone can redistribute the program royalty-free. The license must therefore be connected to instruments that have authority over those other subjects.'
  ]),
  ('5. The dynamic function: three engines, not an algorithmic judge',[
   'OCRF separates three independent decisions. The LCE (License Compliance Engine) tracks a recipient’s license compliance: rights in force, notice, cure period, termination of that recipient’s rights if legal conditions are met, and reinstatement where the governing text provides for it. States are timestamped, documented and tied to a specific code and license version.',
   'The CRE (Commons Resilience Engine) evaluates project health: concentration of maintainers and merge rights, number of independent release paths, successful builds from a mirror, reproducibility, data portability, trademark neutrality, distribution of release keys, funding transparency and succession planning. It emits risk signals and resilience actions; it does not declare that a company has committed abuse.',
   'The MCR (Market Conduct Review) gathers facts that may justify competition analysis: refusal of interoperability, discriminatory access, tying, data lock-in, acquisitions of nascent competitors, control of scarce inputs or restrictions on partners. It prepares an evidence bundle for qualified people. It never automatically labels a company a “monopoly” or imposes a sanction.'
  ]),
  ('6. Formal definition of OCRF',[
   'The public function is defined as OCRF(snapshot, events, policy_version) → {license_state, resilience_alerts, governance_action, market_review}. It is deterministic for the same inputs, event log and policy version. It must output the reasons for each result, the data used, the date, the identity of any human assessor, and a cryptographic identifier for the report.',
   'The engine does not average all signals into a single score. Excellent financial contributions must not cancel a portability failure; a low commit count must not be enough to label a company abusive; low maintainer diversity may reveal fragility but not wrongdoing. Signals remain separate and carry their own scope and limitations.',
   'Prototype triggers (for example, employer share at or above 50%, a bus factor of two, or fewer than two independent release paths) are pilot parameters, not scientific or legal constants. They trigger review, never prove a monopoly or remove rights. The workbook lets users change them and test sensitivity.'
  ]),
  ('7. The legal state machine',[
   'State A — RIGHTS_IN_FORCE: no breach has been confirmed under the applicable procedure. State B — NOTICE_AND_CURE: specific evidence is notified to the recipient; the exact clause, covered file or work, version, facts and requested correction are supplied. State C — RIGHTS_TERMINATED_FOR_RECIPIENT: only where the license and applicable law provide for that consequence and procedural conditions have been met. State D — REINSTATED: when cure or reinstatement under the license is effective.',
   'This logic is inspired by GPLv3 section 8, which provides for termination after unauthorized propagation or modification and for reinstatement and cure mechanisms. Crucially, the text states that termination of the violator’s rights does not terminate licenses of parties who received copies or rights under the license. This prevents one person’s breach from turning the entire commons into a paid product. [S04]',
   'A function must not terminate rights solely on the basis of a risk score, revenue, rumor or ambiguous GitHub event. Machine evidence may create an alert, but confirmation must come from the rights holder, a predefined dispute process or a court where needed.'
  ]),
  ('8. What can be automated and what cannot',[
   'Automatable with reasonable reliability: presence of a LICENSE file; matching a hash to a version; existence of a source-code offer in a release; a reproducible build; publication to mirrors; data test export/import; declared distribution of merge rights in repositories; timestamping and logging notices; calculation of a CHAOSS metric from public data. Tests must be reproducible, contestable and documented.',
   'Partly automatable: economic affiliation of contributors, effective control of keys, value of an upstream contribution, reasonableness of an export format, importance of an API, customer economic dependence, indirect control of subsidiaries, or exclusion of a competitor. These cases require attestations, audits, contracts and off-chain evidence.',
   'Not automatable as a final decision: relevant market definition, market power, abuse, objective justification, competitive effects, intent, proportionality and liability. Code can classify a file as “requiring review”; it cannot replace an independent authority. The European Commission describes DMA interoperability duties as a targeted regime for designated gatekeepers and specific services, and distinguishes specification decisions from non-compliance decisions. [S15]'
  ]),
  ('9. Why an absolutely inviolable function does not exist',[
   'A program can be deterministic and its source can be public, but its result depends on incoming data, recognized identities, keys signing events, loaded configuration and the process approving a new version. If facts are external (consolidated revenue, subsidiary control, cloud access, relevant market), the engine relies on oracles or human attestations. Those inputs need protection against fraud, error, collusion and conflicts of interest.',
   'A smart contract can automatically execute defined obligations, and law can recognize a partly automated contract. The Law Commission of England and Wales concluded that existing law can support smart legal contracts in its jurisdiction. That does not mean code can decide every real-world fact by itself or replace applicable law in other countries. [S19]',
   'The right target is tamper-evidence, not absolute inviolability: public source code; signed versions; immutable configurations for each cycle; append-only logs; dual-control keys; multi-constituency upgrade rules; published audits; appeal rights; and the ability to fork OCRF itself. Any “central authority” able to silently change thresholds or block execution would become a new capture point.'
  ]),
  ('10. Comparing license families',[
   'MIT and BSD maximize simplicity and reuse, but do not require general reciprocity for modifications. Apache-2.0 adds a contributor patent license and a clause terminating that patent license in response to certain infringement litigation; it remains permissive. [S06]',
   'GPLv3 requires reciprocity when covered works are distributed. AGPLv3 adds remote network interaction for a modified version. MPL-2.0 is file-level copyleft. These licenses do not automatically redistribute profits, control trademarks, or guarantee maintainer diversity. Their effectiveness depends on the legal boundary among covered works, separate modules, services and data.',
   'BSL and Fair Source allow source publication under limited commercial conditions, followed by release under an open-source license on a specified date or period. MariaDB states that BSL is not an Open Source license while restrictions apply. This is a time-based transition, not a dynamic sanction triggered by abusive conduct. OSI also explicitly treats conditional licenses as problematic for approval when every possible application cannot meet the OSD. [S02, S07–S08]'
  ]),
  ('11. The economic mechanism: prosperity without capture',[
   'The model should allow a company to prosper while preventing it from privatizing the commons’ exit conditions. Monetize services, support, managed hosting, certification, training, maintenance guarantees, integration and commercial exception licenses, without selling a baseline permission that recipients already received under a valid free license.',
   'For copyleft code, dual licensing can sell a copyright exception to customers who do not want to meet reciprocity obligations. But this requires a clear chain of rights: the licensor must hold the necessary rights in all relevant contributions or have obtained sufficient contractual permissions. A DCO alone does not automatically grant unlimited relicensing power over other people’s contributions. A CLA may do so, but it must be transparent, fair and understood by contributors.',
   'Commons funding should be diversified: maintainer employment, support contracts, grants, a foundation, memberships, security funds, sponsorship and contributions from companies strongly dependent on the project. In the 2025 World of Open Source Europe survey, 28% of surveyed organizations reported employing full-time maintainers or contributors; 81% of those doing so reported high or very high value. The sample and scope are those of the report; this is not a universal statistic. [S11]',
   'A mandatory payment based on revenue or use as a condition for redistribution would fall outside the OSD. It may be a source-available commercial model or a separate service contract, but should not be described as a conventional open-source license. Funding can be visible and measured without making payment a condition of the baseline freedom to use the code.'
  ]),
  ('12. Anti-capture governance',[
   'A license is insufficient if one company controls the name, organization accounts, repositories, domains, release keys, CI pipelines, canonical documentation and roadmap decisions. Trademark neutrality matters: the Linux Foundation notes that when one company controls a project trademark within a community, it creates an imbalance inconsistent with genuinely open governance. [S10]',
   'The recommended constitution separates the founder, governing council, technical maintainers, users and sponsors. No employer should hold sole veto power over the trademark, release, license and infrastructure. Appointment, conflict-of-interest, removal, audit, key-transfer and succession rules must be public. Seats and votes should represent several stakeholder constituencies; exact thresholds belong in the foundation bylaws and depend on applicable law.',
   'Governance access should not be purchasable through sponsorship. Sponsors fund the project but do not automatically control its roadmap. Maintainers retain technical authority under a review process, while structural decisions require multi-party representation.'
  ]),
  ('13. Portability, interoperability and the ability to fork',[
   'Forkability is the safety valve of the commons. It requires more than a Fork button: a complete mirror, reproducible build chain, signed releases, operational documentation, exportable data, test suite, domain-transfer procedure and release keys accessible through distributed governance. The project should conduct an annual recovery exercise from an independent mirror.',
   'User portability differs from code portability. A client may possess the code yet remain trapped by data, closed formats, undocumented APIs or extraction costs. In the EU, the Data Act includes obligations aimed at removing obstacles to switching data-processing services; the Commission explains that charges, procedures and interoperability barriers can impede switching. Its scope is legal and geographic; it does not automatically govern every service worldwide. [S14]',
   'A fork should not be treated as a punishment for the original company. It is a continuity option that anyone can exercise when governance or service quality deteriorates. The project can protect an independent official mark and distinguish forks clearly without preventing them from existing.'
  ]),
  ('14. AI: code, weights, data and compute are different objects',[
   'In AI, publishing inference code or weights is not the same as publishing the preferred form for modifying and reproducing the system. The OSI Open Source AI Definition 1.0 calls for sufficient training-data information, full processing/training/running code and parameters. [S16]',
   'On 1 December 2026, an OSI presentation on the state of Open Source AI reported a Mozilla analysis in which none of 60 prominent open-weight models met the OSI definition, mainly because training-data information was missing. That observation applies to that sample and methodology; it must not be generalized to every model. [S17]',
   'Even a genuinely open AI system does not automatically provide GPUs, energy, data centres, private data or talent. The OECD documents concentration risks along the AI value chain. License design must therefore be complemented by shared-compute policies, public or pooled infrastructure, interoperability, lawful data access and oversight of vertical partnerships. [S12–S13, S18]'
  ]),
  ('15. Competition law: a separate, essential instrument',[
   'High concentration is not by itself proof of abuse. Analysis requires jurisdiction, relevant market, shares and competitive constraints, entry barriers, conduct, effects, justifications and evidence. OCRF can preserve evidence, identify symptoms and prepare a referral; it cannot create a private court.',
   'Competition rules and digital regulation can address conduct that a software license cannot reach. The EU DMA imposes targeted obligations on certain designated gatekeepers, including interoperability duties for specified features. The Commission distinguishes specification decisions from non-compliance decisions. This regime is specific to the EU and designated services. [S15]',
   'OECD work on AI markets in 2026 and AI infrastructure in 2025 highlights possible bottlenecks in cloud, specialized chips, data centres and other inputs. These analyses justify value-chain monitoring, not an automatic finding that a particular company is guilty. [S12–S13]'
  ]),
  ('16. Threats, evasion and defenses',[
   'Subsidiary evasion: a company may isolate a service in a subsidiary to obscure economic control. Defense: define the relevant control perimeter for governance or commercial audits and require relevant disclosures in commercial instruments, but do not smuggle a revenue test into a purportedly universal open-source license.',
   'Outsourced operation: the owner may outsource service operation to a cloud or contractor. Defense: analyze who controls the service, modifies the program, receives contributions and sets access terms; apply AGPL obligations where they actually apply and use appropriate interoperability contracts.',
   'Key and repository capture: one entity can lock releases. Defense: multi-party signatures, mirrors, key escrow, recovery procedure, reproducible builds and a fork drill. Fake contribution: mechanical or low-value commits. Defense: measure roles (code, review, docs, triage, security) and disclose proxy limitations. Financial pressure: a major sponsor threatens withdrawal. Defense: cap governance rights tied to funding, diversify income and maintain a continuity reserve.',
   'False positive: concentration may target a small team whose employees are the only people able to maintain a critical component. Defense: the signal triggers succession and community broadening, never an automatic accusation. Auditor bad faith: a violation is declared to exclude a competitor. Defense: right to respond, written reasons, separation of functions, appeal and independent audit.'
  ]),
  ('17. Validation scenarios',[
   'Scenario A — profitable small startup, regular upstream contributions, exportable data, neutral governance: no economic threshold penalizes it; OCRF observes ordinary technical risks. Scenario B — large fast-growing company, funds multiple maintainers, enables forks and complies with AGPL: it must not be “sunk” because of its size. Scenario C — SaaS provider modifies an AGPL core and does not provide corresponding source: LCE signal, precise notice, cure requested, then recipient-specific termination procedure if conditions are met.',
   'Scenario D — company complies with AGPL but traps customer data in closed formats or export fees: portability and contractual/competition review, not automatically an AGPL violation. Scenario E — company solely controls brand, keys and repository and threatens to shut down the project: CRE activates governance and fork contingency, but copies already under license remain subject to granted rights. Scenario F — company reaches 80% of a market with a better product but no proven exclusionary conduct: OCRF does not label it a monopoly; human competition review occurs only if conduct indicators exist.'
  ]),
  ('18. Implementation in four phases',[
   'Phase 1 — days 0–90: select a pilot project; map components, copyrights, dependencies and release chain; select licenses by component; define contribution status and relicensing rights; publish metrics and limitations. Do not impose a company-size threshold.',
   'Phase 2 — months 3–6: establish mirrors, reproducible builds, portability procedure, multi-party keys, trademark rules and appeal mechanisms. Deploy OCRF in observation-only mode during the pilot; publish false positives and gaps.',
   'Phase 3 — months 6–12: activate compliance notices where evidence is documented; conduct an independent fork exercise; measure maintainer diversity, patch response, funding continuity and export experience; commission an external parameter audit.',
   'Phase 4 — after 12 months: revise parameters using historical data and multi-stakeholder review; make changes non-retroactive; publish an impact report. Any extension of OCRF into legal decisions must undergo review in the relevant jurisdictions.'
  ]),
  ('19. Final decision and conditions for success',[
   'The solution is a system, not a license sentence: a copyleft license suited to closure surfaces; dynamic compliance with cure and termination of only the violating recipient; a transparent resilience engine; neutral governance; real fork and exit options; sustainable funding; and competition law for market abuse.',
   'The function must remain public, deterministic, versioned, auditable and forkable. Its parameters are governance rules, not scientific truths. No rights decision may be triggered solely by a score. No valid downstream recipient rights may be erased by a global switch. Conduct not covered by the license must be handled by contract, governance or competent authorities.',
   'Success is measured by tests: can an independent fork be rebuilt? Can a customer leave with its data? Can a company fund the project without controlling its council? Can a user verify the corresponding source of a modified service? Can maintainers be paid without making baseline freedom paid? Can a powerful company comply with the same rules as a startup? If yes, the ship can grow without taking on water.'
  ]),
 ],
 'formula':[
  ('Reference function','OCRF(snapshot, events, policy_version) → {license_state, resilience_alerts, governance_action, market_review}.'),
  ('Decision principle','Alerts are not averaged away. A critical weakness remains visible even when other indicators are strong.'),
  ('License engine','RIGHTS_IN_FORCE → NOTICE_AND_CURE → RIGHTS_TERMINATED_FOR_RECIPIENT or REINSTATED, according to the license text, verified facts and applicable law.'),
  ('Resilience engine','WATCH → AUDIT → CONTINGENCY based on verifiable signals: concentration, bus factor, independent builds, export, neutral assets and succession.'),
  ('Competition engine','NO_REFERRAL → EVIDENCE_REVIEW → HUMAN/REGULATORY_REFERRAL. Never an automatic monopoly verdict.'),
 ],
 'closing':'The function must not sink a ship because it is large. It must prevent a ship from puncturing the commons’ hull while allowing every other ship to sail, grow and build new routes.'
}


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def set_cell_text(cell, text, bold=False, color=NAVY, size=9):
    cell.text=''
    p=cell.paragraphs[0]
    p.paragraph_format.space_after=Pt(2)
    r=p.add_run(str(text)); r.bold=bold; r.font.name='Inter'; r.font.size=Pt(size); r.font.color.rgb=RGBColor.from_string(color)
    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr(); tblHeader = OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'),'true'); trPr.append(tblHeader)

def add_page_field(paragraph):
    run=paragraph.add_run()
    fldChar1=OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'),'begin')
    instrText=OxmlElement('w:instrText'); instrText.set(qn('xml:space'),'preserve'); instrText.text=' PAGE '
    fldChar2=OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'),'end')
    run._r.append(fldChar1); run._r.append(instrText); run._r.append(fldChar2)

def set_cell_margins(cell, top=90, start=100, bottom=90, end=100):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr(); tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for m,v in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        node = tcMar.find(qn('w:'+m))
        if node is None: node=OxmlElement('w:'+m); tcMar.append(node)
        node.set(qn('w:w'), str(v)); node.set(qn('w:type'),'dxa')

def init_doc(lang, title):
    d=Document()
    sec=d.sections[0]
    sec.page_width=Inches(8.27); sec.page_height=Inches(11.69)
    sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.72); sec.left_margin=Inches(.78); sec.right_margin=Inches(.72)
    styles=d.styles
    normal=styles['Normal']; normal.font.name='Inter'; normal.font.size=Pt(9.4); normal.font.color.rgb=RGBColor.from_string(NAVY)
    normal.paragraph_format.space_after=Pt(6); normal.paragraph_format.line_spacing=1.12
    for sname,sz,col in [('Title',34,NAVY),('Heading 1',18,NAVY),('Heading 2',13,TEAL),('Heading 3',10,TEAL)]:
        st=styles[sname]; st.font.name='Inter'; st.font.size=Pt(sz); st.font.bold=True; st.font.color.rgb=RGBColor.from_string(col)
        st.paragraph_format.keep_with_next=True
        if sname.startswith('Heading'): st.paragraph_format.space_before=Pt(10); st.paragraph_format.space_after=Pt(4)
    header=sec.header.paragraphs[0]
    header.text='OPEN COMMONS RESILIENCE  /  '+('FR' if lang=='FR' else 'EN')
    header.style='Caption'; header.runs[0].font.name='Inter'; header.runs[0].font.size=Pt(7.5); header.runs[0].font.bold=True; header.runs[0].font.color.rgb=RGBColor.from_string(TEAL)
    footer=sec.footer.paragraphs[0]
    footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    fr=footer.add_run('OPEN COMMONS RESILIENCE  •  v3.0  •  '); fr.font.name='Inter'; fr.font.size=Pt(7); fr.font.color.rgb=RGBColor.from_string(GRAY)
    add_page_field(footer)
    d.core_properties.title=title; d.core_properties.subject='Dynamic governance and license resilience'; d.core_properties.author='Open Commons Resilience Research'
    return d

def add_cover(d, data, lang):
    table=d.add_table(rows=1, cols=1); table.alignment=WD_TABLE_ALIGNMENT.CENTER; table.autofit=False
    cell=table.cell(0,0); shade(cell,NAVY); set_cell_margins(cell, top=750, start=500, bottom=700, end=500)
    cell.text=''
    p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(10)
    r=p.add_run('OPEN COMMONS'); r.font.name='Inter'; r.font.size=Pt(14); r.bold=True; r.font.color.rgb=RGBColor.from_string('9AD8D2')
    p=cell.add_paragraph(); p.paragraph_format.space_after=Pt(20)
    r=p.add_run('RESILIENCE'); r.font.name='Inter'; r.font.size=Pt(36); r.bold=True; r.font.color.rgb=RGBColor.from_string(WHITE)
    p=cell.add_paragraph(); p.paragraph_format.space_after=Pt(26)
    r=p.add_run(data['subtitle']); r.font.name='Inter'; r.font.size=Pt(16); r.font.color.rgb=RGBColor.from_string(WHITE)
    p=cell.add_paragraph(); p.paragraph_format.space_after=Pt(0)
    r=p.add_run(data['edition']); r.font.name='Inter'; r.font.size=Pt(9); r.bold=True; r.font.color.rgb=RGBColor.from_string('E9B75C')
    p=d.add_paragraph(); p.paragraph_format.space_before=Pt(16); p.paragraph_format.space_after=Pt(4)
    r=p.add_run('RESEARCH QUESTION  /  QUESTION DE RECHERCHE'); r.bold=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(TEAL)
    question = ('Can a public, dynamic function protect an open commons from capture without taking away the freedoms it exists to preserve?' if lang=='EN' else 'Une fonction publique et dynamique peut-elle protéger un commun ouvert contre la capture sans retirer les libertés qu’elle est censée préserver ?')
    p=d.add_paragraph(question); p.paragraph_format.space_after=Pt(10); p.runs[0].font.size=Pt(13); p.runs[0].bold=True
    d.add_page_break()

def add_callout(d, title, body, fill=MINT, accent=TEAL):
    t=d.add_table(rows=1, cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER
    c=t.cell(0,0); shade(c,fill); set_cell_margins(c, top=130, start=180, bottom=130, end=180)
    c.text=''; p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(4)
    r=p.add_run(title); r.bold=True; r.font.name='Inter'; r.font.size=Pt(9); r.font.color.rgb=RGBColor.from_string(accent)
    p=c.add_paragraph(body); p.paragraph_format.space_after=Pt(0); p.runs[0].font.name='Inter'; p.runs[0].font.size=Pt(9); p.runs[0].font.color.rgb=RGBColor.from_string(NAVY)
    d.add_paragraph().paragraph_format.space_after=Pt(0)

def add_table(d, headers, rows, widths=None):
    t=d.add_table(rows=1, cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Table Grid'; t.autofit=False
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; shade(c,NAVY); set_cell_text(c,h,True,WHITE,8.2); set_cell_margins(c)
    set_repeat_table_header(t.rows[0])
    for ri,row in enumerate(rows):
        cells=t.add_row().cells
        for ci,val in enumerate(row):
            if ri%2==0: shade(cells[ci],PAPER)
            set_cell_text(cells[ci],val,False,NAVY,8.1); set_cell_margins(cells[ci])
    if widths:
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width=Inches(w)
    d.add_paragraph().paragraph_format.space_after=Pt(0)
    return t

def build_report(data, lang, path):
    d=init_doc(lang,data['title'])
    add_cover(d,data,lang)
    d.add_heading(('Executive decision' if lang=='EN' else 'Décision exécutive'),0)
    for h,txt in data['executive']:
        d.add_heading(h,2); d.add_paragraph(txt)
    add_callout(d,('The key distinction' if lang=='EN' else 'La distinction décisive'),
      ('The engine may change the legal status of the violating recipient only under the governing license and applicable law. It must not globally convert the project to paid or erase valid downstream grants.' if lang=='EN' else 'Le moteur peut modifier le statut juridique du seul destinataire fautif, uniquement selon la licence applicable et le droit applicable. Il ne doit pas convertir globalement le projet en produit payant ni effacer les droits valides en aval.'), fill='FFF3D8',accent='9C6814')
    d.add_page_break()
    d.add_heading(('Contents' if lang=='EN' else 'Sommaire'),0)
    contents = [x[0] for x in data['chapters']]
    for i,c in enumerate(contents,1):
        p=d.add_paragraph(f'{i:02d}  {c}'); p.paragraph_format.space_after=Pt(3)
    d.add_paragraph(('Appendix A — OCRF reference function' if lang=='EN' else 'Annexe A — Fonction de référence OCRF'))
    d.add_paragraph(('Appendix B — Evidence and references' if lang=='EN' else 'Annexe B — Preuves et références'))
    d.add_page_break()
    for idx,(head,paras) in enumerate(data['chapters'],1):
        d.add_heading(head,1)
        for j,txt in enumerate(paras):
            d.add_paragraph(txt)
        if idx in (3,5,7,9,11,14,15,19):
            d.add_paragraph().paragraph_format.space_after=Pt(0)
        if idx in (5,9,13,17):
            d.add_page_break()
    d.add_page_break()
    d.add_heading(('Appendix A — OCRF reference function' if lang=='EN' else 'Annexe A — Fonction de référence OCRF'),0)
    for h,body in data['formula']:
        d.add_heading(h,2); d.add_paragraph(body)
    d.add_heading(('Rule table: triggers are not verdicts' if lang=='EN' else 'Table des règles : un signal n’est pas un verdict'),2)
    if lang=='FR':
        rows=[
          ('Concentration','Part d’un employeur dans les droits de fusion/release ; facteur de concentration des contributeurs','Alerte de succession / audit','Ne prouve ni faute ni monopole.'),
          ('Forkabilité','Miroirs, builds reproductibles, signature de releases, capacité de restauration','Test de fork et plan de continuité','Échec technique = fragilité, pas preuve d’abus.'),
          ('Portabilité','Export/import vérifié, formats documentés, API stable','Audit contractuel et de migration','Une absence d’export n’est pas automatiquement une violation de licence.'),
          ('Gouvernance','Contrôle de la marque, dépôts, domaines, clés, CI, conseil','Revue indépendante et séparation des actifs','Le contrôle d’une marque est distinct du copyright du code.'),
          ('Conformité','Version, obligation, source correspondante, notice et cure','Procédure de la licence, puis décision compétente','Pas de terminaison sur un score algorithmique.'),
          ('Concurrence','Indices de tying, discrimination, verrouillage, refus d’accès','Examen juridique et éventuel signalement','Seule une autorité compétente tranche l’abus.'),
        ]
        headers=['Dimension','Données observables','Action OCRF','Limite']
    else:
        rows=[
          ('Concentration','Employer share in merge/release rights; contributor concentration factor','Succession alert / audit','Does not prove wrongdoing or monopoly.'),
          ('Forkability','Mirrors, reproducible builds, signed releases, recovery capability','Fork test and continuity plan','Technical failure means fragility, not abuse.'),
          ('Portability','Tested export/import, documented formats, stable APIs','Contract and migration review','Missing export is not automatically a license breach.'),
          ('Governance','Control of trademark, repositories, domains, keys, CI and council','Independent review and asset separation','Trademark control is distinct from code copyright.'),
          ('Compliance','Version, obligation, corresponding source, notice and cure','License procedure, then competent decision','No termination based on an algorithmic score.'),
          ('Competition','Evidence of tying, discrimination, lock-in or refusal of access','Legal review and possible referral','Only a competent authority decides abuse.'),
        ]
        headers=['Dimension','Observable data','OCRF action','Limit']
    add_table(d,headers,rows,[1.05,2.25,1.65,1.55])
    d.add_heading(('Appendix B — Sources and evidentiary limits' if lang=='EN' else 'Annexe B — Sources et limites probatoires'),0)
    d.add_paragraph(('All sources were checked for this study on 24 December 2026. The reference list distinguishes the source’s authority from the scope of what it proves. Legal text establishes the license wording; it does not decide every product-specific application.' if lang=='EN' else 'Toutes les sources ont été vérifiées pour cette étude le 24 décembre 2026. La bibliographie distingue l’autorité de la source et la portée de ce qu’elle établit. Le texte d’une licence établit ses clauses ; il ne tranche pas toutes les applications à un produit concret.'))
    for sid,title,scope,url in SOURCES:
        p=d.add_paragraph(); p.paragraph_format.space_after=Pt(3)
        r=p.add_run(f'[{sid}] {title}. '); r.bold=True; r.font.size=Pt(8)
        r=p.add_run(scope+' '); r.font.size=Pt(8)
        r=p.add_run(url); r.font.size=Pt(7.4); r.font.color.rgb=RGBColor.from_string(TEAL)
    add_callout(d,('Final principle' if lang=='EN' else 'Principe final'),data['closing'],fill=MINT,accent=TEAL)
    d.save(path)
    return d

# Short briefs
BRIEF_FR = [
 ('Décision','Ne pas adopter une licence qui transforme automatiquement le code entier en produit payant. Cette solution est imprécise, potentiellement rétroactive et injuste envers les destinataires en aval.'),
 ('Solution','Déployer l’Open Commons Resilience Function (OCRF) : conformité de licence avec notification/cure ; indicateurs de résilience du commun ; dossier de conduite potentiellement anticoncurrentielle soumis à examen humain.'),
 ('Licence de base','AGPL-3.0-or-later pour un cœur serveur modifié et exploité à distance ; GPL-3.0-or-later pour les logiciels distribués ; Apache-2.0 pour bibliothèques/SDK selon l’objectif d’adoption. La sélection finale dépend de l’architecture et de la chaîne de droits.'),
 ('Mécanisme dynamique','GPLv3 section 8 : terminaison des droits du destinataire en cas de violation définie, cure/rétablissement selon les conditions prévues ; les licences des personnes ayant reçu des copies/droits en aval ne sont pas automatiquement terminées. Ce n’est pas une conversion payante globale.'),
 ('Protection du commun','Marque et actifs neutres ; gouvernance multi-parties ; clés de release distribuées ; miroirs indépendants ; builds reproductibles ; export des données ; plan de fork ; financement durable et transparent.'),
 ('Ce que la fonction ne fait pas','Elle ne décide pas seule qu’une société est un monopole, ne retire pas des droits pour la seule richesse ou la taille, ne surveille pas secrètement toutes les entreprises et ne remplace pas les tribunaux ou autorités de concurrence.'),
 ('Critères de succès','Un fork autonome peut être reconstruit ; un client peut sortir avec ses données ; aucun sponsor ne contrôle seul le conseil ; les modifications couvertes sont partageables ; les mainteneurs sont rémunérés ; les droits des utilisateurs conformes restent stables.'),
]
BRIEF_EN = [
 ('Decision','Do not adopt a license that automatically converts the entire codebase into a paid product. The mechanism is imprecise, potentially retroactive and unfair to downstream recipients.'),
 ('Solution','Deploy the Open Commons Resilience Function (OCRF): license compliance with notice/cure; commons resilience indicators; and a human-reviewed evidence bundle for potentially anticompetitive conduct.'),
 ('Baseline licenses','AGPL-3.0-or-later for a modified server core operated remotely; GPL-3.0-or-later for distributed software; Apache-2.0 for libraries/SDKs where adoption is the priority. Final selection depends on architecture and the chain of rights.'),
 ('Dynamic mechanism','GPLv3 section 8: termination of the recipient’s rights for a defined breach, with cure/reinstatement under stated conditions; licenses held by people who received copies/rights downstream are not automatically terminated. This is not a global paid conversion.'),
 ('Commons protection','Neutral trademark and assets; multi-stakeholder governance; distributed release keys; independent mirrors; reproducible builds; user data export; fork plan; sustainable and transparent funding.'),
 ('What the function does not do','It does not decide alone that a company is a monopoly, remove rights because of wealth or size, secretly monitor every business, or replace courts and competition authorities.'),
 ('Success criteria','An independent fork can be rebuilt; a customer can leave with data; no sponsor controls the council alone; covered modifications can be shared; maintainers are paid; compliant users retain stable rights.'),
]

SPEC_FR = [
 ('1. Statut','OCRF n’est ni une licence ni un tribunal. C’est une spécification publique, un moteur de référence et une procédure de gouvernance. Le projet peut publier son code sous Apache-2.0, mais le choix de licence du moteur ne donne aucun pouvoir juridique supplémentaire à ses sorties.'),
 ('2. Signature de la fonction','OCRF(snapshot, events, policy_version) retourne quatre objets : license_state, resilience_alerts, governance_action et market_review. Une même entrée et une même version de politique doivent produire le même résultat.'),
 ('3. Entrées','Les entrées sont classées : (a) artefacts techniques vérifiables (hash, tags, builds, mirrors, export tests) ; (b) déclarations de gouvernance signées (qui contrôle les clés, la marque, les dépôts) ; (c) attestations/audits humains ; (d) indices concurrentiels fournis avec source et date. Chaque donnée contient provenance, fraîcheur, niveau de confiance et voie d’appel.'),
 ('4. Moteur LCE','Le moteur LCE ne décide pas lui-même d’une violation. Il consigne : œuvre et version, titulaire de droits, clause, faits, preuve, notice, destinataire, délai prévu par la licence, réponse, correction et décision finale. Les états sont RIGHTS_IN_FORCE, NOTICE_AND_CURE, RIGHTS_TERMINATED_FOR_RECIPIENT et REINSTATED. L’autorité qui confirme et la conséquence dépendent de la licence et du droit applicable.'),
 ('5. Moteur CRE','Le moteur CRE observe plusieurs dimensions sans moyenne globale : concentration des droits de fusion, bus factor/Contributor Absence Factor, diversité d’employeurs, indépendance des miroirs, réussite des builds reproductibles, export/import, neutralité de la marque, distribution des clés, plan de succession, diversité du financement. Les déclencheurs numériques sont des paramètres de pilote et doivent être calibrés avec des données historiques.'),
 ('6. Moteur MCR','Le moteur MCR peut classer les indices : refus d’interopérabilité, tying, traitement discriminatoire, verrouillage de données, acquisition de concurrents émergents, accès à des intrants rares. Il produit un dossier de revue, jamais un verdict. L’analyse exige marché pertinent, pouvoir de marché, conduite, effets, justifications et juridiction.'),
 ('7. Niveaux de réponse','WATCH : enregistrer et observer. AUDIT : audit indépendant, plan correctif daté et publication des réponses. CONTINGENCY : miroir, transfert de clés, runbook de fork, documentation et séparation des actifs communautaires. LEGAL_REVIEW : avis et procédure de licence pour le destinataire concerné. MARKET_REVIEW : examen concurrentiel séparé.'),
 ('8. Anti-manipulation','Éviter les données auto-déclarées uniques : recouper dépôts, attestations, tests de sortie, registres de marque et rapports d’audit. Protéger les données personnelles. Documenter les affiliations économiques. Ne pas utiliser les commits bruts comme proxy unique de valeur. Garder les logs append-only, signer les releases et publier les hash des configurations.'),
 ('9. Gouvernance de la fonction','Une version de politique est gelée pour un cycle donné. Toute mise à jour suit une proposition publique, une période de commentaires, un vote multi-collèges, une publication du diff, un hash signé et une date d’effet future. Aucune règle ne s’applique rétroactivement aux droits déjà accordés. OCRF doit pouvoir être forké.'),
 ('10. Pas de phone-home','Le logiciel OCRF doit pouvoir fonctionner hors ligne ou dans une instance contrôlée par le projet. Aucun appel obligatoire à un serveur central ne doit conditionner le droit d’utiliser le code. Les données privées ou commerciales ne doivent pas être envoyées automatiquement au steward.'),
 ('11. Contestation','Tout signal défavorable exige : motifs, preuves, source, date, niveau de confiance, réponse du concerné, reviewer indépendant, délai d’appel et journal des modifications. Une alerte publique doit être formulée comme un risque ou une question, jamais comme une culpabilité.'),
 ('12. Critères d’acceptation','Même snapshot → mêmes résultats ; chaque alerte reliée à une donnée ; aucun droit révoqué par un simple score ; aucun seuil présenté comme scientifique sans validation ; test de fork reproductible ; procédure de cure testée ; configuration et journaux vérifiables ; possibilité de déployer un fork du moteur.'),
]
SPEC_EN = [
 ('1. Status','OCRF is neither a license nor a court. It is a public specification, reference engine and governance procedure. The project may publish its code under Apache-2.0, but the engine’s license creates no additional legal authority for its outputs.'),
 ('2. Function signature','OCRF(snapshot, events, policy_version) returns four objects: license_state, resilience_alerts, governance_action and market_review. The same input and policy version must produce the same result.'),
 ('3. Inputs','Inputs are classified as: (a) verifiable technical artifacts (hashes, tags, builds, mirrors, export tests); (b) signed governance declarations (who controls keys, trademark and repositories); (c) human attestations/audits; and (d) competition indicators with source and date. Each datum records provenance, freshness, confidence and appeal route.'),
 ('4. LCE engine','LCE does not decide a breach on its own. It records: work and version, rights holder, clause, facts, evidence, notice, recipient, license-defined period, response, cure and final decision. States are RIGHTS_IN_FORCE, NOTICE_AND_CURE, RIGHTS_TERMINATED_FOR_RECIPIENT and REINSTATED. The confirming authority and consequence depend on the license and applicable law.'),
 ('5. CRE engine','CRE observes separate dimensions without one global average: merge-right concentration, bus factor/Contributor Absence Factor, employer diversity, independent mirrors, reproducible-build success, export/import, trademark neutrality, key distribution, succession plan and funding diversity. Numeric triggers are pilot parameters and must be calibrated against historical data.'),
 ('6. MCR engine','MCR may classify indicators: refusal of interoperability, tying, discriminatory treatment, data lock-in, acquisition of nascent competitors and access to scarce inputs. It produces a review file, never a verdict. Analysis requires relevant market, market power, conduct, effects, justifications and jurisdiction.'),
 ('7. Response levels','WATCH: log and observe. AUDIT: independent audit, dated remediation plan and published response. CONTINGENCY: mirror, key transfer, fork runbook, documentation and separation of community assets. LEGAL_REVIEW: legal advice and license process for the relevant recipient. MARKET_REVIEW: separate competition review.'),
 ('8. Anti-gaming','Avoid single-source self-reporting: cross-check repositories, attestations, exit tests, trademark records and audit reports. Protect personal data. Document economic affiliations. Do not use raw commits as the sole proxy for value. Keep append-only logs, sign releases and publish configuration hashes.'),
 ('9. Function governance','A policy version is frozen for a given cycle. Any update requires a public proposal, comment period, multi-constituency vote, published diff, signed hash and future effective date. No rule applies retroactively to rights already granted. OCRF itself must be forkable.'),
 ('10. No phone-home','OCRF software must work offline or in an instance controlled by the project. No mandatory call to a central server may condition the right to use the code. Private or commercial data must not be automatically sent to the steward.'),
 ('11. Challenge process','Every adverse signal requires: reasons, evidence, source, date, confidence level, response from the affected party, independent reviewer, appeal period and change log. A public alert must be phrased as a risk or question, never as guilt.'),
 ('12. Acceptance criteria','Same snapshot → same outputs; every alert linked to data; no rights revoked by a score alone; no threshold described as scientific without validation; reproducible fork test; tested cure process; verifiable configuration and logs; ability to deploy a fork of the engine.'),
]

def build_brief(lang,path):
    d=init_doc(lang,'Decision Brief - Open Commons Resilience')
    data=FR if lang=='FR' else EN
    add_cover(d,data,lang)
    d.add_heading('Décision en une page' if lang=='FR' else 'Decision in one page',0)
    for h,body in (BRIEF_FR if lang=='FR' else BRIEF_EN):
        d.add_heading(h,2); d.add_paragraph(body)
    add_callout(d,'Recommandation' if lang=='FR' else 'Recommendation', data['closing'],MINT,TEAL)
    d.add_heading('Sources clés' if lang=='FR' else 'Key sources',1)
    for sid,title,scope,url in SOURCES[:10]:
        p=d.add_paragraph(f'[{sid}] {title} — {url}'); p.paragraph_format.space_after=Pt(2); p.runs[0].font.size=Pt(7.6)
    d.save(path)

def build_spec(lang,path):
    d=init_doc(lang,'OCRF Function Specification')
    data=FR if lang=='FR' else EN
    add_cover(d,data,lang)
    d.add_heading('Spécification du moteur OCRF' if lang=='FR' else 'OCRF Engine Specification',0)
    add_callout(d,'Avertissement de conception' if lang=='FR' else 'Design warning', ('OCRF n’est pas inviolable et ne retire pas automatiquement les droits. Il est conçu pour être vérifiable, contestable, réplicable et forkable.' if lang=='FR' else 'OCRF is not inviolable and does not automatically remove rights. It is designed to be verifiable, contestable, replicable and forkable.'), 'FFF3D8','9C6814')
    for h,body in (SPEC_FR if lang=='FR' else SPEC_EN):
        d.add_heading(h,1); d.add_paragraph(body)
    d.add_heading('Machine d’états' if lang=='FR' else 'State machine',1)
    if lang=='FR':
        rows=[('RIGHTS_IN_FORCE','Pas de violation établie','Surveillance ordinaire'),('NOTICE_AND_CURE','Preuve précise + notification','Correction / réponse / appel'),('RIGHTS_TERMINATED_FOR_RECIPIENT','Conditions de licence et droit applicables remplies','Seul le destinataire concerné ; licences aval préservées selon le texte applicable'),('REINSTATED','Correction ou rétablissement effectif','Retour à l’état en vigueur'),('WATCH / AUDIT / CONTINGENCY','Signaux de résilience','Mesures de continuité, pas révocation de copyright'),('MARKET_REVIEW','Indices économiques à examiner','Conseil ou autorité compétente')]
        headers=['État','Condition d’entrée','Sortie / action']
    else:
        rows=[('RIGHTS_IN_FORCE','No breach established','Ordinary monitoring'),('NOTICE_AND_CURE','Specific evidence + notice','Cure / response / appeal'),('RIGHTS_TERMINATED_FOR_RECIPIENT','License and applicable-law conditions met','Only the relevant recipient; downstream licenses preserved as applicable'),('REINSTATED','Cure or reinstatement effective','Return to in-force state'),('WATCH / AUDIT / CONTINGENCY','Resilience signals','Continuity measures, not copyright revocation'),('MARKET_REVIEW','Economic indicators requiring review','Counsel or competent authority')]
        headers=['State','Entry condition','Exit / action']
    add_table(d,headers,rows,[1.75,2.1,2.4])
    d.add_heading('Provenance and references' if lang=='EN' else 'Provenance et références',1)
    for sid,title,scope,url in SOURCES:
        p=d.add_paragraph(f'[{sid}] {title}. {scope} {url}'); p.paragraph_format.space_after=Pt(2); p.runs[0].font.size=Pt(7.5)
    d.save(path)

def build_design(path):
    d=init_doc('FR','Editorial Design System')
    add_cover(d,FR,'FR')
    d.add_heading('Design system / Système éditorial',0)
    d.add_heading('Direction artistique',1)
    d.add_paragraph('Institutionnelle, premium, éditoriale et scientifique. Le système doit évoquer la gouvernance numérique, la robustesse, la transparence et la liberté, sans employer de clichés technologiques ni de décoration superflue. La même identité est appliquée aux éditions française et anglaise ; la langue modifie la typographie et les détails de mise en page si nécessaire, jamais le langage visuel.' )
    add_table(d,['Token','HEX','Rôle'],[
      ('Midnight Navy','#12243A','Titres, structure, couverture, fonds profonds'),('Digital Teal','#0B817B','Navigation, liens, accents structurants'),('Soft Mint','#E3F1EE','Explications, synthèses, surfaces pédagogiques'),('Alert Coral','#D96557','Alerte critique uniquement'),('Signal Amber','#E9B75C','Vigilance, validation en attente'),('Paper White','#F5F6F7','Fond de lecture et espaces neutres')],[1.4,1.2,3.5])
    d.add_heading('Typographie',1)
    d.add_paragraph('Titres : Inter / Manrope, graisses 600–750. Corps : Inter ou Source Sans 3, 9.5–11 pt en A4. Données : IBM Plex Mono ou une monospace disponible, 8–9 pt. L’édition arabe éventuelle utilise IBM Plex Sans Arabic et Noto Sans Arabic avec composition RTL réelle. Les polices incorporées doivent avoir une licence compatible avec la redistribution du document.')
    d.add_heading('Grille A4 et rythme',1)
    d.add_paragraph('A4 portrait, marges de 18 à 22 mm, une colonne pour les argumentations longues, deux colonnes uniquement pour les comparaisons courtes. Largeur de texte cible : 65–85 caractères par ligne. Titres numérotés, paragraphes courts, tableaux limités à quatre colonnes. Une idée principale par page lorsque le contenu le permet. Pagination, titre courant et version en pied de page.')
    d.add_heading('Composants',1)
    add_table(d,['Composant','Usage','Règle visuelle'],[
      ('À retenir','Conclusion étayée','Mint + titre Teal, jamais plus d’un par page'),('Attention','Limite ou risque juridique','Amber, texte explicite et portée'),('Alerte critique','Défaut bloquant ou risque élevé','Coral réservé, jamais simple décoration'),('Analyse','Argument, hypothèse, nuance','Navy/Teal, bordure fine'),('Tableau','Comparer plusieurs régimes','En-tête Navy, lignes alternées Paper White'),('Fiche pratique','Étapes de mise en œuvre','Numérotation claire, responsable, preuve et délai'),('Référence','Source vérifiable','URL visible, date, limite de preuve')],[1.4,1.6,3.1])
    d.add_heading('Prototypes',1)
    add_callout(d,'Couverture','Bandeau navy, titre blanc, sous-titre clair, date/version amber, question de recherche sous le bandeau.',NAVY,WHITE)
    add_callout(d,'Page d’analyse','Titre de chapitre navy, sous-titre teal, corps neutre, callout mint ou amber selon la fonction.',MINT,TEAL)
    add_callout(d,'Page de décision','Tableau comparatif compact, conclusion textuelle, limites et actions vérifiables.',PAPER,NAVY)
    d.add_heading('Accessibilité et QA',1)
    d.add_paragraph('Ne jamais utiliser la couleur seule pour signifier un état. Contraster les textes, garder les liens explicites, utiliser des titres hiérarchiques, répéter les en-têtes de tableau, éviter les tableaux trop larges, vérifier le texte sélectionnable dans le PDF et contrôler l’affichage en impression A4. Chaque graphique doit citer ses données et indiquer ses limites. Les versions FR/EN doivent conserver les mêmes numéros de section et les mêmes concepts.')
    d.save(path)

# Create files
build_report(FR,'FR',OUT/'Rapport_Open_Commons_Resilience_FR_v3.0.docx')
build_report(EN,'EN',OUT/'Report_Open_Commons_Resilience_EN_v3.0.docx')
build_brief('FR',OUT/'Note_Decision_OCRF_FR_v3.0.docx')
build_brief('EN',OUT/'Decision_Brief_OCRF_EN_v3.0.docx')
build_spec('FR',OUT/'Specification_OCRF_FR_v3.0.docx')
build_spec('EN',OUT/'Specification_OCRF_EN_v3.0.docx')
build_design(OUT/'Design_System_Open_Commons_Resilience_v3.0.docx')
print('DOCX files created:', *[p.name for p in OUT.glob('*.docx')], sep='\n')
