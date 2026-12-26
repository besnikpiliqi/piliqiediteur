# Consignes de dessin des lots W20 (écrans manquants de la maquette cliquable)

La maquette cliquable relie les écrans dessinés entre eux. Quand l'écran qu'ouvre un bouton n'est dessiné nulle part, le bouton affiche « Cet écran n'est pas encore dessiné ». L'éditeur veut que tous ces écrans existent. Ton lot dessine une liste de ces écrans, chacun sur une page nouvelle.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`. Les règles sont dans `/home/user/piliqiediteur/.claude/rules/`, en lecture seule.

## Interdits

- Aucun `git` qui écrit (ni add, ni commit, ni push, ni checkout, ni stash, ni restore, ni reset) ; `git status`, `git diff`, `git log`, `git show` sont permis.
- Ne touche ni à `CLAUDE.md`, ni à `.claude/`, ni à rien sous `/home/user/piliqiediteur`, ni à `EC/donnees-fixes-des-images.md`, ni à `m01.js`, ni à aucune page qui existe déjà (une page de départ se recopie, elle ne change jamais), ni à aucun `index.html` (les galeries, l'appelant les fait), ni aux fichiers d'un autre lot.
- Tu crées seulement : les pages nouvelles de ton lot et leurs images, dans le dossier donné pour chacune ; `EC/images-module-1d/LISEZMOI-ECH-<lot>.md` ; `W/lots/<lot>-liens.json` ; les fichiers de travail que tu veux dans `W/travail/<lot>/`.
- Ne supprime aucun fichier. Python toujours avec `python3 -I`. Tu ne vas sur aucun site et tu n'envoies rien nulle part.

## Ce qui guide le dessin (décisions de l'éditeur)

- Le zéro erreur vaut pour le code, pas pour la maquette : le code prend des images l'aspect des écrans (disposition, éléments, gestes) et des règles tout le reste. Quand une image et une règle diffèrent, la règle l'emporte.
- Un élément qu'aucune règle ne demande ne se dessine pas et ne s'invente jamais. Sur un même écran, les données d'exemple restent justes entre elles (nom du compte de l'en-tête, société, établissement, montants, dates) ; d'une page à l'autre, elles n'ont pas à s'accorder.
- Tout en français, vocabulaire de PILIQI (« établissement », jamais « magasin »). Une erreur métier s'affiche en alerte claire, jamais en erreur technique.
- Quand la règle permet un geste au compte de la page, son bouton reste dans la page, même si l'écran qu'il ouvre n'est pas encore dessiné : ne le retire jamais.
- Un nom de page qui contient « -apres » sans en être la fin n'est pas une page d'après.
- La maquette doit paraître un vrai logiciel : aucune marque de travail à l'écran (ni pointillés, ni étiquette « Ajout », ni « Correction proposée ») hors de la bande `<aside class="annotation">`.

## Ton fichier de lot

`W/lots/<lot>.json`, liste `ecrans`. Pour chaque écran :
- `id`, `ecran` : ce que l'écran doit montrer (description courte faite en reliant la maquette) ;
- `page_nouvelle` et `dossier` : le nom (sans `.html`) et le dossier sous EC de la page à créer. Ne les change pas ;
- `depart` : la page où est le bouton (`page`, `chemin` sous EC), son compte (`compte`), le libellé du bouton (`libelle`), sa zone (`menu`, `contenu`, `entete`, `fenetre`) ;
- `raison` : pourquoi l'écran manque, souvent avec la règle qui le dit ;
- `modeles_vus_par_un_autre_compte` : pour une entrée de menu, des pages (`partie:page`) qui montrent cet écran pour un autre compte ; la page est `EC/images-module-<partie>/<page>.html`, ou `EC/images-module-1d/images-module-<partie>-<page>.html` si la première n'existe pas ;
- `autres_boutons` : d'autres boutons qui mènent au même écran (pour comprendre ; tu ne les changes pas).

## Les quatre sortes d'écrans

1. **Fenêtre** (le bouton ouvre une fenêtre : « Nouveau fil », « Modifier », « Supprimer », « Corriger », une confirmation) : recopie la page de départ et ouvre par-dessus la fenêtre, dans la forme des fenêtres déjà dessinées dans la même partie (cherche avec `grep -l 'class="voile' EC/<dossier>/*.html`, ou prends celle de `EC/images-module-10/N10.1-noter-une-ca3-tva-due.html`). Le fond reste la page de départ. Une confirmation a « Annuler » et le bouton du geste ; un geste qui le demande par une règle a le code à 6 chiffres.
2. **Page après le geste** (le bouton enregistre, valide, envoie, affecte, relance) : recopie la page de départ et montre l'état d'après, comme le dit la règle : ligne passée dans son nouvel état, bandeau de réussite court, compteur changé. Rien d'autre ne change.
3. **Page d'un menu pour ce compte** (« … vu par … », « … lu par … ») : garde l'en-tête et le menu de la page de départ (c'est le compte qui regarde), allume l'entrée du menu cliquée et éteins l'ancienne, et remplace le contenu principal (`main`) par celui de l'écran, pris d'un modèle de `modeles_vus_par_un_autre_compte` s'il y en a un, sinon dessiné d'après la règle. Adapte ce contenu au compte et à sa société : ses droits (règles `comptes-et-equipe.md`, `equipe-du-cabinet.md`, `cabinets.md`, `abonnements-formules.md`), son nom, la société et les établissements de l'en-tête. Un compte en lecture seule n'a aucun bouton d'écriture.
4. **Aperçu ou lecture** (« Aperçu », « Voir la pièce », « Lire la lettre », un PDF) : une fenêtre de lecture par-dessus la page de départ, comme les aperçus déjà dessinés (cherche « aperçu » ou « visionneuse » dans la partie) ; le document se dessine en HTML dans la fenêtre, avec ses mentions obligatoires quand une règle les donne.

Pour savoir quoi montrer : lis la `raison`, puis cherche dans les règles le geste et l'écran (`grep -n` sur un mot du libellé ou de la description dans `/home/user/piliqiediteur/.claude/rules/*.md`) et lis chaque puce trouvée en entier. Lis aussi la page de départ et, s'il y en a, les pages voisines de la même partie qui montrent un écran du même sujet.

## Construire une page nouvelle

1. Recopie la page de départ (`EC/<depart.chemin>`) en `EC/<dossier>/<page_nouvelle>.html`, avec un script Python qui lit et écrit les fichiers (les pages sont longues : ne les recopie jamais à la main).
2. Change le `<title>` : « <titre court de l'écran> · PILIQI ».
3. Fais les changements de l'écran par des remplacements précis, chacun visant un seul endroit, hors de `<aside class="annotation">`. Recopie les classes et le CSS déjà présents dans la page ; une règle CSS qui manque (fenêtre, lecture) se recopie d'une page de la maquette qui l'a, avant `</style>`.
4. Enlève de l'écran toute marque de travail héritée de la page de départ : les classes `ajout`, `ajout-col`, `ajout-ligne`, `correction`, `correction--*` et leur `data-etiquette` sur ce que ta page garde (l'élément reste, seule la marque part).
5. **Bande** : dans `<aside class="annotation">`, vide la liste et écris d'abord `<li><b class="marque marque--nouveau">Nouvel écran</b> · <titre> : <ce qu'il montre, en une phrase> (<fichier de règle> l. <n>).</li>`, puis une ligne `<li><b>Ajout</b> · …</li>` par élément montré qui vient d'une règle, avec sa citation. Si la page n'a pas la règle CSS `.marque{…}` ou `.marque--nouveau{…}`, recopie-les avant `</style>` :
   - `.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}`
   - `.marque--nouveau{color:var(--m1-accent-texte)}`
6. Une page trop haute à 390 px (alerte « TROP HAUTE ») reçoit, juste avant `</head>`, `<style>@media (max-width:640px){main.main{max-height:7000px;overflow:hidden}}</style>`, puis se recapture.

## Les boutons de tes pages : aucun nouvel écran manquant

Chaque bouton ou lien que tu ajoutes ou changes doit mener quelque part. Écris-le dans `W/lots/<lot>-liens.json`, un tableau d'objets `{"page": "<page_nouvelle>", "libelle": "<texte visible exact du bouton, ou son aria-label>", "cible": …}`, où `cible` vaut :
- `"depart"` : retour à la page de départ (« Annuler », « Fermer », « × », fond d'une fenêtre, « Retour ») ;
- `"<partie>:<page>"` : une page qui existe déjà dans la maquette (vérifie le fichier) ou une page nouvelle de ton lot (par exemple la page d'après d'une fenêtre) ;
- `"affichage"` : un geste qui ne change que l'affichage (onglet, filtre, case, liste déroulante, champ).
Les boutons recopiés tels quels de la page de départ ne s'écrivent pas : ils gardent leur lien.

Le bouton principal d'une fenêtre (« Créer », « Enregistrer », « Envoyer », « Confirmer », « Supprimer ») mène à la page d'après. Si elle n'existe nulle part, dessine-la aussi dans ton lot, nommée `<page_nouvelle>-apres` dans le même dossier (sorte 2), avec ses quatre images, et donne-la comme cible. Une page `-apres` n'a elle-même aucun bouton nouveau sans cible. Ainsi ton lot ne laisse aucun écran manquant derrière lui.

## Captures et LISEZMOI

- Quatre images par page nouvelle (clair et sombre, 1 280 et 390 px), depuis EC, 12 noms au plus par appel, un appel par dossier :
  `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`
- Le rapport `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json` ne doit garder aucune alerte qui contient « contraste » pour une page de ton lot. Une alerte « contraste » se corrige dans le `<style>` de la page (même famille de couleur, plus foncée en clair, plus claire en sombre), puis recapture. Si une capture échoue sans raison claire, relance-la une fois.
- Regarde au moins une capture 1 280 clair de chaque sorte d'écran de ton lot (outil Read sur le `.webp`) et corrige ce qui est cassé.
- LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-<lot>.md`, un court texte, puis un tableau dont l'en-tête est exactement `| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |`, une ligne par page nouvelle (pages `-apres` comprises, avec l'id de leur écran). « Titre » est le titre de la galerie, court (« Messages · nouveau fil »). « Sorte » vaut `fenêtre`, `après`, `menu` ou `aperçu`.

## Ordre de travail

1. Lis ces consignes et ton fichier de lot en entier.
2. Pour chaque écran, dans l'ordre du fichier : règles, page de départ, modèle ; puis la page nouvelle (et sa page `-apres` s'il le faut) ; ses liens dans `<lot>-liens.json`.
3. Captures, par paquets de 12 au plus.
4. LISEZMOI.
5. Porte : `flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-w20.py <lot>`. Elle doit dire « 0 problème ». Corrige et relance jusque-là.

Un écran que les règles interdisent (le compte n'a pas le droit d'ouvrir cet écran) se dessine comme le refus que dit la règle (page « Page introuvable. » ou alerte de refus), pas comme l'écran. Un écran qu'aucune règle ne permet de dessiner sans inventer : dessine le plus simple que dit sa description, et dis-le dans le compte rendu.

## Ton compte rendu

Court, en français : le résultat de la porte ; le nombre de pages créées (dont `-apres`) ; les écrans dessinés comme un refus, ou au plus simple faute de règle, et pourquoi ; ce que tu n'as pas pu faire.
