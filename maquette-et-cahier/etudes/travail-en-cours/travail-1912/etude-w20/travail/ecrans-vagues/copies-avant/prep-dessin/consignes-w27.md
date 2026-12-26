# Lot W27 : réduit à W27i, l'e-reporting par journée

L'éditeur a retiré l'option « Caisse » (commit e1a783f2, 22/12) : la caisse reste comprise dans le forfait de tout établissement d'une société « Entreprise » (`W/travail/W27/ANNULE.md`). Les sous-lots W27a à W27h sont retirés : `lots/W27a.json` à `lots/W27h.json` n'ont plus ni écran ni page à corriger, et portent la raison dans leur champ `retire`. Leur contenu d'avant est gardé dans `W/travail/W27/retires/`. Ne dessine rien de la caisse en option, ni prix, ni case, ni page « sans caisse ». Un cabinet d'expertise comptable, qui n'a pas de caisse, relève du lot W28 (`W/consignes-w28.md`).

Il reste un lot, **W27i**. Tu travailles seul, sans commit. Lis d'abord, en entier :
- `W/consignes-w20.md` (interdits, sortes d'écrans, liens, captures, LISEZMOI) ;
- `W/lots/W27i.json` : `pages_a_corriger` (chemin exact, ce qui change, texte qui doit disparaître et texte qui doit apparaître, variantes `figees`) et `exclus` (variante figée qui ne se touche pas) ;
- les deux règles du lot telles qu'elles seront : `W/travail/W27/archi/regles-apres/facture-electronique.md` l. 100 et `W/travail/W27/archi/regles-apres/caisse-et-clotures.md` l. 52 (règles au commit e1a783f2 avec les changements de `W/travail/W27/propositions-regles.md`) ;
- chaque page à corriger, avec sa capture claire 1280.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`.

## Lot W27i · e-reporting par journée

- Ce qui change : l'e-reporting des ventes aux particuliers se déclare par journée, d'après les ventes à leur date, et les paiements par jour d'encaissement ; la clôture du jour le recoupe, elle n'en est pas la source.
- 22 pages (échéancier, « Impôts et taxes », fenêtres « Noter un dépôt », et leurs copies 1d) : « Transmis automatiquement par la plateforme agréée à partir des Z de caisse » devient « … à partir des ventes de chaque journée ».
- R17.1 (TVA trimestrielle) : « à partir des tickets Z de caisse » devient « à partir des ventes de chaque journée ».
- SP3 (site public, facture électronique) : « ventes aux particuliers à chaque clôture du jour » devient « ventes aux particuliers de chaque journée ».
- Rien d'autre ne change sur ces pages : ni date, ni montant, ni état.
- La page d'origine `images-module-03/E3.12-declarations-cabinet-exercice-2026.html` est une variante figée (son texte diffère de sa copie 1d) : ne la touche pas.

## Ce qui vaut pour le lot

- **Pages vivantes.** Une page à corriger est donnée par son chemin exact : corrige ce fichier-là. Les variantes listées dans `figees` et dans `exclus` ne se touchent pas.
- **Copie avant.** Juste avant de modifier une page, copie-la telle quelle (script Python, octet pour octet) dans `W/travail/W27/avant/W27i/<chemin avec / remplacé par __>` (exemple : `W/travail/W27/avant/W27i/images-module-17__R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union.html`). Sans cette copie, la porte compte la page comme non dessinée.
- **Bandes.** Chaque page corrigée ajoute à sa bande `<aside class="annotation">` une ligne « Changé » qui cite `facture-electronique.md l. 100` ou `caisse-et-clotures.md l. 52` (numéros de `regles-apres`). Ne recopie jamais une citation déjà dans une bande. Aucune citation de règle ni de question hors de la bande.
- **Vocabulaire.** Jamais « magasin ».

## Captures, porte, compte rendu

- Captures, par appel 12 noms au plus et par dossier : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W27i <dossier> <noms sans .html…>` ; aucune alerte « contraste », « TROP HAUTE » ni « texte coupé » ne doit rester pour tes pages.
- LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-W27i.md`, en-tête `| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |`, une ligne par page corrigée.
- Porte : `flock W/verif/porte.lock python3 -I W/verif/porte-lot-w27.py` ; sortie `W/travail/W27/o-porte-lot-w27.txt`. Avant le dessin, elle ne compte que les pages à dessiner ; ton lot est fait quand aucune ligne n'y reste (consignes, pages corrigées, écrans). Les lots retirés s'y lisent à part, hors du total.
- Liste des fichiers créés ou changés (chemins relatifs à `EC`) dans `W/travail/W27/W27i-a-commiter.txt`.
- Compte rendu court, en français : résultat de la porte, pages corrigées, ce que tu n'as pas pu faire et pourquoi.
