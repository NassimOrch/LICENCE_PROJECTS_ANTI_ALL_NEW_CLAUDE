# Logique de décision — Open Source Resilience v2.0

## 1. Objectifs à ne pas confondre

| Objectif | Instrument principal | Ce qu'il ne garantit pas |
|---|---|---|
| Liberté d'utiliser, étudier, modifier et redistribuer | Licence Open Source OSI adaptée | Financement des mainteneurs ou concurrence parfaite |
| Partager les modifications distribuées | GPL-3.0 / MPL-2.0 selon périmètre | Partage des changements exploités uniquement en interne ou à distance |
| Partager les modifications accessibles par réseau | AGPL-3.0 lorsque les conditions s'appliquent | Publication intégrale de la pile cloud ou paiement au projet |
| Adoption et intégration larges | Apache-2.0 / MIT | Réciprocité des modifications privées |
| Empêcher certains usages commerciaux ou concurrents | Licence source-available / contrat commercial | Statut Open Source OSI ; prévention générale du monopole |
| Empêcher la capture de la feuille de route | Gouvernance indépendante, statuts, droits de vote et IP | Neutralité automatique ou absence de capture de la fondation |
| Réduire le verrouillage | Standards, formats ouverts, export et tests de migration | Réduction des coûts de calcul ou contrôle du capital |
| Rémunérer les mainteneurs | Contrats, support, consortium, subventions, achats publics | Paiement automatique par la seule licence |
| Réduire les abus de puissance de marché | Droit de la concurrence, régulation et politique publique | Résultat automatique par la publication du code |

## 2. Arbre de décision de licence

1. **Le projet souhaite-t-il réellement utiliser le terme « Open Source » ?**
   - Oui : choisir une licence approuvée OSI et ne pas discriminer les utilisateurs selon leur taille, chiffre d'affaires, activité ou identité.
   - Non : une licence source-available peut être évaluée, mais annoncer clairement les restrictions, les risques de compatibilité et les dates de conversion.
2. **Le composant est-il une bibliothèque, un SDK ou une interface d'intégration ?**
   - En général, Apache-2.0 est le premier choix à analyser lorsque l'adoption et les droits de brevet priment.
3. **Le composant est-il un service serveur dont on veut partager les modifications proposées à distance ?**
   - Évaluer AGPL-3.0, après cartographie des dépendances et validation des obligations de source correspondante.
4. **Le programme est-il principalement distribué/installé ?**
   - Évaluer GPL-3.0 pour la réciprocité à la distribution.
5. **Le besoin de réciprocité concerne-t-il des fichiers précis dans une base mixte ?**
   - Évaluer MPL-2.0.
6. **Le besoin exige-t-il de faire publier une infrastructure entière de service concurrent ?**
   - Les licences de type SSPL/custom peuvent être étudiées uniquement en acceptant la perte du statut OSI et en chiffrant les coûts juridiques et d'adoption.
7. **La préoccupation est-elle le changement futur de licence par le fondateur ?**
   - Le remède principal est la structure de propriété, la gouvernance, les droits de re-licence, les actes de contribution et les dépôts miroirs, pas une clause vague ajoutée au fichier LICENSE.

## 3. Pourquoi aucun seuil n'est recommandé

Un seuil de chiffre d'affaires ne mesure pas directement la valeur extraite, la marge, le pouvoir de marché, les contributions, les bénéfices reçus ou les pratiques abusives. Le seuil crée une frontière discontinue, un régime de vérification, des définitions de groupe et des incitations à structurer les revenus. Un seuil dépendant du CA ou de la taille discrimine les bénéficiaires et n'est donc pas compatible avec les critères centraux de l'OSD.

L'étude ne fournit aucun montant recommandé. Les valeurs du classeur Excel servent uniquement à montrer comment divers seuils hypothétiques toucheraient différents profils fictifs. Elles ne constituent ni une validation ni une recommandation économique.

## 4. Architecture recommandée

- **Licence** : choisie par composant et par risque technique.
- **Gouvernance** : fondation ou steward neutre, conseil pluriel, transparence des décisions, procédure RFC et appel.
- **Propriété intellectuelle** : carte des titulaires, règle inbound=outbound clairement définie, analyse DCO/CLA, pas de droit de relicence implicite non annoncé.
- **Marque** : politique non discriminatoire de certification et droit de fork sous un autre nom.
- **Interopérabilité** : formats, API, import/export, migration et CI multi-fournisseurs.
- **Financement** : portefeuille diversifié et rémunération explicite du travail critique.
- **Contrôle externe** : veille concurrentielle, achats publics, réglementation et mécanismes de plainte.
- **IA** : licences séparées et documentation des poids, données et pipelines selon le modèle de diffusion.

## 5. Niveau de preuve

### Bien établi par texte ou fait public
- L'OSD prohibe les discriminations par personne/groupe ou domaine d'activité.
- AGPLv3 prévoit une obligation propre aux versions modifiées utilisées à distance dans les conditions de sa section 13.
- Les changements de licences de Redis et Terraform ont été suivis de projets forks documentés, Valkey et OpenTofu.
- Certains régimes Meta et Mistral comprennent des seuils de taille/revenus, mais ne sont pas des licences OSI équivalentes.
- Le pouvoir de marché de l'IA s'étend aux intrants physiques et numériques, pas seulement aux licences de logiciels.

### Raisonnement juridique/économique solide, mais dépendant du contexte
- Un seuil de CA discrimine les utilisateurs selon la taille et n'est pas un proxy direct d'abus ou de valeur captée.
- Le choix de licence doit être fait par composant et modèle de déploiement.
- Des structures de gouvernance et financements diversifiés réduisent certains risques de capture.

### Non démontré / à tester
- Que le paquet recommandé éliminera la formation de monopoles.
- Que l'AGPL augmentera toujours les contributions ou la rémunération des mainteneurs.
- Que les forks resteront viables sans sponsors et neutralité durable.
- Que n'importe quel seuil produit un résultat optimal dans l'ensemble des industries.

## 6. Indicateurs d'évaluation d'un pilote

Mesurer pendant 12 mois : concentration des contributions par employeur, concentration du financement par sponsor, diversité du conseil, délais de correctifs, adoption par catégorie d'utilisateur, nombre de déploiements portables, réussite des tests de sortie, conformité aux licences, diversité des fournisseurs d'hébergement et coût de maintenance par release. Publier les données, les limites et les incidents. Ne pas attribuer un effet causal à la licence seule sans comparaison appropriée.
