# Lots W29a à W29j : le propriétaire vend d'office (vague A)

Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (`comptes-et-equipe.md` l. 33). « Je vends moi-même ici » et « Je facture moi-même ici » disparaissent partout. Dans chaque menu d'un propriétaire d'une société « Entreprise », « Caisse » est la première entrée du groupe « Ventes ».

Ces consignes valent pour les dix lots W29a à W29j de la vague A. La part de W27i dans la vague A (e-reporting par journée) a ses propres consignes, `W/consignes-w27.md`. Tu dessines un lot à la fois, seul, sans commit.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`
EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`
P29 = `W/travail/W29-proprietaire-vend`

## À lire d'abord, en entier

- `W/consignes-w20.md` : interdits, marques de travail (l. 47), page trop haute (l. 51), contraste (l. 67), captures, LISEZMOI.
- `W/lots/<lot>.json` : `pages_a_corriger`, `pages_a_retirer` et `exclus`. Chaque entrée de `pages_a_corriger` donne :
  - `chemin`, `page`, `sorte`, `who` ;
  - `ce_qui_change` ;
  - `doit_disparaitre` et `doit_apparaitre` (texte visible) ;
  - `attributs_a_corriger` et `html_doit_contenir` ;
  - `menu_avant` et `menu_cible` ;
  - `bande_doit_disparaitre`, `bande_doit_apparaitre`, `bande_a_creer` et `ligne_changee_proposee` ;
  - `figees` et `raison`.
- `W/travail/ecrans-vagues/vague-a.md` (ce qui se dessine maintenant) et `W/travail/ecrans-vagues/questions.md` (décisions prises pour la vague : Q10, Q20, Q21, Q26, Q28, Q29, Q30 notamment).
- Les règles en vigueur, dans `/home/user/piliqiediteur/.claude/rules/` (commit 84734c3d), en lecture seule :
  - `comptes-et-equipe.md` l. 31 à 36 ;
  - `caisse-et-clotures.md` l. 18 ;
  - `tableau-de-bord.md` l. 26 ;
  - `societe-et-etablissements.md` l. 18 et l. 45 ;
  - les autres lignes que cite la `raison` de chaque entrée.
- Chaque page de ton lot, avec sa capture claire 1280.

## Interdits

- Ne commite rien, ne pousse rien, ne publie rien.
- N'écris jamais dans :
  - `/home/user/piliqiediteur` (ni règles, ni `CLAUDE.md`, ni `.claude/`) ;
  - `/tmp/claude-0/s/776445562285/scratchpad/plan-parties/` ;
  - `/tmp/claude-0/s/776445562285/scratchpad/notes/` ;
  - `/tmp/claude-0/s/776445562285/scratchpad/historique/` ;
  - `maquette-et-cahier/cahier/`.
- Ne modifie jamais :
  - un fichier `depart-*`, `m01.js`, `piliqi-demo.html`, `maquette-et-cahier/maquette/`, les cahiers 6 et 7 ;
  - une variante figée (champ `figees` d'une entrée, `exclus` d'un lot) ;
  - une page hors de ton lot ;
  - la porte, les fichiers de lot, `W/lots/W29-liens.json` et les fichiers d'empreintes.
- Ne lance aucune chaîne de la maquette cliquable.
- N'efface jamais un fichier qui existait avant toi.
- Python : toujours `python3 -I`. Une longue recherche passe par `/usr/bin/rg`, par `grep` avec `timeout`, ou par un script Python.
- Aucune requête sur Internet. N'arrête que les programmes que tu lances.
- N'affaiblis jamais une porte, un contrôle ni un essai : ni exception, ni seuil, ni liste blanche ajoutés pour passer.
- Ne pose aucune question. Un point qu'aucune consigne ne tranche : prends l'option la plus conforme aux règles et écris-la dans ton compte rendu, suivie de « (décision de Claude, option recommandée) ».
- Aucune adresse e-mail réelle ni aucun identifiant de modèle d'IA dans ce que tu écris.

## Les dix lots

« Outil » donne ce que fait `vague_a.py` (voir « L'outil de la vague A »), mesuré par l'essai, pour chaque lot :
- **faites** : entrées faites en entier, plus rien à la main avant les captures ;
- **en partie** : entrées que l'outil commence, le reste à la main ;
- **à la main** : entrées que l'outil ne touche pas.

| Lot | Objet | Entrées | Outil (faites / en partie / à la main) | Faites, sans retouche après les captures |
|---|---|---|---|---|
| W29a | Inscription, étapes 2 et 3 : la frise passe de 6 à 5 étapes, sans « Votre vente » | 17 (16 vivantes, 1 variante) | 6 / 11 / 0 | 6 |
| W29b | Lien d'inscription, étapes 4 et 5 : frise à 5 étapes, confirmation sans le bloc « Votre vente », index du module 2 | 13 (12 vivantes, 1 index) | 2 / 10 / 1 | 2 |
| W29c | Création et fiche d'un établissement : le bloc et l'étape « Votre vente » s'ôtent, la création passe de 4 à 3 étapes et garde son mot de passe ; index du module 09 | 24 (23 vivantes, 1 index) | 0 / 0 / 24 | 0 |
| W29d | Équipe de l'établissement : la carte du propriétaire garde « Tous les droits », sans case, bulle, mot de passe ni « Vous ne vendez pas ici » | 25 (20 vivantes, 3 variantes, 2 index) | 3 / 20 / 2 | 0 (C19, C21, C22 : élément hors de l'écran à 1 280 px, déjà là) |
| W29e | Postes reconnus vus par le propriétaire (lecture seule comprise) | 19 (12 vivantes, 7 variantes) | 12 / 7 / 0 | 12 |
| W29f | Transmission de la propriété et pages de référence du menu du propriétaire | 19 (12 vivantes, 7 variantes) | 0 / 1 / 18 | 0 |
| W29g | Factures reçues (N9.4, E20.8, F20.5) vues par le propriétaire | 22 (12 vivantes, 10 variantes) | 22 / 0 / 0 | 22 |
| W29h | Exemples de factures reçues (X9) et tableau de bord de Rennes | 31 (16 vivantes, 15 variantes) | 31 / 0 / 0 | 29 (C6, C7 : page trop haute à 390 px, déjà là) |
| W29i | Panneau du propriétaire, ventes et divers (modules 03, 06, 11, 12, 23) | 24 (18 vivantes, 5 variantes, 1 index) | 15 / 7 / 2 | 12 (C16, C18, C20 : contraste, déjà là) |
| W29j | Panneau de Montreuil vu par le propriétaire (module 26) | 16 (16 vivantes) | 14 / 2 / 0 | 12 (C3, C5 : élément hors de l'écran à 1 280 px, déjà là) |

« Faites » veut dire que la porte, superposée aux pages de l'outil, n'a plus pour elles aucune ligne en A, B, C ni E, hors images et rapport. Les captures restent à faire.

La dernière colonne vient de captures d'essai des 105 pages faites, avec l'outil de capture, hors de la maquette :
- 95 n'ont aucune alerte que la porte refuse ;
- les 10 autres ont une alerte que la page avait déjà avant l'outil : à corriger à la main (voir « Captures ») ;
- l'outil n'ajoute aucune alerte (comparaison avec les mêmes captures des pages d'avant).

## Sortes de pages

- **Page vivante.** C'est la copie de `images-module-1d`, sinon celle de `images-module-1c`, sinon l'original. Corrige ce fichier-là, au chemin exact de l'entrée.
- **Variante à corriger.** C'est une autre copie de la même page, qui a sa propre entrée. Elle se corrige comme la page vivante, avec les consignes de son entrée.
- **Variante figée** (`figees` d'une entrée, `exclus` du lot). Elle ne se touche jamais, même si elle dit encore « … moi-même ici ». La porte vérifie son empreinte.
- **Index** (`sorte` = `index` : `images-module-2/index.html`, `images-module-09/index.html`, `images-module-1/index.html`, `images-module-1b/index.html`, `images-module-06/index.html`).
  - Corrige le sommaire et la galerie comme le dit l'entrée : fiches ôtées avec leurs liens et leurs images, légendes, attributs `alt`.
  - Un index n'a ni bande, ni ligne « Changé », ni images à capturer.
- **Pages à retirer** (`pages_a_retirer`, 16 pages). Le coordinateur les retire après le dessin (porte, section F). Ne les touche pas et ne les retire pas toi-même. Aucune page de ton lot ne doit plus les lier (voir « Liens »).

## Ordre de travail d'un lot

1. Lis ces consignes, ton fichier de lot et chaque page de ton lot.
2. Lance l'outil, d'abord en essai, puis pour de vrai, **une seule fois et avant toute retouche à la main** :
   - `cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/outils && python3 -I vague_a.py --essai --lot <lot>`
   - puis `python3 -I vague_a.py --lot <lot>`.

   Après une retouche à la main, l'outil refuse la page : il n'écrit que si la page est encore égale à sa copie « avant ».
3. Lance la porte de ton lot : `cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20 && flock verif/porte.lock python3 -I verif/porte-lot-w29.py --lot <lot>`.
   - Les pages que l'outil a écrites comptent déjà comme dessinées : leurs lignes en C et E sont exactement ce qui leur reste à faire.
   - Les pages sous « Reste à dessiner » sont à faire en entier, à la main.
4. Pour chaque page qui reste, dans l'ordre du fichier de lot :
   - fais la copie « avant » si elle n'existe pas encore ;
   - applique toutes les consignes de son entrée, et rien d'autre (voir « Ce qui change sur une page »).
5. Captures, puis alertes.
6. LISEZMOI et liste à commiter.
7. Relance la porte de ton lot jusqu'à ce que le lot soit fait (voir « Quand un lot est fait »).

## Copie « avant »

La porte compte une page comme dessinée seulement si sa copie « avant » existe. Elle compare la page à cette copie.

- Chemin de la copie : `P29/avant/<lot>/<chemin avec / remplacé par __>`, c'est-à-dire `W/` + `copies_avant` du lot + chemin.
- Exemple : `W/travail/W29-proprietaire-vend/avant/W29d/images-module-1__B-equipe.html`.
- L'outil fait la copie de chaque page qu'il écrit.
- Pour une page qu'il n'écrit pas, fais la copie toi-même, juste avant ta première modification, octet pour octet, sans jamais écraser une copie déjà faite :

```
L=<lot> ; c=<chemin> ; d=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/avant/$L/$(echo "$c" | sed 's#/#__#g') ; mkdir -p "$(dirname "$d")" ; if [ ! -e "$d" ]; then cp -p "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/$c" "$d"; fi
```

## Ce qui change sur une page

Une page se corrige avec toutes les consignes de son entrée, et rien d'autre ne change : ni date, ni montant, ni état, ni nom. Seules exceptions : les points que la porte exige et que cette page-ci rend nécessaires. Ce sont les marques de travail, les citations mortes de la bande et les alertes de capture, décrits plus bas.

- **Texte.** Chaque texte de `doit_disparaitre` quitte le texte visible. Chaque texte de `doit_apparaitre` y entre, mot pour mot.
- **Attributs.** Fais chaque consigne de `attributs_a_corriger` (`alt`, `aria-label`, `title`…).
- **HTML exigé.** Chaque texte de `html_doit_contenir` est dans le HTML de la page.
- **« … moi-même ici » nulle part.** Aucune forme de « moi-même ici » ne reste dans le HTML de la page : texte, bande, attributs, commentaires, scripts, données. La porte le cherche dans le HTML entier, espaces insécables comprises.
- **Frise de l'inscription (W29a, W29b).**
  - Elle passe de 6 à 5 étapes : l'étape « Votre vente » s'ôte et « Confirmation » devient l'étape 5.
  - « Étape N sur 6 » devient « Étape N sur 5 », et « 6 sur 6 » devient « 5 sur 5 ».
  - La barre courte perd un trait.
  - Le style de la frise passe à 5 colonnes : `repeat(5,minmax(0,1fr))` pour `.parcours__liste`, `repeat(5,1fr)` pour `.parcours-court__barre`.
  - Le temps « Votre demande » couvre 3 étapes et « Après votre e-mail » en couvre 2 : `.parcours__temps{…grid-template-columns:minmax(0,3fr) minmax(0,2fr);…}`.

  C'est ce que fait l'outil (décision de Claude, option recommandée).
- **Frise de la création (W29c).** Elle passe de 4 à 3 étapes, comme le dit chaque entrée, à la main. Le champ du mot de passe reste juste avant « Créer » (`societe-et-etablissements.md` l. 45 ; questions.md Q20 et Q21).
- **Raccourcis du tableau de bord.** Quand l'entrée le dit, ajoute :
  - soit « Caisse » et « Nouvelle facture » avant « Nouveau devis » ;
  - soit « Caisse » avant « Nouvelle facture ».

  Copie-les de `images-module-1d/images-module-07-E7.9-a-faire-rendre-ce-qui-a-ete-recu.html`, avec le code d'établissement de la page (`"g"` de `data-r`).

### Menu

- La porte lit chaque menu principal de la page (`<nav … class="side…">`, `id="side"` ou `aria-label="Menu principal"`) comme une liste :
  - chaque entrée vaut le texte de son `<span class="nl">` ;
  - chaque titre de groupe vaut `#` suivi du texte de son `<div class="ng">`.
- Chaque menu doit être exactement `menu_cible`, avec les mêmes entrées, les mêmes groupes et le même ordre.
- Pour 134 des entrées, `menu_cible` est `menu_avant` avec « Caisse » ajouté juste après `#Ventes`. L'outil le fait.
  - L'entrée « Caisse » reprend le balisage de l'entrée qui la suit dans le même menu : même attributs, même ordre, même code d'établissement, sans `on`.
  - Elle prend le libellé « Caisse », la cible `"t":"caisse"` et l'icône du panier de `images-module-1d/REF-8-menu-responsable-panneau-de-montreuil.html`.
  - Une page qui est elle-même la caisse marque « Caisse » ouverte (`class="ni on"`).
- Quand `who` commence par « Propriétaire », « Caisse » doit être la première entrée de « Ventes » dans chaque menu de la page. La porte le vérifie.
- **Établissement en lecture seule (Q28).** « Caisse » s'ajoute au menu comme toute autre entrée, sans autre changement de la page. Le menu garde ses entrées et c'est la caisse qui refuse la vente (`comptes-et-equipe.md` l. 36 ; `societe-et-etablissements.md` l. 18).
- **W29i-C2** (`images-module-06/F6.10-fiche-ticket-sans-bouton-avoir.html`). Le compte qui regarde devient R. Diallo, vendeur. Son menu complet est celui de `images-module-1d/REF-9-menu-vendeur-panneau-de-montreuil.html`. C'est à faire à la main, comme le dit l'entrée.

### Liens vers les pages retirées

- Aucune page de ton lot ne garde un `href` ou un `src` vers une page à retirer (ni `.html`, ni ses images `-clair-…`/`-sombre-….webp`).
- Les 16 pages à retirer :
  - `images-module-2/L2-lien-vente`, `images-module-2/L2-lien-vente-mot-de-passe` ;
  - `A-creation-etape-3` (modules 1, 1d et remises) ;
  - `B-cocher-je-vends`, `C1-refus-caisse-ouverte`, `C2-refus-mot-de-passe` (modules 1, 1d et remises) ;
  - `images-module-22/N22.3-creer-un-jeton-proprietaire-sans-vente`.
- Un bouton ou un lien qui y menait s'ôte ou prend la cible que dit son entrée.
- Les cibles de la maquette cliquable sont déjà dans `W/lots/W29-liens.json`. Le coordinateur les relie après le dessin (section G). Tu n'y touches pas.

### Marques de travail héritées

- Aucune marque de travail ne reste à l'écran, hors de la bande :
  - classes `ajout`, `ajout-col`, `ajout-ligne`, `correction`, `correction--ligne`, `correction--bloc`, `correction--suite` ;
  - `data-etiquette` « Ajout », « Correction proposée », « Nouvel écran », « Nouveau », « Changé », « Retiré ».
- Ôte la marque, garde l'élément (`W/consignes-w20.md` l. 47). L'attribut `class` s'ôte s'il reste vide.
- Un modificateur `ajout--…` ou `correction--…` du même attribut s'ôte aussi quand son style ne faisait que la place du cadre, par un retrait ou une marge non nulle : laissé seul, il décale l'élément de ses voisins (exemple : `ajout--ligne`, `padding:2px 6px`, dans la carte « Encaissé » de E11.1). Il ne s'ôte que si l'affichage de l'élément ne change pas : pas de `display`, ou `display:block` sur une balise de bloc, ou un parent en grille ou en flex. Un modificateur qui ne fait pas de place (`ajout--sans-marge`, `margin-top:0` ; `ajout--inline`, `display:inline-block;margin-top:0`) reste, et la page garde sa mise en page (décision de Claude, option recommandée).
- Un `<div>` qui ne porte que la marque (classes de travail et leurs modificateurs, `data-etiquette` de travail) et qui enveloppe des `<li>` au milieu d'une liste ne servait qu'au cadre : ôte-le et remets ses `<li>` dans la liste (exemple : E12.6, les deux lignes « Dépôt-vente » du « À faire »). Tout autre élément reste.
- La porte les refuse (section E).
- L'outil les ôte sur chaque page qu'il écrit (décision de Claude, option recommandée).

## Bande `<aside class="annotation">`

- **Nouvelle ligne « Changé ».** Chaque page corrigée, hors index, ajoute à la fin de la liste de sa bande une ligne `<li><b>Changé</b> · …</li>` nouvelle.
  - Prends la ou les lignes de `ligne_changee_proposee` de l'entrée, telles quelles. Toutes citent une règle de la `raison`. La vente d'office du propriétaire, c'est `comptes-et-equipe.md` l. 33.
  - La ligne ne nomme jamais la case : jamais « … moi-même ici ».
  - Elle ne recopie jamais une ligne ni une citation déjà dans la bande.
  - La porte veut plus de lignes « Changé » que dans la copie « avant », et une citation d'une règle de la `raison`.
- **Lignes à ôter ou à récrire** (`bande_doit_disparaitre`), chacune exactement comme le dit sa `consigne` :
  - 54 entrées ôtent la ligne entière « Retiré · « Caisse » … ». Cette correction n'a plus lieu : le propriétaire a « Caisse » (`comptes-et-equipe.md` l. 33).
  - D'autres lignes se récrivent ou s'allègent. Exemples :
    - « Règle · comptes-et-equipe.md l. 32 » devient « … l. 32 et l. 33 » ;
    - une citation de l. 34 devient l. 33 (questions.md Q29).
- **Lignes à faire apparaître** (`bande_doit_apparaitre`) : elles sont dans la bande après ta correction.
- **Lignes à garder.** Toutes les autres lignes de la bande restent telles quelles, y compris les autres lignes « Changé », « Ajout », « Retiré » et « Données fixes ». Seule exception : les citations mortes ci-dessous.
- **Bande à créer** (`bande_a_creer`, 34 entrées de W29a, W29b, W29d et W29e). Ces pages n'ont ni bande ni style de bande.
  - Recopie, juste avant `</style>`, les règles de `images-module-2/N2-fenetre-changer-d-application-expert-comptable.html` :
    - `.annotation{…}` ;
    - `.annotation__titre{…}` ;
    - `.annotation__liste{…}` ;
    - `.annotation__liste li{…}` ;
    - `.annotation b{…}` ;
    - `@media (max-width:640px){.annotation{…}}` ;
    - `@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .annotation{…}}` ;
    - `:root[data-theme="dark"] .annotation{…}`.
  - Place la bande juste après `<body…>`, avec son titre « Annotation de maquette · ne se code pas », comme dans cette page. Mets-y la ligne « Changé » proposée.
- **Citations mortes.** La porte refuse, dans la bande d'une page corrigée, une citation vers une ligne qui n'existe plus, ou vers un fichier qui n'est pas une règle (section C). Huit entrées en ont dans des lignes qu'elles gardent. Remplace seulement la référence, sans changer le reste de la ligne (décision de Claude, option recommandée) :

  | Entrées | Citation d'avant | Citation juste |
  |---|---|---|
  | W29c-C20, C21, C22, C23, C24 | `(images-module-1/LISEZMOI.md l. 29 à 35)` (ligne « Données fixes ») | `(images-module-1/LISEZMOI.md, partie « Données »)` |
  | W29f-C2 | `comptabilite.md l. 101` (page « Contrôles ») | `comptabilite-cloture-banque-et-tresorerie.md l. 47` |
  | W29f-C2 | `comptabilite.md l. 103` (page « Trésorerie »), deux fois | `comptabilite-cloture-banque-et-tresorerie.md l. 49` |
  | W29f-C2 | `comptabilite.md l. 104` (page « Impôts et taxes ») | `comptabilite-cloture-banque-et-tresorerie.md l. 51` |
  | W29f-C2, W29f-C4, W29i-C21 | `api-et-webhooks.md l. 21` (ni API ni entrée de menu « API et webhooks ») | `api-et-webhooks.md l. 16` |

  Les autres citations des bandes restent telles quelles, même si leur ligne a pu glisser : seule la ligne au-delà de la fin d'un fichier est refusée.
- Aucune citation de règle ni de question hors de la bande. Jamais « magasin ».

## Captures

- Avant chaque série de captures : `df -h /`. S'il reste moins de 2 Go, arrête-toi et dis-le dans ton compte rendu.
- Captures depuis EC, avec un délai de 600 000 ms par appel. Chaque appel prend un seul dossier et 12 noms au plus :

  `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`

  Chaque appel fait les quatre images de chaque page (clair et sombre, 1 280 et 390 px), en WebP, dans le dossier de la page : `<nom>-clair-1280.webp`, `-clair-390.webp`, `-sombre-1280.webp`, `-sombre-390.webp`. Les commandes exactes de chaque lot sont en fin de fichier. Les index ne se capturent pas.
- La porte veut quatre images par page, plus récentes que la page. Une page modifiée après sa capture se recapture.
- **Langue.** Elle est déjà réglée par l'outil de capture : Chromium est lancé avec `--lang=fr-FR`, `LANG=fr_FR.UTF-8` et `LANGUAGE=fr_FR:fr`, le contexte en `fr-FR` et le fuseau en `Europe/Paris`. Ne change rien. Une date ou un champ en anglais sur une capture est un défaut de la page, pas du navigateur.
- **Rapport.** `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json` ne doit garder, pour tes pages, aucune alerte :
  - « contraste » : se corrige dans le `<style>` de la page, même famille de couleur, plus foncée en clair, plus claire en sombre (`W/consignes-w20.md` l. 67) ;
  - « page trop haute » : `W/consignes-w20.md` l. 51 ;
  - à 1 280 px, « défilement de côté » ou « élément hors de l'écran » : un tableau tient à 1 280 px sans défilement de côté ;
  - « texte coupé ».

  La porte lit « contraste », « page trop haute », « défilement de côté » et « élément hors de l'écran ». « Texte coupé » ne l'est pas par la porte : lis-le toi-même dans le rapport.
- Une page recapturée remplace ses alertes dans le rapport cumulé. Deux pages du même nom dans deux dossiers du lot n'y gardent que la dernière capture : lis le journal de chaque appel.
- **Alerte que la page avait déjà avant toi** : capture aussi sa copie « avant » pour le vérifier, dans un dossier à toi, jamais dans EC.
  - Contraste, page trop haute, défilement de côté et élément hors de l'écran : la porte les refuse quand même. Corrige-les, dans le `<style>` de la page seulement.
  - Un « texte coupé ? » que la copie « avant » a déjà, sur le même élément, ne vient pas de ton dessin. Il ne se corrige pas dans ce lot, parce que l'entrée ne le demande pas et que la page ne change pas autrement. Nomme-le dans ton compte rendu (décision de Claude, option recommandée). Cas connus :
    - le nom de l'établissement en tête du menu, « Montreuil · Croix-de-Chavaux », coupé de 9 px (`B:201>192`) sur toutes les pages de Montreuil ;
    - les champs de fichier cachés (`INPUT:…>20`) ;
    - les cadres de tableau à 2 px près (`fi-ta:922>920`).
- Regarde au moins la capture 1 280 clair de chaque sorte d'écran de ton lot (outil Read sur le `.webp`) et corrige ce qui est cassé.

## LISEZMOI et liste à commiter

- **LISEZMOI** : `EC/images-module-1d/LISEZMOI-ECH-<lot>.md`.
  - Un court texte, puis un tableau dont l'en-tête est exactement `| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |`.
  - Une ligne par page corrigée, index compris, avec l'id de son entrée.
- **Liste à commiter** : `P29/<lot>-a-commiter.txt`, un chemin par ligne, relatif au dépôt de la maquette (`maquette-et-cahier/en-cours/…`) :
  - chaque page corrigée ;
  - ses quatre images (pas pour un index) ;
  - le LISEZMOI.

  Rien d'autre : ni copie « avant », ni rapport, ni fichier de travail.

## Ce que tu ne fais pas

- **Retraits.** Tu ne retires aucune page (section F). Le coordinateur déplace les 16 pages et leurs images dans `/tmp/claude-0/s/776445562285/scratchpad/retires/vague-a/` après le dessin.
- **Documents des modules.** Tu ne touches ni à `TEXTES.md`, ni aux LISEZMOI des modules 1, 1b, 2, 06 et 22, ni à `MODULE-1.md`, ni aux LISEZMOI et `remise.json` des remises (section D). Le coordinateur les met à jour après les retraits, avec `W/travail/ecrans-vagues/documents-a-mettre-a-jour.md`.
- **Maquette cliquable.** Tu ne la touches pas et ne lances aucune de ses chaînes (section G). L'ajout de « Caisse » décale les éléments des menus : le coordinateur relie après le dessin.
- **Hors de ton lot.** Tu ne touches ni W27i (`W/consignes-w27.md`), ni les lots de la vague B ou C, ni `m01.js`, ni `donnees-fixes-des-images.md`.

## Quand un lot est fait

`cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20 && flock verif/porte.lock python3 -I verif/porte-lot-w29.py --lot <lot>`

- L'option `--lot` ne fait que filtrer l'affichage : la porte contrôle toujours tout. Le fichier de sortie `P29/o-porte-lot-w29.txt` reste complet.
- Le lot est fait quand :
  - aucune ligne du lot ne reste en A, B, C et E ;
  - aucune entrée du lot ne reste sous « Reste à dessiner ».
- Le code de sortie reste 1 à cause des sections F (pages à retirer) et G (liens à relier), qui sont le travail du coordinateur après le dessin.
- Un lot inconnu donne le code 2.

## L'outil de la vague A : `P29/outils/vague_a.py`

```
cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/outils
python3 -I vague_a.py --essai --lot W29d    # n'écrit rien : liste, entrée par entrée, ce qui changerait et ce qui reste à la main
python3 -I vague_a.py --essai --tout        # même chose pour tous les lots de la vague A (W27i : tout à la main)
python3 -I vague_a.py --lot W29d            # écrit les pages du lot dans la maquette, chacune après sa copie « avant »
python3 -I vague_a.py --dans DIR --tout     # écrit dans DIR/ec/<chemin> et DIR/<copies_avant>, pour un essai superposé de la porte
```

**Ce qu'il fait, seulement quand l'entrée le décrit exactement, et seulement sur les pages du lot demandé :**
- menu → `menu_cible`, quand c'est `menu_avant` plus « Caisse » en tête de « Ventes » (voir « Menu »), lecture seule comprise ;
- frise de l'inscription de 6 à 5 étapes (W29a, W29b) ;
- raccourcis « Caisse » et « Nouvelle facture », depuis le modèle E7.9 ;
- marques de travail héritées, ôtées sur les pages qu'il écrit, avec les modificateurs `ajout--…` et `correction--…` qui ne faisaient que la place du cadre et les `<div>` de travail qui enveloppent des `<li>` (voir « Marques de travail héritées ») ;
- bande, seulement quand tout le reste de l'entrée est fait et que la page a déjà sa bande : il ôte les lignes que l'entrée ôte en entier, puis ajoute les lignes « Changé » proposées, jamais recopiées.

**Ce qu'il ne fait jamais :**
- toucher une variante figée, un fichier `depart-*` ou une page hors du lot ;
- écraser une copie « avant » ;
- écrire une page qui n'est plus égale à sa copie « avant ».

Chaque page écrite est relue avec les fonctions de la porte : menus égaux au menu cible, « Caisse » en tête de « Ventes », textes, marques. Tout le reste se liste dans l'essai, en « reste : … » :
- texte, cartes, blocs ;
- bande à créer, lignes à récrire, citations mortes ;
- attributs, index ;
- W27i.

L'essai `--essai --tout` sur les 224 entrées donne : 105 faites, 58 en partie, 61 à la main, 0 refusée, rien d'écrit.

Écrites dans un dossier d'essai (`--dans`), puis lues par la porte superposée, les 163 pages qu'il touche donnent :
- 0 problème en A et en B ;
- pour les 105 entrées faites, aucune ligne en C, et en E seulement les images et le rapport à faire ;
- après les captures d'essai, 95 entrées sans aucune ligne hors images.

Preuves et scripts de ces essais : `W/travail/ecrans-vagues/vague-a-outils/essai-outil/`, et `W/travail/ecrans-vagues/preparation-dessin.md`.

## Ton compte rendu

Court, en français :
- le résultat de la porte pour ton lot ;
- les pages corrigées, dont celles que l'outil a faites ;
- les alertes que la page avait déjà, nommées ;
- les décisions prises, suivies de « (décision de Claude, option recommandée) » ;
- ce que tu n'as pas pu faire, et pourquoi.

## Captures de chaque lot (commandes exactes)

- **W29a**
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29a images-module-1d images-module-2b-A3-inscription-anti-robot-en-cours`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29a images-module-2b A3-inscription-anti-robot-en-cours A2-diffusion-partielle-v2 A3-inscription-anti-robot-echec A3-inscription-proprietaire-v2 A3-mot-de-passe-refus-v2`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29a images-module-2 A2-diffusion-partielle A2-inscription-siren A2-repertoire-indisponible A2-siren-ferme A2-siren-inconnu A2-siren-invalide A2-siren-pris A3-inscription-adresse-exemple A3-inscription-champs-obligatoires A3-inscription-erreurs A3-mot-de-passe-refus`
- **W29b**
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29b images-module-2 L1-lien-aucun-etablissement L1-lien-avertissement L1-lien-code-refuse L1-lien-diffusion-partielle L1-lien-etablissements L1-lien-nic-refuse L3-lien-case-non-cochee L3-lien-confirmation L3-lien-trop-de-courriers`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29b images-module-2b L1-lien-avertissement-v2 L1-lien-diffusion-partielle-v2 L3-lien-adresse-introuvable`
- **W29c**
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29c images-module-08 E8.8-creation-code-68-20-logements E8.8-creation-limites-connues E8.8-creation-premier-hebergement F8.2-creation-code-55-restauration`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29c images-module-09 N9.12-fiche-gestion-etablissement-bouton-gerer-apres N9.12-fiche-gestion-etablissement-bouton-gerer`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29c images-module-1d images-module-1-A-creation-bulle images-module-1-A-creation-etape-1 images-module-1-A-creation-etape-4 images-module-1-A-creation-guyane images-module-1-A-creation images-module-1-A-modification-decocher-occasion images-module-1-A-modification-decocher-revente images-module-1-A-modification images-module-1-C3-refus-activite-utilisee images-module-1-C4-refus-occasion-sans-revente images-module-12-E12.6-limites-occasion images-module-24-E24.5-creation-derniere-etape-avant-la-validation`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29c images-module-1d images-remises-p1-p2-A-creation-bulle images-remises-p1-p2-A-creation-etape-1 images-remises-p1-p2-A-creation-etape-4 images-remises-p1-p2-A-creation images-remises-p1-p2-C4-refus-occasion-sans-revente`
- **W29d**
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29d images-module-1 B-autorisations-observateur B-autorisations-vendeur-occasion B-autorisations-vendeur B-equipe N1-creer-compte-dans-etablissement-role-identifiant-apres N1-creer-compte-dans-etablissement-role-identifiant N1-nommer-responsable-vendeur-ou-observateur-confir-apres N1-nommer-responsable-vendeur-ou-observateur-confir N1-reactiver-compte-suspendu-confirmation-apres N1-reactiver-compte-suspendu-confirmation N1-retirer-compte-societe-confirmation-apres N1-retirer-compte-societe-confirmation`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29d images-module-1 N1-suspendre-compte-etablissement-confirmation-apres N1-suspendre-compte-etablissement-confirmation`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29d images-module-1b N1.3-equipe-etablissement-apres-redonner-acces-vidal N1.3-equipe-redonner-l-acces`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29d images-module-1d images-remises-p1-p2-B-autorisations-observateur images-remises-p1-p2-B-autorisations-vendeur-occasion images-remises-p1-p2-B-autorisations-vendeur images-remises-p1-p2-B-equipe`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29d images-remises-p1-p2 B-autorisations-observateur B-autorisations-vendeur B-equipe`
  - Même nom dans deux dossiers (le rapport cumulé ne garde que la dernière capture de ce nom ; lis le journal de chaque appel) : `B-autorisations-observateur`, `B-autorisations-vendeur`, `B-equipe`.
- **W29e**
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29e images-module-1d images-remises-p1-p2-PR1-postes-reconnus-bulle images-remises-p1-p2-PR1-postes-reconnus-vide images-remises-p1-p2-PR4-retirer-ce-navigateur images-remises-p1-p2-PR4-retirer-deja-retire images-remises-p1-p2-PR4-retirer images-remises-p1-p2-PR5-lecture-seule-cede images-remises-p1-p2-PR5-lecture-seule-suspendu`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29e images-remises-p1-p2 PR1-postes-reconnus-bulle PR1-postes-reconnus-vide PR4-retirer-ce-navigateur PR4-retirer-deja-retire PR4-retirer PR5-lecture-seule-cede PR5-lecture-seule-suspendu PR1-postes-reconnus-proprietaire`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29e images-module-2c PR1-postes-reconnus-bulle PR1-postes-reconnus-proprietaire PR5-lecture-seule-cede PR5-lecture-seule-suspendu`
  - Même nom dans deux dossiers (le rapport cumulé ne garde que la dernière capture de ce nom ; lis le journal de chaque appel) : `PR1-postes-reconnus-bulle`, `PR5-lecture-seule-cede`, `PR5-lecture-seule-suspendu`, `PR1-postes-reconnus-proprietaire`.
- **W29f**
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29f images-module-04 N4.13-transmission-propriete-societe-administrateur-fo`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29f images-module-1d REF-1-menu-proprietaire-espace-de-la-societe REF-2-menu-proprietaire-espace-client-propose REF-6-menu-proprietaire-panneau-de-montreuil images-module-2-T1-transmission-proposition images-module-2-T2-transmission-refus images-module-2-T3-transmission-acceptee images-module-2-T5-transmission-adresse-changee images-module-2-T5-transmission-adresse-prise images-module-2-T5-transmission-mot-de-passe images-module-2-T6-transmission-mot-de-passe-identifiant images-module-2-T7-transmission-caisse-ouverte`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29f images-module-1c images-module-2-T1-transmission-proposition images-module-2-T2-transmission-refus images-module-2-T5-transmission-adresse-changee images-module-2-T5-transmission-adresse-prise images-module-2-T5-transmission-mot-de-passe images-module-2-T6-transmission-mot-de-passe-identifiant images-module-2-T7-transmission-caisse-ouverte`
  - Même nom dans deux dossiers (le rapport cumulé ne garde que la dernière capture de ce nom ; lis le journal de chaque appel) : `images-module-2-T1-transmission-proposition`, `images-module-2-T2-transmission-refus`, `images-module-2-T5-transmission-adresse-changee`, `images-module-2-T5-transmission-adresse-prise`, `images-module-2-T5-transmission-mot-de-passe`, `images-module-2-T6-transmission-mot-de-passe-identifiant`, `images-module-2-T7-transmission-caisse-ouverte`.
- **W29g**
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29g images-module-09 N9.4-importer-en-charge-type N9.4-contester-la-facture N9.4-facture-recue-a-traiter N9.4-facture-recue-achat-valide N9.4-facture-recue-charge N9.4-facture-recue-en-litige N9.4-facture-recue-importee N9.4-facture-recue-refusee N9.4-refuser-la-facture N9.4-refuser-sans-motif`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29g images-module-1d images-module-09-N9.4-contester-la-facture images-module-09-N9.4-facture-recue-a-traiter images-module-09-N9.4-facture-recue-achat-valide images-module-09-N9.4-facture-recue-charge images-module-09-N9.4-facture-recue-en-litige images-module-09-N9.4-facture-recue-importee images-module-09-N9.4-facture-recue-refusee images-module-09-N9.4-refuser-la-facture images-module-09-N9.4-refuser-sans-motif images-module-20-E20.8-facture-recue-compte-de-paiement images-module-20-F20.5-N9.4-facture-recue-a-traiter-document-lu`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29g images-module-20 F20.5-N9.4-facture-recue-a-traiter-document-lu`
- **W29h**
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29h images-module-09-exemples N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me X9.0-factures-recues-exemples X9.1-facture-recue-loyer X9.10-facture-recue-cadeaux X9.2-facture-recue-electricite-en-litige X9.2-facture-recue-electricite X9.3-facture-recue-telephone X9.5-facture-recue-gazole X9.6-facture-recue-hotel X9.7-facture-recue-fournitures-doublon X9.7-facture-recue-fournitures X9.7-refuser-doublon`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29h images-module-09-exemples X9.8-facture-recue-sous-traitance X9.9-achat-rattache-transport X9.9-facture-recue-transport`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29h images-module-1d images-module-09-exemples-X9.0-factures-recues-exemples images-module-09-exemples-X9.1-facture-recue-loyer images-module-09-exemples-X9.10-facture-recue-cadeaux images-module-09-exemples-X9.2-facture-recue-electricite-en-litige images-module-09-exemples-X9.2-facture-recue-electricite images-module-09-exemples-X9.3-facture-recue-telephone images-module-09-exemples-X9.5-facture-recue-gazole images-module-09-exemples-X9.6-facture-recue-hotel images-module-09-exemples-X9.7-facture-recue-fournitures-doublon images-module-09-exemples-X9.7-facture-recue-fournitures images-module-09-exemples-X9.7-refuser-doublon images-module-09-exemples-X9.8-facture-recue-sous-traitance`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29h images-module-1d images-module-09-exemples-X9.9-achat-rattache-transport images-module-09-exemples-X9.9-facture-recue-transport images-module-20b-F20b.3-X9.9-achat-rattache-transport-piece-ouvrable`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29h images-module-20b F20b.3-X9.9-achat-rattache-transport-piece-ouvrable`
- **W29i**
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29i images-module-03 F3.14-nouveau-produit-taux-des-dom`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29i images-module-06 F6.10-fiche-ticket-sans-bouton-avoir N6.10-avoirs-etablissement-montreuil-vu-s-haddad-propr N6.10-caisse-securisee-etablissement-montreuil-vu-s-ha N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop N6.10-clotures-caisse-etablissement-montreuil-vu-s-had N6.10-paiements-etablissement-montreuil-vu-s-haddad-pr N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p N6.10-relances-etablissement-montreuil-vu-s-haddad-pro`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29i images-module-12 N12.1-cloture-livre-police-etablissement-apres N12.1-cloture-livre-police-etablissement E12.1-nouveau-depot-estimation E12.1-nouveau-depot E12.6-a-faire-depots`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29i images-module-1d images-module-11-E11.1-tableau-de-bord-du-proprietaire images-module-12-E12.1-nouveau-depot-estimation images-module-12-E12.1-nouveau-depot images-module-12-E12.6-a-faire-depots images-module-23-E23.6-menu-etablissement-paiement-en-ligne images-module-23-E23.9-a-faire-etablissement-proprietaire images-module-23-N23.7-page-introuvable`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29i images-module-11 E11.1-tableau-de-bord-du-proprietaire`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29i images-module-23 N23.7-page-introuvable`
- **W29j**
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29j images-module-26 F26.20-menu-du-compte-panneau-proprietaire N26.20-avoirs-fournisseur-panneau-etablissement-vue-s-h N26.20-avoirs-panneau-etablissement-vue-s-haddad-propri N26.20-caisse-securisee-panneau-etablissement-vue-s-had N26.20-clients-panneau-etablissement-vue-s-haddad-propr N26.20-clotures-caisse-panneau-etablissement-vue-s-hadd N26.20-coordonnees-panneau-etablissement-vue-s-haddad-p N26.20-devis-panneau-etablissement-vue-s-haddad-proprie N26.20-e-reporting-panneau-etablissement-vue-s-haddad-p N26.20-inventaire-ouverture-panneau-etablissement-vue-s N26.20-livre-police-panneau-etablissement-vue-s-haddad N26.20-paiements-panneau-etablissement-vue-s-haddad-pro`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W29j images-module-26 N26.20-postes-reconnus-panneau-etablissement-vue-s-hadd N26.20-produits-panneau-etablissement-vue-s-haddad-prop N26.20-services-panneau-etablissement-vue-s-haddad-prop N26.20-societe-panneau-etablissement-vue-s-haddad-propr`
