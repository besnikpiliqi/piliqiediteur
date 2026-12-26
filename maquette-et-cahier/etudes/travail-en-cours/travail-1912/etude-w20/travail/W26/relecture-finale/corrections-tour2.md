# Lot W26 : corrections du tour 2 (après la vérification indépendante)

Source : `relecture-finale/verification.md` (points 1 à 11). Chaque page changée est toujours sa copie d'avant plus les étapes
de `travail/W26/finitions/finitions.py`, rejouées et vérifiées (`finitions.py verifier` : 225 pages, 0 problème).

Copies d'avant ce tour : `travail/W26/avant-finitions-tour2/`.
- `pages/` : 80 pages, une par fichier, « / » devenu « __ ».
  - 75 pages ont été copiées avant le premier changement.
  - Les 5 pages du livre de police changées plus tard (alerte de B9, ci-dessous) ont été recalculées avec le `finitions.py`
    du tour 1 (`outils/finitions.py`, `attendu()`). Le calcul donne exactement la copie déjà faite pour les 70 autres pages
    qu'il connaît (70 égales, 0 différente).
- `captures/` : les 300 images d'avant des 75 premières pages.
- `outils/` (finitions.py, liens_finitions.py, reindexer_finitions.py, essai_porte_e.py, scripts de la chaîne),
  `moteur/` (relier.py, verifier.py, decisions.py, LISEZMOI.md, _reliure.json), `dessin-26b/cap.js`.
- `lisezmoi/` (LISEZMOI-ECH-W26a et W26b), `listes/` (a-commiter.txt, a-publier-v21.json), `journaux/` (sorties du tour 1),
  `liens-effectifs.json` (relevé de tous les liens avant ce tour).

Les preuves de ce tour sont dans `travail/W26/finitions-tour2/` : outils, `o-*.txt`, `clics/`.

## Décisions de Claude appliquées

- « (décision de Claude, option recommandée) » s'écrit une seule fois, sans parenthèses doublées. Dans les bandes, on lit
  « …, selon QW26a-1 (décision de Claude, option recommandée) ; … » (`DCQ` dans finitions.py).
- Deux exceptions étroites restent, chacune prouvée par falsification sur l'état final : la règle 7 de `moteur/verifier.py`
  et la section E de la porte W26b. Elles sont écrites avec leur preuve dans `maquette-cliquable/moteur/LISEZMOI.md` et dans
  `images-module-1d/LISEZMOI-ECH-W26b.md`, section « Exceptions étroites ». Les chiffres sont ceux de la dernière passe (voir
  « Vérifications »).
- B9 : la règle `livre-de-police-et-occasion.md` l. 34 prime. Un rachat sans pièce est refusé, et une pièce ne se complète
  jamais après coup.
  - F21.1-198, -202 et -206 sont alignées sur les pages corrigées. Le rachat 2027-147 a sa pièce : carte nationale
    d'identité n° K4TR8N2PX, du 09/05/2022, préfecture du Rhône. Il n'y a plus ni « Pièce manquante 1 » ni « Manquante ».
  - Le reste de ces pages ne change pas, et la bande est mise à jour.
- Captures plus anciennes que leur page, hors des pages que je change : laissées (décision du 19/12 : pas de recapture de
  masse). C'est écrit dans les deux LISEZMOI.

## Points de la vérification

### 1 · Q2 : tuile « À faire » et parenthèses doublées — fait

**Tuile.** `q2_retirer_programmer_0633` retire la ligne « 0633 Programmer l'approbation des comptes 2027 » et baisse d'un
chacun de ces compteurs :
- la tuile « À faire N · 8 urgentes » ;
- la carte ;
- « Tout », « Pour information », « Tous les dossiers » et « Lebrun Mobile ».

Sur les 50 pages de `qw26a1-programmer-0633.txt`, la tuile égale maintenant « Tout ».

**Bandes.** `q2_bandes` réécrit, dans la bande seule et en une seule passe, chaque phrase qui comptait l'« À faire » avant
ce retrait (`Q2_BANDES`). Exemples : « passent à 44 entrées » → 43, « les 43 lignes de l'accueil gardées » → 42, « « Pour
information » 14 et « Lebrun Mobile » 6 » → 13 et 5. Si un ancien nombre reste, la passe s'arrête en erreur (`Q2_RESTES`). Les lignes touchées
sont dans `finitions-tour2/q2-lignes-de-bande.txt`.

**Parenthèses doublées.** Sur les 54 pages, « (QW26a-1, (décision de Claude, option recommandée)) » devient « selon QW26a-1
(décision de Claude, option recommandée) ».

**Preuves.**
- `finitions-tour2/outils/preuves_tour2.py` (`o-preuves-tour2.txt`) :
  - « Q2 : 50 pages contrôlées ». Sur chaque page, la tuile, la carte, « Tout », « Tous les dossiers » et le nombre de
    lignes de la liste sont égaux.
  - Dans la bande, chaque phrase visée par ses motifs (« passent à N entrées », « « À faire » N (la tuile… », « restent N »,
    « disent N », « Cette page montre N entrées », « Pour information » et « Lebrun Mobile ») donne le nombre de la page.
    Les autres phrases de la bande sont tenues par `Q2_RESTES`.
  - « parenthèses doublées : 0 », sur toutes les pages html de `en-cours`, hors `depart-*`.
- Recherche dans tous les html et les `.md` de `en-cours` de « , (décision de Claude » et de « (QW26a-[0-9], (déc » : aucun
  résultat.
- Les 50 pages sont recapturées. Sur `images-module-13/R13.1-accueil-proprietaire-clair-1280.webp`, la tuile montre
  « À faire 43 · 8 urgentes » et la bande dit « passent à 43 entrées ».

### 2 · Pages « À traiter » retirées — fait

`R15.2-a-traiter-retire` et `F18.2-R15.2-a-traiter-retire` portent l'étiquette `Q2b` : c'est une suite de Q2, sans bouton
retiré. Elles disent maintenant :
- « Programmer l'approbation des comptes 2027 » (5 dossiers) ;
- « Cinq lignes « Pour information » » ;
- l'écran 216 avait 29 lignes (Urgent 4, Cette semaine 15, À planifier 10) ;
- « Tous 29 ».

Le contrôle de la réindexation pour Q2 attend un seul « Ouvrir » retiré. `Q2b` garde au contraire le contrôle par défaut, plus
strict : aucun élément ne disparaît ni n'apparaît, et aucun libellé ne change. Ce contrôle passe.

Les deux pages et leurs 8 images sont dans `a-commiter.txt` (10 lignes nouvelles).

Preuve : `preuves_tour2.py` vérifie que chaque nouveau texte est là une fois et qu'aucun ancien ne reste (« 6 dossiers »,
« Six lignes », « Tous 30 », « À planifier (11) », « 30 lignes »).

### 3 · Bande de R18.4 juriste — fait

Dans la bande, « cinq dossiers » devient « quatre dossiers ». L'« À faire » du juridique y est maintenant « approbation à
programmer et délai passé », sans 2777 ni IFU. La ligne « Changé » dit pourquoi : Marc L. n'a pas de rôle dans 0655, dont
l'IFU reste au portefeuille du signataire.

Preuve : `preuves_tour2.py` vérifie la bande (« quatre dossiers », plus « cinq dossiers » ni « 2777 et IFU à déposer ») et
compte les rangées du tableau : 4.

### 4 et 6 · TVA vue par l'expert-comptable déclaré (C3 et les autres pages TVA de Jean P.) — fait

`tva_ecd` s'applique aux 16 pages listées par la vérification. Les copies `depart-*` sont gelées et ne sont pas touchées.
Rien n'y est plus adressé au propriétaire, et rien n'y suppose un cabinet lié :
- sous-titre « CA3 trimestrielle, déposée par vous hors de PILIQI et notée ici » ;
- message « Crédit de TVA saisi par la société : … à vérifier · … Vous le confirmez ou le corrigez » ;
- carte « Crédit de TVA de départ de la société », placée sur les déclarations de la société, avec « Saisi par la société,
  ce montant est à vérifier : vous le confirmez ou le corrigez » (ou « Ce montant est vérifié ») ;
- état « À vérifier » ;
- tuile « À déposer hors de PILIQI » au lieu de « Préparée en janvier » ;
- période en cours déposée par lui, hors de PILIQI, puis notée.

Le message de refus d'un solde positif reste cité mot pour mot, comme sa règle le cite. Citations : cabinets.md l. 16, l. 77
et l. 83 ; declaration-de-tva.md l. 24 ; prorata-et-credit-de-tva.md l. 38, l. 43 et l. 45.

Preuves :
- `preuves_tour2.py` : sur les 16 pages, le corps hors bande ne contient aucun mot de `TVA_ECD_INTERDITS` (« votre
  comptable », « Votre crédit », « Faites vérifier », « Préparée en janvier », « par le cabinet », « cabinet lié »,
  « votre expert-comptable », « votre TVA », …).
- Capture `images-module-14/N14.2-tva-ca3-notee-vue-expert-comptable-declare-clair-1280.webp`, regardée.

Hors de ces 16 pages, des pages non TVA de Jean P. gardent encore des tournures de cabinet lié (voir « Restes dits »).

### 5 · « Échanges » de Jean P. — fait, cause trouvée

**Cause.** Dans `relier.py`, l'entrée « hors » « Échanges » est reliée par classement des candidats. La « partie maison »
de ce libellé est la partie 18. L'entrée menait donc au fil « Paie » `18:N18.4-expert-comptable-variables-du-mois`.

**Correction.**
- `relier.py` reçoit `ENTREES_DU_MENU_FIXEES` : la ligne (Jean P., « Échanges ») mène à `15:N15.1-echanges-expert-comptable`,
  avant tout classement.
- Dans les parties 15 et 18, l'entrée n'est pas « hors ». Là, `liens_finitions.py --explicites` pose la même cible en
  décision fixe : 16 décisions « Échanges Jean P. », en plus des 3 de B4.
- Seule la liste elle-même garde « affichage » (`ECHANGES_GARDES`). La page `N15.1-echanges-sans-echange`, d'abord gardée en
  « affichage », mène maintenant elle aussi à la liste.

Preuves :
- `finitions-tour2/outils/echanges_jean_p.py` (`o-echanges-jean-p.txt`) : {'juste': 87} sur 87 pages de Jean P. qui ont
  « Échanges ».
- Clics réels dans Chromium sur publie-tout, sans clic forcé ni clic en JS (`finitions-tour2/clics/`, `clics.json`), sur les
  87 pages :
  - 59 arrivent sur `15:N15.1-echanges-expert-comptable`. C'est le cas de `14:E14.2-tva-credit-a-verifier`,
    `15:N15.1-echanges-sans-echange`, `18:N18.4-expert-comptable-variables-du-mois`, `18:N18.5-expert-comptable-dsn-notee`
    et des pages de la partie 17.
  - Sur la liste elle-même, le clic ne change rien, comme voulu.
  - Sur 27 pages, le clic est impossible : une fenêtre ouverte couvre le menu (`clics-fenetre.json`, élément qui reçoit le
    clic : `div.voile`, `div.ov` ou `pile-m__voile modal-m`). Leur lien est pourtant `../15/N15.1-echanges-expert-comptable.html`
    (26 pages) ou `N15.1-echanges-expert-comptable.html` (1 page). Un clic réel n'y atteint pas le menu tant que la fenêtre
    est ouverte, comme partout dans la maquette.
  - 0 erreur JS.

### 6 · voir point 4

### 7 · C5 et les champs de date — fait

`dessin-26b/outils/cap.js` lance Chromium avec `--lang=fr-FR` et l'environnement `LANG=fr_FR.UTF-8`, `LANGUAGE=fr_FR:fr`.

Un champ de date vide rend alors « jj/mm/aaaa ». Comparaison des modes de lancement dans `/dev/shm/t2/essai-canal/compare.txt`
(mémoire vive, volatile) ; essai gardé dans `finitions-tour2/essai-canal/`.

Toutes les pages de ce tour sont recapturées ainsi. Sur la capture de C5,
`images-module-14/E14.1-fenetre-ajouter-une-charge-expert-comptable-declare-clair-1280.webp`, on lit « Date de paiement
jj/mm/aaaa », « Date de la pièce 01/12/2027 » et « Mois de TVA décembre 2027 ». La capture de F21.1-206 montre
« Délivrée le jj/mm/aaaa ».

### 8 · B9 : F21.1-206, -198 et -202 — fait (décision de Claude ci-dessus)

**F21.1-206.** `rachat_avec_piece` donne au rachat 2027-147 sa pièce et l'état « Contrôlé ». La pastille « Pièce
manquante » de sa ligne disparaît, le filtre « Pièce manquante » passe à 0, et l'alerte « 1 rachat sans pièce d'identité »
disparaît. La ligne de bande sur la couleur de cette pastille (« en rouge → en orange ») ne vaut plus : elle est retirée.

**Fenêtres de 198, 202 et 206.** La fenêtre « Compléter la pièce d'identité » de PAR-041 (198), de 2027-801 (202) et de
2027-127 (206) montrait « Manquante ». Elle reprend maintenant la pièce que la ligne du même rachat montre déjà au livre
(`fenetre_piece_du_livre`) :
- PAR-041 : passeport n° PL5RZVPFE, 18/03/2021, préfecture de police de Paris ;
- 2027-801 : carte nationale d'identité n° E7TXA3R9D, 20/10/2017, préfecture de la Loire-Atlantique ;
- 2027-127 : carte nationale d'identité n° C0DZAFA0N, 03/01/2016, préfecture du Rhône.

Ces trois fenêtres restent des fenêtres d'un rachat dont la pièce est déjà saisie. La bande et une « Note » le disent.

**Défaut trouvé en chemin.** Les 5 pages B9 du tour 1 et F21.1-206 montraient encore l'alerte « 1 rachat sans pièce
d'identité … Ajoutez-la en mention datée ». C'est contraire à la l. 34, et la vérification ne l'avait pas relevé.
`rachat_avec_piece` la retire : une seule fois par page, sinon erreur. Les pages concernées sont :
- `images-module-21/N21.1-cloture-livre-police-etablissement` ;
- dans `images-module-22` : `F21b.3-livre-de-police-phrase-du-cabinet`,
  `N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph`, `N21b.3-cloture-livre-police-etablissement-confirmation` et
  `-apres`.

**F21.1-077.** Sa « Note » est gardée.

**Preuves.**
- Porte W26b, section F : 0 problème. Le contrôle B9 y vérifie l'absence de « Manquante », de `lpid` et de « Pièce
  manquante 1 ».
- `preuves_tour2.py` :
  - « pages F21.1 contrôlées, fenêtre comprise : 3 » ;
  - « pages du livre sans rachat sans pièce : 8 » ;
  - sur F21.1-206, filtre à 0 et K4TR8N2PX hors de la bande.
- Captures regardées : la fenêtre montre la pièce, il n'y a plus d'alerte et les filtres sont à 0.

### 9 · Liens sans page juste — reste dit (accepté par la vérification)

`finitions/liens-restants.json` compte 529 groupes et 3 110 liens sans page juste du compte (535 groupes à la vérification).
Sur ces 3 110 liens, 129 onglets « Synthèse » ont maintenant le repli marqué « Autre exemple » (point 11). Restent en défaut
2 981 liens : 703 entrées de menu et 2 278 onglets.

Le bilan disait « page juste existe » pour ces 129 replis : c'était un faux libellé. La cible est l'accueil d'un autre membre,
pas une page juste du compte. `bilan()` de `liens_finitions.py` dit maintenant « aucune page juste » pour eux (code des
décisions inchangé ; `--bilan` seul relancé, sans la chaîne ; `finitions-tour2/o-liens-bilan.txt`).

Les liens « Paie et DSN » et « Juridique » de Paul R. sur 0641 mènent encore aux pages de 0427 sans marque « Autre
exemple ». Ils sont dans cette liste (« autre dossier », 5 liens chacun) et restent à dessiner.

Le repli « Synthèse » est traité au point 11.

### 10 · Captures d'avant le lot — reste dit (décision du 19/12)

Les pages de la liste que ce tour ne change pas gardent leurs captures, plus anciennes que la page. Ce sont des pages où
seule la barre d'onglets ou la bande a changé. C'est écrit dans `LISEZMOI-ECH-W26a.md` (ligne « Captures ») et
`LISEZMOI-ECH-W26b.md` (ligne B7).

Chaque page changée par ce tour a ses quatre captures, plus récentes qu'elle, et dans la liste (voir « Listes »).

### 11 · Mineurs — faits

**« Banque » de 0633.** L'expression `APRES` de `liens_finitions.py` ne compte plus « etat- » : « état de rapprochement »
est le nom d'une page de départ. Les trois « Banque » d'Inès B. mènent à `16:F16.17-banque-etat-de-rapprochement`, en
décision fixe (`BANQUE_0633`). Ce sont ceux de `16:F16.17-controles-ecart-du-rapprochement`,
`18:R18.1-onglets-role-sans-acces-paie-0633-ines-b` et `…-juridique-0633-ines-b`.

Effet de ce changement d'`APRES`, mesuré :
- La falsification « état d'après » de la porte W26b reste refusée 7 fois sur 7.
- La comparaison des liens effectifs de toute la maquette (159 850 éléments, `o-liens-effectifs-comparer.txt`) donne
  199 écarts, tous voulus :
  - 111 « Synthèse » ;
  - 83 « Échanges » de Jean P. ;
  - 3 « Banque » ;
  - le filtre « Pièce manquante 1 → 0 » de F21.1-206, compté une fois comme élément retiré et une fois comme élément
    nouveau.

**Repli « Autre exemple » de « Synthèse ».** Un onglet « Synthèse » sans page juste du même compte mène à l'accueil du même
dossier dessiné pour un autre membre du cabinet. Il est marqué « Autre exemple », sur 129 liens. Ce repli n'est jamais posé
sur un bouton dont la décision W26b a été recalée : `replis-non-poses.json` est vide.

**QW26a-2 du LISEZMOI.** La ligne dit maintenant « Paie 0512, Paie 0655, Paie et Juridique 0719 de Claire D. ».

**Preuve par clics réels** (`clics.json`) :
- les 3 « Banque » arrivent sur `16:F16.17-banque-etat-de-rapprochement` ;
- 3 « Synthèse » (14:R14.1-journal-clotures, 18:R18.2-paie-et-dsn-proprietaire-sans-role,
  16:N16.4-banque-apres-validation-proposition-affectation) arrivent sur l'accueil d'un autre membre ;
- l'élément porte la classe `essai-exemple`, et la bande « Qui regarde » nomme l'autre compte.

## Outils changés (copies d'avant dans `avant-finitions-tour2/`)

- `finitions/finitions.py` : Q2 (tuile et `q2_bandes`), `DCQ`, `Q2b`, R18.4 juriste, `tva_ecd` (16 pages),
  `rachat_avec_piece` (retrait de l'alerte, sans paramètre de fenêtre gardée), `fenetre_piece_du_livre`, entrées B9 de 198,
  202 et 206. Copies intermédiaires de ce tour : `finitions-tour2/copies-intermediaires/` (finitions.avant-b9.py, finitions.avant-alerte.py, liens_finitions.avant-sans-echange.py).
- `finitions/liens_finitions.py` : `APRES` sans « etat- », `ECHANGES_JEAN_P`, `BANQUE_0633`, repli « Synthèse », recalées
  écartées du repli (`replis-non-poses.json`), bilan qui compte les replis, `ECHANGES_GARDES` réduit à la liste. Après la
  chaîne, seul le libellé du bilan pour les replis a changé (« aucune page juste ») : copie d'avant ce dernier changement dans
  `finitions-tour2/copies-intermediaires/liens_finitions.avant-libelle-bilan.py`.
- `finitions/reindexer_finitions.py` :
  - Un élément de fenêtre « Compléter la pièce d'identité Rachat n° X du … » va à la fenêtre du même rachat, si chacune est
    seule de son rachat parmi les éléments non appariés (`FENETRE_B9`).
  - Il le fallait parce que le libellé de la fenêtre contient sa ligne « Pièce d'identité », que B9 change.
  - Sans ce changement, la première relance de la chaîne s'arrêtait sur « B9 ne doit retirer que « Compléter » du rachat
    2027-147 » (sortie gardée dans `finitions-tour2/copies-intermediaires/o-reindex-analyse-2-echec.txt`).
  - Le contrôle de B9 n'est pas changé. Rapport : pour les trois pages, 0 élément disparu et 0 nouveau ; seul le libellé de
    la fenêtre change, et à 206 le filtre « Pièce manquante 1 → 0 ».
- `finitions/essai_porte_e.py` : étendu, pas affaibli. Il liste chaque bouton qui prend la branche sans être refusé par la
  porte d'avant. Pour chacun, il compare la décision recalée, la décision appliquée et l'entrée des finitions, et écrit
  PROBLÈME si elles diffèrent ou si un refus de la porte d'avant tombe hors de la branche.
- `maquette-cliquable/moteur/relier.py` : `ENTREES_DU_MENU_FIXEES`.
- `dessin-26b/outils/cap.js` : Chromium en français.
- Nouveaux, dans `finitions-tour2/outils/` :
  - pages_changees, capturer_tour2, preuves_tour2, echanges_jean_p, tva_jean_p, menus_jean_p, menus_explicites,
    banque_f1617, liens_effectifs ;
  - `finitions-tour2/clics/` : faire_cas.py, clics.js et clics-fenetre.js, copies du clics.js de la vérification sur le
    port 8782.

## Captures

`capturer_tour2.py` lance Chromium en français, avec le `cap.js` ci-dessus : clair et sombre, 1280 et 390.
- Première passe : 76 pages, 304 images, 0 manquante.
- Puis 3 pages F21.1 : 12 images.
- Puis F21.1-206 et les 5 pages de l'alerte : 24 images.

En tout, 81 pages : les 80 pages changées et C5. Toutes ont leurs quatre images plus récentes que la page.

Alertes du rapport (`finitions-tour2/rapport-captures.json`) :
- « page trop haute », sur 38 pages à 390, réduites à 16 383 px ;
- « élément hors de l'écran », sur la rangée des filtres du livre de police et des en-têtes de tableaux ;
- « texte coupé ? INPUT » sur C5, déjà dite au tour 1 ;
- contraste 3,77 de « Confirmer le crédit », « Noter une CA3 » et « Noter la CA3 » en clair, sur `E14.2-tva-credit-a-verifier`
  et `E14.2-noter-une-ca3`. C'est d'avant le lot : 9 pages de Jean P. sont dites au tour 1, à corriger dans un lot de
  contraste.

Les captures du tour 1 des 5 pages de l'alerte et de C5 ont été remplacées sans copie : leurs pages d'avant sont dans
`avant-finitions-tour2/pages/` (C5 n'a pas changé). De l'image d'avant de C5, il ne reste qu'un extrait, la bande des dates
(1 760 × 200), dans `relecture-finale/verif/vues/c5-dates.png` de la vérification.

## Chaîne d'intégration de la maquette cliquable v21

La chaîne est la même qu'au tour 1 (`o-chaine-w26a.txt`, corrections.md), lancée une seule fois à la fois. `faire-decisions.py`
et « suite » ne sont pas relancés.

Le premier passage de ce tour s'est fait avant B9, l'alerte et `N15.1-echanges-sans-echange`. Le second, après, s'est arrêté
à la réindexation (voir `reindexer_finitions.py`). Il a été repris à partir de la réindexation, sur l'étape 1 déjà faite
(`/dev/shm/t2/chaine3.sh`, journal `finitions-tour2/o-chaine3-pilote.txt`). Étapes :
1. `etape1-inventaires.sh` : ok.
2. `reindexer_finitions.py`, analyse puis `--ecrire`, et `reindexer_contexte.py --ecrire` : ok.
3. `liens_finitions.py --explicites` : 115 décisions (en-tête administrateur 40, M2 27, B4 21, Échanges Jean P. 16, B11 8,
   Banque 0633 3).
4. `integrer.py appliquer` : ok.
5. `relier.py` : ok.
6. `--generiques` : 1 999 décisions.
7. `chaine-finitions.sh` (`o-chaine-finitions-2.txt`) :
   - relier code 0, 36 545 entrées reliées ;
   - 36 « RÉSULTAT : OK » ;
   - assembler code 0 : 36 parties, 3 676 pages, 189 fichiers, 77,7 Mo.

## Vérifications (état final)

- `finitions.py verifier` : 225 pages, 0 problème ; `essai` : 0 erreur.
- Porte W26a : 0 problème, 32 avertissements, les mêmes que dans `relecture-finale/verif/o-porte-w26a.txt`.
- Porte W26b : sections A à F à 0 problème, 343 avertissements.
  - Ce sont les 346 de la vérification, moins les trois « fichier suivi changé » de F21.1-198, -202 et -206, désormais
    pages des finitions.
  - Aucun avertissement nouveau.
- Les portes officielles ont été lancées en dernier, après la porte d'avant la section E, qui écrit les mêmes fichiers.
- `verifier.py` officiel, sur les 36 parties : toutes OK.
- Exception de la règle 7 :
  - Le vérificateur d'avant l'exception, relancé sur les 36 parties, ne trouve d'erreur que dans la partie 16 : 185 erreurs,
    toutes de la règle 7 (`finitions/o-verifier-16.txt`, résumé `finitions-tour2/o-verifier-ancien-resume.txt`).
  - `essai_regle7.py` (`finitions/o-essai-regle7.txt`) : l'exception permet exactement ces 185 entrées. Chaque trait faussé
    est refusé 185 fois sur 185. Les 185 liens portent « Autre exemple ».
- Exception de la section E :
  - La porte d'avant (`verif/o-porte-lot-w26b-ancienne-E.txt`) donne E à 14 problèmes et F à 0.
  - `essai_porte_e.py` (`finitions/o-essai-porte-e.txt`) :
    - 15 boutons prennent la branche ; la porte d'avant en refuse 14, et aucun hors de la branche ;
    - le quinzième, « Banque » de F16.17, porte exactement la décision recalée (égales : True) ;
    - falsifications : autre dossier 11/11, autre compte 8/8, état d'après 7/7, non appliquée 15/15, lien effectif
      différent 14/14.
  - Le « identiques : False » de la première ligne vient de ce quinzième bouton.
- `controle-valeurs.py` : 810 écarts, contre 764 à la vérification. Il y en a 46 nouveaux et 0 disparu : 36 « Synthèse » et
  10 « Échanges », tous posés par W26-finitions dans ce tour (`finitions-tour2/o-controle-valeurs-ecarts-nouveaux.txt`).
- Essais `essai-v21` (`finitions/essais-finitions.sh`, serveur sur le port 8765 lancé et arrêté par son PID), identiques au
  tour 1 et à la vérification :
  - tout : 0 erreur ;
  - fenêtres : 1 043 pages, 0 erreur ;
  - menu : 0 erreur JS ;
  - gestes : 104 sortes, 380 essais, 178 réagissent, 118 rien, 84 introuvables, 0 erreur ;
  - en-tête : 0 erreur JS.
- `preuves_tour2.py` : 0 problème.

## Listes

**a-commiter.txt.** `liste-commit.py` donne 1 750 lignes, contre 1 728 au tour 1 : 22 lignes nouvelles et aucune retirée.
- Les 22 nouvelles sont les 2 pages « À traiter » avec leurs 8 images, et les 12 images de F21.1-198, -202 et -206.
- Tous les chemins sont relatifs à `scratchpad/maquette` et existent. Aucun n'est gelé.
- Les 80 pages changées dans ce tour sont dans la liste avec leurs quatre images, plus récentes que la page : 0 problème
  (`finitions-tour2/pages-changees-tour2.txt`).
- `a-commiter-en-attente.txt` est vide.

**a-publier-v21.json.** `moteur/a_publier.py publie-tout`, lancé sans `--publie` : 45 fichiers, les mêmes chemins qu'au
tour 1, tous présents. `etat-publie-publie-tout.json` n'est pas touché.

**LISEZMOI.**
- `LISEZMOI-ECH-W26a.md` : lignes Q2 (tuile, pages « À traiter ») et QW26a-2, et ligne « Captures ».
- `LISEZMOI-ECH-W26b.md` : lignes B5, B7 et B9, section « Exceptions étroites » avec ses preuves, et ligne « Liens ».
- `maquette-cliquable/moteur/LISEZMOI.md` : règle 7, `ENTREES_DU_MENU_FIXEES`, section E, repli « Synthèse », `APRES`,
  « Banque ».

## Restes dits

- Liens sans page juste du compte : 3 110 liens en 529 groupes (`liens-restants.json`). 129 ont le repli « Autre exemple » ;
  2 981 restent en défaut, dont Paul R. 0641 vers 0427 sans « Autre exemple ».
- Captures plus anciennes que leur page, hors des pages de ce tour : décision du 19/12.
- Tournures de cabinet lié sur des pages non TVA de Jean P., hors du point 6 (`finitions-tour2/o-tva-jean-p.txt`) : sur 88
  pages, « par le cabinet » 81 fois, « cabinet lié » 10, « votre expert-comptable » 8, « votre TVA » 1. Par exemple :
  - au fond de C5, « Validée par le cabinet » et « Telle que votre tableau de bord la compte » ;
  - les pages « Paie » N18.x : « votre expert-comptable ».

  Ce sont des pages d'avant le lot, à reprendre dans un lot de textes de l'expert-comptable déclaré.
- La galerie `images-module-15/index.html` dit encore « « À traiter » (216) retiré : où va chacune de ses 30 lignes ». La page
  dit maintenant 29. Ce fichier, d'un lot antérieur (8fbabcff), n'est pas changé par ce lot et n'est pas dans la liste : le
  changer ajouterait un fichier hors du lot. À faire à la prochaine mise à jour de cette galerie.
- Recherche dans toutes les galeries `images-module-*/index.html` de « 30 lignes », « 6 dossiers », « Six lignes », « cinq
  dossiers », « 44 entrées », « À faire » 43 à 47 et « 2777 et IFU ». Trois résultats :
  - celui du module 15, ci-dessus ;
  - « ses 6 dossiers » au module 13 : un autre membre, sans rapport avec 0633 ;
  - au module 18, « vue par Marc L., juriste : cinq dossiers ». Cette galerie est déjà dans la liste et déjà changée par le
    lot. Corrigé : « quatre dossiers (0633 Lebrun Mobile retiré : sa lettre de mission ne prévoit pas le juridique, selon
    QW26a-1) ». Copie d'avant : `avant-finitions-tour2/pages/images-module-18__index.html`. Les portes W26a et W26b,
    relancées après, donnent toujours 0 problème, 32 et 343 avertissements, sans aucun nouveau. La liste est inchangée.
    Les galeries ne sont pas des pages de la maquette cliquable.
- « Voir les 30 actions » (34 pages) : les 34 occurrences sont toutes dans des bandes, qui citent le bouton retiré
  (« Retiré · la carte « Vos priorités » et son bouton « Voir les 30 actions » »). Aucune n'est dans le corps : rien à changer.
- Contraste 3,77 des boutons verts de Jean P. (pages E14.2) : d'avant le lot, dit au tour 1.

## Incident de disque

La partition racine était pleine (environ 0 octet libre ; les sorties des commandes se perdaient). Pour continuer :
- J'ai déplacé, sans rien effacer, mes images intermédiaires du tour 1
  (`scratchpad/retires/finitions-w26/png-hautes`, 211 Mo) vers `/dev/shm/retires/finitions-w26/png-hautes`.
- Les PNG intermédiaires de ce tour sont aussi en mémoire vive : `/dev/shm/t2/png` (852 Mo), `png-avant-b9` et
  `png-avant-alerte`.

`/dev/shm` est volatile : ces fichiers se perdent au redémarrage. Ce ne sont que des images intermédiaires ; les captures
webp sont dans la maquette. Les grosses sorties de ce tour sont aussi dans `/dev/shm/t2/`, et leurs résumés dans
`finitions-tour2/`. Il reste environ 156 Mo libres sur la racine.

## Bilan

Points 1 à 8 et 11 : faits. Points 9 et 10 : restes dits, acceptés par la vérification.

Portes W26a et W26b : 0 problème, aucun avertissement nouveau. Vérificateur : OK. Essais : 0 erreur. Clics réels : 0 erreur
JS, et toutes les cibles attendues sont atteintes là où le menu est cliquable.

Rien n'est commité, poussé ni publié. Aucun fichier gelé n'est touché.
