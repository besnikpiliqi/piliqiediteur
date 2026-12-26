# Intégration de la vague A (W29a à W29j, W27i) dans la maquette cliquable, version 22 (non publiée)

Maquette au commit 28b7ae5c. Rien n'est commité, poussé ni publié. Aucun fichier de la maquette ne change
(`git status` : aucun fichier suivi modifié ; les 24 non suivis existaient avant) : `a-commiter-integration.txt` est vide.
Les galeries des modules 06, 09, 1, 1b et 2 sont déjà dans 28b7ae5c ; l'étape `galeries` de la chaîne ne les change pas.

Sauvegardes d'avant : `maquette-cliquable/sauvegardes-moteur/vague-a/`.
Outils de cette intégration : `integration/` (à côté de ce fichier).

## Étapes

1. Inventaires : `moteur/index_global.py`, puis `inventaire.py` des 23 parties dont une page a changé.
2. `integration/reindexer_w29.py --ecrire` : 154 pages changées ; chaque décision est remise sur son bouton
   (29 fichiers) ; 6 pages retirées ; les entrées des pages retirées et des boutons ôtés sont ôtées.
3. `integration/liens_w29.py --ecrire` : les 16 liens de `lots/W29-liens.json` et les deux règles « contenu|continuer| »
   (parties 08 et 2). La règle « contenu|voir les établissements| » de la partie 2 est ôtée (son bouton n'existe plus).
4. `integrer.py` : galeries, preparer, telechargements, suite, manuel, corrigees. `suite` et `manuel` avaient remplacé
   6 entrées de lots plus récents (parties 06, 14, 16, 26) : elles sont remises telles quelles.
5. `integration/caisses_w29.py --ecrire` puis `maintien_w29.py --ecrire`, `integrer.py appliquer`,
   `outils/refaire-parties.sh`, `moteur/relier.py`, `refaire-tout.sh`, `moteur/assembler.py ../publie-tout` et `essai.html`.
   `reagir/assembler-essai.sh` n'est pas lancé (il arrête tout serveur sur le port 8765).

`reindexer_w29.py --ecrire` repart de la copie d'avant : le relancer efface les étapes 3 à 5, à refaire dans l'ordre.

## Contrôles

- Porte `porte-lot-w29.py` : A à G à 0, TOTAL 0, code 0 (section G : 93 avant).
- `refaire-tout.sh` : « RÉSULTAT : OK » pour chaque partie. La ligne « INSTABLE : 33 parties » de `stabilite.py` compare
  à la sauvegarde ancienne `avant-passe-0350`.
- `integration/controle_w29.py` (code 0) : chaque décision d'élément d'avant est à son nouveau bouton, inchangée
  (40 125), ou sa différence vient de la vague A (55 décisions des 6 pages retirées, 17 boutons ôtés, 2 menu ou en-tête
  de F6.10, 29 reprises par une entrée W29). Règles : les trois changements de l'étape 3.
- `travail/W25/controle-restauration.py` n'est pas à 0 : 1 736 écarts avant toute modification, 2 165 après
  (W26 : 900 puis 1 329). Ces deux contrôles comparent des index bruts, que le redessin décale ; `controle_w29.py`
  compare les mêmes décisions à travers la carte des index.
- Liens effectifs (`integration/comparer_w29.py`, `classer_w29.py`) : 590 écarts, 0 inexpliqué.
  - 220 éléments des pages retirées ; 51 boutons ôtés ; 94 entrées « Caisse » et raccourcis nouveaux ;
  - F6.10 vue par un vendeur : 157 cibles, 4 éléments nouveaux, 18 retirés ;
  - 25 cibles du tableau de bord de Rennes (les 24 « MTR » et l'entrée « Factures » de son menu) ;
  - les 16 liens ;
  - 5 en-têtes de M. Joseph (Lyon) mènent à son propre menu du compte (suggestions relancées de l'inventaire).

## Liens reliés (compte de `relier.py`, avant -> après)

| Mesure | v21 | v22 |
|---|---|---|
| menus reliés, même compte | 36 545 | 36 547 |
| menus reliés, même sorte | 13 078 | 12 993 |
| menus reliés, même côté | 3 589 | 3 580 |
| contenu relié, même compte | 20 696 | 20 648 |
| contenu relié, même sorte | 3 722 | 3 707 |
| contenu relié, même côté | 3 936 | 3 956 |
| éléments menant à une page | 127 805 | 127 592 |
| éléments « à dessiner » | 130 | 233 |
| éléments au total | 159 849 | 159 658 |

Assemblage : 36 parties, 3 670 pages, 200 fichiers, 78,5 Mo. Aucune des 6 pages retirées n'est dans `publie-tout`.

## Essais (`maquette-cliquable/essai-v22/`, code 0)

- `essai-tout.js` : erreurs aucune ; `essai-fenetres.js` : erreurs aucune (1 041 pages à fenêtre).
- `essai-menu.js` : 0 erreur JavaScript. 8 pages à fenêtre où le clic sur « ⋯ » expire, les mêmes qu'en v21 : cause non
  établie (ces pages ont une fenêtre ouverte).
- `essai-gestes.js` : 181 réagissent, 118 rien, 81 introuvables, 0 erreur (v21 : 178, 118, 84, 0).
- `essai-entete.js` : 0 erreur ; liens dans le voile (`essai.html` et `page.html`) : 266 essayés, 0 erreur.

## Publication (liste écrite, rien de publié, sans `--publie`)

- `a-publier-v22.json` : 38 fichiers, 47 592 148 octets (47,6 Mo).
- `a-publier-v22-1.json` : 27 fichiers, 23,0 Mo ; `a-publier-v22-2.json` : 11 fichiers, 24,6 Mo, `manifeste.json` compris.
  Envoyer la liste 1 puis la liste 2, à la suite.
- `publie-tout/page.html` (62 Ko), la page de l'artefact elle-même, n'est pas dans `fichiers.json`, donc dans aucune de ces
  listes : elle se publie comme page, avec la dernière liste.
- 57 feuilles de style de l'état publié ne sont plus produites : elles restent en ligne sans être lues.

## Décisions

- Menu et raccourci « Caisse » d'un propriétaire : aucune caisse d'un propriétaire n'est dessinée. Le bouton est « à dessiner »,
  avec l'écran nommé (établissement et personne), et ne mène jamais à la caisse d'un autre compte ou d'un autre établissement
  (décision de Claude, option recommandée).
- Pour Montreuil, l'autre choix possible est la caisse de H. Perrin marquée « Autre exemple » : au coordinateur d'en juger.
- Les « Caisse » de Claire D. (cabinet) existaient avant la vague A et gardent leur cible, la caisse de H. Perrin marquée
  « Autre exemple » ; elles relèvent du lot W28.
- Rennes : un geste mène à la page de Rennes qui montre le même objet, marquée « Autre exemple » ; la création d'une facture
  ou d'un devis mène à leur formulaire ; « Toutes les factures » mène à une fiche de facture de Rennes, « Voir les factures
  à encaisser » et les factures en retard à la facture de retenue échue, faute de liste ; les autres listes (devis, factures
  en brouillon, produits en stock bas, « Les caisses »), les tickets, « Carte microSD 128 Go » et la nouvelle facture d'achat
  sont « à dessiner » (décision de Claude, option recommandée).
- « Nouvelle facture » et « Nouveau paiement » hors de Rennes mènent au formulaire de Montreuil marqué « Autre exemple »,
  comme les mêmes boutons déjà reliés ; celui de J. Masson (Nantes, autre société) aussi (décision de Claude, option
  recommandée).
- F6.10 (vue par R. Diallo) : « Avoirs » et « Paiements » sont reliés par `relier.py`, marqués « Autre exemple » ;
  « Paiements » mène à la liste de S. Haddad. « Ma caisse » est « à dessiner » : ses seules pages sont dans la même partie
  et d'autres vendeurs (décision de Claude, option recommandée). Comme F6.10 a « Factures » ouverte et est du compte de R. Diallo,
  le menu « Factures » des vendeurs mène à cette fiche de ticket, faute de liste de factures d'un vendeur (décision de Claude, option recommandée).
- Le menu du compte d'un administrateur garde sa cible de la v21 (31 boutons), que la relance des suggestions aurait changée
  (décision de Claude, option recommandée).
- N23.9 « Factures » mène à E23.6, page de S. Haddad de la même partie (décision de Claude, option recommandée).

## Restes : écrans à dessiner (103 boutons de la vague A)

« Caisse » d'un propriétaire (87 boutons : la consigne « mène à la caisse du même établissement et du même compte » n'est
pas remplie tant qu'ils ne sont pas dessinés) :

| Écran | Boutons |
|---|---|
| Montreuil, S. Haddad | 57 |
| Lyon · Les Halles, C. Ferrand | 17 |
| Nantes · Talensac, J. Masson | 6 |
| Rennes, S. Haddad | 3 |
| Vincennes, S. Haddad | 3 |
| Fort-de-France, C. Ferrand | 1 |

Autres (16 boutons) :

| Écran | Boutons |
|---|---|
| Rennes : liste des « Devis » | 2 |
| Rennes : « Les caisses » | 2 |
| Rennes : « Produits » en stock bas | 2 |
| Rennes : fiches des tickets TK-RRN-2027-008187 à 008192 | 6 |
| Rennes : fiche « Carte microSD 128 Go » | 1 |
| Rennes : « Factures » en brouillon | 1 |
| Rennes : « Nouvelle facture d'achat » | 1 |
| Montreuil : « Ma caisse » vue par R. Diallo, vendeur | 1 |
