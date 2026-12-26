# Préparation du dessin de la vague A

État au moment de l'écriture :
- maquette au commit 9e5a6807, aucune page de la maquette changée ;
- règles au commit 84734c3d, lues seulement.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`
V = `W/travail/ecrans-vagues`
P29 = `W/travail/W29-proprietaire-vend`
EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`

Avant toute modification, chaque fichier existant de W changé ici a sa copie dans `V/copies-avant/prep-dessin/`.

## Porte avant le dessin (point 6)

`cd W && flock verif/porte.lock python3 -I verif/porte-lot-w29.py` donne le code 1, attendu à cause de F et G :

```
== A. Montants : 0 problème(s)
== B. Consignes justes avant le dessin : 0 problème(s)
== C. Pages corrigées : 0 problème(s) (pas encore dessiné)
== D. Liens et documents : 0 problème(s) (pas encore dessiné)
== E. Écrans : 0 problème(s) (pas encore dessiné)
== Reste à dessiner : 224 page(s) (pas encore dessiné)
== F. Reste à retirer (coordinateur) : 16 page(s)
== G. Reste à relier (maquette cliquable, après le dessin) : 93 lien(s)
TOTAL : 333 (dont 224 à dessiner, 16 à retirer et 93 à relier)
```

- `sha256sum verif/porte-lot-w29.py` : `c23c0350937422b58684922bd0a58df319045ab1f926815cd12f69b42c44e840`.
- Le fichier d'empreintes `V/empreintes-w29-avant-dessin.json` n'a pas bougé pendant ce lancement : `6cd38549…7ffbc8` avant et après.
- Il n'existe ni `P29/avant` ni `W/travail/W27/avant` : aucune page ne compte comme dessinée.

## Point 1 : les trois défauts de `verification-1.md`

**a) Les deux pages N13.5 passent en vague B.** Il s'agit de `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html` et de `…-commence-sans-la-complete.html`.
- Raison donnée : « touchée par la carte ; touchée par W30 lot 1 ».
- Changés : `recouvrements.tsv`, `recouvrements.md` (529 pages : A 170, B 190, C 169 ; carte `162|0|132|30` ; W30 lot 1 `140|0|129|11`) et la liste de `vague-a.md`, régénéré par `vague-a-outils/ecrire_vague_a.py`.
- Q4 de `questions.md` est mis à jour : 93 pages (A 77, B 283, C 169).
- Relancer `outils/recouvrements.py` remettrait ces deux pages en C, par `vue_cabinet()` l. 137 à 138. Le tableau a donc été corrigé à la main (décision de Claude, option recommandée).

**b) La porte dit 162.** La docstring de `verif/porte-lot-w29.py` dit « W29 : 162 pages vivantes, 48 variantes, 29 figées », comme `ATTENDU_W29 = (162, 48, 29)`.

**c) Q27 et section D de la porte.**
- La liste DOCS de la porte compte neuf documents : `images-module-2/TEXTES.md`, les LISEZMOI des modules 1, 1b, 2, 06 et 22, `MODULE-1.md`, `images-remises-p1-p2/LISEZMOI.md` et `images-remises-p1-p2/remise.json`.
- La section D refuse un document absent, un JSON illisible, une page retirée encore nommée, et un document qui décrit encore la case (« … moi-même ici »). C'est un renforcement, jamais un affaiblissement.
- `remise.json` n'est lu par aucun outil ; c'est `scratchpad/rm/fin.py` qui l'écrit. Il garde sa forme : `json.dumps(ensure_ascii=False, indent=1)`, mêmes champs.
- Q27 est récrite (décision de Claude, option recommandée).
- Les consignes exactes sont dans `V/documents-a-mettre-a-jour.md` : 108 changements, chacun présent une seule fois dans son document. L'outil `vague-a-outils/documents_a_jour.py` les applique (`--appliquer`, pour le coordinateur, après les retraits).
- Preuve : `documents_a_jour.py --essai` applique les 108 changements sur des copies, puis lance la porte superposée avec les pages retirées absentes. Résultat : « D. Liens et documents : 0 problème(s) », plus aucune mention « moi-même ici », comptes de `TEXTES.md` justes, `remise.json` relu à 40 écrans.
- L'essai de la porte, `vague-a-outils/essai/essai_porte.py` (13 cas, bilan dans `essai/bilan-essai.txt`), passe :
  - tous les cas sont OK ;
  - `retraits-docs-anciens` donne D = 23, `retraits-docs-case` D = 1 (`MODULE-1.md`, 4 mentions), `retraits-docs-justes` D = 0 et F = 0 ;
  - `--lot` ne fait que filtrer l'affichage : les lignes se partagent exactement entre les lots, aucune n'est sans lot.

## Point 2 : les dix empreintes « avant dessin »

- `vague-a-outils/renoter_empreintes.py` tient le verrou de la porte. Il renote une empreinte seulement quand les octets du fichier sont égaux à `git show 9e5a6807:<chemin>`.
- Résultat :
  - W27 : 9 renotées (N1-réactiver, N1.3, N17.10 dépôt noté par l'expert-comptable déclaré, N17.10 impôts et taxes de l'expert-comptable ×2, fenêtre « Noter un dépôt » de l'expert-comptable ×2, F18.8 ×2) ;
  - W28 : 1 renotée (`donnees-fixes-des-images.md`).
- Mêmes clés, dans le même ordre ; exactement 9 et 1 valeurs changées.
- Les 30 variantes figées de la vague A ont l'empreinte de leur fichier dans `empreintes-w29-avant-dessin.json`, et 0 est à revoir.
- `outils/empreintes.py` a été relancé : W27 donne 203 « égale aux deux » et 10 « égale à 9e5a6807 seulement » ; W28 donne 45 et 1. Q8 de `questions.md` le dit.

## Point 3 : `W/consignes-w27.md` (W27i, part de la vague A)

- Le fichier est récrit pour les 14 entrées de `pages_a_corriger` seulement. Les 10 entrées de `renvoyees_a_la_vague_c` ne se touchent pas.
- Il cite `facture-electronique.md` l. 100 et `caisse-et-clotures.md` l. 52 des règles en vigueur (84734c3d). Il n'a plus aucune référence à `regles-apres` : la l. 100 de `regles-apres` diffère de la règle en vigueur.
- Il prévoit :
  - les copies « avant » dans `W/travail/W27/avant/W27i/<chemin, / remplacé par __>` ;
  - la variante figée E3.12 ;
  - une ligne « Changé » proposée ;
  - les captures `ECH-W27i`, en commandes exactes ;
  - `LISEZMOI-ECH-W27i.md` et `W27i-a-commiter.txt`.
- La porte de W27i est `porte-lot-w29.py --lot W27i`.
- **`verif/porte-lot-w27.py` n'est plus la porte de W27i.**
  - Lancé à part, sortie et empreintes détournées dans `prep-vague-a/tmp/w27/`, il compte encore les mêmes 14 entrées : A à E 0, 14 à dessiner, lots W27a à W27h retirés.
  - Il lit d'abord une copie des règles d'avant 84734c3d.
  - Il reste inchangé, parce qu'il sert aussi à W28.
- Les alertes de capture sont nommées une à une (la porte lit « contraste », « page trop haute », « défilement de côté » et « élément hors de l'écran »). Un « texte coupé ? » déjà là suit la même règle que dans `consignes-w29.md`.
- Deux exigences de la porte qu'aucune entrée de W27i ne disait sont ajoutées aux consignes :
  - **marques de travail** sur 9 pages (C1, C4, C5, C9, C10, C13, C14, C17, C18) ;
  - **citations mortes** sur 13 pages (C1 à C21 ; l. 106 manque à C4 et C5) : `comptabilite.md` l. 104 devient `comptabilite-cloture-banque-et-tresorerie.md` l. 51, et l. 106 devient l. 53. Ces lignes ont été retrouvées dans `git show d1de5144:.claude/rules/comptabilite.md`, où l. 101 est « Contrôles », l. 103 « Trésorerie », l. 104 « Impôts et taxes » et l. 106 l'estimation de l'impôt sur les sociétés. Leur texte est le même aux lignes 47, 49, 51 et 53 du fichier en vigueur, vérifié par `git show 84734c3d:…`.

- **Essai des consignes à la main** (`vague-a-outils/essai-outil/essai_consignes_a_la_main.py`, sortie `essai-consignes-a-la-main.txt`). Sur les 14 pages, dans un dossier de travail :
  1. copie « avant » ;
  2. remplacement du texte (une seule occurrence par page) ;
  3. marques ôtées ;
  4. citations remplacées ;
  5. ligne « Changé » proposée ajoutée.

  La porte superposée `--lot W27i` (`porte-superposee-w27i-a-la-main.txt`) donne A 0, B 0, C 0 ; en E, 57 lignes, toutes « image absente » ou « rapport-cumule absent », qui se lèvent avec les captures.

## Point 4 : `W/consignes-w29.md` (W29a à W29j)

Le fichier suit le modèle de `consignes-w27.md` et de `consignes-w20.md`. Il donne :
- les interdits ;
- le tableau des dix lots, avec ce que fait l'outil et ce qui reste après les captures d'essai ;
- les sortes : page vivante, variante à corriger, variante figée jamais touchée, index sans bande ni images, pages à retirer ;
- l'ordre de travail : outil d'abord, puis la porte `--lot` comme liste de travail ;
- la copie « avant » dans `P29/avant/<lot>/…`, avec sa commande exacte ;
- les changements de chaque page :
  - textes et attributs ;
  - aucune forme de « moi-même ici » dans le HTML ;
  - frises, raccourcis ;
  - `menu_cible` comme la porte le compare, avec « Caisse » en tête de « Ventes » et la lecture seule de Q28 ;
  - W29i-C2 à la main ;
  - liens vers les 16 pages retirées et boutons ôtés ;
  - marques de travail ;
- la bande :
  - nouvelle ligne « Changé », qui cite une règle de la raison (`comptes-et-equipe.md` l. 33 pour la vente d'office), ne nomme jamais la case et ne recopie rien ;
  - lignes à ôter, à récrire et à garder ;
  - bande à créer, avec son style exact ;
  - tableau des citations mortes ;
- les captures :
  - `cap-lot.sh`, un dossier et 12 noms par appel, délai de 600 000 ms, `df -h` ;
  - langue de Chromium déjà réglée ;
  - alertes ;
  - commandes exactes de chaque lot ;
- le LISEZMOI et la liste `P29/<lot>-a-commiter.txt` ;
- ce que le dessinateur ne fait pas : retraits, documents des modules, maquette cliquable ;
- quand un lot est fait ;
- le mode d'emploi de l'outil.

## Point 5 : `P29/outils/vague_a.py`

- Le modèle est `W/travail/W26/onglets.py`. Options : `--lot <id>` ou `--tout`, `--essai` (n'écrit rien), et `--dans DIR` pour un essai superposé.
- L'outil ne touche jamais :
  - une variante figée ;
  - un `depart-*` ;
  - une page hors du lot ;
  - la bande, si l'entrée n'est pas faite en entier.
- La copie « avant » est celle qu'attend la porte, faite octet pour octet, jamais écrasée.
- L'outil lit les fonctions de la porte dans son source et ne les recopie pas.

**Changements faits :**
- **menu → `menu_cible`** : 134 entrées sur les 135 où le menu change. W29i-C2, le menu du vendeur, se fait à la main.
- **frise de 6 à 5 étapes** : 29 pages de W29a et W29b.
- **raccourcis** : 7 pages.
- **marques de travail** : 62 pages. Les marques sont ôtées sur les pages que l'outil écrit, comme le dit `consignes-w20.md` l. 47, parce que la porte les refuse (décision de Claude, option recommandée). Un modificateur `ajout--…` ou `correction--…` du même attribut part aussi quand son style ne faisait que la place du cadre, par un retrait ou une marge non nulle, et seulement si l'affichage de l'élément ne change pas : pas de `display`, ou `display:block` sur une balise de bloc, ou un parent en grille ou en flex. Un modificateur nommé aussi par un sélecteur en contexte reste, comme celui qui ne fait pas de place (`ajout--sans-marge`, `ajout--inline`) : la page garde sa mise en page. Résultat (`modificateurs-otes.txt`) : 3 `ajout--ligne` ôtés, dans la carte « Encaissé », en grille, de E11.1, de sa copie 1d et de la copie 1d de E23.9. Le retrait `padding:2px 6px` décalait la ligne « Remboursé ».
- **enveloppes de liste** : un `<div>` qui ne porte que la marque et enveloppe des `<li>` au milieu d'une liste s'ôte, et ses `<li>` reviennent dans la liste. Cela concerne E12.6 et sa copie 1d : le `<div class="ajout ajout--groupe">` (`padding:4px 8px`, `display:flex`) laissait les deux lignes « Dépôt-vente » en retrait, sans le filet de la première. Cas d'essai : un `<div>` qui a un autre attribut, ou qui contient autre chose que des `<li>`, reste en place, sans sa marque.
- **bande** : seulement quand l'entrée est alors complète.

**Preuves** (dossier `V/vague-a-outils/essai-outil/`) :
- **Reste après la recette, pour les 105 entrées faites.** Après chaque préfixe reconnu (menu, lecture seule, frise, ligne de bande ôtée, raccourcis), le texte de la consigne ne demande rien de plus que l'outil ne fasse. Il cite la règle ou le menu cible, ou donne la lecture attendue de la frise. Pour W29a et W29b, cette lecture est dans `doit_apparaitre`, et les 29 pages de l'outil l'ont.
- **Recette de l'entrée « Caisse ».** Elle est appliquée à l'entrée qui suit « Caisse » dans les 1 421 menus de la maquette qui l'ont déjà (`preuve-entree-caisse.txt`) :
  - 1 335 sont identiques octet pour octet ;
  - 85 sont identiques sauf `on` (la page est la caisse) ;
  - 1 est différente, `images-module-1/C1-refus-caisse-ouverte.html`, une des 16 pages à retirer.
- **`--essai --tout`** (`essai-tout.txt`) :
  - 224 entrées : 105 faites, 58 en partie, 61 à la main, 0 refusée ;
  - le `git status` de la maquette ne change pas, aucun fichier de EC n'est plus récent, `P29/avant` n'est pas créé.
- **Menus.** Les 134 pages écrites par `--dans` ont leur menu égal à `menu_cible`, relu avec `menus()` de la porte : 134 menus lus, 0 différent. La porte superposée n'a aucune ligne « menu différent », « Caisse n'est pas en tête » ni « lien vers la page retirée ».
- **Porte superposée sans rapports** (`porte-superposee-sans-rapports.txt`, `mesure.txt`) :
  - pages écrites dans `prep-vague-a/tmp/dans`, porte lancée avec `--superpose DIR/ec --avant DIR/ --rapports --sortie --empreintes` vers des fichiers d'essai ;
  - A 0, B 0 ;
  - les 105 entrées annoncées faites n'ont aucune ligne en C ni en E hors images et rapport ;
  - les 105 annoncées et les 105 confirmées sont les mêmes ;
  - les lignes E sans image sont refaites page par page, avec `controle_ecran` de la porte : 0.
- **Captures d'essai** (`capture_essai.sh`, `capture_avant.sh`, `compare_alertes.py`, `bilan-alertes.json`, `compare-alertes-final.txt`). Refaites sur la sortie finale de l'outil, après la règle des modificateurs, avec les mêmes résultats :
  - les 105 pages faites ont été capturées avec `cap.js` dans un dossier d'essai, sans écrire dans EC ; les PNG ont été effacés ;
  - les mêmes pages ont été capturées telles qu'elles sont dans la maquette ;
  - l'outil n'ajoute aucune alerte ;
  - 10 entrées gardent une alerte que la porte refuse et qui était déjà là (W29d-C19, C21, C22 : élément hors de l'écran à 1 280 px ; W29h-C6, C7 : page trop haute à 390 px ; W29i-C16, C18, C20 : contraste ; W29j-C3, C5 : élément hors de l'écran à 1 280 px) ;
  - 71 entrées gardent un « texte coupé ? » déjà là, que la porte ne lit pas.
- **Porte superposée avec les rapports des captures d'essai** (`porte-superposee-avec-rapports.txt`, `mesure-apres-captures.txt`) : **95 entrées** n'ont plus aucune ligne hors des images WebP, que les captures d'essai n'écrivent pas.
- **Rendu regardé à l'œil**, en clair, à 1 280 et à 390 px, sur la sortie finale de l'outil :
  - `A3-inscription-champs-obligatoires` : frise de 5 étapes en 5 colonnes ; « Étape 3 sur 5 » et barre de 5 traits à 390 px ;
  - `E12.6-a-faire-depots` : « Caisse » en tête de « Ventes » ; raccourcis « Caisse », « Nouvelle facture », « Nouveau devis », « Facture d'achat » ; les deux lignes « Dépôt-vente » alignées sur leurs voisines, avec leur filet ;
  - `N9.4-facture-recue-a-traiter` : « Caisse » en tête de « Ventes », rien d'autre ne bouge. Elle a été regardée sur une version intermédiaire de l'outil, qui ôtait aussi `ajout--sans-marge` (`margin-top:0`). La version finale le garde ; ses alertes de capture finales sont celles de la page d'avant ;
  - `E11.1-tableau-de-bord-du-proprietaire` (1 280 px) : la ligne « Remboursé : 24,00 € · Espèces » alignée sous « Carte bancaire », sans retrait ;
  - copie 1d de E12.6 (1 280 px) : `ajout--inline` gardé dans le menu, mise en page du menu comme avant l'outil ;
  - copie 1d de E23.9 : capturée ; mêmes alertes que la page d'avant, comme N9.4 et les deux E12.6 (`rapports-avant` et `rapports-apres`).

  Les rapports de ces captures sont dans `vue-*-rapport.json`. Les PNG ont été effacés.

**`entrees_faites_par_outil` = 95.** Ce sont les entrées que l'outil fait en entier sans aucune retouche à la main ; il ne reste que les captures.
- 105 entrées passent la porte avant les captures (A, B, C et E hors images à 0).
- 95 la passent encore avec les rapports des captures d'essai. Les 10 autres ont une alerte déjà là, que la porte refuse et qui se corrige à la main.
- Sur ces 95, 24 n'ont aucune alerte retenue. Les 71 autres gardent un « texte coupé ? » déjà là, que la porte ne lit pas et que les consignes laissent (décision de Claude, option recommandée).

## Décisions de Claude (option recommandée)

- Les deux pages N13.5 passent en vague B. `recouvrements.md` est corrigé à la main, l'outil les remettrait en C.
- Q4 vaut 93.
- La section D contrôle aussi la case. `remise.json` garde sa forme, et la différence du mot de passe s'y remplace sans s'effacer : le champ reste avant « Créer », `societe-et-etablissements.md` l. 45.
- Les dix empreintes sont renotées après une vérification octet pour octet.
- `porte-lot-w27.py` est inchangé et n'est plus la porte de W27i. Les règles en vigueur sont citées, jamais `regles-apres`.
- La frise de 5 étapes prend 5 colonnes, et `.parcours__temps` en `minmax(0,3fr) minmax(0,2fr)`.
- L'outil ôte les marques de travail sur les pages qu'il écrit. Il ôte aussi les modificateurs `ajout--…` et `correction--…` qui ne faisaient que la place du cadre, sans changer l'affichage de l'élément, et le `<div>` de travail qui enveloppe des `<li>` dans une liste.
- Les citations mortes se remplacent par la ligne en vigueur ; `LISEZMOI.md l. 29 à 35` devient `LISEZMOI.md, partie « Données »`.
- Un « texte coupé ? » déjà là ne se corrige pas dans le lot et se nomme dans le compte rendu.
- La bande à créer prend le style de `images-module-2/N2-fenetre-changer-d-application-expert-comptable.html`.

## Problèmes pour le coordinateur

- **Citations mortes.** 21 entrées ne peuvent pas passer la section C sans corriger des citations de bande qu'aucune entrée ne vise : 13 de W27i, W29c-C20 à C24, W29f-C2, W29f-C4 et W29i-C21. La correction est donnée dans les consignes.
- **Alertes déjà là.** 10 entrées ont une alerte de capture que la porte refuse, déjà là avant W29. Elles demandent une retouche de style hors de la consigne de l'entrée. Seules les 105 pages faites par l'outil ont été capturées. Les 119 autres entrées ne l'ont pas été et peuvent avoir d'autres alertes déjà là.
- **Nom d'établissement coupé.** « Montreuil · Croix-de-Chavaux » est coupé de 9 px en tête du menu (`B:201>192`) sur toutes les pages de Montreuil. Le corriger regarde toute la maquette, pas ce lot.
- **`donnees-fixes-des-images.md` l. 47.** Cette ligne relève de W28a (vague C). `fichiers_a_corriger` de W28a lui ferait dire « Je facture moi-même ici », ce que W29 interdit.
- **Maquette cliquable.** L'ajout de « Caisse » décale les éléments des menus. Le coordinateur relie après le dessin (section G, 93 liens).
- **Documents des modules.** Ils ne se mettent à jour qu'après les retraits : `documents_a_jour.py --appliquer`, qui refuse tant qu'une page retirée existe.
