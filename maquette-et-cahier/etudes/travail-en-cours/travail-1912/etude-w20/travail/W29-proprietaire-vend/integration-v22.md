# Intégration de la vague A (W29a à W29j, W27i) dans la maquette cliquable, version 22 (non publiée)

Maquette au commit 28b7ae5c. Rien n'est commité, poussé ni publié. Aucun fichier de la maquette ne change
(`git status` : aucun fichier suivi modifié ; les 24 non suivis existaient avant) : `a-commiter-integration.txt` est vide.
Les galeries des modules 06, 09, 1, 1b et 2 sont déjà dans 28b7ae5c ; l'étape `galeries` de la chaîne ne les change pas.

Sauvegardes d'avant : `maquette-cliquable/sauvegardes-moteur/vague-a/`.
Outils de cette intégration : `integration/` (à côté de ce fichier).

## Étapes

1. Inventaires : `moteur/index_global.py`, puis `inventaire.py` des 23 parties dont une page a changé et des parties dont
   une liste de cibles possibles nommait encore une page retirée (05, 07, 15, 19, 21, 22, 25, 26c).
2. `integration/reindexer_w29.py --ecrire` : 154 pages changées ; chaque décision est remise sur son bouton
   (29 fichiers) ; 6 pages retirées ; les entrées des pages retirées et des boutons ôtés sont ôtées.
3. `integration/liens_w29.py --ecrire` : les 16 liens de `lots/W29-liens.json` et les deux règles « contenu|continuer| »
   (parties 08 et 2). La règle « contenu|voir les établissements| » de la partie 2 est ôtée (son bouton n'existe plus).
4. `integrer.py` : galeries, preparer, telechargements, suite, manuel, corrigees. `suite` et `manuel` avaient remplacé
   6 entrées de lots plus récents (parties 06, 14, 16, 26) : elles sont remises telles quelles.
5. `integration/caisses_w29.py --ecrire` puis `maintien_w29.py --ecrire`, `frise_w29.py --ecrire`, `integrer.py appliquer`,
   `outils/refaire-parties.sh`, `moteur/relier.py`, `refaire-tout.sh`, `moteur/assembler.py ../publie-tout` et `essai.html`.
   `reagir/assembler-essai.sh` n'est pas lancé (il arrête tout serveur sur le port 8765).

6. Corrections après la vérification 2 (`corrections-integration-2.md`) : `integration/corrections2_w29.py --ecrire` (cinq
   boutons, parties 06, 12 et 20), `assembler.py` (un lien vers la page affichée rouvre une fenêtre fermée sur place), puis
   `refaire-parties.sh 06 12 20`, `relier.py`, `refaire-tout.sh`, `assembler.py` et `essai.html`.

`reindexer_w29.py --ecrire` repart de la copie d'avant : le relancer efface les étapes 3 à 5, à refaire dans l'ordre.

## Contrôles

- Porte `porte-lot-w29.py` : A à G à 0, TOTAL 0, code 0. La section G tire les pages retirées des chemins de retrait des
  lots et des `sources.json` du moteur : sur le moteur de la version 21, elle relève 93 liens.
- `refaire-tout.sh` : « RÉSULTAT : OK » pour chaque partie. La ligne « INSTABLE : 33 parties » de `stabilite.py` compare
  à la sauvegarde ancienne `avant-passe-0350`.
- `integration/controle_w29.py` (code 0) : chaque décision d'élément d'avant est à son nouveau bouton, inchangée
  (40 118), ou sa différence vient de la vague A et de ses corrections (55 décisions des 6 pages retirées, 17 boutons ôtés,
  2 menu ou en-tête de F6.10, 36 reprises par une entrée W29). Règles : les trois changements de l'étape 3.
- `travail/W25/controle-restauration.py` : 13 035 entrées des lots d'avant W25, 0 écart, code 0. Il aligne une à une, dans
  l'ordre, les entrées de chaque page sur les boutons de même libellé : 9 772 au même index, 2 829 à un autre index, 385
  reprises par un lot postérieur, 27 sur des pages retirées, 22 dont le bouton a disparu. Un échange de cibles, une entrée
  ôtée ou une cible changée le font sortir en code 1.
- `travail/W26/controle-restauration-w26.py`, propre au lot W26 et hors de la chaîne, compare des index bruts : 1 329
  écarts (900 sur la version 21). Sa référence et ses champs sont ceux du contrôle W25, qui le couvre.
- Liens effectifs, de la version 21 à l'intégration avant `frise_w29.py` (`integration/comparer_w29.py`, `classer_w29.py`) :
  590 écarts, 0 inexpliqué.
  - 220 éléments des pages retirées ; 51 boutons ôtés ; 94 entrées « Caisse » et raccourcis nouveaux ;
  - F6.10 vue par un vendeur : 157 cibles, 4 éléments nouveaux, 18 retirés ;
  - 25 cibles du tableau de bord de Rennes (les 24 « MTR » et l'entrée « Factures » de son menu) ;
  - les 16 liens ;
  - 5 en-têtes de M. Joseph (Lyon) mènent à son propre menu du compte (suggestions relancées de l'inventaire).
- De cet état à l'assemblage final (`carte_publie.py`, `diff_carte.py`) : 7 différences, les 7 boutons du parcours
  d'inscription d'une entreprise qui mènent à la page à 5 étapes ; `essai-frise.js` : 7 clics, 0 faute.
- De là aux corrections de la vérification 2 (`carte_publie.py`, `diff_carte.py`) : 5 différences, les 5 boutons corrigés ;
  `essai-corrections2.js`, à 1 280 et 390 px : 0 faute, 0 erreur JavaScript.

## Liens reliés (compte de `relier.py`, avant -> après)

| Mesure | v21 | v22 |
|---|---|---|
| menus reliés, même compte | 36 545 | 36 547 |
| menus reliés, même sorte | 13 078 | 12 993 |
| menus reliés, même côté | 3 589 | 3 580 |
| contenu relié, même compte | 20 696 | 20 651 |
| contenu relié, même sorte | 3 722 | 3 707 |
| contenu relié, même côté | 3 936 | 3 956 |
| éléments menant à une page | 127 805 | 127 591 |
| éléments « à dessiner » | 130 | 232 |
| éléments au total | 159 849 | 159 658 |

Assemblage : 36 parties, 3 670 pages, 200 fichiers, 78,5 Mo. Aucune des 6 pages retirées n'est dans `publie-tout`.

## Essais (`maquette-cliquable/essai-v22/`, code 0)

- `essai-tout.js` : erreurs aucune ; `essai-fenetres.js` : erreurs aucune (1 041 pages à fenêtre).
- `essai-menu.js` : 0 erreur JavaScript. 8 pages à fenêtre où le clic sur « ⋯ » expire, les mêmes qu'en v21 : cause non
  établie (ces pages ont une fenêtre ouverte).
- `essai-gestes.js` : 181 réagissent, 118 rien, 81 introuvables, 0 erreur (v21 : 178, 118, 84, 0).
- `essai-entete.js` : 0 erreur ; liens dans le voile (`essai.html` et `page.html`) : 266 essayés, 0 erreur.

## Publication (liste écrite, rien de publié, sans `--publie`)

- `a-publier-v22.json` : 38 fichiers, 47 592 128 octets (47,6 Mo), à envoyer en un seul appel si l'outil le permet : avec
  `page.html`, 39 fichiers, 47 654 363 octets, sous les limites annoncées par `publish_files` (256 fichiers, 64 Mio par
  appel, 32 Mio par fichier). L'état en ligne n'est alors jamais à moitié changé.
- `a-publier-v22-1.json` : 27 fichiers, 23,0 Mo ; `a-publier-v22-2.json` : 11 fichiers, 24,6 Mo, `manifeste.json` compris.
  Sinon envoyer la liste 1 puis, aussitôt, la liste 2 avec `page.html` : entre les deux, des parties neuves sont en ligne
  sous l'ancien manifeste.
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
  « Paiements » mène à la liste de S. Haddad. « Ma caisse » mène à la page « Ma caisse » que ce menu ouvre sur sa page de
  référence (REF-9 : `E6.6-ma-caisse-especes-a-part`, T. Girard, Vincennes), marquée « Autre exemple » (décision de Claude,
  option recommandée). Comme F6.10 a « Factures » ouverte et est du compte de R. Diallo,
  le menu « Factures » des vendeurs mène à cette fiche de ticket, faute de liste de factures d'un vendeur (décision de Claude, option recommandée).
- « Refuser » d'un compte bancaire à confirmer (deux pages de la partie 20) ouvre la fenêtre de refus du compte
  (`N20.3-refuser-le-compte-motif-obligatoire`), et non le refus d'une facture reçue (décision de Claude, option recommandée).
- « Fermer » et « Annuler » de la clôture du livre de police ferment la fenêtre sur place (règle 4) ; la seule page de ce
  livre sans fenêtre est celle du livre clos (décision de Claude, option recommandée).
- `assembler.py` : un lien vers la page affichée la redessine quand une fenêtre y a été fermée sur place, sans quoi « Clore »
  ne rouvrait rien (décision de Claude, option recommandée).
- Menu de Rennes : une entrée reste au compte de la page (règle 7) ; les seules pages de Rennes de S. Haddad sont le tableau
  de bord et une facture reçue, déjà reliées (décision de Claude, option recommandée).
- Le menu du compte d'un administrateur garde sa cible de la v21 (32 boutons), que la relance des suggestions aurait changée
  (décision de Claude, option recommandée).
- N23.9 « Factures » mène à E23.6, page de S. Haddad de la même partie (décision de Claude, option recommandée).
- Parcours d'inscription d'une entreprise : « Continuer », « recommencez la demande » et « Modifier » ouvrent
  `2b:A3-inscription-proprietaire-v2`, à 5 étapes. « Continuer » du parcours d'un cabinet (`2:A2-inscription-cabinet`)
  garde `2:A3-inscription-proprietaire`, à 6 étapes, jusqu'à la vague C (décision de Claude, option recommandée).

## Restes : écrans à dessiner (102 boutons de la vague A)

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

Autres (15 boutons) :

| Écran | Boutons |
|---|---|
| Rennes : liste des « Devis » | 2 |
| Rennes : « Les caisses » | 2 |
| Rennes : « Produits » en stock bas | 2 |
| Rennes : fiches des tickets TK-RRN-2027-008187 à 008192 | 6 |
| Rennes : fiche « Carte microSD 128 Go » | 1 |
| Rennes : « Factures » en brouillon | 1 |
| Rennes : « Nouvelle facture d'achat » | 1 |

## Restes à dire sur la page de revue

- Vague B : `E24.5-creation-derniere-etape-apres-la-validation` dit encore « Je vends moi-même ici : cochée », en 4 étapes.
- Vague C : A1 (trois états), A2 du cabinet (deux pages) et `2:A3-inscription-proprietaire` sont en 6 étapes avec « Votre
  vente » ; `REF-13-menu-proprietaire-panneau-du-cabinet` (lot W28a) dit encore « Je vends moi-même ici » ; E3.13, F3.15, N17.10 de l'expert-comptable déclaré (trois pages) et F18.8-N17.10 disent encore « à partir des
  Z de caisse ».
- Pages qu'aucun bouton n'ouvre, comme en version 21 (`orphelins.py` avant et après les corrections : les mêmes) :
  `EM01-lien-inscription` (l'e-mail lui-même), `L1-lien-avertissement` et sa v2 (arrivée par le lien d'un e-mail),
  `F10.12-impots-et-taxes-quatrieme-acompte` (une date), `E8.8-creation-premier-hebergement` et
  `F8.2-creation-code-55-restauration` (états d'un formulaire). Elles s'ouvrent par « Tous les écrans ».
  `A1-inscription-type-choisi` ne s'ouvre que par « Retour » depuis l'étape 2, le choix d'un type étant un geste d'affichage.
  Ne s'atteignent pas non plus depuis un rôle, faute de bouton dont ce soit le résultat : la suite de l'e-mail d'inscription
  (L1, L3, V1), l'e-mail de transmission et sa suite (EM06, T1, T2, T3), T7, le tableau de bord de Rennes, F17.20-094,
  F20.5, E20.8, PR5 « cédé », N9.4 « sans motif », A2 « diffusion partielle » (v2) et L3 « adresse introuvable ».
- Antérieur à la vague A, hors de la liste de la vérification 2 : 64 liens « Annuler », « Fermer » ou « × » de 36 pages
  mènent à une page qui porte une autre fenêtre ; certains sont justes (fenêtre du dessous), d'autres non (« Annuler » de
  « Noter une preuve » ouvre « Annuler la preuve », partie 07). À reprendre dans une passe de liens.
- Antérieur à la vague A : l'entrée « Équipe de l'établissement » de S. Haddad à Montreuil mène à une page de Vincennes
  (`1:N1-reactiver-compte-suspendu-confirmation-apres`), aucune page d'équipe de Montreuil vue par le propriétaire n'étant
  dessinée.

