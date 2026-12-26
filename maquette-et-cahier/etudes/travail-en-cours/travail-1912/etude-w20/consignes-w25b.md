# Lot W25b : « Veille et mises à jour » vue par l'expert-comptable déclaré

Tu travailles seul, sans commit. Lis d'abord, en entier :
- `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` (interdits, sortes d'écrans, liens, captures, LISEZMOI, porte), avec le lot `W25b` ;
- ton fichier de lot `W/lots/W25b.json` (1 écran, sorte 3 : « page d'un menu pour ce compte ») ;
- la page de départ `EC/images-module-14/E14.1-charges-expert-comptable.html` et sa capture claire 1280 : son en-tête et son menu sont ceux du compte qui regarde (Jean P., expert-comptable déclaré, dans l'espace de la société) ;
- le modèle `EC/images-module-03/N3.9-veille-et-mises-a-jour.html` (la même page vue par le propriétaire d'une société), sa bande et sa capture claire 1280, ainsi que ses deux voisines `N3.9-veille-et-mises-a-jour-sans-version-a-venir.html` et `N3.9-veille-et-mises-a-jour-loi-retroactive.html` ;
- chaque règle que cite la bande du modèle, ligne par ligne, et `/home/user/piliqiediteur/.claude/rules/ecrans.md` l. 90 (lecture seule : tu ne touches jamais à rien sous `/home/user/piliqiediteur`).

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`.

## La page

`EC/images-module-03/N3.9-veille-et-mises-a-jour-vue-expert-comptable-declare.html` : recopie la page de départ (script Python), garde son en-tête et son menu, allume le pied « Règles fiscales 2027.4 · Veille et mises à jour » (l'entrée de la page ouverte), éteins l'entrée qui était allumée, et remplace le contenu principal (`main`) par celui du modèle, adapté au compte : mêmes blocs, même ordre, mêmes textes et nombres sur les règles fiscales (ce sont celles de PILIQI, les mêmes pour tous) ; aucun bouton d'écriture ni réglage que les règles ne donnent pas à l'expert-comptable déclaré (s'il y en a un dans le modèle, cherche la règle ; s'il n'est donné qu'au propriétaire, ne le montre pas). Change le `<title>` (« Veille et mises à jour · expert-comptable déclaré · PILIQI »). Aucune marque de travail à l'écran, aucune citation de règle dans les textes de l'écran (seulement dans la bande). Le mot « magasin » ne s'écrit jamais.

## Liens, captures, porte, compte rendu

- `W/lots/W25b-liens.json` : chaque bouton nouveau du contenu (onglets, filtres, dépliants : `"affichage"` ; un lien vers une page existante : `"<partie>:<page>"`, vérifie le fichier ; sinon, ne l'ajoute pas). Les entrées du menu et de l'en-tête recopiées de la page de départ ne s'écrivent pas.
- Captures : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W25b images-module-03 N3.9-veille-et-mises-a-jour-vue-expert-comptable-declare` ; aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». Regarde la capture claire 1280, côte à côte avec celle du modèle.
- LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-W25b.md`.
- Porte : `flock W/verif/porte.lock python3 -I W/verif/porte-w20.py W25b`, jusqu'à « 0 problème ».
- Liste des fichiers créés (chemins relatifs à `EC`) dans `W/travail/W25b-a-commiter.txt`.
- Compte rendu court, en français : résultat de la porte, ce que tu as retiré du modèle et pourquoi, ce que tu n'as pas pu faire.
