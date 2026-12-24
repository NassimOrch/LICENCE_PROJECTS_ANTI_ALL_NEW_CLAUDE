# Open Source Resilience — Étude v2.0

**Date de référence : 24 décembre 2026**  
**Langue : français**  
**Périmètre : logiciels, chaînes d'infrastructure numérique et systèmes d'intelligence artificielle**  
**Statut : étude stratégique et documentaire, non avis juridique**

## Objet

Cette étude a été reconstruite depuis les principes fondamentaux. Elle ne retient pas le seuil de 1 million de dollars comme prémisse ni comme recommandation. Elle cherche à déterminer quels mécanismes peuvent réduire la capture économique, le verrouillage et la concentration, tout en préservant les libertés Open Source lorsque cet objectif est revendiqué.

## Résultat central

Aucune licence et aucun seuil de chiffre d'affaires ne peuvent, à eux seuls, empêcher les monopoles. Une licence qui réserve ou conditionne des libertés selon le chiffre d'affaires, la taille ou la catégorie d'utilisateur n'est pas conforme aux critères de non-discrimination de l'Open Source Definition de l'OSI. Elle doit être qualifiée honnêtement de *source-available* ou de licence personnalisée restrictive.

La recommandation principale est une architecture de résilience multicouche, appliquée composant par composant :

1. Apache-2.0 pour bibliothèques, SDK, clients d'API et composants d'interopérabilité lorsque l'adoption et les droits de brevet sont prioritaires.
2. AGPL-3.0 pour un cœur serveur lorsque le partage des modifications proposées aux utilisateurs à distance est un objectif central.
3. GPL-3.0 pour les programmes distribués où le copyleft à la redistribution est approprié.
4. MPL-2.0 lorsque le copyleft au niveau du fichier correspond mieux au découpage technique.
5. Gouvernance indépendante, droits de contribution non capturables, contrôle communautaire de la marque, standards et formats portables, financement diversifié, tests de fork et recours au droit de la concurrence.
6. Pour l'IA, séparation des licences et informations de code, poids, données, pipelines d'entraînement, outils d'inférence, API et marques.

Cette architecture est un cadre de réduction des risques, pas une garantie démontrée d'absence de monopole. Elle doit être testée par des pilotes et des indicateurs de résilience.

## Livrables

Dans `deliverables/` :

- `Rapport_Open_Source_Resilience_v2.0.pdf` — étude principale, 22 pages.
- `Rapport_Open_Source_Resilience_v2.0.docx` — version modifiable.
- `Rapport_Open_Source_Resilience_v2.0.md` — source éditoriale.
- `Note_de_decision_v2.0.pdf/.docx/.md` — synthèse de décision.
- `Blueprint_Gouvernance_Anti_Capture_v2.0.pdf/.docx/.md` — dispositif de gouvernance anti-capture.
- `Design_System_Open_Source_Resilience_v2.0.pdf/.docx/.md` — charte éditoriale et règles graphiques.
- `Matrice_Decision_Open_Source_Resilience_v2.0.xlsx` — six feuilles de travail comparatives et scénarios, valeurs hypothétiques signalées comme telles.

Dans `research/` : éléments de preuve, références et limites.  
Dans `analysis/` : logique de décision, critères et limites d'inférence.  
Dans `design/` : système graphique et modèle de référence.  
Dans `qa/` : rendus et planches de contrôle visuel.  
`build_documents.py` contient le script de génération des documents.

## Limites importantes

- Le rapport ne prétend pas qu'AGPL ou toute autre licence règle les problèmes de calcul, de cloud, d'énergie, de données, de capital, de distribution ou d'effets de réseau.
- Les parts de marché sont limitées au segment et à la période précisés dans chaque source ; concentration n'est pas synonyme d'abus illégal.
- Les déclarations de Redis, Mistral, Meta et autres entreprises sont attribuées à leurs auteurs lorsqu'il s'agit de sources de première partie.
- Les scénarios du classeur sont des exemples paramétriques et non des recommandations de seuil.
- Le choix final d'une licence nécessite un audit des composants, des dépendances et des titulaires de droits, puis une revue juridique dans les juridictions ciblées.

## Sauvegardes

Trois copies de travail séparées sont fournies sous `workspaces/A_PRIMARY`, `workspaces/B_MIRROR` et `workspaces/C_ARCHIVE`, avec des archives ZIP séparées. Les sauvegardes de jalons antérieurs (Stage 00 et Stage 01) sont conservées. Les trois copies finales restent dans le même environnement de stockage local : elles ne sont pas trois sauvegardes cloud ou hors site indépendantes. Il est recommandé de transférer au moins une archive vers un dépôt ou stockage externe contrôlé par l'utilisateur.

## Vérification

Les PDF ont été exportés au format A4 et contrôlés page par page par rendus. Les DOCX ont été rendus en aperçu pour vérifier la présence et la lisibilité des tableaux. Les archives finales sont testées avec `unzip -t`. Le manifeste SHA-256 permet de vérifier l'intégrité des fichiers livrés.
