# Plan des modules des étapes 7 à 13 : troisième correction (défauts du troisième contrôle)

## Où

- Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/copie`, branche `travail-modules-etapes`, commit de départ `0a441796` (ta seconde correction). Ne touche pas au `stash@{0}` ancien de cette copie.
- Tu travailles dans `maquette-et-cahier/`. Tu ne fais ni commit ni push, et tu ne modifies ni `CLAUDE.md` ni `.claude/` : le coordinateur relit, écrit les règles, commite et pousse.
- Contrôles, depuis `maquette-et-cahier/`, à la fin et quand tu en as besoin :
  - `python3 -B maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js` ;
  - `python3 -B maquette/demo/build.py`, puis `python3 -B maquette/demo/build.py --publique` (contrôles C0 à C18) ;
  - `python3 -B maquette/outils/verifier.py` ;
  - `node --test 'maquette/tests/base/*.test.js'`.
- Tout doit finir vert. Note dans ton rapport les sorties (codes de retour, nombre de tests).

## À lire d'abord

1. `/home/user/piliqiediteur/CLAUDE.md`.
2. Les règles À JOUR : `/home/user/piliqiediteur/.claude/rules/` (commit `4a189e28` du dépôt principal), pas celles de la copie, qui datent de `3b6a2221`. En entier : `comptabilite.md`, `cabinets.md`, `isolation-et-lectures.md`, `charges-et-tva.md`, `tva-exigible-et-regimes.md`, `achats-et-stock.md`, `prix-et-tva.md`, `paiements-et-avoirs.md`, `documents-de-vente.md`, `organisation-du-travail.md`. Deux changements depuis ta seconde correction te concernent directement :
   - `99d0e18a` : le cabinet lié et l'expert-comptable déclaré voient, sans case, le stock de chaque établissement ouvert (quantités et valeur à toute date) et les chiffres de leur client par mois et par année ; ils ne comptent ni ne changent jamais le stock. La phrase du plan « le cabinet ne lit jamais la valeur du stock » et le dépôt d'un état du stock par le propriétaire pour le dossier deviennent faux ou inutiles : réécris le stock de clôture du dossier d'après cette règle (lecture du stock à la date de clôture, aucune écriture dans le stock).
   - `4a189e28` (règles G1 à G10) : achats hors de France (acquisition intracommunautaire et importation autoliquidées, frais d'approche dans le coût du stock, monnaie étrangère), paiement en ligne (mode « Paiement en ligne », frais du prestataire en charge), ticket transformé en facture (avoir d'annulation et facture, même période), avoir d'un fournisseur sur une charge, société suspendue ou résiliée (charges et CA3 arrêtées, nouveau crédit de départ à la levée). Là où ces règles touchent les écritures générées, la TVA ou la clôture du plan, reporte-les dans le plan et dans `cahier/2` avec leurs tests ; sinon, dis dans ton rapport pourquoi elles ne le touchent pas.
3. Le troisième contrôle, en entier : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/troisieme-controle/rapport.md`. Le PCG 2026 est dans `troisieme-controle/sources/pcg2026.pdf` (texte : `pcg2026.txt`). Tout compte que tu écris doit y figurer : vérifie-le par une recherche dans ce texte, et cite sa page dans ton rapport pour chaque compte nouveau.
4. Ton rapport précédent, `modules-etapes/rapport-2.md`, et `modules-etapes/rp6.md`.

## Ce que tu corriges

Chaque défaut, comme le contrôle le prouve et le propose, avec ses tests (cas permis et refusés, limites, isolation, concurrence) dans `cahier/5` et le plan :

- **B1.** Une table de la société pour les CA3 notées (proposition du contrôle : `ca3_societe`, en ajout seul, la dernière note de la période valant), avec sa clé composée, son isolation (`BelongsToSociete`), ses contraintes (date de dépôt, accusé, ligne 27, TVA nette due) et la mise à jour de `app:verifier-isolation`. `credits_de_tva` ne garde que les crédits de départ. Pour la CA3 déposée par le cabinet : choisis la voie la plus simple que les règles permettent déjà (lecture permise existante ou copie) ; si aucune règle ne la permet, n'invente rien : écris la phrase de règle qu'il faudrait dans ton rapport, partie « Règles proposées au coordinateur », et marque le point « en attente » dans le plan.
- **B2 (question Q1 à l'éditeur, en attente).** D'ici sa réponse, applique le sens le plus sûr pour l'isolation : la copie au rattachement ne copie que les écritures, lettrages et lignes du FEC des établissements de la déclaration, plus celles de la société sans établissement, et ne copie jamais un FEC archivé qui contient un autre établissement. Marque LP-66 et la ligne 2875 « en attente de la réponse de l'éditeur à Q1 », et ajoute au test de la ligne 2901 les trois cas du contrôle (écriture générée, lettrage, colonne `CodeEtbt`).
- **A1 à A10, M1 à M6.** Tous. Pour A4, A7, A10 et M1, applique la proposition du contrôle (Q5, Q8, Q7, Q6) en la marquant « proposition en attente de l'éditeur ». Pour A1, retire tout compte absent du PCG 2026 des contraintes, du plan et de `cahier/1`, et mets les bons comptes.
- Les points de droit P1 à P6 vont dans CS1 (`cahier/4`), avec ta proposition, sans rien trancher.

## Ce que tu rends

`/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/rapport-3.md` :
1. Pour chaque défaut (B1, B2, A1 à A10, M1 à M6) : ce que tu as changé, fichier et ligne, et le test qui le couvre.
2. Les règles G et la règle du stock : ce que tu as reporté, ou pourquoi rien.
3. Règles proposées au coordinateur (texte prêt à écrire, fichier de règles visé), s'il y en a.
4. Les questions à l'éditeur qui restent, chacune avec ta proposition, en langage simple.
5. Les sorties des contrôles.

Rends compte en français clair et simple. Pas de commit, pas de push.
