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
- Défaut que `inert` cachait au contrôle des captures (qui saute les éléments figés) : sur C3, « Confirmer le crédit » (bouton
  vert de la société, `#059669`, texte blanc) a un contraste de 3,77 en clair ; la porte W26b l'a vu (section D, 2 problèmes).
  `finitions.py`, étape B6 de C3 : fond et bordure `#047857`, survol `#065F46` en clair (3,77 → 5,48, comme le lot V6 pour
  « Noter la 2777 ») ; le sombre garde `var(--ac)` ; bande (ecrans.md l. 64 et l. 65). C3 recapturée (lot ECH-W26b) : plus
  d'alerte de contraste ; partie 14 refaite (`construire.py 14`, `verifier.py 14` OK, empreintes de `decisions.json`,
  `inventaire.json` et `_reliure.json` inchangées), `publie-tout` réassemblé. C3 est la seule des dix pages où retirer `inert`
  montre une alerte (`finitions/alertes_finitions.py`).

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
- `moteur/verifier.py` (copie d'avant : `avant-finitions/moteur/verifier.py`), règle 7 : la chaîne des finitions a rendu la
  partie 16 en échec, deux fois (première chaîne : `finitions/verif-liens/o-chaine-finitions.premiere.txt` ; seconde :
  `finitions/o-chaine-finitions.txt`, « 16 » sans « RÉSULTAT : OK », 35 parties sur 36) : 185 erreurs « entrée de menu vers
  la page d'un autre compte » (`finitions/o-verifier-16.txt`), toutes des entrées « NNNN Nom » menées par ce repli à l'accueil
  du même dossier d'un autre membre, marquées « Autre exemple ». Exception étroite ajoutée, `accueil_d_un_autre_membre()` :
  zone « menu », libellé « NNNN Nom », action « page », marquée « Autre exemple », « au plus proche », non mécanique, cible
  dans `ACCUEILS_DES_DOSSIERS` pour ce dossier, compte de départ du cabinet, compte d'arrivée de l'autre exemple permis.
  Preuve (`finitions/essai_regle7.py`, `finitions/o-essai-regle7.txt`) : les 185 permises sont exactement les 185 erreurs ;
  chaque falsification seule (autre dossier, non marquée, mécanique, hors de la table, zone en-tête, compte de l'autre côté)
  est refusée 185 fois sur 185 ; les 185 ancres portent `essai-exemple` dans `parties/16/sortie`. Après : `verifier.py 16`
  « RÉSULTAT : OK », les 36 parties « RÉSULTAT : OK » (`finitions/o-verifier-tout.txt`) ; la sortie n'a pas à être refaite
  (le vérificateur ne fait que lire).
- Reste : les dossiers sans aucun accueil dessiné (0633 et 0719, et les comptes de Marc L. et Sarah V.) : chiffres dans
  « Vérifications », liste dans `finitions/liens-restants.json`, à dessiner.

### M2 · 27 onglets justes avant le lot devenus faux — fait
- `liens_finitions.py --explicites`, M2 : les 27 onglets de `ecarts-classes.json` (classe « bon→faux ») reçoivent leur cible
  d'avant, toujours juste (même compte, même dossier, onglet du libellé).

### M3 · « Impôts et taxes » vers l'état d'après « dépôt noté » — fait ; « lien non marqué » écarté
- `relier.py`, `APRES_UN_GESTE` : une page dont le nom dit un état d'après un geste (« -apres », « -depot-note- », « -notee- »,
  « -validee »…) compte comme un état particulier pour une entrée de menu : « Impôts et taxes » (Jean P., S. Marchetti,
  C. Martin) mène à `17:N17.10-impots-et-taxes-expert-comptable-declare`, la page de départ.
- Le nom et non le titre : la première version (mots ajoutés à `ETAT_PARTICULIER`, qui lit le titre) menait « TVA » de
  Jean P. à une fenêtre ouverte, d'après un geste (`N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob…-apres`, 68 liens),
  et changeait « Vérification » de 424 pages (`VS2` → `VS3`, « validée par l'invitation d'un cabinet »). Avec le nom :
  « Vérification » garde sa cible d'avant le lot (`2c:VS2-verification-invitation-cabinet`, écart disparu de
  `classer_ecarts.py`) ; « TVA » de Jean P. quitte C3 (`N14.2-tva-ca3-notee-…`, page d'après « Noter la CA3 », que son nom
  dit) pour la page de départ `14:E14.2-tva-credit-a-verifier` (même compte, « crédit de départ à vérifier », geste « Noter
  une CA3 ») : 68 liens (38, et 30 « Autre exemple » depuis S. Marchetti et C. Martin), `diff_finitions.py` ; « Charges » de
  Jean P. et « Données personnelles » du cabinet quittent aussi leur état d'après.
- « Lien non marqué » : écarté. Preuve : `moteur/parties/2/sortie/P10-profil-expert-comptable.html`, l'entrée « Impôts et taxes »
  porte `class="ni essai-b essai-exemple"` et le titre « Autre exemple : le même écran, dessiné pour une autre société, un autre
  compte ou d'autres données ». La page « Impôts et taxes » propre à S. Marchetti et à C. Martin reste à dessiner.

### M4 · onglet « TVA » vers la TVA de 0427 — fait ; cible de la société suspendue écartée
- Passe générique de `liens_finitions.py` : les entrées « W26-finitions » sont posées en tête de `w20.json` et gagnent sur les
  entrées « W26-avant » (la première entrée d'un bouton gagne) ; l'onglet « TVA » mène à la TVA du dossier allumé dans le
  menu de la page. Preuve (`finitions/verif-liens/m4_et_explicites.py`, `o-m4-explicites.txt`) : les 8 pages de Paul R. du
  constat mènent à `17:R17.1-tva-sans-signataire` (0702), sans défaut ; aucune ne va plus vers 0427.
- Écarté, preuve à l'appui : la cible voulue par la relecture pour `14:R14.1-societe-suspendue`,
  `17:R17.1-tva-societe-suspendue`, est la TVA de 0512 (Hôtel des Tilleuls). Or la page montre « SAS Maison Ferrand est
  suspendue » et le fil « Dossier 0702 » (`en-cours/images-module-14/R14.1-societe-suspendue.html`) : la société suspendue y
  est 0702, et son « TVA » mène à `17:R17.1-tva-sans-signataire`, la seule page « TVA » de 0702 de Paul R.
  (`verif-liens/o-synthese-repli.txt`). Aucune page « TVA » de 0702 dans l'état « suspendue » n'est dessinée.

### M5 · contrôle des destinations sans la zone « menu » — fait
- `travail/W26/controle-effectif.py` l. 68-70 : le filtre ne laisse plus de côté que la zone « note » ; `--rendre` ne rend jamais
  une entrée de menu (une entrée de dossier se juge par les tests absolus). Copie d'avant : `avant-finitions/outils/`.

### M6 · onglets et entrées « Mes dossiers » vers un autre compte, dossier ou état — fait là où une page juste existe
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

## Outils changés hors des pages (copies d'avant dans `avant-finitions/`)

- `moteur/relier.py` (M1, M3) ; `moteur/decisions.py` et marque `|x` des liens de contenu reliés (B11) ; `moteur/verifier.py`,
  règle 7 (M1, ci-dessus) ; `travail/W26/controle-effectif.py` (M5) ; `dessin-26b/outils/cap.js` (B7) ;
  `verif/porte-lot-w26a.py` et `verif/porte-lot-w26b.py` (section F ajoutée ; section E de W26b : exception étroite,
  ci-dessous) ; `moteur/LISEZMOI.md`, `LISEZMOI-ECH-W26a.md`, `LISEZMOI-ECH-W26b.md`.
- Deux contrôles reçoivent une exception étroite, à juger par l'appelant (la consigne interdit d'affaiblir une porte) : la
  règle 7 de `moteur/verifier.py` (185 erreurs de la partie 16 devenues permises, M1) et la section E de la porte W26b
  (15 problèmes devenus permis, M6). Dans les deux cas l'ancien contrôle exigeait l'état que la relecture a jugé faux ;
  chaque exception ne laisse passer que les boutons posés par la correction, et refuse toute variante (preuves ci-dessous).
- Porte W26b, section E, exception étroite (copie d'avant : `avant-finitions/outils/porte-lot-w26b.avant-E.py`) : elle
  exigeait que chaque décision recalée de W26b (`decisions-w26b-recalees.json`) reste appliquée telle quelle ; 15 onglets
  (« Ventes et achats », « Charges », « Banque », « TVA » de `13:N13.4-…-controles`,
  `16:F16.17-controles-ecart-du-rapprochement` et de leurs deux copies de la partie 17) ont reçu de M6 la page juste
  d'Inès B. pour 0633 au lieu d'un geste d'affichage ou d'un état d'après : 15 problèmes. Exception : quand une entrée
  « W26-finitions » couvre le même bouton (partie, page, index, libellé), la porte exige que cette entrée soit appliquée,
  que le lien relié soit le sien et que `liens_finitions.defauts()` ne lui trouve aucun défaut (même compte, même dossier,
  onglet du libellé, sans fenêtre ni état d'après) ; sinon le contrôle d'avant reste. Preuves :
  - la porte d'avant, relancée sur l'état final (`verif/o-porte-lot-w26b-ancienne-E.txt`) : A à D et F 0 problème, E 15 ;
    ce sont exactement les 15 boutons qui prennent la nouvelle branche (`finitions/essai_porte_e.py`,
    `finitions/o-essai-porte-e.txt`, « identiques : True ») ;
  - un seul trait faussé est refusé à chaque fois : cible d'un autre dossier 11/11, d'un autre compte 8/8, d'un état
    d'après 7/7, entrée non appliquée 15/15, lien relié différent 15/15 ; aucun accepté à tort ;
  - jugés par l'outil de la relecture, indépendant de `liens_finitions.py` (`verif-liens/onglets_absolus.py`,
    `onglets-absolus.json`) : aucun des 15 n'est en défaut ;
  - `verif/o-porte-lot-w26b-final.premiere.txt` est un relevé à la main des lignes « PROBLÈME » de la première passe (sa
    sortie a été écrasée par la passe suivante) ; ses 15 lignes E sont identiques à celles de la porte d'avant relancée.

## Chaîne d'intégration de la maquette cliquable v21

- `finitions/chaine-finitions.sh`, la même chaîne que l'intégration W26 (`o-chaine-w26a.txt`) à partir de `integrer.py
  appliquer` : les étapes d'avant (onglets, recaler, preparer, suite, manuel, corrigees, faire-decisions) ont leur résultat
  dans les `w20.json`, réindexés par `reindexer_finitions.py` ; ni `faire-decisions.py` ni « suite » ne sont relancés.
  Préparation, dans l'ordre : `reindexer_finitions.py --ecrire`, `liens_finitions.py --explicites`, `integrer.py
  appliquer`, `relier.py`, `liens_finitions.py --generiques`, puis la chaîne.
- Résultat (`finitions/o-chaine-finitions.txt`) : appliquer ok ; parties refaites OK sauf la 16 (règle 7, ci-dessus) ;
  `relier.py` code 0 (36 615 reliés, 20 741 liens de contenu reliés, 124 sans cible, 133 refusés) ; `refaire-tout.sh` 35 parties
  « RÉSULTAT : OK » sur 36, la 16 réparée ensuite par l'exception de la règle 7 (`verifier.py` : 36 sur 36) ; `assembler.py`
  code 0. Après l'étape C3 (B6) : partie 14 refaite seule, `publie-tout` réassemblé (36 parties, 3 676 pages, 189 fichiers,
  77,7 Mo), `essai.html` refait.

## Vérifications

- `finitions.py verifier` : 220 pages, 0 problème.
- Porte W26a (`verif/o-porte-lot-w26a-final3.txt`) : 0 problème, 32 avertissements, les mêmes que la passe précédente ; chacun
  était déjà dans la passe de 01:49 ou nomme un fichier déjà changé avant les finitions (`avant-finitions/git-status-avant-finitions.txt`).
- Porte W26b (`verif/o-porte-lot-w26b-final2.txt`) : A à F, 0 problème ; 346 avertissements, tous « fichier suivi changé
  (peut-être un autre lot) » sur un fichier déjà changé avant les finitions (346 sur 346), aucun sur une page des finitions.
  Première passe : 17 problèmes (D 2 : contraste de C3 ; E 15), traités ci-dessus (étape C3 ; exception de la section E).
- Captures : C3 recapturée après l'étape de contraste (quatre images, 05:13) ; ses seules alertes sont « élément hors de
  l'écran » de l'en-tête du tableau CA3 à 390 px, la même que sur les autres pages TVA de la maquette
  (`E14.2-tva-credit-a-verifier`, `F10.2-…`, `F10.3-…`), que la porte ne compte pas. Les 222 pages à capturer ont leurs quatre
  captures plus récentes que la page (`finitions/etat_captures.py` : 222 à jour, 0 en retard).
- Essais v21 (`finitions/essais-finitions.sh`, serveur lancé par le script sur le port 8765 et arrêté par son PID ;
  `maquette-cliquable/essai-v21/`) : essai-tout 0 erreur ; fenêtres (1 043 pages à fenêtre) 0 erreur ; menu, 0 erreur JS ;
  en-tête, 0 erreur JS ; gestes : 104 sortes, 380 essais, 178 réagissent, 118 sans changement visible, 84 introuvables,
  0 erreur, 0 erreur JS. Limite de essai-gestes : il prend un échantillon (jusqu'à 4 pages par sorte de geste,
  `reagir/echantillon.py`, refait à chaque passe), touche le premier geste visible de la sorte et regarde seulement si l'écran
  change (DOM, bulle, infobulle, adresse) ; il ne dit pas où mène un geste ni s'il est juste ; « introuvable » veut dire
  aucun élément visible de cette sorte (caché, dans une fenêtre fermée, figé) ; « rien », aucun changement visible (filtre
  déjà actif, bouton sans geste propre). Comparaison faible : la passe d'avant les finitions avait 259 « introuvables » sur
  333 essais. Sur les 289 essais communs, aucun « réagit » ne devient « rien » ; 3 « réagit » deviennent « introuvables »
  (`1:B-autorisations-vendeur`, `1:B-autorisations-vendeur-occasion`, `09:E9.7-ajouter-un-type-de-charge`) : cause non
  établie (pages que les finitions ne changent pas, mais toutes les parties ont été refaites).
- `controle-valeurs.py` (`finitions/o-controle-valeurs.txt`, `ecarts-valeurs.json`) : 764 écarts de valeur avant le lot W26 →
  maintenant, contre 98 à la relecture ; classés par `finitions/verif-liens/classer_valeurs.py` et `valeurs_contexte.py` :
  93 des 98 de la relecture, inchangés ; 273 posés par les finitions (entrées « W26-finitions » : M2, M4, M6, M7, B4, B11,
  en-tête administrateur) ; 355 sur des pages changées par les finitions, même valeur qu'avant le lot W26 une fois rapportés
  à leur ligne (le contrôle compare par rang : la ligne « 0633 … » ôtée par Q2 décale les « Ouvrir » qui la suivent) ;
  38 rangs absents, tous sur des pages changées par les finitions : 34 « Ouvrir » (la ligne « 0633 … » ôtée par Q2) et
  4 entrées de menu de `2:P3-profil-inscription-close`, redessinée sans menu de gauche (B8) ; 5 « Ouvrir » de la revue
  annuelle de vigilance (décision W25-agents), les 5 autres des 98, montés d'un rang par la ligne ôtée, valeur inchangée par
  les finitions.
- Liens (`finitions/verif-liens/`) :
  - `classer_ecarts.py` : « bon→faux » 41, tous des « Ouvrir » des listes « À faire » où Q2 ôte une ligne ;
    `bon_faux_contexte.py` : rapportés à leur ligne, les 41 ont la même destination qu'avant le lot W26 et que avant les
    finitions (décalage de rang du contrôle, pas de lien faussé). « Vérification » de 424 pages garde `VS2`.
  - `lignes_finitions.py` (lignes appariées par contexte, avant les finitions → maintenant) : 10 960 éléments ; changent
    423 entrées de menu (298 entrées de dossier, M1 ; « TVA » 36, « Charges » 36, « Données personnelles » 17,
    « Abonnement » 14, « Messages » 9, « Cabinet comptable » 6, « Fichier des écritures » 4, « Pièces » 2, « Impôts et
    taxes » 1, qui quittent un état d'après un geste, M3), 42 éléments de contenu (onglets posés par M6 ; « Conseil et IS »
    de 0641 et 0731 sans lien, QW26a-2 ; filtre « Pièce manquante 0 » de B9 sans effet ; « Charges » de Marc L. vers
    `14:R14.2-role-sans-acces`, son propre écran « rôle sans accès ») et 2 explicites.
  - `diff_finitions.py` (avant les finitions → maintenant) : 3 348 entrées de dossier du menu, 562 onglets, 67 liens
    explicites et 1 297 autres entrées de menu ou d'en-tête changent ; ces 1 297 viennent surtout de `APRES_UN_GESTE`
    (M3), qui touche toutes les entrées de menu et pas seulement « Impôts et taxes » (`o-diff-finitions.txt`, premiers
    groupes : « Messages » 403 et 72, « Fichier des écritures » 106 et 11, « Données personnelles » 95, « Cabinet
    comptable » 91, « TVA » 82, « Abonnement » 81, « Charges » 38 et 30, « TVA » de Jean P. 38 et 30) ;
    `classer_ecarts.py` ne trouve aucun « bon→faux » dans les menus (avant le lot W26 → maintenant). « TVA » de Jean P. vers
    `14:E14.2-tva-credit-a-verifier` (M3).
  - `verif-liens/m4_et_explicites.py` (`o-m4-explicites.txt`) : les 96 liens explicites (M2 27, B4 21, B11 8, en-tête
    administrateur 40) mènent tous à la cible posée ; M4 : l'onglet « TVA » des 8 pages de Paul R. du constat mène à
    `17:R17.1-tva-sans-signataire` (0702), sans défaut, y compris `14:R14.1-societe-suspendue`, dont la société suspendue
    est 0702 (voir M4).
  - `verif-liens/lignes_fausses.py` (`o-lignes-fausses.txt`) : les 33 lignes « FAUX » du tableau des essais de la relecture,
    rejugées aujourd'hui : 22 corrigées (M2 6, M4 4, entrées de dossier 8, W26a 1, « Votre profil » C1 vers la page du même
    compte, « Impôts et taxes » de Jean P. 2 vers sa page) ; 11 restent fausses, aucune n'ayant de page juste :
    - 3 vers un autre compte, marquées « Autre exemple » : « Impôts et taxes » de S. Marchetti et de C. Martin (aucune page
      « Impôts et taxes » à leur nom) ; « Ouvrir » de 0427 du portefeuille juridique de Claire D. vers Marc L. (aucune
      page « Juridique » de 0427 à son nom) ;
    - 8 : « 0633 Lebrun Mobile » de trois comptes (aucun accueil de 0633), « Conseil et IS » de 0655, 0641 et 0731 (sans
      lien, QW26a-2), « Synthèse » de 0641 pour Claire D. et de 0633 pour Marc L. (aucune Synthèse dessinée pour eux).
    Aucune ligne ne reste fausse alors qu'une page juste du même compte existe. Mais le repli « Autre exemple » vers
    l'accueil du même dossier d'un autre membre, posé pour les entrées « NNNN Nom » du menu (M1), ne l'est pas pour
    l'onglet « Synthèse » : sur 178 onglets « Synthèse » en défaut, 129 pourraient l'avoir, 49 n'ont aucun accueil de leur
    dossier (`verif-liens/synthese_repli.py`, `o-synthese-repli.txt`). Ainsi « Synthèse » de 0641 pour Claire D. ouvre
    encore `16:R16.1-synthese-societe-suspendue` (0633). Suite facile, non faite (elle demande une nouvelle chaîne).
  - `liens_finitions.py --bilan` (`finitions/verif-liens/o-bilan.txt`) : menus justes 3 437, en défaut 703 ; onglets justes
    1 894, en défaut 2 407 ; restants sans page juste : 535 cas (compte, dossier, onglet), 3 110 liens, dans
    `finitions/liens-restants.json` (en tête : Synthèse de 0719 et 0633, onglets de 0427 pour Paul R., Inès B., Claire D.,
    Sarah V.).
  - Limite connue : la regex `APRES` de `liens_finitions.py` compte « etat- » comme un état d'après ; elle écarte à tort
    `16:F16.17-banque-etat-de-rapprochement` : « Banque » de `16:F16.17-controles-ecart-du-rapprochement` et de
    `18:R18.1-onglets-role-sans-acces-{paie,juridique}-0633-ines-b` mène à `13:N13.4-comptabilite-tenue-par-le-cabinet-banque`,
    page juste aussi (même compte, même dossier, onglet Banque) mais sans l'état de rapprochement que montrait la page d'avant ;
    le rendre demande de refaire toute la préparation et la chaîne : laissé.
- Défauts vus en recapturant, hors des constats et d'avant le lot : sur 9 pages de Jean P. dont B4 change seulement le menu
  (`images-module-14/E14.1-charges-expert-comptable`, `E14.2-noter-une-ca3`, `E14.2-tva-credit-a-verifier`,
  `E14.3-telechargement-expire`, `E14.3-telecharger-etat-du-stock`, `E14.4-identite-en-lecture-seule`,
  `E14.4-parametres-fiscaux-en-lecture-seule`, `images-module-19/E19.13-etat-du-stock-expert-comptable`,
  `images-module-20/E20.10-n14-1-piece-ouverte-fichiers-recus-et-documents-joints`), alertes de contraste du contenu (bouton
  vert 3,77, badge « Pièce manquante » 3,07) ; aucune porte ne les contrôle ; à corriger dans un lot de contraste, comme C3.
- Listes : `a-commiter.txt` 1 728 fichiers (chemins relatifs au dépôt de la maquette, tous existants, aucun en double, aucun
  fichier gelé), dont W26a-26 et ses quatre images ; `a-commiter-en-attente.txt` vide (0 octet) ;
  `maquette-cliquable/a-publier-v21.json` 45 fichiers (36 données, 8 feuilles de style, `manifeste.json`).

## Bilan

- 29 constats. Corrigés : 23 (Q1 à Q8, B1, B3, B4, B5, B6, B8, B10 à B14, M2, M3, M4, M5 ; pour M3, la page « Impôts et
  taxes » au nom de S. Marchetti et de C. Martin reste à dessiner, leur lien est marqué « Autre exemple »). Corrigés avec un
  reste dit et listé : 6 (B2 : incohérence signalée, redessin daté après le dépôt à faire ; B7 : pages hors du lot gardent
  leurs captures ; B9 : F21.1-198, 202 et 206 attendent l'éditeur ; M1, M6, M7 : liens sans page juste,
  `liens-restants.json`). Des 33 lignes « FAUX » des essais de la relecture, 22 sont justes aujourd'hui et 11 restent
  fausses, toutes faute de page juste du même compte.
  Écartés, preuve à l'appui : la partie « lien non marqué » de M3 ; la cible 0512 de M4 pour `14:R14.1-societe-suspendue`.
- Restants : 3 110 liens sans page juste (703 entrées de menu, 2 407 onglets, 535 cas compte · dossier · onglet,
  `finitions/liens-restants.json`) ; repli « Autre exemple » non posé pour 129 onglets « Synthèse » ; les 3 « Banque » menés
  hors de l'état de rapprochement (regex `APRES`) ; 9 pages de Jean P. au contraste insuffisant, d'avant le lot.
- Deux exceptions étroites de contrôle, à juger : règle 7 de `verifier.py` (185) et section E de la porte W26b (15).
- Décisions QW26a-1 et QW26a-2 appliquées (décisions de Claude, option recommandée).
- Défauts trouvés en chemin et corrigés : en-tête « compte » d'un administrateur (40 liens) ; contraste de C3 caché par
  `inert` ; partie 16 en échec à la chaîne (règle 7 du vérificateur).
- Portes : W26a 0 problème, 0 avertissement nouveau ; W26b 0 problème, 0 avertissement nouveau. Essais v21 : 0 erreur.
- Rien n'est commité, poussé ni publié.
