---
title: "DCL Editorial Design System"
subtitle: "Charte graphique bilingue FR / EN · v0.1"
date: "24 December 2026"
lang: fr-FR
---

\newpage

# 1. Direction artistique / Art direction

**FR.** Publication de recherche juridique, économique et technique. Ton premium, institutionnel, analytique et accessible. La conception privilégie les preuves, les tableaux lisibles, les schémas fonctionnels et les espaces blancs. Le design ne transforme jamais une hypothèse en certitude : les badges et couleurs signalent le statut de connaissance (fait, hypothèse, paramètre pilote, limite).

**EN.** Legal, economic and technical research publication. Premium, institutional, analytical and accessible. The design prioritizes evidence, readable tables, functional diagrams and white space. Visual styling must never make a hypothesis look like a certainty: labels and colours distinguish established fact, hypothesis, pilot parameter and limitation.

# 2. Palette institutionnelle / Institutional palette

| Couleur / Colour | HEX | Fonction / Function |
|---|---|---|
| Midnight Navy | `#12243A` | Titres, structure, crédibilité / Titles, structure, credibility |
| Digital Teal | `#0B817B` | Accent, liens, système dynamique / Accent, links, dynamic system |
| Soft Mint | `#E3F1EE` | Explications, surfaces secondaires / Explanatory and secondary surfaces |
| Alert Coral | `#D96557` | Gel, risque critique, erreurs / Freeze, critical risk, errors |
| Signal Amber | `#E9B75C` | Soupçon faible/moyen, vigilance / Low/medium suspicion, caution |
| Paper White | `#F5F6F7` | Fonds de lecture / Reading backgrounds |

**FR.** Le Navy est la couleur de structure ; le Teal porte les interactions et les calculs ; le Mint accompagne les explications ; l'Amber indique une vigilance non définitive ; le Coral est réservé aux états payant provisoire/gel ou aux risques critiques. La couleur n'est jamais l'unique signal : le texte de l'état est toujours explicite.

**EN.** Navy carries structure; Teal identifies interactions and calculations; Mint supports explanations; Amber indicates non-final caution; Coral is reserved for provisional paid/frozen states or critical risk. Colour is never the only signal: the state label is always explicit.

# 3. Typographie / Typography

| Usage | Typographie / Typeface | Taille A4 indicative / Indicative A4 size |
|---|---|---:|
| Couverture / Cover | Inter ExtraBold | 28–32 pt |
| Titre niveau 1 / Heading 1 | Inter Bold | 17–19 pt |
| Titre niveau 2 / Heading 2 | Inter SemiBold | 12–14 pt |
| Corps / Body | Inter or Source Sans 3 | 10–11 pt |
| Notes / Captions | Inter | 8–9 pt |
| Code / IDs / formule | IBM Plex Mono | 8–9 pt |

**FR.** Pour les livrables bilingues, chaque édition autonome conserve le même rythme typographique. Les expressions techniques et identifiants sont en monospace. Les polices doivent être incorporables ou remplacées par une famille libre équivalente avant publication.

**EN.** Each standalone language edition uses the same typographic rhythm. Technical expressions and identifiers use monospace. Fonts should be embeddable or replaced by an equivalent libre family before publication.

# 4. Grille et pagination / Grid and pagination

- A4 portrait; margins 18–22 mm; one-column text body; tables may use full page width.
- Line length target: 65–85 characters where possible; paragraphs 3–6 lines.
- Header: collection name, version and discreet teal rule.
- Footer: document code, publication date and page number.
- Tables: repeated header row, alternating minimal shading only if helpful, no dense full-page tables without a narrative explanation.
- Figures: every chart states units, source, date and whether values are measured or illustrative.

# 5. Composants / Components

| Composant / Component | Code visuel / Visual code | Usage / Use |
|---|---|---|
| À retenir / Key point | Mint surface + Teal left rule | Conclusion synthétique / Concise conclusion |
| Hypothèse / Hypothesis | Navy outline, explicit label | Unproven proposition / Unproven proposition |
| Paramètre pilote / Pilot parameter | Amber surface + “not validated” | Weights, thresholds / Weights, thresholds |
| Risque critique / Critical risk | Coral surface + warning text | Paid/frozen state, severe caveat |
| Exemple / Scenario | Neutral grey table | Illustrative scenario only |
| Source / Reference | Teal short link and [S#] key | Independent verification |
| Machine à états / State machine | Navy nodes, Teal arrows, Coral terminal freeze | Dynamic function explanation |

# 6. Règles de graphiques et de schémas / Diagram rules

- Use a state diagram with six explicit states: FREE (zero only), LIGHT_RESTRICTION, MEDIUM_RESTRICTION, STRONG_RESTRICTION, PROVISIONAL_PAID, FROZEN.
- Show the suspicion score and the threshold bands together; do not use colour without labels.
- Show that accepted rebuttal removes an indicator and triggers recalculation.
- Show that the enterprise-specific state does not automatically terminate independent downstream grants.
- Distinguish “indicator”, “contractual risk state” and “legal finding”.

# 7. Accessibilité et qualité / Accessibility and QA

- Contrast target: WCAG AA where practical; no reliance on colour alone.
- Body text at least 10 pt in print; tables must remain readable at 100% zoom.
- Keep headings hierarchical and links descriptive.
- Verify PDF text selection, bookmarks/navigation where available, table wrapping, page numbers, fonts and margins.
- Render DOCX and PDF pages; visually inspect covers, tables and dense pages before release.
