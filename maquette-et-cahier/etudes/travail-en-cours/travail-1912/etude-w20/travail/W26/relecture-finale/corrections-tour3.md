# Lot W26 : corrections du tour 3 (après la vérification indépendante du tour 2)

Source : `relecture-finale/verification-tour2.md` (trois bloquants, puis les points non bloquants). Chaque page changée est
toujours sa copie d'avant plus les étapes de `travail/W26/finitions/finitions.py`, rejouées et vérifiées
(`finitions.py verifier` : 262 pages, 0 problème, `finitions-tour3/o-finitions-verifier-final.txt`).

Copies d'avant ce tour : `travail/W26/avant-finitions-tour3/`.
- Premier passage (les trois bloquants) : `pages/` (les 10 pages, « / » devenu « __ »), `captures/` (leurs 40 images),
  `outils/`, `portes/`, `lisezmoi/` (LISEZMOI-ECH-W26a, LISEZMOI-ECH-W26b et `moteur/LISEZMOI.md` d'avant le tour),
  `listes/` (`a-commiter.txt` et `a-publier-v21.json` d'avant le tour), `pages-tour3.txt`, `moteur/` (état du moteur).
- Second passage (points non bloquants) : `lot2/` : `pages-lot2.txt` (30 fichiers), `pages.tgz` (leur HTML d'avant),
  `captures/` (16 images d'avant des pages déjà changées par le lot), `git-etat.txt` (HEAD, état et blobs des fichiers
  propres), `outils/` (finitions.py, registre.json, les deux portes et `etape1-inventaires.sh` d'avant ce passage),
  `moteur-etat.tgz` (état du moteur après la première chaîne), `inventaires/inventaires-avant.tgz` (les 23 inventaires
  d'avant le second passage), `donnees-fixes-des-images.md` (d'avant ses marques),
  `lisezmoi-etat-apres-lot2/` (les deux LISEZMOI du lot pris après leurs premières retouches du second passage).
- Pour une page encore égale à HEAD, la copie d'avant est son blob git, noté dans `avant-finitions/avant-git.json`
  (26 entrées : page, commit, blob, sha256) et relu par `git cat-file`, avec contrôle du sha256 ; les autres sont des
  copies sur disque (`avant-finitions/pages/`, 238 fichiers).

Preuves de ce tour : `travail/W26/finitions-tour3/` (sorties `o-*.txt`, `portes/`, `clics/`, `outils/`, rapports de
captures).

## Décisions de Claude appliquées

- Les deux exceptions étroites du tour 1 restent telles quelles : la règle 7 de `moteur/verifier.py` (185 cas) et la
  section E de la porte W26b (15 cas), écrites avec leur preuve dans `maquette-cliquable/moteur/LISEZMOI.md` et dans
  `images-module-1d/LISEZMOI-ECH-W26b.md`.
- B9 : `livre-de-police-et-occasion.md` l. 34 prime (décision de Claude, option recommandée). Le rachat 2027-147 a sa
  pièce : carte nationale d'identité n° K4TR8N2PX, du 09/05/2022, préfecture du Rhône.
- Les captures plus anciennes que leur page, hors des pages que je change, restent telles quelles (décision du 19/12).
- La marque s'écrit une seule fois, seule entre ses parenthèses : « (décision de Claude, option recommandée) ». Un renvoi
  qui la précédait dans la même parenthèse passe dans sa propre parenthèse, juste avant.

## Points 1 à 7 de la consigne

Chacun est déjà fait et vérifié par la vérification du tour 2 (tableau « Points dits corrigés », l. 100 à 111, et
clics réels, l. 165 à 180). Ce tour ne touche à aucune de leurs pages, hors les deux E14.2 du module 14 (contraste,
ci-dessous ; le texte de Jean P. n'y change pas) et la page filtrée par dossier (bloquant 1).

1. Tuile « À faire » égale à « Tout » et parenthèses doublées : déjà fait, vérifié (ligne « 1 · Q2 » : OK sur les 50
   pages, sauf la page filtrée, corrigée ici au bloquant 1 ; ligne « Parenthèses doublées » : aucune).
2. « À traiter » retiré : déjà fait, vérifié (ligne 2 : 5 dossiers, « Cinq lignes », 29 lignes). Les deux pages et leurs
   huit captures sont dans `a-commiter.txt`.
3. Bande de R18.4-juridique-portefeuille-juriste : déjà fait, vérifié (ligne 3 : quatre dossiers, ni 2777 ni IFU).
4. C3 et autres pages TVA de Jean P. : déjà fait, vérifié (ligne « 4 et 6 » : 16 pages, texte de l'expert-comptable
   déclaré, clic « TVA » vers `14:E14.2-tva-credit-a-verifier`).
5. « Échanges » de Jean P. : déjà fait, vérifié (ligne 5 : 14 pages de départ vers `15:N15.1-echanges-expert-comptable`
   par clic réel, 0 erreur JS ; les 5 pages à fenêtre ouverte sont voulues).
6. C5 et ses dates : déjà fait, vérifié (ligne « 7 · C5 » : champ vide « jj/mm/aaaa », captures plus récentes que la
   page).
7. Repli « Autre exemple » des « Synthèse » et « Banque » : déjà fait, vérifié (17 replis cliqués avec la classe
   `essai-exemple` ; ligne « 11 · Banque » : 3 clics vers `16:F16.17-banque-etat-de-rapprochement`). Les deux
   « Synthèse » que la vérification n'a pas pu cliquer, sur `N20.1-fil-comptable-clos` et
   `N20.1-relance-envoyee-demande-comptable` (pages figées sans fenêtre dans HEAD), sont dans les 25 pages du bloquant 3 :
   le clic réel y mène maintenant à `16:R16.1-synthese-tenue-par-mon-cabinet`.

## Bloquants

### 1 · « À faire » filtré par dossier : compteurs à 44 — fait

- Étape `Q2c` de `finitions.py`, sur `images-module-15/R15.2-a-faire-filtre-par-dossier.html` et
  `images-module-18/F18.2-R15.2-a-faire-filtre-par-dossier.html` : « Tout » 44 → 43, « Tous les dossiers » 44 → 43,
  « Pour information » 14 → 13, « Lebrun Mobile » 6 → 5. « Urgent 8 », « En attente 22 », les autres puces et les 9
  lignes de 0427 ne changent pas. La ligne « compteurs seuls » de la bande dit les nouveaux nombres, et une ligne de
  bande dit le changement.
- Captures neuves : 4 par page (`finitions-tour3/rapport-captures-lot1.json`).
- Preuve : la porte W26a refuse ces pages hors de l'étape `Q2c` (contrôle des filtres et des puces) ; la preuve de
  `preuve_conditions.py` refuse leur état d'avant et accepte l'état actuel ; `a-commiter.txt` a les deux pages et leurs
  huit captures, toutes plus récentes que leur page.

### 2 · F21.1-077 : 2027-147 encore « Manquante » — fait

- Étape `B9` (tour 3) sur `images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html` : la ligne
  2027-147 reçoit sa pièce (K4TR8N2PX, 09/05/2022, préfecture du Rhône) et l'état « Contrôlé » ; « Compléter », la
  pastille « Manquante », le filtre « Pièce manquante 1 » (il passe à 0) et l'alerte « 1 rachat sans pièce
  d'identité » disparaissent. La fenêtre est gardée pour mémoire avec sa Note : elle montre la pièce que le livre donne
  au rachat ouvert, et son formulaire est vide (numéro, date « jj/mm/aaaa », autorité), comme sur F21.1-206. La pièce
  préremplie F4KZR29T7 et sa ligne de bande sont retirées.
- La ligne B9 de `LISEZMOI-ECH-W26b.md` est mise à jour (les pages et ce qui change sur chacune ; sur F21.1-198 et
  F21.1-202, dont le livre avait déjà la pièce de chaque rachat, rien d'autre ne change pour B9).
- La porte W26b, section F, couvre maintenant 077 (fenêtre avec la pièce du livre et formulaire vide, pièce préremplie
  absente). Captures neuves : 4.

### 3 · Pages figées sans fenêtre — fait, étendu à toutes les pages de la maquette

- Étape `B6` (tour 3) sur les sept pages du lot figées sans fenêtre : les trois pages de Sarah V.
  (`R18.1-onglets-paie-0702-sarah-v`, `R18.1-onglets-role-sans-acces-conseil-0702-sarah-v`,
  `R18.1-onglets-role-sans-acces-juridique-0702-sarah-v`) et les quatre pages N17.12 du lot (FEC produit, FEC remis,
  mois figé, nouvelle écriture). `inert` est retiré de `header.top` et de `div.shell` ; la bande le dit
  (ecrans.md l. 65).
- Second passage : les pages d'avant le lot figées sans fenêtre (la vérification en compte 17 ; le balayage strict, qui
  compte aussi l'en-tête figé seul, en trouve 25). Dix-sept pages ont l'en-tête et la page figés, huit l'en-tête seul
  (N13.1 et sept N13.2) ; l'attribut s'y écrit `inert` ou `inert=""`. Les 25 pages sont listées dans `finitions.py`
  (`B6_AVANT_LOT`) et dans la ligne B6 de `LISEZMOI-ECH-W26b.md`.
- Balayage de toutes les pages `images-module-*` (hors `depart-*` et galeries) : 2 258 pages ont un `inert`, aucune
  n'est figée sans fenêtre (fenêtre cherchée dans le HTML seul, sans le CSS ni les scripts).
- Captures neuves : 4 par page (28 au premier passage, 100 au second).
- Clics réels dans `publie-tout` (`finitions-tour3/clics/`, Chromium, sans clic forcé ni en JS) : 59 clics sur les 32
  pages, tous comme attendu, 0 erreur JS, aucune fenêtre ouverte avant le clic (`bilan-clics.txt`) :
  - « Dossiers » du menu sur les 7 pages du lot : mène à la page « Dossiers » du compte ;
  - « Synthèse » : sur les 3 pages de Sarah V., mène à l'accueil du dossier 0702 (« Autre exemple ») ; sur les 4 pages
    N17.12 (Paul R., 0633), c'est un geste d'affichage, le clic se fait et la page reste : aucune page juste n'existe,
    c'est le reste accepté de `liens-restants.json` (Paul R., 0633, « Synthèse », « sans destination (affichage) ») ;
  - « Rechercher » de l'en-tête sur les 25 pages d'avant le lot : 4 mènent à la palette de partie 26, 21 ouvrent la
    palette sur la page (le lien porte `data-a="palette"`, que le script de la page ouvre sur place) ;
  - la première entrée du menu sur les 17 pages entièrement figées : mène ailleurs ;
  - l'onglet « Synthèse » des pages entièrement figées qui en ont un (les deux N20.1 que la vérification n'a pas pu
    cliquer) : mène à `16:R16.1-synthese-tenue-par-mon-cabinet`.
  - Le premier passage des clics (`clics/premier-passage/`) cherchait `button.srch`, alors que la page servie a un lien
    `a.srch`, et attendait un lien sur « Synthèse » de N17.12 ; le second (`clics/deuxieme-passage/`) ne relevait pas
    la palette ouverte sur place ; le troisième (`clics/troisieme-passage/`, 56 sur 56) ne cliquait pas « Synthèse » sur
    les pages d'avant le lot. `faire_cas.py` prend maintenant l'attendu de la décision finale du moteur, et `clics.js`
    relève les fenêtres ouvertes avant et après le clic.

## Points non bloquants

| Point | Fait ? | Comment | Preuve |
|---|---|---|---|
| Lien de la puce « Atelier Morel 9 » (R15.2-a-faire-du-cabinet et sa copie 18) | Non fait | Les puces « Filtrer par dossier » sont des `<span>` du dessin d'avant le lot, sur 58 pages (`chips14`) : l'inventaire du moteur ne les voit pas, il n'y a rien à relier. En faire des boutons change le dessin accepté de 58 pages, hors des finitions. La page filtrée s'ouvre par « Tous les écrans ». | `grep` de `class="chips14" aria-label="Filtrer par dossier"` : 58 pages |
| Liens sans page juste | Reste accepté | `liens-restants.json` refait sur l'état final : 529 cas, 3 110 liens, comme avant ce tour. | `finitions-tour3/o-bilan-liens-restants.txt` |
| Vieilles captures (323 pages) | Reste accepté | Hors des pages de ce tour, dont les 156 captures sont toutes plus récentes que leur page. | contrôle de `a-commiter.txt` ci-dessous |
| 5 « Échanges » derrière une fenêtre ouverte | Voulu | Le voile de la fenêtre prend le clic, comme pour tous les liens au fond d'une fenêtre. | vérification du tour 2 |
| Pages figées sans fenêtre déjà dans HEAD | Fait | Voir le bloquant 3 (25 pages). | porte W26b, balayage global ; clics |
| Mots du cabinet sur les pages non TVA de Jean P. | Non fait | Pas plus que dans HEAD. Les textes de l'expert-comptable déclaré hors TVA (« par le cabinet », « cabinet lié », « votre expert-comptable ») demandent un lot à eux, page par page, hors des finitions. | vérification du tour 2, balayage C |
| -613,89 € (E14.2 module 14) contre -600,00 € (sa copie de 1d, F17.4) | Non fait : question à l'éditeur | Le lot W20r (commit 37e83ff6, E200) a mis le crédit de départ à -613,89 €, le report de la ligne 22 de la CA3, sur deux pages seulement (N14.2 confirmé et E14.2 du module 14). Une cinquantaine de pages gardent 600,00 € : crédit saisi, tableaux « TVA à reporter » (1 910,41 − 600,00 = 1 310,41 €), fiches et « À faire » (« 600,00 € saisis par J. Masson »). Les accorder demande de recalculer ces montants dans un sens ou dans l'autre : c'est un calcul à trancher, pas une finition. | `git log -S` ; balayage « 600,00 » : 54 pages |
| Somme des puces « À faire » inférieure à « Tous les dossiers » | Voulu | Les lignes sans dossier n'ont pas de puce (écart de 2 déjà dans HEAD). | vérification du tour 2 |
| Forme des marques | Fait | `LISEZMOI-ECH-W26b.md` (B9) et `moteur/LISEZMOI.md` (exception étroite) au premier passage ; bandes de W26a-26 et de la page « lien terminé » de 0731 (étape `T3m` : « …, selon QW26a-1 (décision de Claude, option recommandée) ») ; les neuf marques de `donnees-fixes-des-images.md` (étape `T3m` : « (N10.7) (décision de Claude, option recommandée) »). La porte W26a refuse un mot devant la marque dans toutes les pages du lot et des finitions, dans les deux LISEZMOI du lot, dans `moteur/LISEZMOI.md` et dans `donnees-fixes-des-images.md`. Restent 181 marques avec un mot devant dans 7 fichiers d'autres lots, hors de `a-commiter.txt`. | porte W26a ; preuve 43/43 |
| Galerie 18 plus récente que l'assemblage | Fait | Nouvel assemblage à 10:24:30 ; aucune des 3 676 sources ni aucune des 35 galeries `images-module-*/index.html` n'est plus récente. | contrôle de fraîcheur |
| Galerie 15 : « 30 lignes » | Fait | Étape `T3g` : « ses 29 lignes », comme R15.2-a-traiter-retire. | porte W26b (T3g) |
| Contraste 3,77 | Fait | Étape `T3c` sur les deux E14.2 du module 14 (« tva-credit-a-verifier » et « noter-une-ca3 ») : bouton principal en clair #059669 → #047857, survol #065F46 (3,77 → 5,48), comme « Confirmer le crédit » de N14.2 ; le sombre garde sa couleur (ecrans.md l. 64). Plus aucune alerte de contraste sur ces pages. Les six jumelles (`images-module-1d/images-module-14-E14.2-*`, servies par la partie 14, `images-module-17/F17.4-E14.2-*` et `images-module-1d/images-module-17-F17.4-E14.2-*`, servies par la partie 17) n'avaient pas le défaut : leur bouton principal prend déjà `var(--p700)`, et les captures du tour 2 n'y relèvent aucun contraste. | porte W26b (T3c) ; captures ; `finitions-tour2/rapport-captures.json` |

## Outils changés (rien d'affaibli)

- `finitions/finitions.py` : copie d'avant par blob git pour une page encore égale à HEAD (`avant-git.json`, sha256
  contrôlé) ; étapes du tour 3 : `Q2c`, `B9` (077), `B6` (7 + 25 pages), `T3m`, `T3c`, `T3g`.
- `finitions/etape1-inventaires.sh` : inventorie aussi les parties 04, 07, 1, 11, 1b, 20b et 23, qui servent les pages
  d'avant le lot rendues non figées.
- `verif/porte-lot-w26a.py` (renforcée) : formes de marque exigées sur W26a-26 et 0731 ; marque avec un mot devant
  refusée (pages du lot et des finitions, LISEZMOI, données fixes) ; compteurs `Q2c` ; page figée reconnue avec
  `inert` ou `inert=""`, fenêtre cherchée dans le HTML seul.
- `verif/porte-lot-w26b.py` (renforcée) : balayage de toutes les pages `images-module-*` (une page figée sans fenêtre
  est un problème) ; liste des 25 pages d'avant le lot (copie d'avant figée, page dans `B6`, plus aucun `inert` hors de
  la bande) ; 077 dans la section F ; `T3c` et `T3g`.
- `finitions-tour3/outils/preuve_conditions.py` (nouveau) : applique les conditions des portes aux états d'avant et aux
  pages actuelles : 43 cas, 43 où l'état d'avant est refusé et la page actuelle acceptée.
- `finitions-tour3/clics/faire_cas.py` et `clics.js` : voir le bloquant 3.

## Intégration (chaîne de la maquette cliquable)

Même chaîne qu'au tour 1, une seule à la fois, sans `faire-decisions.py` ni « suite » (rien à recaler) :
`etape1-inventaires.sh` (code 0) → `reindexer_finitions.py` (analyse : 191 pages appariées, les 27 pages servies du
second passage sans élément disparu, nouveau ni libellé changé ; puis `--ecrire`, 42 fichiers) → `reindexer_contexte.py
--ecrire` → `liens_finitions.py --explicites` (119) → `integrer.py appliquer` → `relier.py` → `liens_finitions.py
--generiques` (1 999) → `chaine-finitions.sh`.

- Explicites 115 → 119 : quatre en-têtes « compte » d'administrateur (N4.1-fournisseurs-de-la-societe-administrateur,
  N4.2-fiche-fournisseur-administrateur, C5-refus-activites-administrateur, F1.1-menu-espace-client-administrateur),
  vus maintenant que leurs parties (04, 1, 1b) sont inventoriées de nouveau, reçoivent la règle des 40 autres : le menu
  du compte d'un administrateur, « Autre exemple ».
- Décisions mécaniques des parties inventoriées de nouveau (04, 07, 1, 1b, 20b, 23), comparées une à une à leur
  inventaire d'avant (`avant-finitions-tour3/lot2/inventaires/inventaires-avant.tgz`) : 103 éléments changent. Pour 101, seule la liste des candidats
  change, la cible reste la même (en-têtes « compte » des propriétaires et administrateurs, « Charges » de la partie 23,
  « Règles fiscales » de la partie 1b). Les deux autres sont sur `1b:D1.2-premier-mot-de-passe-journal-d-audit`, vue par
  M. Joseph, responsable à Lyon : la cloche passe de `N26.5-carte-de-notification-etablissement-ouverture-de-session` à
  `N26.8-cloche-ouverte-avec-sa-carte-vue-m-joseph-respon`, et le menu du compte de `E26.1-menu-du-compte-etablissement-ferme`
  à `N26.8-menu-compte-ouvert-vu-m-joseph-responsable-lyon` : la même personne, plus juste qu'avant. Aucun lien juste
  n'est devenu faux.
- `chaine-finitions.sh` : appliquer ok ; 33 parties « RÉSULTAT : OK » (la 16 n'en écrit pas avant `relier.py`, comme
  aux tours 1 et 2) ; `relier.py` code 0 (36 545 reliés, comme au premier passage) ; `refaire-tout` code 0, 36
  « RÉSULTAT : OK » ; `assembler.py` code 0 : 36 parties, 3 676 pages, 189 fichiers, 77,7 Mo ; aucun fichier vide,
  aucun JSON invalide dans `publie-tout`.

## Vérifications

| Contrôle | Résultat | Tour 2 |
|---|---|---|
| Porte W26a | code 0 ; 0 problème, 32 avertissements, les mêmes | 0 / 32 |
| Porte W26b | code 0 ; 0 problème, 339 avertissements, aucun nouveau (les 4 « fichier suivi changé » des N17.12, entrées dans les finitions, sont partis) | 0 / 343 |
| `finitions.py verifier` | 262 pages, 0 problème | 225 pages, 0 |
| `preuve_conditions.py` | 43 cas sur 43 | — |
| `controle-valeurs.py` | 810 écarts, identiques à ceux d'avant ce passage | 810 |
| Essais `essai-v21` | serveur 200 ; 1 043 pages à fenêtre ; tout : code 0, aucune erreur ; fenêtres : aucune erreur ; 104 sortes, 380 essais ; menu : 0 erreur JS ; gestes : réagit 178, rien 118, introuvable 84, erreur 0 ; en-tête : 0 erreur JS | identique |
| Clics réels | 59 sur 59 comme attendu, 0 erreur JS | 40 sur 60 |

Captures : Chromium complet, LANG=fr_FR.UTF-8, LANGUAGE=fr_FR:fr, --lang=fr-FR ; clair et sombre, 1280 et 390.
Premier passage : 40 images (10 pages). Second passage : 116 images (29 pages ; la galerie du module 15 n'en a pas).
Alertes relevées : « texte coupé ? » sur le libellé du compte de l'en-tête et « élément hors de l'écran » à 390, comme
dans les rapports des lots d'avant ; une alerte de contraste d'avant le lot, sur
`images-module-20/N20.6-fenetre-corriger-charge-validee-motif-obligatoir-apres` : le « · » de `.piliqi-charges__rien`
(4,20 en clair, 2,10 en sombre), dont la même règle CSS est sur 238 pages et déjà relevée par les rapports de
dessin-1d, ECH-R3 et ECH-W26-finitions. La page reste non figée ; ce point de toute la maquette n'est pas corrigé ici.

## Listes

- `travail/W26/a-commiter.txt` : 1 902 lignes (1 750 avant ce tour), toutes uniques, chemins relatifs au dépôt
  `maquette`, toutes sur le disque, aucune gelée. Les 152 lignes de plus : 25 pages d'avant le lot × 5 (page et 4
  captures), les 2 pages `Q2c` × 5, les 16 captures des 4 pages N17.12 (pages déjà listées) et la galerie du module 15.
  Les 40 fichiers de ce tour y sont, chaque page avec ses 4 captures, toutes plus récentes que la page ;
  `donnees-fixes-des-images.md` et les deux LISEZMOI du lot y sont.
- Contrôle inverse (`git status --porcelain` de `maquette-et-cahier/en-cours`) : les 1 595 fichiers suivis modifiés
  sont tous dans la liste ; des 328 fichiers nouveaux, 307 y sont, et les 21 autres sont le prototype
  `essai-factures-recues`, d'un autre travail, hors de ce lot.
- `maquette-cliquable/a-publier-v21.json` : 45 fichiers, ceux de `publie-tout` dont le sha256 diffère de la dernière
  publication.

## Restes et non faits

- Liens sans page juste (`liens-restants.json`, 3 110 liens) et captures plus vieilles que leur page hors de ce tour :
  restes acceptés.
- Puces « Filtrer par dossier » : non fait (dessin d'avant le lot, 58 pages).
- Mots du cabinet sur les pages non TVA de Jean P. : non fait (lot à part).
- Crédit de TVA de départ, 600,00 € ou 613,89 € : question à l'éditeur. Option recommandée : 613,89 €, le report de la
  ligne 22 de la CA3, déjà choisi par W20r, avec le recalcul des tableaux et des textes qui disent 600,00 € ; à faire
  dans un lot à part après sa réponse.
- « · » de `.piliqi-charges__rien` à 4,20 / 2,10 : contraste de toute la maquette, hors des finitions.
- 181 marques avec un mot devant dans 7 fichiers d'autres lots (LISEZMOI des modules 12 et QM73, site public, C9.3,
  C10.2) : hors du lot.
