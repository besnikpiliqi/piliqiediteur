# Lot W22b : ordre des étapes de la clôture d'un dossier, et la révision « Sans objet »

Tu travailles seul, sans commit. Lis d'abord, en entier :
- `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, sa façon de construire une page nouvelle, ses liens, ses captures, son LISEZMOI et sa porte valent ici, avec le lot `W22b` (fichier `W/lots/W22b.json`, liens `W/lots/W22b-liens.json`, LISEZMOI `EC/images-module-1d/LISEZMOI-ECH-W22b.md`, captures `ECH-W22b`) ;
- `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w21.md`, partie B et « Captures, porte, compte rendu » : la façon de corriger en place une page existante (copie d'abord dans `W/travail/W22b/avant/`, remplacements précis par un script Python, recapture des quatre images, ligne `<li><b>Corrigé le 21/12/2026</b> · … (<fichier> l. <n>).</li>` en tête de la bande) ;
- les règles `/home/user/piliqiediteur/.claude/rules/production-comptable-du-cabinet.md` l. 36 et `/home/user/piliqiediteur/.claude/rules/methodes-du-cabinet.md` l. 49 à 54 (lecture seule : tu ne touches jamais à `/home/user/piliqiediteur`) ;
- la question QW22-8 de `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/etudes/etude-w22/questions.md` (option a appliquée).

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`.

## Ce qui est faux aujourd'hui

Les pages `EC/images-module-17/N17.1-cloture-*.html` montrent la clôture d'un exercice en six étapes : 1 Contrôles bloquants, 2 Rapprochements et lettrages, 3 Inventaire et extournes, **4 Révision visée, 5 Comptes arrêtés**, 6 Clôture définitive. La règle dit l'inverse : les comptes s'arrêtent d'abord, le signataire vise ensuite la révision au niveau 3, et l'arrêté des comptes n'attend jamais la révision. La clôture définitive attend la révision visée au niveau 3 seulement quand la lettre de mission signée du dossier prévoit la présentation des comptes (« La clôture attend la révision visée au niveau 3. ») ; ailleurs, la révision ne bloque rien.

## B. Pages corrigées en place (liste fermée)

Les onze pages `EC/images-module-17/N17.1-cloture-*.html` (étapes 1 à 6, exercice-clos, lien-termine, role-refuse, sans-signataire, societe-suspendue). Garde leurs noms de fichiers : les autres pages y renvoient.

1. Dans le pas à pas de chaque page, l'ordre devient : 1 Contrôles bloquants, 2 Rapprochements et lettrages, 3 Inventaire et extournes, **4 Comptes arrêtés, 5 Révision visée**, 6 Clôture définitive. Chaque pastille d'étape qui est un lien garde sa cible (la page de son étape) ; l'état de chaque pastille (« Fait », « En cours », rien) suit le nouvel ordre.
2. `N17.1-cloture-etape-5-comptes-arretes.html` devient l'étape 4 en cours : étapes 1 à 3 « Fait », 5 et 6 pas encore ; son bloc s'intitule « 4 · Comptes arrêtés » ; retire toute condition qui ferait attendre l'arrêté des comptes sur la révision ; « Étape précédente » mène à l'étape 3, « Étape suivante » à `N17.1-cloture-etape-4-revision-visee.html`.
3. `N17.1-cloture-etape-4-revision-visee.html` devient l'étape 5 en cours : étapes 1 à 4 « Fait » (dont « Comptes arrêtés ») ; son bloc s'intitule « 5 · Révision visée » ; il dit, en une phrase courte, que la clôture attend la révision visée au niveau 3 parce que la lettre de mission signée du dossier prévoit la présentation des comptes ; « Étape précédente » mène à `N17.1-cloture-etape-5-comptes-arretes.html`, « Étape suivante » à l'étape 6. Le reste de son contenu (cycles visés, feuille à revoir, « Viser au niveau 3 ») ne change pas.
4. `N17.1-cloture-etape-3-inventaire-et-extournes.html` : « Étape suivante » mène à `N17.1-cloture-etape-5-comptes-arretes.html`. `N17.1-cloture-etape-6-cloture-definitive.html` : « Étape précédente » mène à `N17.1-cloture-etape-4-revision-visee.html`, et toute liste de conditions de la clôture qu'elle porte suit l'ordre de la règle.
5. Lis aussi `N17.15-fenetre-viser-la-revision-niveau-3*.html` et `N17.3-attestation-refusee.html` : corrige seulement une phrase qui contredirait la règle (révision avant l'arrêté des comptes, arrêté qui attendrait la révision). Si rien ne la contredit, n'y touche pas et dis-le.
6. Cherche enfin, avec `timeout 60 grep -l`, toute autre page de `EC/images-module-*` qui montre ce pas à pas de clôture (« Révision visée » avec « Comptes arrêtés » et « Clôture définitive ») et traite-la de même ; donne la liste dans le compte rendu.

## A. Une page nouvelle

`EC/images-module-17/N17.1-cloture-etape-5-revision-sans-objet.html` : l'étape 5 de la clôture d'un dossier dont la lettre de mission signée ne prévoit pas la présentation des comptes (par exemple une mission de tenue et de déclarations). Prends ce dossier dans `EC/donnees-fixes-des-images.md` ; s'il n'y en a pas, choisis un dossier du cabinet Exemple et ajoute ce fait à la fin de ce fichier, sous un titre « W22b · mission sans présentation » (ajout seul, jamais de changement). Pas à pas : étapes 1 à 4 « Fait », 5 « Sans objet », 6 à faire. Le bloc « 5 · Révision visée » dit : « Sans objet : la lettre de mission signée de ce dossier ne prévoit pas la présentation des comptes ; la clôture n'attend pas la révision. » et garde un lien « Ouvrir la révision » vers `R17.2-revision-cycles-et-visas.html` (la révision reste possible). « Étape suivante » mène à l'étape 6. Bande : première ligne « Nouvel écran », puis ce qui se montre, avec `methodes-du-cabinet.md l. 54` et `production-comptable-du-cabinet.md l. 36`.

Fichier du lot `W/lots/W22b.json` au format exact de `W/lots/W22.json` : une entrée `W22b-1`, page nouvelle ci-dessus, départ `N17.1-cloture-etape-5-comptes-arretes` (son « Étape suivante » pour ce dossier) ou une autre page existante d'où l'on y arrive vraiment ; `raison` : `methodes-du-cabinet.md l. 54`.

## Captures, porte, compte rendu

- Captures : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W22b images-module-17 <noms sans .html…>` pour chaque page changée ou créée ; relis à l'œil la capture claire 1280 des étapes 4 et 5 et de la page nouvelle.
- Porte : `flock W/verif/porte.lock python3 -I W/verif/porte-w20.py W22b`. Les problèmes « page de départ changée » qui viennent seulement d'une page B de la liste ci-dessus sont attendus : dis-les dans le compte rendu ; tout autre problème se corrige.
- Liste des fichiers créés ou changés (chemins relatifs à `EC`) dans `W/travail/w22b-a-commiter.txt`.
- Compte rendu court, en français : pages corrigées, page créée, porte, ce que tu n'as pas pu faire.
