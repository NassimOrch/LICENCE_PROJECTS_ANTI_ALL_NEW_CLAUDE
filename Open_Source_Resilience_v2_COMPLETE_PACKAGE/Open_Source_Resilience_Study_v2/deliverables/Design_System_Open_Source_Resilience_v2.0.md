# DESIGN SYSTEM ÉDITORIAL — OPEN SOURCE RESILIENCE

**Version 2.0 — 24 décembre 2026**  
**Usage :** rapports de recherche, notes de décision, chartes de gouvernance, matrices comparatives et supports de synthèse.

## 1. Direction artistique

Identité institutionnelle, analytique et technologique. Le système combine une structure sobre, une hiérarchie éditoriale forte et une densité adaptée à un rapport de recherche. L'information prime sur la décoration. Les pages doivent respirer, mais ne jamais simuler un vide premium au détriment de la précision.

## 2. Palette chromatique

| Couleur | HEX | Fonction | Règle d'usage |
|---|---|---|---|
| Midnight Navy | #12243A | Titres, couverture, structure | Couleur d'ancrage et d'autorité ; jamais comme fond dominant sur toutes les pages. |
| Digital Teal | #0B817B | Accent, sous-titres, filets et repères | Accent principal et navigation éditoriale. |
| Soft Mint | #E3F1EE | Méthode, synthèse, contexte | Fonds secondaires légers. |
| Alert Coral | #D96557 | Risques, avertissements | Uniquement lorsqu'une action ou une vigilance est nécessaire. |
| Signal Amber | #E9B75C | Hypothèses, limites, points à valider | Ne signifie pas automatiquement une erreur ; libellé explicite requis. |
| Paper White | #F5F6F7 | Fond, tableaux, respiration | Fond neutre principal. |
| White | #FFFFFF | Surface et contraste | Utilisé sur les aplats Navy/Teal. |
| Ink | #253241 | Corps de texte | Texte principal, contraste élevé. |

La couleur ne doit jamais être le seul signal d'une information. Chaque alerte comporte un mot-clé (« Risque », « Limite », « À vérifier ») et une explication.

## 3. Système typographique

- **Titres et chapitres :** Inter / Inter Display, 18–32 pt selon le niveau, graisses 600–700.
- **Corps :** Source Sans 3 est la cible du système ; Noto Sans ou Inter constitue un repli acceptable si Source Sans 3 n'est pas disponible. Le rendu de cette édition emploie Inter pour assurer la cohérence de génération.
- **Données et identifiants :** IBM Plex Mono lorsqu'il est disponible ; sinon une police monospace système.
- **Métadonnées :** Inter 7,5–9 pt.
- **Tables denses :** 8–9 pt si nécessaire ; préférer 9 pt et ne pas forcer plus de 5 colonnes sur une page A4 portrait.

La police effectivement utilisée doit être contrôlée sur le poste de production et lors de l'incorporation dans le PDF. Les polices non disponibles ne doivent pas être supposées présentes chez le destinataire.

## 4. Grille A4 portrait

- Format : 210 × 297 mm, portrait.
- Marges de travail : environ 18–20 mm à gauche et à droite ; environ 18 mm en haut et en bas.
- Corps du rapport : une colonne pour l'analyse continue.
- Tables : utiliser une page paysage ou décomposer le tableau si plus de 5 colonnes sont indispensables.
- Espacement : privilégier des intervalles réguliers plutôt que des encadrés répétés.
- Pagination : nom court de la collection, version et numéro de page en pied.
- En-tête : repère discret, filet Teal, sans concurrence avec le titre de page.

## 5. Bibliothèque de composants

| Composant | Apparence | Usage |
|---|---|---|
| À retenir | Fond Mint, filet Teal, titre Navy | Conclusion intermédiaire ou règle à mémoriser. |
| Attention / Risque | Fond blanc, filet Coral, libellé explicite | Conséquence importante, incompatibilité ou danger juridique. |
| Méthode / Source | Fond Paper White, filet Navy discret | Périmètre, preuve, provenance et limites d'une source. |
| Hypothèse / À valider | Accent Amber, titre explicite | Hypothèse non démontrée ou point dépendant d'une juridiction. |
| Comparatif | En-tête Navy, lignes alternées Paper White | Distinguer les mécanismes et leurs limites. |
| Cas empirique | Contexte → résultat documenté → limite | Éviter de présenter un cas comme preuve universelle. |
| Décision | Texte bref, critères et réserve | Recommandation et conditions d'application. |

## 6. Couverture et gabarits

**Couverture :** nom de collection, titre, sous-titre descriptif, version, date, périmètre et une conclusion centrale courte. Utiliser un aplat Navy limité au titre ou un filet Teal ; éviter les illustrations génériques de puces ou de robots.

**Sommaire :** liste numérotée, titres courts, niveaux cohérents, sans surcharger de couleurs.

**Page d'analyse :** une idée principale, titre explicite, preuve sourcée, paragraphe de limites.

**Page comparative :** tableau lisible, colonnes limitées, note sous le tableau, pas de texte comprimé dans des cellules étroites.

**Fiche pratique :** étapes, responsable, preuve de réalisation et critère de réussite.

## 7. Illustration et visualisation

Privilégier des schémas fonctionnels, cartes de couches, diagrammes de dépendances et chronologies. Les images décoratives, photographies de stock et illustrations d'IA génériques ne sont pas nécessaires à cette étude. Les graphiques doivent toujours indiquer la période, l'unité, la définition du marché et la source.

## 8. Accessibilité et contrôle qualité

- Viser un contraste WCAG AA pour le texte courant.
- Utiliser des styles Word structurés pour les titres.
- Identifier les en-têtes de tableau et éviter les cellules fusionnées complexes.
- Conserver des liens descriptifs et des références consultables.
- Vérifier les césures, veuves/orphelines, marges, tables, glyphes accentués et pagination.
- Inspecter le PDF rendu en images ; ne pas se fier au seul texte extrait.
- Vérifier que le texte PDF reste sélectionnable et recherchable.

## 9. Règles de cohérence de collection

Conserver la même palette, les mêmes familles typographiques, la même grille, le même style de table et les mêmes repères de pagination. Les variations doivent venir du type de document (rapport, note, charte) et non d'un changement arbitraire de style.
