# Dossier de recherche — Licence à seuil de chiffre d’affaires (LSPR-1M)

**Version du dossier :** 1.0  
**Date :** 24 décembre 2026  
**Langue :** français  
**Statut :** étude indépendante et projet de discussion — pas un avis juridique.

## Résultat principal

Une licence qui autorise l'usage commercial gratuit sous un seuil de chiffre d'affaires, mais exige une licence distincte au-delà, peut être un outil contractuel de protection économique. Elle ne répond toutefois pas à l'Open Source Definition de l'Open Source Initiative (OSI), car elle réserve les droits selon la taille économique de l'utilisateur. Il faut donc la présenter comme **source-available / source publique à seuil de revenu**, et non comme « open source » au sens reconnu par l'OSI.

L'étude ne conclut pas que la proposition est meilleure que MIT, Apache-2.0, GPL ou AGPL en général. Elle identifie le compromis : plus de contrôle sur certains usages commerciaux de grands groupes, contre une adoption potentiellement plus faible, une compatibilité réduite avec l'écosystème open source et davantage de coûts de conformité.

Le seuil de **1 million USD annuel consolidé** est traité comme une hypothèse de travail, pas comme un seuil empiriquement optimal. Il doit être testé contre des alternatives (par exemple 3M, 5M et 10M USD), avec une définition précise du groupe, du revenu, de la période et des cas d'usage. Les effets de seuil, les startups acquises, les groupes diversifiés et les filiales imposent une rédaction contractuelle minutieuse.

## Contenu du dossier

### `deliverables/`
- `Charte_Graphique_Editoriale_LSPR1M_v1.0.pdf` — charte éditoriale et design system en PDF, 7 pages.
- `Charte_Graphique_Editoriale_LSPR1M_v1.0.docx` — version Word modifiable de la charte.
- `Etude_Licence_Seuil_1M_USD_v1.0.pdf` — rapport final en PDF, 20 pages.
- `Etude_Licence_Seuil_1M_USD_v1.0.docx` — version Word modifiable du rapport.
- `Projet_Licence_LSPR-1M_v0.1_FR.pdf` — projet de licence en PDF, 5 pages.
- `Projet_Licence_LSPR-1M_v0.1_FR.docx` — version Word modifiable du projet de licence.
- `Projet_Licence_LSPR-1M_v0.1_FR.md` — source Markdown du texte de licence.
- `Comparatif_Licences_Scenarios_LSPR1M.xlsx` — classeur comparatif avec les feuilles `Comparatif`, `Scénarios` et `Paramètres`.

### `sources/`
- `registre_sources.md` — registre des sources primaires et secondaires utilisées, avec URL et notes de pertinence.

### Scripts de génération
- `build_report.py` — script source de génération du rapport Word.
- `build_design_guide.py` — script source de génération de la charte graphique.

## Principales conclusions et réserves

1. **Ne pas employer le label « open source » pour LSPR-1M.** La restriction de revenu est incompatible avec les critères OSI de non-discrimination et de liberté d'utilisation dans tout domaine d'activité.
2. **La licence n'empêche pas à elle seule la concentration du marché de l'IA.** Elle ne contrôle ni les effets de réseau, ni les données, ni le calcul, ni les API propriétaires, ni la réimplémentation indépendante.
3. **Le chiffre d'affaires consolidé est moins facile à contourner mais peut être excessivement large.** Un groupe qui dépasse le seuil dans une autre activité peut perdre l'usage gratuit, même si le projet n'en tire presque aucun revenu.
4. **Le seuil d'un million peut être trop bas pour certains usages.** Le rapport recommande une validation empirique et une consultation communautaire avant de le figer.
5. **Il faut séparer le droit d'utiliser le logiciel et les éventuelles restrictions liées à l'entraînement de modèles.** Une clause IA additionnelle doit définir précisément les actes visés et ne pas interdire indistinctement l'usage normal d'outils d'assistance au développement.
6. **Une adoption publique devrait attendre une revue juridique multi-juridictionnelle.** Le projet v0.1 contient des paramètres volontairement signalés comme restant à arbitrer.

## Méthode et limites

L'étude s'appuie prioritairement sur les textes et documents officiels des licences, GitHub, l'OSI, des éditeurs concernés et des sources institutionnelles. Elle compare les conditions contractuelles et les effets attendus sur des scénarios-types. Elle ne prétend pas fournir une mesure statistique exhaustive de la taille du marché des logiciels source-available à seuil : les données publiques comparables nécessaires à une telle estimation n'existent pas sous une forme suffisamment homogène. Les exemples d'entreprises sont analysés comme des précédents documentés, pas comme une preuve universelle.

Les conditions juridiques peuvent différer selon la juridiction, le statut de la personne morale, la structure du groupe, les contrats de distribution et les circonstances d'utilisation. Le dossier ne remplace pas un avis d'avocat spécialisé en propriété intellectuelle, licences logicielles, fiscalité des groupes et droit de l'IA.

## Trois copies de sauvegarde

Trois copies du dossier ont été placées dans trois dossiers distincts (`workspaces/WORKSPACE_A_PRIMARY`, `WORKSPACE_B_MIRROR`, `WORKSPACE_C_ARCHIVE`) et emballées dans trois archives ZIP distinctes. Elles sont vérifiées par sommes SHA-256 et test d'intégrité ZIP.

**Limite importante :** les trois dossiers et les archives se trouvent dans le même espace de stockage de cette session. Ce sont des copies séparées au niveau logique, pas trois lieux physiques, comptes cloud ou fournisseurs indépendants. Pour une vraie résilience, téléverser au moins une archive vers un stockage distant et conserver une autre copie hors site.

## État de publication

**Ne pas publier le projet de licence en production tel quel.** Avant publication, compléter les paramètres de l'annexe, décider du mécanisme de tarification commerciale, préciser la loi applicable et la juridiction, définir les contributions (DCO/CLA), obtenir deux revues juridiques indépendantes et faire tester les cas pratiques par des utilisateurs de tailles différentes.
