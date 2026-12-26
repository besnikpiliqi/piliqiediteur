# Lot W22 : écrans des méthodes du cabinet

Lis d'abord en entier :
- `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, sa façon de construire une page nouvelle, ses liens, ses captures, son LISEZMOI et sa porte valent ici, avec le lot `W22` (fichier `W/lots/W22.json`, liens `W/lots/W22-liens.json`, LISEZMOI `EC/images-module-1d/LISEZMOI-ECH-W22.md`, captures `ECH-W22`) ;
- `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w21.md`, partie B et « Captures, porte, compte rendu » : la façon de corriger en place une page existante (copie d'abord dans `W/travail/W22/avant/`, remplacements précis par un script Python, recapture des quatre images, ligne `<li><b>Corrigé le 20/12/2026</b> · … (<fichier> l. <n>).</li>` en tête de la bande) ;
- `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/etudes/etude-w22/ecrans-a-dessiner.md` : la liste des écrans, leur contenu, leurs états et leurs gestes. C'est la source de ce lot ; suis-la à la lettre, avec les deux changements ci-dessous ;
- `/home/user/piliqiediteur/.claude/rules/methodes-du-cabinet.md` en entier, et `equipe-du-cabinet.md` l. 25 à 30 et l. 52 (lecture seule : tu ne modifies rien dans `/home/user/piliqiediteur`).

Les écrans suivent l'option a de chaque question de `etudes/etude-w22/questions.md`. Pour QW22-2, l'option a est désormais celle écrite dans `ecrans-a-dessiner.md`, écrans 3, 4, 11 et 12 : le chef de mission et le signataire règlent eux-mêmes les règles de leur dossier, sans proposition au propriétaire.

Deux changements à `ecrans-a-dessiner.md` :
1. L'écran 20 ne s'appelle pas `E17.3-revision-vue-par-la-societe` (le préfixe E est réservé aux écrans d'origine) mais `N17.17-revision-vue-par-la-societe`, dans `images-module-17`.
2. Le mot « Selon » de chaque écran décrit les autres options : ne les dessine pas.

## 0. Fichier du lot

Avant de dessiner, écris `W/lots/W22.json` au format exact de `W/lots/W21.json` (lis-le) : une entrée par écran nouveau de `ecrans-a-dessiner.md` (ids `W22-1` à `W22-20`, dans l'ordre du fichier), avec `page_nouvelle`, `dossier`, et `depart` = la page existante d'où l'on y arrive (`N16.7-plan-standard-du-cabinet` pour les onglets 1, 3, 5 et 8, l'onglet de la même page pour ses fenêtres, `R16.4-banque-tenue-par-mon-cabinet` pour l'écran 11, la page « Écritures » du dossier 0427 que tu trouves dans `images-module-16` pour l'écran 10, `R17.2-revision-cycles-et-visas` pour 13 et 17, la feuille 13 pour ses fenêtres 14 à 16, `N17.1-cloture-etape-4-revision-visee` pour 18, `N17.6-lettre-de-mission-modele-et-rubriques` pour 19, la page « Mon cabinet » de la société que tu trouves dans `images-module-17` pour 20), son compte, son libellé et `menu` (« menu » ou « contenu ») ; `raison` cite `methodes-du-cabinet.md` et sa ligne. Les pages `-apres` ne sont pas des entrées du lot : elles se dessinent avec leur page.

## A. Pages nouvelles

Les 20 écrans nouveaux de `ecrans-a-dessiner.md`, avec l'aspect et les données fixes qu'il donne. Un état qui change la page (après un geste) a sa page `-apres` ; les autres états qu'il décrit (vide, refus) se montrent dans la même page quand c'est possible, sinon chacun a sa page au nom de l'état (comme dans la maquette). Chaque bouton a son lien dans `W22-liens.json` : vers la page qu'il ouvre, sinon `"affichage"` pour un geste qui ne change que l'affichage.

## B. Pages existantes corrigées en place (liste fermée)

Toutes dans `EC/`, chacune d'abord copiée dans `W/travail/W22/avant/`.
1. Les six écrans du tableau « Écrans existants à reprendre » de `ecrans-a-dessiner.md`, comme il le dit. Dans N16.7-plan-standard-du-cabinet, retire aussi l'annotation de la bande qui cite QW13-2. Dans R16.4, le lien « Créer une règle » vise `N16.12-fenetre-regle-du-dossier`. Dans N17.6, la référence « l. 61 » de la bande devient « l. 67 ».
2. Les autres pages `images-module-16/N16.7-*.html` qui portent l'entrée de menu « Plan standard » (fenêtres et pages `-apres` du plan standard et du modèle de la plaquette) : l'entrée de menu devient « Méthodes du cabinet », le titre de page « Plan standard du cabinet » devient « Méthodes du cabinet », et leur barre d'onglets prend les six onglets. Ne touche pas aux mentions « Plan standard du cabinet » qui nomment le plan d'un dossier dans d'autres pages (fiches du chef de mission, etc.).

## Captures, porte, compte rendu

- Captures des pages nouvelles (pages `-apres` comprises) et des pages B, quatre images chacune, par dossier, 12 noms au plus par appel. Aucune alerte « contraste ».
- Regarde au moins la capture 1 280 clair des écrans 1, 3, 5, 9, 13 et 20, et de R17.2 corrigé.
- LISEZMOI : une ligne par page nouvelle (pages `-apres` comprises), puis la liste « Pages corrigées en place ».
- Porte : `flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-w20.py W22`, jusqu'à « 0 problème » (les écarts attendus parce qu'une page B est aussi une page de départ se disent dans le compte rendu, comme au lot W21).
- Vérifie par un petit script, pour chaque page B, que le texte attendu est présent et qu'aucune marque de travail ne se voit à l'écran.
- Écris dans `W/travail/w22-a-commiter.txt` la liste de tous les fichiers créés ou changés dans `EC/` (html, webp, LISEZMOI), un chemin par ligne, relatif à `maquette-et-cahier/en-cours/`.
- Compte rendu court, en français : porte, pages créées, pages B corrigées, ce que tu n'as pas pu faire.

Interdits en plus de ceux de `consignes-w20.md` : aucun commit git ; rien dans `/home/user/piliqiediteur` ; aucune écriture dans une base de page de revue ; ne touche aucune page `E…` d'origine.
