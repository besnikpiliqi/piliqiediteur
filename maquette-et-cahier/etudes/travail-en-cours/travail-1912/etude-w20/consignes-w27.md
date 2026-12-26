# Lot W27 : réduit à W27i, l'e-reporting par journée (vague A)

L'éditeur a retiré l'option « Caisse » : la caisse reste comprise dans le forfait de tout établissement d'une société « Entreprise » (`W/travail/W27/ANNULE.md`). Les sous-lots W27a à W27h sont retirés : `lots/W27a.json` à `lots/W27h.json` n'ont plus ni écran ni page à corriger et portent la raison dans leur champ `retire` ; leur contenu d'avant est gardé dans `W/travail/W27/retires/`. Ne dessine rien de la caisse en option, ni prix, ni case, ni page « sans caisse ». Un cabinet d'expertise comptable, qui n'a pas de caisse, relève du lot W28 (`W/consignes-w28.md`).

Il reste un lot, **W27i**, et seulement sa part de la vague A : les **14 entrées** de `pages_a_corriger` (8 pages vivantes et 6 variantes). Les 10 entrées de `renvoyees_a_la_vague_c` ne se touchent pas maintenant (elles se dessineront avec la vague C, `W/travail/ecrans-vagues/vague-a.md`). Tu travailles seul, sans commit. Lis d'abord, en entier :
- `W/consignes-w20.md` (interdits, marques de travail, captures, LISEZMOI) et `W/consignes-w29.md` (copie « avant », porte de la vague A, captures, citations à mettre à jour) ;
- `W/lots/W27i.json` : `pages_a_corriger` (chemin exact, ce qui change, texte qui doit disparaître et texte qui doit apparaître, variantes `figees`) et `exclus` (variante figée qui ne se touche pas) ;
- les deux règles du lot, dans les règles en vigueur (`/home/user/piliqiediteur/.claude/rules/`, commit 84734c3d, en lecture seule) : `facture-electronique.md` l. 100 (les ventes aux particuliers se déclarent par journée ayant des opérations, à la date de chaque vente, et les paiements par jour d'encaissement, jamais d'après le contenu d'une clôture) et `caisse-et-clotures.md` l. 52 (la clôture du jour montre le net de ses ventes aux particuliers, que l'e-reporting de la journée recoupe) ;
- chaque page à corriger, avec sa capture claire 1280.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`, EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`.

## Lot W27i · e-reporting par journée

- Ce qui change : l'e-reporting des ventes aux particuliers se déclare par journée, d'après les ventes à leur date, et les paiements par jour d'encaissement ; l'e-reporting de la journée recoupe la clôture du jour, qui n'en est pas la source.
- 13 pages (« Impôts et taxes », fenêtres « Noter un dépôt », déclarations de l'exercice, et leurs copies 1d) : « à partir des Z de caisse » devient « à partir des ventes de chaque journée » :
  - `images-module-1d/images-module-03-E3.12-declarations-cabinet-exercice-2026.html` (W27i-C1) ;
  - `images-module-10/F10.12-impots-et-taxes-quatrieme-acompte.html` (C4) et sa copie 1d (C5) ;
  - `images-module-17/F17.20-083-impots-et-taxes-troc-multimedia.html` (C6) et sa copie 1d (C7) ;
  - `images-module-17/N17.10-impots-et-taxes-depot-note.html` (C9) et sa copie 1d (C10) ;
  - `images-module-17/N17.10-impots-et-taxes-noter-un-depot-proprietaire.html` (C13) et sa copie 1d (C14) ;
  - `images-module-17/N17.10-noter-un-depot-fenetre-proprietaire.html` (C17) et sa copie 1d (C18) ;
  - `images-module-18/F18.8-F17.20-083-impots-et-taxes-troc-multimedia.html` (C20) et sa copie 1d (C21).
- `site-public/SP3-facture-electronique.html` (C24) : « ventes aux particuliers à chaque clôture du jour » devient « ventes aux particuliers de chaque journée ».
- Rien d'autre ne change sur ces pages (ni date, ni montant, ni état, ni nom), sauf les trois points de « Ce qui vaut pour le lot » que la porte exige : marques de travail, citations mortes, ligne « Changé ».
- La page d'origine `images-module-03/E3.12-declarations-cabinet-exercice-2026.html` est une variante figée (son texte diffère de sa copie 1d) : ne la touche pas. Aucune page de `renvoyees_a_la_vague_c` ne se touche.
- Ces 14 pages sont dans l'espace de la société ou sur le site public : leur menu ne change pas. L'outil de la vague A (`vague_a.py`, `W/consignes-w29.md`) ne fait rien pour W27i : tout ce lot se fait à la main.

## Ce qui vaut pour le lot

- **Pages vivantes.** Une page à corriger est donnée par son chemin exact : corrige ce fichier-là. Les variantes listées dans `figees` et dans `exclus` ne se touchent pas, ni aucun fichier `depart-*`.
- **Copie avant.** Juste avant de modifier une page, copie-la telle quelle, octet pour octet, dans `W/travail/W27/avant/W27i/<chemin avec / remplacé par __>`, sans jamais écraser une copie déjà faite :
  `c=<chemin> ; d=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/avant/W27i/$(echo "$c" | sed 's#/#__#g') ; mkdir -p "$(dirname "$d")" ; if [ ! -e "$d" ]; then cp -p "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/$c" "$d"; fi`
  (exemple : `W/travail/W27/avant/W27i/images-module-17__N17.10-impots-et-taxes-depot-note.html`). Sans cette copie, la porte compte la page comme non dessinée.
- **Marques de travail héritées.** Les pages C1, C4, C5, C9, C10, C13, C14, C17 et C18 portent encore, hors de la bande, des classes de travail (`ajout`, `correction`) et leur `data-etiquette`. Ôte-les comme le dit `W/consignes-w20.md` l. 47 : l'élément reste, seule la marque part (classes `ajout`, `ajout-col`, `ajout-ligne`, `correction`, `correction--ligne`, `correction--bloc`, `correction--suite`, et les `data-etiquette` « Ajout », « Correction proposée », « Nouvel écran », « Nouveau », « Changé », « Retiré »), avec, dans le même attribut `class`, les modificateurs `ajout--…` et `correction--…` qui ne faisaient que la place du cadre, selon la règle de `W/consignes-w29.md`, « Marques de travail héritées ». La porte les refuse (section E).
- **Citations mortes de la bande.** Les bandes des pages C1 à C21 citent `comptabilite.md` l. 104 (toutes) et l. 106 (toutes sauf C4 et C5), lignes qui n'existent plus (le fichier a 80 lignes) ; la porte les refuse (section C, « au-delà de sa fin »). Remplace seulement ces numéros, sans changer le texte des lignes (décision de Claude, option recommandée) :
  - `comptabilite.md l. 104` (la page « Impôts et taxes » ne montre que les échéances notées ou remises) devient `comptabilite-cloture-banque-et-tresorerie.md l. 51` ;
  - `comptabilite.md l. 106` (la dernière estimation de l'impôt sur les sociétés remise par le cabinet) devient `comptabilite-cloture-banque-et-tresorerie.md l. 53`.
  Les autres citations des bandes restent telles quelles.
- **Bandes.** Chaque page corrigée ajoute, à la fin de la liste de sa bande `<aside class="annotation">`, une ligne « Changé » nouvelle qui cite `facture-electronique.md l. 100` et `caisse-et-clotures.md l. 52`, par exemple :
  - pages C1 à C21 : `<li><b>Changé</b> · « à partir des Z de caisse » devient « à partir des ventes de chaque journée » : les ventes aux particuliers se déclarent par journée, à la date de chaque vente, jamais d'après une clôture ; l'e-reporting de la journée recoupe la clôture du jour (facture-electronique.md l. 100 ; caisse-et-clotures.md l. 52).</li>`
  - page C24 : `<li><b>Changé</b> · « ventes aux particuliers à chaque clôture du jour » devient « ventes aux particuliers de chaque journée » : les ventes aux particuliers se déclarent par journée, à la date de chaque vente, jamais d'après une clôture ; l'e-reporting de la journée recoupe la clôture du jour (facture-electronique.md l. 100 ; caisse-et-clotures.md l. 52).</li>`
  Ne recopie jamais une ligne déjà dans une bande. Aucune citation de règle ni de question hors de la bande.
- **Vocabulaire.** Jamais « magasin ».

## Captures, porte, compte rendu

- Avant chaque série de captures : `df -h /` ; s'il reste moins de 2 Go, arrête-toi et dis-le dans ton compte rendu.
- Captures, depuis EC, un dossier et 12 noms au plus par appel, avec un délai de 600 000 ms :
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W27i images-module-1d images-module-03-E3.12-declarations-cabinet-exercice-2026 images-module-10-F10.12-impots-et-taxes-quatrieme-acompte images-module-17-F17.20-083-impots-et-taxes-troc-multimedia images-module-17-N17.10-impots-et-taxes-depot-note images-module-17-N17.10-impots-et-taxes-noter-un-depot-proprietaire images-module-17-N17.10-noter-un-depot-fenetre-proprietaire images-module-18-F18.8-F17.20-083-impots-et-taxes-troc-multimedia`
  - `... cap-lot.sh ECH-W27i images-module-10 F10.12-impots-et-taxes-quatrieme-acompte`
  - `... cap-lot.sh ECH-W27i images-module-17 F17.20-083-impots-et-taxes-troc-multimedia N17.10-impots-et-taxes-depot-note N17.10-impots-et-taxes-noter-un-depot-proprietaire N17.10-noter-un-depot-fenetre-proprietaire`
  - `... cap-lot.sh ECH-W27i images-module-18 F18.8-F17.20-083-impots-et-taxes-troc-multimedia`
  - `... cap-lot.sh ECH-W27i site-public SP3-facture-electronique`
- La langue du navigateur est déjà réglée par l'outil de capture (Chromium lancé avec `--lang=fr-FR`, `LANG=fr_FR.UTF-8`, contexte `fr-FR`, fuseau `Europe/Paris`) : ne change rien.
- Le rapport `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-W27i/rapport-cumule.json` ne doit garder, pour tes pages, aucune alerte « contraste », « page trop haute » ni « texte coupé », ni, à 1 280 px, « défilement de côté » ou « élément hors de l'écran ». La porte lit « contraste », « page trop haute », « défilement de côté » et « élément hors de l'écran » ; « texte coupé » ne l'est pas par la porte : lis-le toi-même dans le rapport. Contraste : dans le `<style>` de la page (`W/consignes-w20.md` l. 67) ; page trop haute : `W/consignes-w20.md` l. 51. Une page recapturée remplace ses alertes dans le rapport cumulé.
- Alerte que la page avait déjà avant toi : capture aussi sa copie « avant » pour le vérifier, dans un dossier à toi, jamais dans EC. Contraste, page trop haute, défilement de côté et élément hors de l'écran : la porte les refuse quand même ; corrige-les, dans le `<style>` de la page seulement. Un « texte coupé ? » que la copie « avant » a déjà, sur le même élément, ne vient pas de ton dessin : il ne se corrige pas dans ce lot, parce que l'entrée ne le demande pas et que rien d'autre ne change ; nomme-le dans ton compte rendu (décision de Claude, option recommandée).
- LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-W27i.md`, un court texte, puis le tableau d'en-tête exact `| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |`, une ligne par page corrigée.
- Liste des fichiers créés ou changés, chemins relatifs au dépôt de la maquette (`maquette-et-cahier/en-cours/...`) : les 14 pages, leurs 4 images chacune et le LISEZMOI, dans `W/travail/W27/W27i-a-commiter.txt`.
- Porte de la vague A : `cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20 && flock verif/porte.lock python3 -I verif/porte-lot-w29.py --lot W27i`. Ton lot est fait quand elle n'affiche aucune ligne de W27i en A, B, C et E, et qu'aucune entrée de W27i ne reste sous « Reste à dessiner ». Le code de sortie reste 1 à cause des sections F et G (pages à retirer et liens à relier, travail du coordinateur après le dessin).
- `W/verif/porte-lot-w27.py` n'est plus la porte de W27i : il compte encore les mêmes 14 entrées, mais lit d'abord une copie des règles d'avant le commit 84734c3d, et non les règles en vigueur. Ne le lance pas pour ce lot et ne le change pas (il sert aussi à W28).
- Compte rendu court, en français : résultat de la porte, pages corrigées, ce que tu n'as pas pu faire et pourquoi.
