# Consignes communes des lots K1 à K3 (plan à part des caisses)

Tu corriges des pages HTML de la maquette de PILIQI, en français, selon un plan déjà fait. Un dessinateur par lot K. D'autres dessinateurs travaillent peut-être en même temps, sur les lots AB1 à AB3 (abonnements) ou sur les lots du plan W : ne touche à aucune page d'un autre lot, ni d'un autre plan.

Interdits :
- aucun `git` qui écrit (ni add, ni commit, ni push, ni checkout, ni stash, ni restore) ; `git status`, `git diff`, `git log`, `git show` sont permis, toujours avec `GIT_OPTIONAL_LOCKS=0` devant (`GIT_OPTIONAL_LOCKS=0 git -C … status`) : d'autres travaillent dans le même dépôt ;
- ne touche ni à `CLAUDE.md`, ni à `.claude/`, ni à rien sous `/home/user/piliqiediteur`, ni à `EC/donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune), ni au dossier `EC/site-public/` ; ne supprime aucun fichier ;
- les dossiers `controles/`, `etude-u/`, `etude-v/`, `etude-w/`, `etude-abonnements/` et `etude-caisses/` se lisent seulement : seuls les trois outils nommés ici s'y lancent (copies, captures, porte) ; jamais `palette_c.py` ni `palette_v.py` : aucune palette ne se pose dans ce plan ;
- Python toujours avec `python3 -I` ; tu ne vas sur aucun site.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`.

## Décision de l'éditeur du 19/12/2026

Le zéro erreur vaut pour le code, pas pour la maquette (`nouveau-piliqi.md` l. 41). Les écrans servent à l'éditeur pour voir à quoi PILIQI ressemble. Dans la maquette ne se corrige que ce qui changerait le code (une règle, une fonction, un droit, une mention, une façon de calculer) ou une erreur visible sur un seul écran. Les données d'exemple (montants, dates, noms, numéros, historiques) ne s'accordent plus d'une page à l'autre.

Pour toi :
- fais chaque changement du plan en entier : le plan réduit du 19/12/2026 ne garde que des règles, des fonctions, des mentions et des erreurs visibles sur un seul écran ;
- sur un même écran, les montants restent justes entre eux (lignes, totaux, TVA) ;
- ne cherche pas à accorder une page avec une autre page : une donnée d'exemple différente ailleurs n'est pas un problème.

## Option légère des listes (décision de Claude, option recommandée, 19/12/2026)

Aucune ligne ne s'ajoute à une liste. Sur chaque liste, la période choisie, les tuiles, l'onglet, le pied et le total suivent les seules lignes que la liste montre : c'est comme si sa période n'avait que ces lignes (`ecrans.md` l. 106). Les changements du plan le font déjà ; voici comment écrire ceux qui touchent au code de la page :

- **Période** : « Changé · filtre « Période » : l'option choisie passe de « Toutes les dates » à « X » ». Dans le `<select class="cx-sel" data-c="lxs" data-k="per">` de la page, ôte `selected=""` de l'option « Toutes les dates » et pose-le sur l'option « X ». La porte veut une seule option choisie, celle-là.
- **Champ « Du »** : « Changé · le champ « Du » du filtre prend la valeur 03/12/2027 ». Dans `<input data-c="regf" data-k="du" type="date" value=""/>`, écris `value="2027-12-03"` (forme AAAA-MM-JJ).
- **Tuile qui ne se marque plus choisie** (deux pages à part de K1 : celles de E9.3-liste-des-factures-transmission et de E6.2-factures-nature-et-recherche) : le plan donne une paire de balisage, du bouton `<button aria-pressed="true" class="cx-tile on" data-a="lxt" data-k="" data-v="" type="button">` au même bouton avec `aria-pressed="false" class="cx-tile"`. Écris le bouton d'après exactement comme le plan le donne (mêmes attributs, même ordre). La porte lit cette paire dans le code de la page, pas dans le texte de l'écran.
- **Lignes retirées** : « Retiré · « ligne 1 » ; « ligne 2 » → (raison) » : ôte chaque ligne entière (sa rangée `<tr>` ou sa carte `<article>`), pas seulement son texte.
- **Pied, total, barre de pages** : écris-les comme le plan le dit (« Affichage de 1 à N sur N résultats », « Total TTC : … », « 1 Suivant » avec « Suivant » grisé).
- **Renumérotations** (registres, `caisse-et-clotures.md` l. 155) : en un seul passage par page, avec une table « ancien → nouveau » appliquée en une fois, sur la valeur entière de chaque séquence.

## À lire d'abord

1. `/tmp/claude-0/s/776445562285/scratchpad/etude-v/consignes-dessin-v.md`, sections « Ce que tu fais » (sans son point « Journaux par page »), « Contraste des captures », « Façons du plan V » et « Captures et LISEZMOI » : elles valent ici pour le métier, avec ce que ces consignes-ci remplacent. Ces consignes-ci priment. Ne lis pas ses autres sections, ni la chaîne de consignes qu'il demande de lire. Remplacements à faire en le lisant :
   - « plan V » se lit « plan à part des caisses » (fichiers ci-dessous) ; les lots se lisent K1 à K3 ;
   - les passes P et C sont faites : leurs lignes de bande sont des lignes d'avant ; aucune palette à poser ;
   - les copies se refont par `copies_k.py` (plus bas), pas par `copies_bande_propre_v.py` ;
   - la porte est celle d'en bas ;
   - les questions sont QM115 à QM139 et QM190 à QM199.
2. `/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/plan.md` : la « Synthèse », les « Valeurs changées », puis, sous « Lots », la section de ton lot, page par page.
3. `/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/plan.json` : `lots["K<n>"]` donne, pour chaque page, son chemin depuis EC (`page`), son compte, sa façon (`facon` et `facon_texte`), sa page de départ ou d'origine (`source`) et TOUS ses changements. Chaque changement a son texte (`texte`), ses règles (`regles`) et sa ligne de bande exacte (`bande`). Il n'y a pas de liste `nouveaux_ecrans` : un écran nouveau se lit dans sa page du lot (plus bas).
4. `/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/questions.txt` : l'option « a » s'applique (décision de Claude, option recommandée), sauf ce que dit le champ `application` de la question dans `plan.json` (`questions["QM…"]`) ; une question abandonnée ou retirée ne fait rien. Les changements du plan suivent déjà ces choix.
5. `/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/donnees-fixes-proposees.md` : les lignes de données proposées (K1, K2, K13, K15, K23). Lis-le seulement ; n'écris rien dans `EC/donnees-fixes-des-images.md`.
6. Les règles, en lecture seule, dans `/home/user/piliqiediteur/.claude/rules/` : les numéros de ligne du plan sont ceux d'aujourd'hui (commit 23c780f5). Les six lignes écrites le 19/12/2026 pour ce plan : `charges-et-tva.md` l. 133 (assurance sans TVA, hors du prorata), `caisse-et-clotures.md` l. 154 (paiement noté hors de la caisse) et l. 155 (registre signé, six suites), `ecrans.md` l. 106 (compteurs d'une liste), `declaration-de-tva.md` l. 74 (ventes faites hors de PILIQI après l'arrivée), `comptabilite.md` l. 111 (trésorerie et CA3).

## Lots

| Lot | Pages | Changements | Façons |
|---|---|---|---|
| K1 | 35 | 189 | 24 « part » (dont 1 à créer), 11 « claude » |
| K2 | 34 | 64 | 23 « claude », 11 « part » |
| K3 | 18 | 30 | 13 « claude », 3 « nouveau » (N10.7), 2 « copie » |

## État de départ

Le dossier de travail de `/tmp/claude-0/s/776445562285/scratchpad/maquette` est au commit `7464d804` (passe C). Chaque page du plan y a les textes d'écran du plan (ceux du commit `c88b3302`) et, sauf six pages, la palette de la passe C avec sa ligne de bande :
- les six pages sans la palette sont des pages des lots V, que la passe C a laissées de côté (`etude-v/passe-c/passe-c-liste.json`, « exclues ») : `images-module-1d/images-module-06-E6.6-releves-compter-et-ecart.html`, la page à part à créer `images-module-1d/images-module-06-E6.6-releves-journee-cloturee.html` (sa page d'origine ne l'a pas), et les quatre pages à part de E23.7 (`…-E23.7-banque-versements-du-prestataire.html`, `…-E23.7-affecter-versement-du-prestataire-attente.html`, `-charge.html`, `-choix.html`) ;
- tu ne poses la palette sur aucune page, ni sur ces six-là : la porte le dit en avertissement ;
- ne change aucun style d'une page qui a la palette, sauf pour une alerte « contraste » des captures (plus bas).

Restent à créer : la page à part `images-module-1d/images-module-06-E6.6-releves-journee-cloturee.html` (K1) et les trois écrans nouveaux N10.7 (K3). La porte lancée « à blanc » sur ce départ (`etude-caisses/essai-k/o-porte-K<n>-a-blanc.txt`) montre ce que chaque lot doit faire tomber.

## Ordre de travail

1. **Textes.** Pour chaque page « claude » et « part » existante de ton lot, applique tous ses changements, à l'écran, puis ajoute à la fin de sa bande la ligne `bande` de chaque changement.
2. **Page à part à créer** (K1) et **écrans nouveaux** (K3) : plus bas.
3. **Copies** (K3) : refais-les avec `copies_k.py`, quand leur source est finie.
4. **Captures.** Recapture chaque page de ton lot, copies comprises : quatre images par page.
5. **LISEZMOI.** Écris `images-module-1d/LISEZMOI-ECH-K<n>.md`.
6. **Porte.** Lance-la, puis corrige jusqu'à 0 problème.

## Bande

- L'écran change, la bande d'avant jamais. Chaque `<li>` d'avant reste identique, octet pour octet, à sa place et dans son ordre, les lignes des passes P et C comprises.
- Les lignes nouvelles s'ajoutent à la fin, une par changement, dans l'ordre du plan : `<li><b>Changé</b> · …</li>`. Le texte est celui du champ `bande` : son étiquette (« Changé », « Ajout », « Retiré ») en `<b>`, le reste tel quel, ses règles entre parenthèses comprises, avec `&`, `<` et `>` écrits `&amp;`, `&lt;` et `&gt;`.
- Aucun `sed` ni remplacement sur tout le fichier : chaque remplacement vise un seul endroit de l'écran, hors de `<aside class="annotation">`.
- Paires « a » → « b » : la porte vérifie que chaque texte « a » (8 caractères ou plus) est parti de l'écran et que chaque texte « b » y est, tel quel, espaces normalisés, « · » lu comme un espace. Écris « b » exactement comme le plan le donne. Un changement qui vise une seule ligne d'une liste (« ligne … ») peut laisser « a » sur les autres lignes.
- « Retiré · » : chaque texte cité avant « → » part de l'écran.
- Le contrôle c-bande-ecran relit les paires de la bande : simulées sur les écrans « après » du plan, elles ne donnent aucune erreur (`etude-caisses/o-simulation-bande-ecran.txt`).

## Page à part à créer (K1)

`images-module-1d/images-module-06-E6.6-releves-journee-cloturee.html`, depuis `images-module-06/E6.6-releves-journee-cloturee.html` (sa `source` dans `plan.json`), qui ne change pas :
- recopie la page d'origine sous le nom du plan ;
- dans sa bande, écris d'abord une ligne « Correction proposée », sur le modèle des autres pages à part : `<li><b class="marque marque--correction">Correction proposée</b> · <b>E6.6</b> · …</li>` (ce que la page à part corrige, en une phrase) ;
- puis les lignes de la page d'origine, telles quelles ;
- puis une ligne par changement (champ `bande`) ;
- quatre images.

## Écrans nouveaux (K3)

Les trois pages N10.7 de `images-module-10/` (façon « nouveau », reprises du lot W6 du plan W) :
- leur page de départ est leur `source` : `images-module-1d/images-module-10-E10.4-tresorerie.html`, « prise après son changement de ce plan ». Cette page est du lot K2. Le dessinateur de K3 ne l'ouvre jamais en écriture :
  1. il prend la page de départ au commit de base : `GIT_OPTIONAL_LOCKS=0 git -C /tmp/claude-0/s/776445562285/scratchpad/maquette show 7464d804:maquette-et-cahier/en-cours/images-module-1d/images-module-10-E10.4-tresorerie.html > <écran nouveau>` ;
  2. il y applique, à l'écran seulement et sans leurs lignes de bande, les changements que `plan.json` donne à cette page dans `lots["K2"]` (les deux onglets « Aujourd'hui » et « Semaines à venir », la ligne sous « Fournisseurs à payer ») ;
  3. il applique ensuite les changements propres à l'écran nouveau : son état, l'onglet « Semaines à venir » ouvert, le contenu de l'onglet « Aujourd'hui » retiré, les textes de son état (chiffres de l'état « rempli » : ligne K23 de `donnees-fixes-proposees.md`) ;
- vide la liste de la bande de la page recopiée. Écris d'abord la première ligne, que donne `facon_texte` : `<li><b class="marque marque--nouveau">Nouvel écran</b> · onglet “Semaines à venir” de la “Trésorerie” de SAS Mobile Express ; état “…”</li>`. Ensuite, une ligne par changement (champ `bande`) ;
- change le `<title>` et la description de la page pour cet écran ;
- les styles de la page de départ viennent avec elle (palette de la passe C comprise) : n'en change aucun ;
- quatre images.

## Copies (K3)

Les deux copies de `images-module-11/N11.2-lecture-seule.html` (dans `images-module-1d/` et `images-module-1c/`). Quand la source est finie :
1. `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-caisses/scripts/copies_k.py K3 --essai` ;
2. puis la même commande sans `--essai`.

Ce que fait le script : chaque copie prend le HTML de sa source tel qu'il est ; sa bande garde ses lignes du commit `7464d804`, puis reçoit les lignes nouvelles de sa source ; son titre et sa description restent les siens. Ne corrige jamais une copie à la main. Si tu corriges la source après coup, relance le script, puis recapture les copies.

## Captures et LISEZMOI

Captures, depuis EC, 12 noms au plus par appel :

`cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-K<n> <dossier> <noms sans .html…>`

- Le rapport est `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-K<n>/rapport-cumule.json`. Il ne doit garder aucune alerte qui contient « contraste » pour une page de ton lot.
- Une alerte « contraste » se corrige comme le dit « Contraste des captures » des consignes V : dans le `<style>` de la page, même famille de couleur, ligne de bande, recapture. Une page à part se corrige sur elle-même, jamais sur sa page d'origine.
- Une page « TROP HAUTE » à 390 px reçoit, juste avant `</head>`, `<style>@media (max-width:640px){main.main{max-height:7000px;overflow:hidden}}</style>`, puis se recapture.
- Si une capture échoue sans raison claire, relance-la une fois.

LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-K<n>.md`. Il contient un court texte, puis un tableau dont l'en-tête est exactement :
`| Dossier | Page | Compte | Façon | Ce qui change | Règles |`
- Une ligne par page de ton lot, copies et écrans nouveaux compris.
- « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte du lot

Quand tout est fait, lance, en une seule commande, avec ton lot à la place de K<n>. Le verrou fait attendre ton tour quand un autre dessinateur lance sa porte ; compte jusqu'à 30 minutes.

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-caisses/verif/porte-lot-k.py K<n> --base 7464d804 --avant /tmp/claude-0/s/776445562285/scratchpad/controles/resultats/porte-C`

Ce qu'elle vérifie : les quatre images de chaque page, plus récentes que la page ; le rapport de capture ; la bande (lignes d'avant gardées, lignes nouvelles ; « Correction proposée » d'une page à part à créer ; « Nouvel écran » d'un écran nouveau) ; chaque paire, chaque retrait, chaque période choisie et chaque champ « Du » ; la palette de la passe C encore là où la page de base l'avait ; les copies ; le LISEZMOI ; aucune page ni image changée hors des plans K, AB et W ; les contrôles de `controles/tout.py`, puis `c-caisses` (contrôle de l'étude des caisses), sur le dossier de travail.

- Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte.
- Un problème qui vient d'une page hors de ton lot (un autre dessinateur au travail) se dit dans le compte rendu, sans toucher à cette page.
- Ces avertissements ne bloquent rien (décision du 19/12/2026) :
  - un compte de contrôle plus haut qu'avant ;
  - une erreur d'un contrôle qui ne vérifie que l'accord des données d'exemple d'une page à l'autre (documents, personnes, dossiers, identifiants, établissements) ou de `c-caisses` (il compare des pages entre elles ; ses règles « compteur » d'une tuile et « grand-total » lisent une liste comme toute l'histoire, alors que la tuile suit la période) ;
  - des pages des plans AB et W changées, dessinées en même temps ;
  - un groupe de copies d'un autre lot ou d'un autre plan ;
  - la palette de la passe C absente d'une des six pages des lots V.

  Tu n'as pas à les faire tomber : dis-les dans le compte rendu.
- Les autres avertissements s'expliquent un par un.
- La sortie est aussi écrite dans `etude-caisses/verif/o-porte-K<n>.txt`.

## Ton compte rendu

Court, en français :
- le résultat de la porte (problèmes et avertissements) ;
- les pages corrigées, la page à part créée, les écrans nouveaux, les copies refaites ;
- les alertes de contraste corrigées (page, élément, couleurs et contrastes avant et après) et les autres alertes nouvelles des captures ;
- un texte « avant » introuvable à l'écran, s'il y en a (ne l'invente pas) ;
- chaque contradiction trouvée entre le plan et une règle : ne tranche pas une contradiction de fond, fais le reste et dis-la.
