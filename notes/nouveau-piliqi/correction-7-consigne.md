# Correction 7 : suites de la correction 6 du module 1 et règles G1 à G10 dans le plan et le cahier

## Où

- Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/correction-7/copie`, branche `travail-correction-7`, commit de départ `67a9610d` (maquette `f51c6b49` après la fusion de la correction 6, plus les règles recopiées et 49 lignes du registre remplies).
- Tu travailles dans `maquette-et-cahier/`. Tu ne fais ni commit ni push, et tu ne modifies ni `CLAUDE.md` ni `.claude/` : le coordinateur relit, écrit les règles, commite et pousse.
- Contrôles, depuis `maquette-et-cahier/` :
  - `python3 -B maquette/demo/build.py`, puis `python3 -B maquette/demo/build.py --publique` (C0 à C18) ;
  - `node --test 'maquette/tests/base/*.test.js'` ;
  - à la fin, `bash maquette/run-all.sh` (plus de 10 minutes : lance-le en arrière-plan et attends sa fin), qui doit dire « TOUT EST VERT ».
- Chaque correction de code a son test et une mutation tuée, comme à la correction 6 (`correction-6/mut/`) : range les tiennes dans `correction-7/mut/`.

## À lire d'abord

1. `/home/user/piliqiediteur/CLAUDE.md` et, en entier, `.claude/rules/` de ta copie (identiques à ceux du dépôt principal, sauf `isolation-et-lectures.md`, qui attend la fusion du plan comptable) : `organisation-du-travail.md`, `nouveau-piliqi.md`, `ecrans.md`, `comptes-et-equipe.md`, `societe-et-etablissements.md`, `outillage.md`, puis les onze fichiers des règles G : `achats-et-stock.md`, `caisse-et-clotures.md`, `catalogue.md`, `charges-et-tva.md`, `documents-de-vente.md`, `facture-electronique.md`, `paiements-et-avoirs.md`, `prix-et-tva.md`, `territoires-et-ventes-hors-de-france.md`, `tva-exigible-et-regimes.md`.
2. Le rapport de la correction 6 : `/tmp/claude-0/s/776445562285/scratchpad/correction-6/rapport.md` (parties 1 et 5).
3. La liste des corrections des règles G : `/tmp/claude-0/s/776445562285/scratchpad/regles-g/corrections.md`. Ses numéros de ligne datent de `9151436b` : relis chaque endroit dans ta copie avant de le changer. Les textes des règles et leurs sources sont dans `regles-g/textes.md`.

## Partie A : suites de la correction 6 (module 1)

Le coordinateur a tranché les six points de la partie 1 du rapport 6. Les règles sont écrites (commit `f37c23e6` du dépôt principal, recopié dans ta copie) :

1. « Écran indisponible » entre au catalogue des messages (clé `page.ecran_indisponible`, et la même dans les entrées qui citent `lang/fr`) ; `repliDuRendu` (`app-ui.js`) le lit au catalogue et ne garde une copie du texte que pour le cas où le catalogue ne se lit pas.
2. Le nom retapé pour céder se compare au nom tel qu'il est écrit, majuscules et accents compris, seuls les espaces de tête et de fin étant ôtés : la base (`cession.verifier`) les ôte aussi, pour qu'une requête forgée avec des espaces autour du bon nom passe et qu'un nom en minuscules reste refusé.
3. La route d'un écran d'une activité que l'établissement n'a pas cochée (par exemple « Factures d'achat » d'un établissement sans « Revente d'articles ») affiche « Page introuvable. », sans la page, comme la route d'un autre établissement (`ecrans.md`).
4. Les libellés d'heure de Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon sont dans `outillage.md` : vérifie que la maquette et les entrées les écrivent ainsi.
5. « Transmettre la propriété » : chaque refus de la liste ordonnée de `comptes-et-equipe.md` a sa clé au catalogue des messages (plus aucun texte seulement à l'écran), et le refus de l'adresse e-mail de l'administrateur est le seul message que la règle écrit, le même pour tous les cas qu'elle couvre. Le texte de `refus.comptes.nomination_changee` attend toujours l'éditeur : ne le change pas.
6. `cahier/5`, L02 : écris les dix territoires.

Chaque point a son test (base, navigateur pour un geste d'écran) et son entrée dans `cahier/7-tests-de-piliqi/module-01-socle.md` ou `tests-generaux.md`, au format des entrées existantes, citant la puce de la règle par son extrait du registre (contrôle C16).

## Partie B : règles G1 à G10 dans le plan et le cahier

Applique `regles-g/corrections.md`, points de départ 1 à 7 et « Autres corrections », avec ces limites :

- **Écrans** : le protocole (point 8) n'admet aucun écran nouveau ni aucun changement d'écran sans image acceptée par l'éditeur. Tu ne codes donc dans la maquette aucun bouton, aucun champ ni aucun écran nouveau (transformer un ticket, nature et monnaie d'un achat, frais d'approche, lien de paiement, avoir sur une charge, annulations de preuve ou de bordereau). Écris-les dans `PLAN-BASE` comme « écran à faire accepter par l'éditeur », au module qui les portera. Seuls changent dans `demo/` :
  - le retrait de la carte cadeau `CRT-PSN` (point 1) ;
  - le contrôle des dates du devis (points 3 et 4 : attribut `min` à l'écran, sans appel au serveur, et refus dans `validerLaVente`).
- **Base de données (`cahier/2`)**, gestes (`PLAN-BASE`), lots et tests (`cahier/5`), et lignes de `cahier/6` : tout ce que la liste demande, chaque table nouvelle avec son isolation (`BelongsToEtablissement` ou `BelongsToSociete`, clés composées), ses contraintes et sa place dans `app:verifier-isolation`.
- **Point 8 (catégorie O)** : attend l'éditeur ; n'y touche pas.
- **`cahier/4`** : n'y écris rien ; le coordinateur y mettra R10 à R19 après la fusion du plan comptable.
- Un autre agent corrige en même temps le plan comptable (étapes 7 à 13) dans une autre copie : ne touche ni aux modules 11 à 18 de `PLAN-BASE`, ni aux tables de la comptabilité de `cahier/2` (écritures, exercices, journaux, FEC, crédits de TVA). Si un point des règles G les touche, note-le dans ton rapport sans le faire.

## Ce que tu rends

`/tmp/claude-0/s/776445562285/scratchpad/correction-7/rapport.md` :
1. Partie A, point par point : ce qui a changé (fichier et ligne), le test, la mutation tuée.
2. Partie B, point par point de `corrections.md` : fait, laissé (et pourquoi), ou écran à faire accepter.
3. Les écrans à faire accepter par l'éditeur, chacun en une phrase simple.
4. Les questions qui restent, chacune avec ta proposition, en langage simple.
5. Les sorties des contrôles (build, base, `run-all.sh`).

Rends compte en français clair et simple. Pas de commit, pas de push.
