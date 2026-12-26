# Lot W23c : deux pages d'essai, « Charges » et « TVA » du dossier dans l'espace du cabinet, au même écran que celui de la société

Lis d'abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-W23c`) et son aspect valent ici. Ce lot ne crée aucune page nouvelle : il corrige en place deux pages seulement, qui serviront d'exemple à l'éditeur avant que toutes les autres pages de ces onglets suivent.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`, `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`.

Ne touche à rien dans `EC/images-module-16/`, `EC/images-module-17/` hors de la page 2 ci-dessous, ni à aucune autre page de `EC/images-module-14/` que la page 1 (d'autres lots y dessinent). Ne fais aucun commit. Ne touche ni `.claude/`, ni `CLAUDE.md`, ni la maquette unique (lecture seule).

## Pourquoi

Décision de l'éditeur du 20/12/2026 : les pages « Charges » et « TVA » sont le même écran dans l'espace de la société et dans le dossier du cabinet, celui de la maquette unique ; seuls les gestes changent selon les droits de chacun. Les pages modernisées du cabinet s'en sont écartées. Il faut reprendre l'écran du modèle, et l'améliorer de tout ce que la page modernisée avait de plus (rôle dans le dossier, gestes du cabinet, états) et de ce que les règles y changent (« établissement », jamais « magasin »), sans rien perdre.

Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : `charges-et-tva.md` (l. 12 surtout, jusqu'au bout de la ligne), `declaration-de-tva.md` (l. 21 à 45), et la dernière ligne de `ecrans.md` (compteurs d'une liste). Cite « charges-et-tva.md l. 12 » ou « declaration-de-tva.md l. 22 ».

## Le modèle

Ouvre la démonstration dans le navigateur, en lecture seule, comme `/tmp/claude-0/s/776445562285/scratchpad/correction-4/sonde-p19-dos.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)`. Trouve dans le code de `piliqi-demo.html` les routes de l'onglet « Charges » et de l'onglet « TVA » d'un dossier (compte `claire`, `{ v: 'dos', d: '0633', t: … }`) et celles des pages « Charges » et « TVA » de l'espace de la société (compte du propriétaire d'une société). Enregistre une capture 1280 de la zone principale de chacune et son `outerHTML` : `W/travail/W23c/modele-charges-cabinet.png`, `modele-charges-societe.png`, `modele-tva-cabinet.png`, `modele-tva-societe.png` (et `.html`). Scripts dans `W/travail/W23c/`. Les pages de la société dessinées depuis le modèle (`EC/images-module-10/E10.1-charges-entete-et-tva-du-mois.html` et ses sœurs `E10.1-*`, les pages « TVA » de la société `EC/images-module-*/E*tva*`) montrent les mêmes écrans : sers-t'en pour les classes et l'allure.

## Page 1 : `EC/images-module-14/R14.2-charges-collaboratrice.html`

Garde à l'identique, octet pour octet, tout ce qui vient avant le contenu de l'onglet (barre du haut, menu, en-tête et onglets du dossier, ligne du rôle). Puis le contenu de l'onglet « Charges » du modèle, dans son ordre et son allure : les tuiles (« Charges validées en 2027 », « TVA récupérée », « À valider », « Renvoyées à la société »), les filtres « Période », « Vue », « Établissement » (jamais « Magasin ») et « Télécharger », les boutons « Ajouter une charge », « Types de charge », « Ajouter un type », la carte « Ce qui est déjà saisi » (une case par type et par mois, ses couleurs et sa légende), puis « Charges de novembre 2027 » avec les puces des mois et la liste des charges du mois et leurs gestes. Ajoute tout ce que la page modernisée avait de plus et que le modèle n'a pas (gestes de validation et de renvoi de la collaboratrice, ce que dit son rôle, mentions, états), à l'allure du modèle. Les charges, montants, types, états et noms sont ceux de la page ; ce que le modèle demande en plus (tuiles, cases du tableau des mois) se tire des chiffres de la page et du modèle du même dossier (0633 Lebrun Mobile dans la démonstration), pour tomber juste.

## Page 2 : `EC/images-module-17/R17.1-tva-a-preparer.html`

Même règle pour le haut de la page. Puis le contenu de la page « TVA » du modèle (de la société et de l'onglet « TVA » du dossier), dans son ordre et son allure, avec les gestes du cabinet que la page modernisée montre (préparer la CA3, l'envoyer pour accord…) et ses mentions, à l'allure du modèle. Chiffres : ceux de la page ; ceux qu'il faut ajouter se calculent pour tomber juste.

Ajoute à la fin de `EC/donnees-fixes-des-images.md` (ce fichier ne s'écrit qu'à la fin, jamais au milieu) une section « W23c · Charges et TVA du cabinet » qui liste chaque chiffre ajouté.

## Pour chaque page

- Copie d'abord la page et ses quatre images actuelles dans `W/travail/W23c/avant/`.
- Change la page par un script Python dans `W/travail/W23c/`.
- Garde son `<title>` et sa bande `<aside class="annotation">`. En tête de la bande, ajoute `<li><b>Corrigé le 20/12/2026</b> · même écran que la page de la société, celui de la maquette unique, avec tout ce que l'écran modernisé y avait ajouté ; seuls les gestes suivent les droits du rôle (<fichier> l. <n>).</li>` ; change seulement, dans les autres lignes, les mots qui décrivent l'ancienne disposition.
- Aucune marque de travail à l'écran.
- Recapture ses quatre images par `cap-lot.sh ECH-W23c <dossier> <nom>`. Aucune alerte « contraste ». À 390, rien ne déborde.
- Regarde toi-même la capture claire 1280 à côté de la capture du modèle : même disposition, même allure.

## Vérification

`W/travail/W23c/verifier.py` : pour chaque page, `<title>` et HTML avant le contenu de l'onglet identiques à la copie `avant/` (bande mise à part) ; tous les montants et numéros de la copie `avant/` encore présents ; aucun « magasin » ; aucune marque de travail hors de la bande ; images plus récentes que la page. Il doit finir sans problème.

## Compte rendu

Court, en français : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, chiffres ajoutés, résultat de `verifier.py`, ce que tu n'as pas pu faire.
