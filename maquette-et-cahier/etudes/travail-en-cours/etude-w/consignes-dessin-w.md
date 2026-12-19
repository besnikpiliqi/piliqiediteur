# Consignes communes des lots W (W1, W1b, W2, W3, W6)

Tu corriges des pages HTML de la maquette de PILIQI, en français, selon un plan déjà fait. Chaque dessinateur a un lot W. Pendant ce temps, d'autres dessinateurs font les lots AB1 à AB3 (abonnements) : ne touche à aucune page d'un autre lot.

Interdits :
- aucun `git` qui écrit (ni add, ni commit, ni push, ni checkout, ni stash, ni restore) ; `git status`, `git diff`, `git log`, `git show` sont permis ;
- ne touche ni à `CLAUDE.md`, ni à `.claude/`, ni à rien sous `/home/user/piliqiediteur`, ni à `EC/donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune) ; ne supprime aucun fichier ;
- `EC/site-public/` : seul le lot W3 y écrit, et seulement ses pages (SP10, SP14, SP15) ;
- les dossiers `controles/`, `etude-u/`, `etude-v/`, `etude-w/`, `etude-caisses/` et `etude-abonnements/` se lisent seulement : seuls les deux scripts nommés ici s'y lancent (copies, porte) ; jamais `palette_c.py` ni `palette_v.py` ;
- Python toujours avec `python3 -I` ; tu ne vas sur aucun site.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`.

## Décision de l'éditeur du 19/12/2026

Le zéro erreur vaut pour le code, pas pour la maquette (`nouveau-piliqi.md` l. 41). Les écrans servent à l'éditeur pour voir à quoi PILIQI ressemble. Dans la maquette ne se corrige que ce qui changerait le code (une règle, une fonction, un droit, une mention, une façon de calculer) ou une erreur visible sur un seul écran. Les données d'exemple (montants, dates, noms, numéros) ne s'accordent plus d'une page à l'autre.

Le plan W a été réduit dans ce sens le 19/12/2026 : il ne garde que des fonctions, des règles, des droits, des mentions, des calculs, des écrans nouveaux et des erreurs visibles sur un seul écran.

Pour toi :
- fais chaque changement du plan en entier ;
- sur un même écran, les montants restent justes entre eux (lignes, totaux, TVA) ;
- ne cherche pas à accorder une page avec une autre page : une donnée d'exemple différente ailleurs n'est pas un problème ;
- les images se refont pour un écran nouveau ou changé, pas pour une page dont l'écran ne change pas (plus bas).

## Ordre des lots

1. **W1**, puis **W1b**, **W2**, **W3**, et enfin **W6**.
2. **W2 vient après W1.** Ses écrans nouveaux N5.13, N5.14, N5.15 et N7.12 partent de pages de W1 (`images-module-1d/images-module-05-E5.5-totaux-par-taux.html`, `images-module-1d/images-module-05-E5.6-fiche-achat.html`, `images-module-19/N19.8-etiquettes-de-prix.html`), prises après leurs changements de W1. W2 ne commence qu'une fois la porte de W1 à 0 problème.
3. W1b, W3 et W6 ne partent d'aucune page d'un autre lot W.
4. **AB4 attend W3.** Le bouton « Demander un devis » de SP8 (AB4) ouvre « Écrire à l'éditeur », que W3 ajoute avec SP10. AB4 ne se dessine qu'une fois la porte de W3 à 0 problème.
5. Les lots W ne partagent aucune page avec les lots AB ni avec les lots K (vérifié le 19/12/2026).

## À lire d'abord

1. `/tmp/claude-0/s/776445562285/scratchpad/etude-v/consignes-dessin-v.md`, sections « Ce que tu fais », « Contraste des captures », « Façons du plan V » et « Captures et LISEZMOI ». Elles valent ici pour le métier, avec ce que ces consignes-ci remplacent. Ces consignes-ci priment. Ne lis pas ses autres sections, ni la chaîne de consignes qu'il demande de lire. Son paragraphe du 14/12/2026 est remplacé par la décision du 19/12/2026 ci-dessus. En le lisant :
   - « plan V » se lit « plan W » (fichiers ci-dessous) ; les lots se lisent W1, W1b, W2, W3, W6 ;
   - les passes P et C sont faites : leurs lignes de bande sont des lignes d'avant ; aucune palette à poser ;
   - les copies se refont par `copies_w.py` (plus bas), pas par `copies_bande_propre_v.py` ;
   - la porte est celle d'en bas ;
   - les questions sont celles du point 4 ;
   - le point « Journaux par page » ne vaut que si un changement de ton lot le demande ; la ligne sur `EC/site-public/` est remplacée par les interdits d'en haut.
2. `/tmp/claude-0/s/776445562285/scratchpad/etude-w/plan.md` :
   - « Réduction du 19/12/2026 (à lire d'abord) » ;
   - « 2. Façons et porte des lots W » ;
   - « 5. Écrans nouveaux », seulement les écrans de ton lot (les sections W4 et W5 sont remplacées) ;
   - « 6. Pages à part à créer » ;
   - « 7. Détail par lot », la section de ton lot, page par page.
3. `/tmp/claude-0/s/776445562285/scratchpad/etude-w/plan.json`. Il prime sur `plan.md`.
   - `lots["<ton lot>"]` donne, pour chaque page, son chemin depuis EC, son compte, sa façon (`facon` et `facon_texte`) et TOUS ses changements. Chaque changement a son texte (`changements[].texte`), ses règles (`changements[].regles`) et sa ligne de bande exacte (`changements[].bande`).
   - `nouveaux_ecrans` : pour chaque écran nouveau, sa page de départ (`depart`), ce qui se montre, son état, son compte, ses textes (`textes`), ses règles et ses données.
   - `pages_a_part_a_creer` : la page à part à créer et sa page d'origine.
4. `/tmp/claude-0/s/776445562285/scratchpad/etude-w/questions.txt`, QM140 à QM154 :
   - l'option « a » s'applique partout (décision de Claude, option recommandée) ; les changements du plan la suivent déjà ;
   - seules QM140 (W2), QM149 (W1, W1b), QM153 et QM154 (W1b) touchent encore les lots W ; les autres sont nées des lots W4 et W5, remplacés, ou sont passées aux lots K ;
   - un changement qui cite QM181 renvoie à `etude-abonnements/questions.txt` (option a).
5. `/tmp/claude-0/s/776445562285/scratchpad/etude-w/donnees-fixes-proposees.md` : les données que montrent les écrans nouveaux. Lis-le seulement ; n'écris rien dans `EC/donnees-fixes-des-images.md`.
6. Les règles que cite chaque changement, dans `/home/user/piliqiediteur/.claude/rules/`, en lecture seule. Les numéros de ligne du plan sont ceux d'aujourd'hui.

## État de départ

Le dossier de travail de `/tmp/claude-0/s/776445562285/scratchpad/maquette` est au commit `7464d804` (passe C). Chaque page du plan W y a déjà la palette de la passe C et sa ligne de bande. Les écrans nouveaux et la page à part à créer n'existent pas encore.

Vérifié avec `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w/verif/essai-plan-w.py base 7464d804` : 142 pages lues, 40 textes d'avant lus, 0 problème.

## Ordre de travail dans ton lot

1. **Textes.** Pour chaque page « claude », « cabinet », « part » et « part-passe-c » de ton lot, applique tous ses changements, à l'écran, puis ajoute à la fin de sa bande la ligne `bande` de chaque changement.
2. **Page à part à créer** (W1b seulement), comme plus bas.
3. **Écrans nouveaux.** Crée-les depuis leur page de départ, prise après l'étape 1 quand elle est dans ton lot, ou après son lot W s'il vient avant le tien.
4. **Copies** (W3 seulement) : refais-les avec `copies_w.py`.
5. **Captures.** Recapture chaque écran changé ou nouveau, copies comprises. Une page dont l'écran ne change pas ne se recapture pas.
6. **LISEZMOI.** Écris `images-module-1d/LISEZMOI-ECH-<lot>.md`.
7. **Porte.** Lance-la, puis corrige jusqu'à 0 problème.

Une page corrigée après coup (contraste, oubli) se recapture, et ses copies se refont puis se recapturent.

## Bande

- L'écran change, la bande d'avant jamais. Chaque `<li>` d'avant reste identique, octet pour octet, à sa place et dans son ordre, les lignes des passes P et C comprises.
- Les lignes nouvelles s'ajoutent à la fin, une par changement, dans l'ordre du plan : `<li><b>Ajout</b> · …</li>`. Le texte est celui du champ `bande`, tel quel ; son étiquette (« Changé », « Retiré », « Ajout ») va en `<b>`. La porte cherche chaque ligne `bande` du plan dans la bande, balises ôtées.
- Aucun `sed` ni remplacement sur tout le fichier : chaque remplacement vise un seul endroit de l'écran, hors de `<aside class="annotation">`.
- Paires « a » → « b » : la porte vérifie que chaque texte « a » (8 caractères ou plus) est parti de l'écran et que chaque texte « b » y est, tel quel, espaces normalisés, « · » lu comme un espace. Écris « b » exactement comme le plan le donne, dans un seul élément de texte quand c'est possible.
- Un changement qui ne vise qu'une ligne d'une liste, ou que le titre (« (titre) »), peut laisser le texte « a » ailleurs (autres lignes, pied de page) : il doit seulement y être une fois de moins.
- « Retiré · » : chaque texte cité avant « → » part de l'écran.

## Façons du plan W

- **claude** et **cabinet** : la page se corrige à sa place ; quatre images recapturées.
- **part** : page à part existante de `images-module-1d/`, corrigée à sa place ; sa page d'origine ne change jamais.
- **part-passe-c** (W1 : `images-module-1d/images-module-19-E19.1-produits-lecture-seule.html`) : page à part que la passe C a créée. Elle existe au commit `7464d804`. Elle se corrige comme une page « part » : ses lignes de bande d'avant (« Correction proposée » et la ligne de la passe C comprises) restent telles quelles, les nouvelles s'ajoutent à la fin.
- **part-a-creer** (W1b : `images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule.html`, depuis `images-module-05/E5.9-prix-de-vente-lecture-seule.html`) : copie de la page d'origine sous le nom du plan. Sa bande commence par une ligne `<li><b class="marque marque--correction">Correction proposée</b> · <b>E5.9</b> · …</li>` qui dit ce que la page corrige. Suivent les lignes de la page d'origine, telles quelles, puis une ligne par changement. Quatre images. La page d'origine ne change pas.
- **copie** (W3 : les deux pages à part de R26.1) : voir « Copies ».
- **nouveau** : voir « Écrans nouveaux ».
- **Écran qui ne change pas** (W3 : les deux pages F26.20) : leur seul changement commence par « Ajout · ligne de bande seule ». Rien ne change à l'écran. Ajoute la ligne `bande` à la fin de la bande, telle quelle. Les quatre images se gardent, sans capture. La porte vérifie que l'écran est celui du commit `7464d804`.

## Écrans nouveaux

- Pour chaque page de façon « nouveau », recopie sa page de départ (`nouveaux_ecrans[].depart`) sous le nom du plan. La page de départ ne change pas.
- Prends la page de départ telle qu'elle est quand tu crées l'écran : après tes changements de l'étape 1 si elle est dans ton lot ; après le lot W1 pour les écrans de W2 qui partent d'une page de W1.
- Change l'écran comme le disent `nouveaux_ecrans` (compte, état, textes) et les changements de la page.
  - Le compte qui regarde est celui de `nouveaux_ecrans[].compte`. Quand il n'est pas celui de la page de départ, l'en-tête et le menu changent comme le dit un changement de la page.
  - Ce qui reste de la page de départ et n'appartient pas à l'écran nouveau se retire, comme le disent ses changements « Retiré ».
  - Chacun des « textes de cet état » (changement « Ajout · textes de cet état : « … » ; « … » ») doit être à l'écran, tel quel : la porte le vérifie. Un texte cité avec “ ” s'écrit avec “ ” à l'écran.
- Vide la liste de la bande de la page recopiée. Écris d'abord la première ligne, que donne `facon_texte` : `<li><b class="marque marque--nouveau">Nouvel écran</b> · …</li>`. Ensuite, une ligne par changement (champ `bande`).
- Quatre images. Une longue page du site public (SP14, SP15) peut sortir en parties (`-1`, `-2`…) : la porte l'accepte.
- Couleur des mots d'état : `/tmp/claude-0/s/776445562285/scratchpad/etude-u/etats-et-couleurs.md`, comme le dit le changement.

## Copies

Quand les sources de ton lot sont finies :
1. `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts/copies_w.py W3 --essai` ;
2. puis la même commande sans `--essai`.

Ce que fait le script :
- chaque copie prend le HTML de sa source tel qu'il est ;
- sa bande garde ses lignes du commit `7464d804`, puis reçoit les lignes nouvelles de sa source ;
- son titre et sa description restent les siens.

Ne corrige jamais une copie à la main. Si tu corriges une source après coup, relance le script, puis recapture la copie.

## Captures et LISEZMOI

Captures, depuis EC, 12 noms au plus par appel :

`cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`

- Exemple : `bash …/cap-lot.sh ECH-W1 images-module-1d images-module-05-E5.6-fiche-achat`. Le dossier peut être `site-public` (W3).
- Le rapport est `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json`. Il ne doit garder aucune alerte qui contient « contraste » pour une page de ton lot.
- Une alerte « contraste » se corrige comme le dit « Contraste des captures » des consignes V : dans le `<style>` de la page, même famille de couleur, ligne de bande, recapture. Une page à part se corrige sur elle-même, jamais sur sa page d'origine.
- Une page du panneau « TROP HAUTE » à 390 px reçoit, juste avant `</head>`, `<style>@media (max-width:640px){main.main{max-height:7000px;overflow:hidden}}</style>`, puis se recapture.
- Si une capture échoue sans raison claire, relance-la une fois.

LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-<lot>.md`. Il contient un court texte, puis un tableau dont l'en-tête est exactement :
`| Dossier | Page | Compte | Façon | Ce qui change | Règles |`
- Une ligne par page de ton lot, copies, pages dont l'écran ne change pas et écrans nouveaux compris.
- « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte du lot

Quand tout est fait, lance, en une seule commande, avec ton lot (W1, W1b, W2, W3 ou W6) à la place de `<lot>`. Le verrou fait attendre ton tour quand un autre dessinateur lance la sienne ; compte jusqu'à 30 minutes.

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w/verif/porte-lot-w.py <lot> --base 7464d804 --sans-comptes --avant /tmp/claude-0/s/776445562285/scratchpad/controles/resultats/porte-C`

- Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte.
- Un problème qui vient d'une page hors de ton lot (un autre dessinateur au travail) se dit dans le compte rendu, sans toucher à cette page.
- Ces avertissements ne bloquent rien (décision du 19/12/2026) :
  - un compte de contrôle plus haut qu'avant ;
  - une erreur d'un contrôle qui ne vérifie que l'accord des données d'exemple d'une page à l'autre (documents, personnes, dossiers, identifiants, établissements) ;
  - des fichiers changés des lots AB ou K, dessinés en même temps ;
  - un groupe de copies d'un autre lot.

  Tu n'as pas à les faire tomber : dis-les dans le compte rendu.
- Les autres avertissements s'expliquent un par un.
- La sortie est aussi écrite dans `etude-w/verif/o-porte-<lot>.txt`.

## Ton compte rendu

Court, en français :
- le résultat de la porte (problèmes et avertissements) ;
- les pages corrigées, les écrans nouveaux, la page à part créée, les copies refaites, les pages dont l'écran ne change pas ;
- les alertes de contraste corrigées (page, élément, couleurs et contrastes avant et après) et les autres alertes nouvelles des captures ;
- un texte « avant » introuvable à l'écran, s'il y en a (ne l'invente pas) ;
- chaque contradiction trouvée entre le plan et une règle : ne tranche pas une contradiction de fond, fais le reste et dis-la.
