# Consignes communes des lots AB1 à AB3 (écrans d'abonnement, quatre formules)

Tu corriges des pages HTML de la maquette de PILIQI, en français, selon un plan déjà fait. Trois dessinateurs travaillent en même temps, un sur AB1, un sur AB2, un sur AB3 : ne touche à aucune page d'un autre lot. AB4 ne se dessine pas maintenant.

Interdits :
- aucun `git` qui écrit (ni add, ni commit, ni push, ni checkout, ni stash, ni restore) ; `git status`, `git diff`, `git log`, `git show` sont permis ;
- ne touche ni à `CLAUDE.md`, ni à `.claude/`, ni à rien sous `/home/user/piliqiediteur`, ni à `EC/donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune), ni au dossier `EC/site-public/` ; ne supprime aucun fichier ;
- les dossiers `controles/`, `etude-u/`, `etude-v/`, `etude-w/` et `etude-abonnements/` se lisent seulement : seuls les trois scripts nommés ici s'y lancent (palette, copies, porte) ;
- de `palette_c.py`, seule l'étape `abonnement` se lance : jamais `appliquer`, `liste`, `essai` ni `compter` ; jamais `palette_v.py` ;
- Python toujours avec `python3 -I` ; tu ne vas sur aucun site.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`.

## Décision de l'éditeur du 19/12/2026

Le zéro erreur vaut pour le code, pas pour la maquette (`nouveau-piliqi.md` l. 41). Les écrans servent à l'éditeur pour voir à quoi PILIQI ressemble. Dans la maquette ne se corrige que ce qui changerait le code (une règle, une fonction, un droit, une mention, une façon de calculer) ou une erreur visible sur un seul écran. Les données d'exemple (montants, dates, noms, numéros, historiques) ne s'accordent plus d'une page à l'autre.

Pour toi :
- fais chaque changement du plan en entier : le plan ne porte que des règles, des fonctions, des droits et des mentions ;
- sur un même écran, les montants restent justes entre eux (lignes, totaux, TVA) : une erreur visible sur un seul écran se corrige ;
- ne cherche pas à accorder une page avec une autre page : une donnée d'exemple différente ailleurs n'est pas un problème ;
- les images se refont pour un écran nouveau ou changé, pas pour une seule correction de couleur (pages « palette seule », plus bas).

## À lire d'abord

1. `/tmp/claude-0/s/776445562285/scratchpad/etude-v/consignes-dessin-v.md`, sections « Ce que tu fais », « Contraste des captures », « Façons du plan V » et « Captures et LISEZMOI » : elles valent ici pour le métier, avec ce que ces consignes-ci remplacent. Ces consignes-ci priment. Ne lis pas ses autres sections, ni la chaîne de consignes qu'il demande de lire. Son paragraphe du 14/12/2026 est remplacé par la décision du 19/12/2026 ci-dessus. Remplacements à faire en le lisant :
   - « plan V » se lit « plan des abonnements » (fichiers ci-dessous) ;
   - les lots se lisent AB1 à AB3 ;
   - la passe P, déjà dans tes pages, reste telle quelle ; la palette à poser est celle de la passe C (plus bas) ;
   - les copies se refont par `copies_ab.py`, pas par `copies_bande_propre_v.py` (plus bas) ;
   - la porte est celle d'en bas ;
   - les questions sont QM155 à QM186.
2. `/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/plan.md` : la liste du début, le tableau « Lots », puis la section de ton lot, page par page.
3. `/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/plan.json` :
   - `lots["AB<n>"]` donne, pour chaque page, son chemin depuis EC, son compte, sa façon (`facon` et `facon_texte`) et TOUS ses changements. Chaque changement a son texte (`changements[].texte`), ses règles (`changements[].regles`) et sa ligne de bande exacte (`changements[].bande`) ;
   - `nouveaux_ecrans` : pour chaque écran nouveau, sa page de départ (`depart`), ce qui se montre, son état, son compte, ses textes (`textes`), ses règles et ses données.
4. `/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/questions.txt`, QM155 à QM186 :
   - l'option « a » s'applique partout (décision de Claude, option recommandée) ; les changements du plan la suivent déjà ;
   - QM182 et QM185 sont abandonnées : rien ne se fait pour elles ;
   - QM183 et QM184 sont réduites : seul ce que dit leur texte réduit se fait.
5. `/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/donnees-fixes-proposees.md` : les données des sociétés d'exemple que montrent les écrans nouveaux (formule, comptes, factures de PILIQI). Lis-le seulement ; n'écris rien dans `EC/donnees-fixes-des-images.md`.
6. Les règles : `/home/user/piliqiediteur/.claude/rules/abonnements-formules.md` (l. 21 à l. 67) et `abonnements.md`, en lecture seule. Les numéros de ligne du plan sont ceux d'aujourd'hui.

## État de départ

Le dossier de travail de `/tmp/claude-0/s/776445562285/scratchpad/maquette` est au commit `7464d804` (passe C). Chaque page du plan y est encore celle du commit `c88b3302`, sans la palette de la passe C ; seules trois pages ont déjà cette palette : `N25.16-avoir-de-piliqi`, `N25.16-virement-recu` et la page à part de E25.3. Vérifié avec `etude-abonnements/verif/essai-plan.py base 7464d804` : 140 pages lues, 0 problème. Les écrans nouveaux n'existent pas encore.

## Ordre de travail

1. **Textes.** Pour chaque page « claude » et « part » de ton lot, applique tous ses changements, à l'écran, puis ajoute à la fin de sa bande la ligne `bande` de chaque changement.
2. **Écrans nouveaux.** Crée-les depuis leur page de départ, prise après l'étape 1 et avant la palette (plus bas).
3. **Palette.** Pose la palette de la passe C sur toutes les pages de ton lot, sauf les copies : pages « claude », « part » et écrans nouveaux.
4. **Copies.** Refais-les avec `copies_ab.py`.
5. **Captures.** Recapture chaque écran changé ou nouveau, copies comprises. Une page « palette seule » ne se recapture pas.
6. **LISEZMOI.** Écris `images-module-1d/LISEZMOI-ECH-AB<n>.md`.
7. **Porte.** Lance-la, puis corrige jusqu'à 0 problème.

Une page corrigée après la palette (contraste, oubli) se repasse à la palette, puis ses copies se refont, puis tout se recapture.

## Bande

- L'écran change, la bande d'avant jamais. Chaque `<li>` d'avant reste identique, octet pour octet, à sa place et dans son ordre, la ligne de la passe P comprise.
- Les lignes nouvelles s'ajoutent à la fin, une par changement, dans l'ordre du plan : `<li><b>Changé</b> · …</li>`. Le texte est celui du champ `bande`, son étiquette (« Changé », « Ajout », « Retiré », « Données fixes ») en `<b>`.
- Aucun `sed` ni remplacement sur tout le fichier : chaque remplacement vise un seul endroit de l'écran, hors de `<aside class="annotation">`.
- Paires « a » → « b » : la porte vérifie que chaque texte « a » (8 caractères ou plus) est parti de l'écran et que chaque texte « b » y est, tel quel, espaces normalisés, « · » lu comme un espace. Écris « b » exactement comme le plan le donne, dans un seul élément de texte quand c'est possible.
- « Retiré · » : chaque texte cité avant « → » part de l'écran.
- La ligne Q24.1 d'avant reste telle quelle ; la ligne nouvelle « Q24.1 close » vient à la fin, comme le plan le dit.

## Palette de la passe C

Commande, une fois les textes faits, pour une ou plusieurs pages de ton lot (chemins depuis EC) :

`python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/palette_c.py abonnement images-module-24/N24.1-abonnement-actif.html [autres pages…]`

Ce que fait la commande :
- elle change les styles de la page (contraste AA en clair et en sombre) ;
- elle ajoute à la fin de la bande la ligne de la passe C : « Changé · contraste AA des couleurs hors de la palette … (… passe C du plan V) ».

Ce que tu dois savoir :
- Tu ne l'écris jamais à la main.
- Essaie d'abord avec `--essai` (n'écrit rien).
- Une page qui l'a déjà répond « rien à poser » : c'est le cas des trois pages de la passe C de l'état de départ, et d'une page déjà passée.
- La commande refuse une copie, une galerie et une page hors des lots AB. Si elle refuse ou signale quoi que ce soit, elle n'écrit rien : dis-le dans ton compte rendu.
- Dans `facon_texte` et dans les changements, « palette_c.py essai sur la page, puis sa ligne de bande ligne_de() » se lit : cette commande.

**Pages « palette seule »** : leur seul changement commence par « Ajout · aucun texte ne change ; la palette de la passe C seule ». Pour ces pages :
- rien ne change à l'écran ;
- la ligne de la passe C, posée par la commande, est leur seule ligne nouvelle : n'ajoute pas la ligne `bande` du plan ;
- leurs quatre images se gardent, sans capture ; leurs copies se refont par le script, sans capture non plus.

## Écrans nouveaux

- Pour chaque page de façon « nouveau », recopie sa page de départ (`nouveaux_ecrans[].depart`) sous le nom du plan. Prends-la après tes changements de l'étape 1, avant la palette. La page de départ ne change pas.
- Change l'écran comme le disent `nouveaux_ecrans` (compte, état, textes) et les changements de la page.
- Vide la liste de la bande de la page recopiée. Écris d'abord la première ligne, que donne `facon_texte` : `<li><b class="marque marque--nouveau">Nouvel écran</b> · …</li>`. Ensuite, une ligne par changement (champ `bande`).
- La palette se pose ensuite par la commande, comme sur les autres pages.
- Quatre images.
- Un écran nouveau qui part d'un autre écran nouveau (N24.1-abonnement-a-l-annee, N24.10-changer-votre-formule-fenetre) se crée après lui, depuis son état d'après l'étape 1 de cet écran, avant toute palette.
- **Deux écrans nouveaux de AB1 partent d'une page de AB2** :
  - `N24.10-changer-votre-formule-refus-poste-reconnu`, depuis `images-module-24/N24.4-resilier-refus-poste-reconnu.html` ;
  - `N24.4-resilier-a-l-annee`, depuis `images-module-24/N24.4-resilier-fenetre.html`.

  Pour chacun, le dessinateur de AB1 fait ceci, sans jamais ouvrir en écriture la page de AB2 :
  1. Il prend la page de départ au commit de base : `git -C /tmp/claude-0/s/776445562285/scratchpad/maquette show 7464d804:maquette-et-cahier/en-cours/images-module-24/N24.4-resilier-fenetre.html > <écran nouveau>`.
  2. Sur l'écran nouveau, il applique les changements que `plan.json` donne à la page de départ dans `lots["AB2"]` : à l'écran seulement, sans leurs lignes de bande.
  3. Il applique ensuite les changements propres à l'écran nouveau.

  Leur `facon_texte` dit « prise après son changement du lot AB1 » : lis « du lot AB2 ».

## Copies

Quand toutes les sources de ton lot sont finies, palette comprise :
1. `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/scripts/copies_ab.py AB<n> --essai` ;
2. puis la même commande sans `--essai`.

Ce que fait le script :
- chaque copie prend le HTML de sa source tel qu'il est ;
- sa bande garde ses lignes du commit `7464d804`, puis reçoit les lignes nouvelles de sa source ;
- son titre et sa description restent les siens.

Ne corrige jamais une copie à la main. Si tu corriges une source après coup, relance le script. Recapture ensuite chaque copie dont la source a changé d'écran ; une copie d'une page « palette seule » garde ses images.

## Captures et LISEZMOI

Captures, depuis EC, 12 noms au plus par appel :

`cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-AB<n> <dossier> <noms sans .html…>`

- Le rapport est `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-AB<n>/rapport-cumule.json`. Il ne doit garder aucune alerte qui contient « contraste » pour une page de ton lot.
- Une alerte « contraste » se corrige comme le dit « Contraste des captures » des consignes V : dans le `<style>` de la page, même famille de couleur, ligne de bande, recapture. Une page à part se corrige sur elle-même, jamais sur sa page d'origine.
- Une page « TROP HAUTE » à 390 px reçoit, juste avant `</head>`, `<style>@media (max-width:640px){main.main{max-height:7000px;overflow:hidden}}</style>`, puis se recapture.
- Si une capture échoue sans raison claire, relance-la une fois.

LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-AB<n>.md`. Il contient un court texte, puis un tableau dont l'en-tête est exactement :
`| Dossier | Page | Compte | Façon | Ce qui change | Règles |`
- Une ligne par page de ton lot, copies, pages « palette seule » et écrans nouveaux compris.
- « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte du lot

Quand tout est fait, lance, en une seule commande, avec ton lot à la place de AB<n>. Le verrou fait attendre ton tour quand un autre dessinateur lance la sienne ; compte jusqu'à 30 minutes.

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/verif/porte-lot-ab.py AB<n> --base 7464d804 --sans-comptes --avant /tmp/claude-0/s/776445562285/scratchpad/controles/resultats/porte-C`

- Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte.
- Un problème qui vient d'une page hors de ton lot (un autre dessinateur au travail) se dit dans le compte rendu, sans toucher à cette page.
- Ces avertissements ne bloquent rien (décision du 19/12/2026) :
  - un compte de contrôle plus haut qu'avant ;
  - une erreur d'un contrôle qui ne vérifie que l'accord des données d'exemple d'une page à l'autre (documents, personnes, dossiers, identifiants, établissements) ;
  - un groupe de copies d'un autre lot.

  Tu n'as pas à les faire tomber : dis-les dans le compte rendu.
- Les autres avertissements s'expliquent un par un.
- La sortie est aussi écrite dans `etude-abonnements/verif/o-porte-AB<n>.txt`.

## Ton compte rendu

Court, en français :
- le résultat de la porte (problèmes et avertissements) ;
- les pages corrigées, les écrans nouveaux, les copies refaites, les pages « palette seule » ;
- les alertes de contraste corrigées (page, élément, couleurs et contrastes avant et après) et les autres alertes nouvelles des captures ;
- un texte « avant » introuvable à l'écran, s'il y en a (ne l'invente pas) ;
- chaque contradiction trouvée entre le plan et une règle : ne tranche pas une contradiction de fond, fais le reste et dis-la.
