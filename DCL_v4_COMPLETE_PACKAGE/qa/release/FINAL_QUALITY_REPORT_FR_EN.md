# Final quality report / Rapport qualité final — DCL v0.1

Date: 24 December 2026

## FR — Contrôles effectués

- Le moteur Python (`engine/dcl.py`) et la politique JSON portent le même SHA-256 de politique : `eb3d9f597ca730092aeee08e5e79a105c99aacda4037fd9e8edf309cac539fc6`.
- Le simulateur HTML affiche ce hash ; l'ancien hash de développement n'est plus présent dans le simulateur livré. Le manifeste distingue aussi le hash du code Python (`ec7a51dbc129e278fb67fbffc6e8510934eb676fba01cc03b9616e216bdf5907`) de celui de la politique.
- 12 tests unitaires passent, notamment les frontières `0`, `0,01`, `20`, `40`, `60` et `80`, l’arrondi positif minimal et le sous-débordement flottant : score nul = gratuit ; tout score positif = restriction légère au minimum ; les niveaux suivants sont moyen, fort, payant provisoire et gel.
- Un signalement isolé non vérifié ne peut pas, à lui seul, déclencher le payant ou le gel. La taille et le chiffre d'affaires ne sont pas des indicateurs de score.
- Les PDF ont été vérifiés avec `pdfinfo` : chaque fichier est au format A4. Leur texte est extractible avec `pdftotext`.
- Le classeur Excel livré est un fichier XLSX valide. Le contrôle de formules du classeur final a relevé zéro occurrence de `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?` ou `#N/A` dans la vérification enregistrée pendant la production.
- Le classeur contient un onglet historique explicitement nommé `Legacy Fee Schedule (do not use)` ; utiliser uniquement `Fee Schedule`.

## EN — Checks performed

- The Python engine (`engine/dcl.py`) and JSON policy carry the same policy SHA-256: `eb3d9f597ca730092aeee08e5e79a105c99aacda4037fd9e8edf309cac539fc6`.
- The delivered HTML simulator shows that hash; the earlier development hash is absent. The release manifest separately records the Python engine hash (`ec7a51dbc129e278fb67fbffc6e8510934eb676fba01cc03b9616e216bdf5907`) and the policy hash.
- All 12 unit tests pass, including boundary tests at `0`, `0.01`, `20`, `40`, `60` and `80`, the minimum positive rounding floor, and floating-point underflow: zero alone is free; any positive score triggers at least a light restriction; higher bands are medium, strong, provisional paid and frozen.
- A single unverified tip cannot by itself trigger paid or frozen status. Company size and revenue are not score inputs.
- All PDFs were checked with `pdfinfo`: A4 page size. Text extraction with `pdftotext` succeeds.
- The delivered workbook is a valid XLSX. The final formula scan recorded zero occurrences of `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?` or `#N/A`.
- The workbook retains an explicitly archived sheet named `Legacy Fee Schedule (do not use)`; use only the active `Fee Schedule` sheet.

## Limitations / Limites

- The seven indicator weights, source coefficients, 180-day half-life and thresholds are pilot parameters, not empirically calibrated values. The addition of a light restriction for any positive score is an explicit design rule, not a validated empirical optimum.
- A fee schedule is not yet numerically populated. The paid state must not be activated in a real deployment until the tariff basis, amounts, escrow trustee, audit process and refund rules are published before acceptance.
- The code hash is an integrity reference, not a multi-party digital signature. No deployed multisignature policy registry or append-only public log exists yet.
- No real-world pilot, false-positive study, court validation or local counsel opinion has been completed.
- The DCL state is a provisional contractual state, not a public-law finding of guilt. The enterprise bears the contractual burden of producing rebuttal material under the proposed agreement; mandatory public-law burdens of proof remain unchanged.
- The freeze changes the legal authorization for the named enterprise's future covered acts. It cannot remotely disable all offline copies already distributed, and does not automatically extinguish independent downstream grants.
