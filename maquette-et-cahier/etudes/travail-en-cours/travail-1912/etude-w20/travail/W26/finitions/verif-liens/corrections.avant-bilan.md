# Lot W26 : corrections après la relecture finale

Source des constats : `relecture-finale/constats.md` et `constats.json` (29 constats). Les changements de pages sont écrits une
seule fois dans `travail/W26/finitions/finitions.py` (copie d'avant + étapes, rejoués et vérifiés par les portes W26a et W26b),
sauf ceux des pages dessinées par `travail/W26/dessiner.py` (W26a), changés dans ce script. Copies d'avant :
`travail/W26/avant-finitions/` (pages : `avant-finitions/pages/`, un fichier par page, « / » devenu « __ » ; outils, moteur,
listes, essais, LISEZMOI : sous-dossiers du même nom).

État : voir « Bilan » en bas.

## Décisions appliquées

- QW26a-1 : la lettre de mission de 0633 ne prévoit pas le juridique (décision de Claude, option recommandée). W26a-26 est gardée
  et passe dans `a-commiter.txt` avec ses quatre images ; les pages qui supposaient le contraire sont corrigées (Q1, Q2, Q8).
- QW26a-2 : ce qui est dessiné est gardé (décision de Claude, option recommandée) ; cohérence vérifiée (Q4 à Q6).
- Les deux décisions sont écrites dans `images-module-1d/LISEZMOI-ECH-W26a.md` (section « Décisions de Claude », l. 66 et 67) et
  dans la bande des pages touchées (« (QW26a-1, (décision de Claude, option recommandée)) »).

## Défauts

### Q1 · portefeuille juridique qui suivait 0633 — fait
- Pages : `images-module-18/R18.4-juridique-portefeuille-signataire`, `images-module-26b/F26.22-R18.4-juridique-portefeuille-signataire`
  (Claire D.) et `images-module-18/R18.4-juridique-portefeuille-juriste` (Marc L.).
- Comment : lignes « Dividendes décidés le 02/12/2027 … · 0633 » et « Dividendes payés … 2777 … · 0633 » retirées (aucun
  dossier à mission juridique ne convient : 0655 a payé et déclaré sa 2777 le 03/12/2027, données fixes l. 164 ; 0702 n'a pas
  de dividende payé) ; « IFU 2027 … · 0655 Troc Multimédia · rappel de janvier 2028 » chez Claire D. (dividende payé à J. Masson
  le 03/12/2027, l. 164 ; 0655 a le juridique : `R18.3-juridique-associe-unique-dirigeant`) ; ligne IFU retirée chez Marc L., qui
  n'a pas 0655 dans son tableau ; rangée 0633 retirée des trois tableaux ; ligne de bande « Données fixes » remise d'accord ;
  bande « Changé … (QW26a-1, décision de Claude, option recommandée) (missions-du-cabinet.md l. 15) ».
- La rangée « Dividendes décidés … 0633 », que le constat ne nommait pas, suppose elle aussi le juridique de 0633 : retirée.
- La page figée `images-module-26b/depart-F26.22-R18.4-juridique-portefeuille-signataire` n'est pas touchée (fichier gelé).
- Preuve : porte W26a, section F (chaque page = copie d'avant + étapes de `finitions.py`).

### Q2 · « 0633 Programmer l'approbation des comptes 2027 » — fait
- Pages : les 50 de `relecture-finale/qw26a1-programmer-0633.txt`.
- Comment : la ligne est retirée ; compteurs baissés d'un : en-tête, « Tout », « Pour information », « Tous les dossiers »,
  « Lebrun Mobile ». Avant le retrait, chaque page est contrôlée : en-tête = « Tout » = « Tous les dossiers » = nombre de lignes.
- « Pour information » plutôt qu'« En attente » (décision de Claude) : sur la page de 44 lignes, « Pour information » vaut 14 =
  les 8 lignes à l'icône `--info` + les 6 « Programmer l'approbation » (icône simple) ; la page « après » où la ligne `--info`
  de Café Rivoli est retirée baisse ce seul compteur (14 → 13), et les pages de 47 lignes, qui ajoutent une ligne `--info`, le
  montent (15).
- Les lignes d'échéancier « 0633 Approbation des comptes 2027 · Planifié » restent (production-comptable-du-cabinet.md l. 31).
- Maquette cliquable : le retrait d'une ligne décale les éléments qui la suivent. Les décisions sont remises à leur bouton par
  `finitions/reindexer_finitions.py` (appariement par zone, clé et contexte de la ligne, toujours depuis les copies d'avant).
  Le générateur de la partie 13 lit en plus `parties/13/outils/contexte.txt` (texte du bloc, par index), resté à l'ancien
  ordre : sur les accueils de la propriétaire, les « Ouvrir » et « N charges à valider » qui suivent la ligne retirée menaient
  au dossier d'à côté (« 5 charges à valider » de 0641 vers les charges de 0633, « Ouvrir » de 0731 vers l'écran de 0719…).
  Corrigé par `finitions/reindexer_contexte.py --ecrire` (copie d'avant : `avant-finitions/moteur/parties/13/outils/`) :
  100 lignes remises à leur index, 4 retirées (l'« Ouvrir » de la ligne retirée), 2 laissées (déjà décalées avant le lot, sur
  une page dont les boutons ont des décisions fixes). Preuve : voir « Vérifications ».

### Q3 · décisions encore en questions, W26a-26 hors de la liste à commiter — fait
- `LISEZMOI-ECH-W26a.md` l. 66 et 67 : QW26a-1 et QW26a-2 écrites comme décisions de Claude (option recommandée), avec les cases
  de QW26a-2 (Conseil 0641 non prévu, l. 139 ; Conseil 0655 prévu, l. 110 ; Juridique 0655 prévu ; Paie 0512, Paie et Juridique
  0719 sans page, sans lien) ; bandes de W26a-26 et de `R18.1-onglets-lettre-de-mission-sans-juridique`.
- `a-commiter.txt` : W26a-26 (`images-module-18/R18.1-onglets-sans-mission-juridique-0633-claire-d.html`) et ses quatre images y
  sont ; `a-commiter-en-attente.txt` est vide (0 octet).

### Q4 · Conseil 0641 montré comme prévu — fait
- Données fixes l. 139 gardées : « Conseil et IS » de 0641 (Claire D., Paul R., Inès B.) sans lien (`liens_finitions.py`,
  `SANS_LIEN`) jusqu'à sa page « ne prévoit pas le conseil » ; LISEZMOI : « Conseil 0641 : non prévu (données fixes l. 139) ».

### Q5 · Conseil 0655 — fait
- LISEZMOI : « Conseil 0655 : prévu (données fixes l. 110) » ; les liens qui menaient à la page « ne prévoit pas le conseil » de
  0702 ou à la page de 0512 sont ôtés : « Conseil et IS » de 0655 (Claire D., Paul R., Inès B.) sans lien jusqu'à sa page.

### Q6 · cases de QW26a-2 sans page propre — fait
- Juridique 0655 de Claire D. : vers `18:R18.3-juridique-associe-unique-dirigeant` (passe générique, page juste du même compte).
- Paie 0512, Paie et Juridique 0719, Paie 0655 de Claire D., Conseil 0731 (Claire D., Paul R.) : sans lien jusqu'à leur page,
  au lieu d'un autre dossier (65 onglets « sans lien (QW26a-2) » en tout avec Q4 et Q5).

### Q7 · Paie 0731 — fait
- `dessiner.py` (W26a) : « rien de ce dossier ne se lit plus ici » au lieu de « sa paie ne se lit plus ici » sur
  `R18.1-onglets-lien-termine-paie-0731-claire-d` (les données fixes l. 81 ne donnent pas de paie à 0731) ; recapturée.

### Q8 · Marc L. juriste de 0633 — fait
- Bande de `R18.1-onglets-lettre-de-mission-sans-juridique` : « le rôle de juriste reste nommé sur 0633 ; la lettre ne prévoyant
  pas le juridique, l'onglet le dit (QW26a-1, (décision de Claude, option recommandée)) (missions-du-cabinet.md l. 15) ».

### B1 · « Impôts et taxes » de l'expert-comptable déclaré — fait
- Pages : W26b-2 et ses fonds (`N17.10-impots-et-taxes-expert-comptable-declare`, `N17.10-noter-un-depot-fenetre-expert-comptable-declare`,
  `F18.8-N17.10-…`, et leurs trois copies de `images-module-1d`).
- Comment : « celles que le cabinet lié remet à la société » → « celles de la société ; vous les lisez et notez les dépôts que
  vous faites hors de PILIQI » ; CA3 « préparée par le cabinet en janvier …, télétransmise après votre accord » → « déposée par
  vous hors de PILIQI, à noter » ; liasse « Télétransmise par le cabinet » → « À déposer par vous hors de PILIQI » (même défaut,
  sur les six pages où la liasse n'est pas déposée) ; bande (cabinets.md l. 16 ; l. 83).

### B2 · dépôt du 12/05/2028 sur une page du 03/12/2027 — fait (incohérence gardée et signalée)
- Bande de W26b-2 : « Note · le dépôt du 12/05/2028 suit le modèle de J. Masson ; les autres lignes restent celles du
  03/12/2027 : incohérence de date gardée, à redessiner avec une page datée après le dépôt (cabinets.md l. 16). »
- `LISEZMOI-ECH-W26b.md`, section « Finitions de la relecture finale » : la même phrase. Le redessin daté après le dépôt reste
  à faire dans un lot suivant.

### B3 · estimation de la TVA de novembre — fait, autrement que le constat
- Le constat propose 5 187,79 € (5 287,00 − 99,21) pour 0633. Or la commission de la place de marché PDM-COM-11-2027 (Irlande,
  62,21 €) est autoliquidée : sa TVA est collectée et déductible, et ne change pas la TVA due. Preuve : l'écran de référence
  `images-module-14/R14.2-charges-collaboratrice` (commité) dit « TVA du mois (estimation) 1 227,48 € avec 99,21 € de TVA de
  charges à valider » pour une TVA réelle de 1 264,48 € (écart 37,00 €) et une collectée estimée plus haute de 62,21 €
  (13 646,17 → 13 708,38 au trimestre).
- Les autres pages n'avaient pas les mêmes charges à valider que 0633 : chaque page reçoit l'estimation de ses propres charges.
  - 0633 (5 pages) : 5 250,00 € « avec 99,21 € de TVA de charges à valider » ; trimestre estimé 27 854,21 / 17 884,21 / 9 970,00.
  - W26b-3 (0633, après la validation de Fret Express) : 5 250,00 € « avec 62,21 € … » ; même trimestre estimé ; la note
    « écart de 371 € … à revoir à part » est retirée.
  - 0427 (2 pages) : Bois du Jura 204,00 + Fret Express FE-27-4488 56,00 → 5 027,00 €, déductible estimée 9 285,00 €.
  - 0702 (2 pages) : Emballages du Rhône 160,00 + Antilles Fret 0,00 → 5 127,00 €, déductible estimée 9 185,00 €.
  - 0641 (2 pages) : une seule charge à valider (Pro Mobile Distribution 220,00) → 5 067,00 € « avec la charge à valider »
    (la page disait « les 2 »).
- Données fixes l. 227, l. 231, l. 261, l. 264 et l. 268 remises d'accord.

### B4 · menu de Jean P. hors de REF-5 — fait
- `finitions.py`, étape `menu_ref5` : le menu de gauche de REF-5 sur 128 pages (les 129 de `menus-jean-p-hors-ref5.txt` moins
  `images-module-16/N16.1-pieces-declaration-retiree`, dont le menu réduit est voulu et dit dans sa bande), l'entrée allumée
  restant celle de la page ; bande (ecrans.md l. 99 ; cabinets.md l. 83 et l. 84).
- Maquette cliquable : les 21 entrées nouvelles du menu (« Impôts et taxes », « Échanges ») reçoivent une décision fixe vers la
  page du même compte (`liens_finitions.py --explicites`, B4).

### B5 · C3, TVA vue par l'expert-comptable déclaré — fait
- Sous-titre « CA3 trimestrielle, déposée par vous hors de PILIQI et notée ici. » ; message « Crédit de TVA saisi par la
  société : -600,00 € …, à vérifier » / « Vous le confirmez ou le corrigez », boutons gardés ; « Période en cours » : déposée
  par l'expert-comptable déclaré hors de PILIQI puis notée (même défaut, même page) ; bande (cabinets.md l. 16 ; l. 83).

### B6 · pages figées sans fenêtre — fait
- Les 10 pages : `inert` retiré de `<div class="pile-m__page">` ; l'enveloppe `.pile-m` (une grille d'une case, sans hauteur ni
  débordement) reste ; bande (ecrans.md l. 65 : tout se fait au clavier).

### B7 · champs de date en anglais sur les captures — fait en partie
- Outil : `dessin-26b/outils/cap.js` (copie d'avant : `avant-finitions/outils/cap.js`) lance Chromium avec `--lang=fr-FR`,
  `LANG=fr_FR.UTF-8`, `LANGUAGE=fr_FR:fr` et un contexte `locale: 'fr-FR'`, `timezoneId: 'Europe/Paris'` (le seul réglage qui,
  à l'essai de la relecture, rend « 01/12/2027 », « jj/mm/aaaa » et « décembre 2027 »).
- Recapturées avec cet outil : C5 et toutes les pages changées des finitions (voir « Captures »).
- Reste : les autres pages à champ de date ou de mois, que le lot ne change pas, gardent leurs captures d'avant jusqu'à leur
  prochaine capture (la recapture de masse est abandonnée depuis la décision du 19/12).

### B8 · « Votre profil » de J. Lambert — fait
- `images-module-2/P3-profil-inscription-close` et sa copie servie `images-module-1d/images-module-2-P3-profil-inscription-close`
  redessinées pour J. Lambert, SARL Garage Lambert, sur l'en-tête de la page « Inscription close » (ni menu de gauche, ni
  recherche, ni cloche ; identifiant, mot de passe, double authentification ; adresse de connexion retirée) ; bande
  (inscription-et-verification.md l. 50 ; connexion-et-securite.md l. 34 et l. 53) ; lignes de bande de l'avatar « MA » retirées
  de la copie (plus de sélecteur).
- Maquette cliquable : la page est maintenant du même compte que celle d'où part « Votre profil » : le lien n'est plus marqué
  « Autre exemple ».

### B9 · rachat 2027-147 sans pièce d'identité — fait en partie
- Cinq pages (`images-module-21/N21.1-cloture-livre-police-etablissement`, `images-module-22/F21b.3-livre-de-police-phrase-du-cabinet`,
  `N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph`, `N21b.3-cloture-livre-police-etablissement-confirmation` et
  `-apres`) : le rachat a sa pièce (carte nationale d'identité n° K4TR8N2PX, 09/05/2022, préfecture du Rhône) et est contrôlé ;
  « Compléter » et le filtre « Pièce manquante 1 » disparaissent ; le filtre « Pièce manquante 0 » ne fait plus rien
  (livre-de-police-et-occasion.md l. 34).
- `images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite` : fenêtre gardée, « Note » : elle ne se code pas,
  le livre donne au rachat sa pièce.
- Reste : `F21.1-198`, `F21.1-202` et `F21.1-206` (pages « Correction proposée » d'un lot antérieur, espace du cabinet) ne sont
  pas changées : leur bande dit déjà que le cabinet ne voit pas le livre de police et que, si l'onglet est gardé, la fenêtre ne
  s'y montre pas (cabinets.md l. 21 ; R14.3 propose de retirer l'onglet) ; leur sort attend la réponse de l'éditeur à ces
  corrections.

### B10 · citation du « mot de passe actuel » — fait
- W26b-1 : « …, comme la fenêtre du profil P16 (connexion-et-securite.md l. 59 ; inscription-et-verification.md l. 50). »

### B11 · fenêtres d'une autre pièce sans « Autre exemple » — fait
- `liens_finitions.py --explicites`, B11 : 8 liens posés « au plus proche » (« Poser une question » de
  `R14.1-fenetre-encaissements-carte-troc-nantes` et `R14.1-fenetre-reglement-du-deposant`, « Corriger » de
  `N17.12-charge-validee-collaboratrice` hors le premier, qui est la charge même que corrige la fenêtre) ; `relier.py` marque
  « |x » un lien de contenu « au plus proche » vers une autre partie, `decisions.py` une entrée de menu ou d'en-tête posée « au
  plus proche » vers un autre compte du même côté.

### B12 · compteurs de contrôles — fait
- C7 à C10 : « Satisfaisants 5 · À surveiller 2 · Anomalies 0 », les sept lignes montrées ; bande
  (comptabilite-cloture-banque-et-tresorerie.md l. 47).

### B13 · fenêtres sur un fond d'après geste — fait
- W26b-4 et W26b-5 : bandeau « Question envoyée au client. » retiré du fond ; « Note » (cabinet-hors-des-etablissements.md l. 20).

### B14 · nom de la société coupé à 390 px — fait
- Les quatre pages « Inscription close » et les deux pages P3 : bouton du compte de 210 à 240 px ; aucun texte ne change ; bande
  (ecrans.md l. 65).

### M1 · entrées « Mes dossiers » vers un onglet ou un état particulier — fait là où l'accueil est dessiné
- `relier.py` : `ACCUEILS_DES_DOSSIERS` (12 accueils, par compte et dossier) et `accueil_du_dossier()` : l'entrée « NNNN Nom »
  mène à l'accueil du dossier (onglet « Synthèse ») du même compte, sinon à celui d'un autre membre du cabinet pour le même
  dossier, marqué « Autre exemple » ; `liens_finitions.py --generiques` pose les autres entrées vers la page juste.
- Reste : les dossiers sans aucun accueil dessiné (0633 et 0719, et les comptes de Marc L. et Sarah V.) : chiffres dans
  « Vérifications », liste dans `finitions/liens-restants.json`, à dessiner.

### M2 · 27 onglets justes avant le lot devenus faux — fait
- `liens_finitions.py --explicites`, M2 : les 27 onglets de `ecarts-classes.json` (classe « bon→faux ») reçoivent leur cible
  d'avant, toujours juste (même compte, même dossier, onglet du libellé).

### M3 · « Impôts et taxes » vers l'état d'après « dépôt noté » — fait ; « lien non marqué » écarté
- `relier.py`, `APRES_UN_GESTE` : une page dont le nom dit un état d'après un geste (« -apres », « -depot-note- », « -notee- »,
  « -validee »…) compte comme un état particulier pour une entrée de menu : « Impôts et taxes » (Jean P., S. Marchetti,
  C. Martin) mène à `17:N17.10-impots-et-taxes-expert-comptable-declare`, la page de départ.
- Le nom et non le titre : la première version (mots ajoutés à `ETAT_PARTICULIER`, qui lit le titre) détournait « TVA » de
  Jean P. de sa page de départ « TVA · CA3 notée » (C3) vers la fenêtre d'après « crédit de départ corrigé » (68 liens) et
  changeait « Vérification » de 424 pages (« validée par l'invitation d'un cabinet ») ; avec le nom, ces liens restent ceux
  d'avant le lot, et « Charges » de Jean P. et « Données personnelles » du cabinet quittent leur état d'après.
- « Lien non marqué » : écarté. Preuve : `moteur/parties/2/sortie/P10-profil-expert-comptable.html`, l'entrée « Impôts et taxes »
  porte `class="ni essai-b essai-exemple"` et le titre « Autre exemple : le même écran, dessiné pour une autre société, un autre
  compte ou d'autres données ». La page « Impôts et taxes » propre à S. Marchetti et à C. Martin reste à dessiner.

### M4 · onglet « TVA » vers la TVA de 0427 — fait
- Passe générique de `liens_finitions.py` : les entrées « W26-finitions » sont posées en tête de `w20.json` et gagnent sur les
  entrées « W26-avant » (la première entrée d'un bouton gagne) ; l'onglet « TVA » des pages de 0702 sans signataire et de 0512
  suspendue mène à la TVA de son dossier. Preuve : voir « Vérifications ».

### M5 · contrôle des destinations sans la zone « menu » — fait
- `travail/W26/controle-effectif.py` l. 68-70 : le filtre ne laisse plus de côté que la zone « note » ; `--rendre` ne rend jamais
  une entrée de menu (une entrée de dossier se juge par les tests absolus). Copie d'avant : `avant-finitions/outils/`.

### M6 · onglets et entrées « Mes dossiers » vers un autre compte, dossier ou état — fait en grande partie
- Passe générique de `liens_finitions.py` : onglets posés vers la page du même compte, du même dossier et de l'onglet du
  libellé, sans fenêtre ni état d'après ; entrées de dossier vers l'accueil ; cases de QW26a-2 sans lien.
- Reste : les liens sans page juste gardent leur cible ; ils sont listés, avec ce qui reste à dessiner, dans
  `finitions/liens-restants.json` (chiffres dans « Vérifications »).

### M7 · onglets des pages W26a cliqués dans publie-tout — fait là où la page existe
- Même passe que M6 sur les pages des parties 16 et 18 ; « Conseil et IS » de 0655 et de 0731 : sans lien (Q5, Q6) ;
  « Synthèse » de 0633 : aucune Synthèse ordinaire de 0633 n'est dessinée, le lien reste l'état « société suspendue », listé à
  dessiner.

### Défaut trouvé en refaisant les liens : en-tête « compte » d'un administrateur — corrigé
- Les inventaires des parties touchées, refaits par la chaîne, donnent à l'en-tête « compte » cinq candidats dont aucun n'est
  d'un administrateur : le bouton du compte d'un administrateur menait au menu du compte d'un propriétaire.
  `liens_finitions.py --explicites` pose pour ces 40 boutons le menu du compte d'un administrateur
  (`26:F26.20-menu-du-compte-panneau-administrateur`, « Autre exemple ») : 8 y menaient avant le lot, 32 menaient déjà au
  menu d'un propriétaire.

## Captures

- 222 pages à capturer (`finitions/a-capturer.json` : ECH-W26a 2, ECH-W26b 12, ECH-W26-finitions 208) : chacune a ses quatre
  captures (clair et sombre, 1280 et 390), toutes plus récentes que la page.
- 38 pages plus hautes à 390 px que la limite du WebP (16 383 px) : captures réduites (`finitions/capturer_hautes.py`, comme
  `en-webp.py`), 76 fichiers.
- 15 captures trouvées dans `images-module-03` (deux captures du même lot en même temps partagent le dossier PNG de
  `cap-lot.sh`), identiques octet pour octet à celles de `images-module-26b` : déplacées dans
  `/tmp/claude-0/s/776445562285/scratchpad/retires/finitions-w26/captures-egarees/images-module-03/`.

## Vérifications

(complété après la chaîne, les portes, les essais et `controle-valeurs.py`)
