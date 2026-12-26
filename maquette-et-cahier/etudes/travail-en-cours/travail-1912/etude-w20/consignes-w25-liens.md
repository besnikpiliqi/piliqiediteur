# Lot W25, boutons restants : proposer un lien pour chaque bouton pas encore relié de la maquette cliquable

Tu travailles seul, en lecture seule sur la maquette : tu n'écris qu'un seul fichier, ta liste de propositions. Aucune commande git qui écrit ; ne touche à rien sous `/home/user/piliqiediteur` (lecture seule) ; ne modifie aucune page, aucun `decisions.json`, aucun `w20.json`. Python toujours avec `python3 -I`. Tu ne vas sur aucun site et tu n'envoies rien nulle part.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`.

## Ce qu'est la maquette cliquable

Des milliers de pages HTML (une page = un écran, ou un écran avec une fenêtre ouverte par-dessus, ou l'état d'après un geste), rangées par partie. Chaque bouton, lien ou entrée de menu d'une page mène à une autre page dessinée, ou ne fait que changer l'affichage. Ton groupe de boutons n'a encore aucune destination : tu proposes la sienne.

## Tes entrées

- Ta liste : `W/travail/W25/reste-<GROUPE>.json`. Chaque élément : `partie`, `page` (nom sans `.html`), `i` (rang du bouton dans la page), `libelle` (texte visible), `zone` (`menu`, `entete`, `contenu`, `fenetre`), `action` (`hors` : pas encore relié ; `a_dessiner` : on croyait l'écran manquant), `cible_hors` et `candidats_hors` (ce que le moteur avait proposé, souvent refusé parce que c'est une page d'un autre côté), `motif` (pourquoi il reste), `compte` (le compte qui regarde la page), `ecran`, `aria`.
- Toutes les pages et leur compte : `W/travail/W25/pages-et-comptes.tsv` (partie, page, compte, titre). Cherche-y avec `grep`.
- Les pages elles-mêmes : `EC/images-module-<partie>/<page>.html`, ou `EC/images-module-1d/images-module-<partie>-<page>.html` si la première n'existe pas (pour la partie `roles`, cherche le nom de la page avec `find EC -name '<page>.html'`). Lis la page autour du bouton pour comprendre ce qu'il fait ; la bande `<aside class="annotation">` dit ce que montre l'écran et ses règles.
- Les règles de l'éditeur : `/home/user/piliqiediteur/.claude/rules/*.md` (cherche avec `grep -n`), quand il faut savoir si ce compte a le droit de faire le geste et ce que le geste montre.

## Ce que tu proposes pour chaque bouton

Une décision parmi :
- `"page"` avec `"cible"` : une page de la MÊME partie qui montre ce que fait le bouton (la fenêtre qu'il ouvre, l'écran où il mène, l'état d'après le geste) ;
- `"hors"` avec `"cible_hors": "NN:page"` : la même chose, dans une AUTRE partie (`NN` comme dans la colonne partie de `pages-et-comptes.tsv`) ;
- `"affichage"` : le geste ne change que l'affichage de la page (onglet, filtre, tri, case à cocher, champ, liste déroulante, dépliant, mois choisi, pagination, copie dans le presse-papiers) ;
- `"sans_effet"` : le bouton ne mène à aucun écran de PILIQI (site extérieur, comme Stripe ou un service de l'État), ou le compte n'a pas le droit de faire ce geste et la page le montre refusé ;
- `"a_dessiner"` avec `"ecran"` (une phrase : ce que l'écran doit montrer) : aucune page de toute la maquette ne montre ce que fait ce bouton, pour ce compte ou un compte du même côté ;
- `"laisser"` : tu ne sais pas, dis pourquoi.

Comment choisir la cible, dans cet ordre :
1. une page du même compte (même personne, même société ou même cabinet) qui montre ce que fait le bouton ;
2. sinon, une page d'un autre compte du MÊME côté qui montre le même écran (« au plus proche » : ajoute `"au_plus_proche": true`) ;
3. jamais une page de l'autre côté : un compte d'un cabinet d'expertise comptable (propriétaire du cabinet, membres du cabinet, et l'expert-comptable déclaré d'une société) ne mène jamais à une page vue par un compte d'une société (propriétaire, administrateur, responsable, vendeur, observateur), ni l'inverse ;
4. une entrée de menu ou d'en-tête mène seulement à une page du même compte, ou d'un compte de la même sorte (un propriétaire de société vers un autre propriétaire de société, un expert-comptable déclaré vers un autre) ; sinon `a_dessiner`.

Ne propose jamais un lien vers la page elle-même (c'est `affichage`). Un même libellé sur des pages jumelles d'un même compte a en général la même cible : sois cohérent.

## Ta sortie

Un fichier JSON, `W/travail/W25/propositions-<GROUPE>.json` : un tableau, un objet par élément de ta liste, sans en oublier ni en ajouter :
`{"partie": "...", "page": "...", "index": <i>, "libelle": "<libellé exact de ta liste>", "decision": "...", "cible" | "cible_hors": "...", "au_plus_proche": true|false, "ecran": "..." (a_dessiner), "raison": "<une phrase en français : ce que fait le bouton et pourquoi cette cible ; cite le fichier de règle et sa ligne quand une règle décide>"}`.

Contrôle-le, et corrige jusqu'à « 0 fautes » :
`cd W/travail/W25 && python3 -I controle-propositions.py propositions-<GROUPE>.json`
Le contrôle refuse un lien interdit (règles 3 et 4), une cible qui n'existe pas, un libellé faux. Un refus pour un lien interdit veut dire : cherche une autre cible du bon côté, sinon `a_dessiner`.

## Ton compte rendu

Court, en français : nombre de propositions par décision ; la liste des `a_dessiner` (page, libellé, écran) ; les `laisser` et pourquoi ; le résultat du contrôle.
