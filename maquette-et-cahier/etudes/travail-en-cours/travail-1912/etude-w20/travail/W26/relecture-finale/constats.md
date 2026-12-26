# Relecture finale du lot W26 (indépendante, adversariale)

Rien n'a été changé dans la maquette ni dans le moteur. Tout ce qui suit a été relevé dans :

- `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/` (pages, bandes, captures) ;
- `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/` (décisions et `parties/NN/sortie`) ;
- `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/` (assemblé à 01:55:09, après `_reliure.json` (01:47:19) et après toutes les décisions (dernière à 01:53:49)).

Les constats complets (preuve et correction exacte) sont dans `constats.json`. La même liste est reprise en clair à la section 6.

## 1. Résultat

| Gravité | Nombre |
|---|---|
| bloquant | 0 |
| important | 21 |
| mineur | 8 |
| **total** | **29** |

Aucun constat n'est classé bloquant. Plusieurs liens mènent pourtant à une page d'un autre compte ou d'une autre société sans porter la marque « Autre exemple » :
- « Impôts et taxes » de S. Marchetti (SAS Maison Ferrand) et de C. Martin (SAS Mobile Express) ouvre la page de Jean P. sur SARL Troc Multimédia (M3) ;
- des onglets et des entrées de dossier ouvrent un autre dossier ou la page d'un autre membre (M6, M7).

Je les classe importants et non bloquants pour deux raisons. Ce sont des cibles de liens de la maquette cliquable, en partie antérieures au lot. Aucune page, elle, ne mêle deux sociétés. M3 est à reclasser bloquant si tout lien non marqué vers une autre société doit l'être.

Aucun fichier gelé n'a été touché :
- `travail/W26/git-status-apres-integration.txt` ne montre aucune modification de `depart-*`, `m01.js`, `piliqi-demo.html`, `maquette-et-cahier/maquette/` ni des cahiers 6 et 7 ;
- `a-commiter*.txt` n'en contient aucun ;
- aucun de ces fichiers n'a changé depuis le début du lot : `find -newer` sur `tmp-avant` (21/12 06:50) ne rend rien.

Le contrôle de restauration (`travail/W26/controle-restauration-w26.py`, entrées des lots d'avant W25) rend 0 écart :
- 12 740 entrées d'avant W25 sont retrouvées telles quelles ;
- 291 sont reprises par un lot W25 ;
- 1 est reprise par un lien posé par W26 ;
- 3 ont été retirées d'une page corrigée par W26b.

Les défauts relevés sont donc ailleurs : dans des destinations que le moteur a recalculées, et dans des textes ou des données hérités.

### Constats importants

| Id | Partie | Constat | Page ou fichier |
|---|---|---|---|
| M1 | intégration | Une entrée de dossier du menu du cabinet ouvre un onglet ou un état particulier au lieu de l'accueil du dossier. Exemples : 0641 → Juridique, 0702 → Paie et DSN ou fiche, 0633 → clôture étape 5, 0731 → lien terminé. | menus « Mes dossiers » : Claire D. 717 pages, Paul R. 43 pages, Inès B. 10 pages |
| M2 | intégration | 27 onglets de dossier qui étaient justes avant le lot sont devenus faux. Le contrôle de 01:44 les avait relevés, mais ils n'ont pas été rendus. | 25 pages (parties 03, 13, 14, 16, 17, 20, 23, 26) |
| M3 | intégration | « Impôts et taxes » ouvre l'état d'après « dépôt noté » au lieu de la page de départ. | menus de Jean P., S. Marchetti et C. Martin |
| M4 | intégration | L'onglet « TVA » a été rendu vers la TVA du dossier 0427 depuis d'autres dossiers. | 8 pages de Paul R. |
| M5 | intégration | `controle-effectif.py` ignore la zone « menu » : 802 changements d'entrées de menu n'ont jamais été vus. | `travail/W26/controle-effectif.py` l. 68 |
| M6 | intégration | Des onglets et des entrées « Mes dossiers » mènent à un autre compte, un autre dossier, un autre onglet ou un état d'après (4 936 liens visibles). | toute la partie cabinet |
| M7 | intégration | Des onglets des pages W26a, cliqués dans `publie-tout`, arrivent dans un autre dossier, chez un autre compte ou dans un état particulier. | parties 16 et 18 |
| B1 | W26b | La page de Jean P., expert-comptable déclaré, suppose un cabinet lié : « le cabinet lié remet », « CA3 … télétransmise après votre accord ». | W26b-2, avec F18.8 et N17.10 |
| B2 | W26b | Le dépôt est noté le 12/05/2028 sur une page du 03/12/2027. Ni la bande ni le LISEZMOI ne le signalent. | W26b-2 |
| B3 | W26b | La TVA estimée de novembre est 4 916,00 € ; selon les charges à valider, elle devrait être 5 187,79 €. | 12 pages, dont W26b-3 |
| B4 | W26b | Le menu de Jean P. diffère de REF-5 sur 129 pages, dont 11 qui gardent l'ancien menu. | `menus-jean-p-hors-ref5.txt` |
| B5 | W26b | La page TVA vue par Jean P. garde un texte écrit pour le propriétaire : « préparée par le cabinet », « votre comptable ». | W26b-C3 |
| B6 | W26b | 10 pages sont entièrement inertes, sans fenêtre : aucun bouton ni menu ne répond. | W26b-C3 et 9 autres |
| B7 | W26b | Sur les captures, les champs de date sont en anglais : « 12/01/2027 », « mm/dd/yyyy », « December 2027 ». | W26b-C5 et 163 pages à champ de date |
| B8 | W26b | « Votre profil » de J. Lambert, inscription close, ouvre le profil de C. Ferrand avec le menu complet de SAS Maison Ferrand. | `images-module-2/P3-profil-inscription-close` |
| B9 | W26b | Le rachat 2027-147 est inscrit sans pièce d'identité, et une fenêtre « Compléter la pièce d'identité » existe, contrairement à la règle que C7 à C10 appliquent. | parties 21 et 22 (8 pages) |
| Q1 | QW26a-1 | Le portefeuille juridique suit la 2777, l'IFU et l'approbation des comptes de 0633. | R18.4 signataire et juriste, F26.22 |
| Q2 | QW26a-1 | La ligne « 0633 Programmer l'approbation des comptes 2027 » figure dans l'« À faire » du cabinet. | 50 pages (`qw26a1-programmer-0633.txt`) |
| Q4 | QW26a-2 | Conseil 0641 est montré comme prévu alors que la lettre de mission ne le prévoit pas (données fixes l. 139). | onglet « Conseil et IS » de 0641 |
| Q5 | QW26a-2 | Conseil 0655 : un lien dit « ne prévoit pas le conseil », alors que l'IS de 0655 est estimé par le cabinet (données fixes l. 110). | onglet « Conseil et IS » de 0655 |
| Q6 | QW26a-2 | Des cases n'ont pas de page propre et leur onglet ouvre un autre dossier : Paie 0512, Paie et Juridique 0719, Juridique 0655, Conseil 0731, Paie 0655 de Claire D. | onglets de Claire D. et Paul R. |

### Constats mineurs

| Id | Constat |
|---|---|
| B10 | W26b-1 : la bande cite inscription l. 50 pour le « mot de passe actuel ». La source est le modèle P16 et connexion l. 59. |
| B11 | « Corriger » et « Poser une question » ouvrent une fenêtre qui porte sur une autre pièce, sans la marque « Autre exemple ». |
| B12 | C7 à C10 : le compteur annonce 11 contrôles, mais la page n'en montre que 7. |
| B13 | W26b-4 et W26b-5 sont dessinées sur un fond qui montre un état d'après geste (« Question envoyée au client. »). |
| B14 | C1 : à 390 px, le nom de la société est tronqué dans l'en-tête. |
| Q3 | QW26a-1 et QW26a-2 sont encore écrites comme des questions dans le LISEZMOI. W26a-26 n'est pas dans `a-commiter.txt`. |
| Q7 | Paie 0731 : « sa paie ne se lit plus ici » suppose une paie que les données fixes l. 81 ne donnent pas à 0731. |
| Q8 | Marc L. est juriste de 0633 alors que la lettre de mission ne prévoit pas le juridique. Il faut le dire dans la bande. |

## 2. Partie 1 : pages W26b

Pour chaque page, j'ai relu le texte visible, la bande, le menu, les fenêtres ouvertes et les 4 captures (planches dans `planches/01.png` à `15.png`). J'ai aussi comparé chaque page corrigée avec sa copie « avant » (`travail/W26/avant/W26b/`).

| Page | Textes, chiffres, dates | Compte et rôle | Menu | Bande | Fenêtre | Captures | Liens | Isolation |
|---|---|---|---|---|---|---|---|---|
| W26b-1 `images-module-2/X1-inscription-close-telecharger-mes-donnees` | ok | J. Lambert, ok | 3 entrées (l. 50) | citation à revoir (B10) | une seule, boutons du modèle P16 | 4, à jour | ok (5 essais) | ok |
| W26b-2 `images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare` | B1, B2 | Jean P., ok | REF-5 | ok | aucune | 4, à jour | « TVA » et « Impôts et taxes » en affichage, ok | ok |
| W26b-3 `images-module-17/N17.12-charge-validee-collaboratrice` | totaux justes ; estimation fausse (B3, signalée dans la Note) | Inès B., ok | menu du cabinet, ok | ok | aucune | 4, à jour | ok | ok |
| W26b-4 `images-module-14/R14.1-fenetre-encaissements-carte-troc-nantes` | ok | Inès B., ok | ok | ok (cabinet-hors l. 23) | une seule, en lecture | 4, à jour | ok ; « Poser une question » sur une autre pièce (B11) | lecture permise par cabinet-hors l. 23 |
| W26b-5 `images-module-14/R14.1-fenetre-reglement-du-deposant` | ok | Inès B., ok | ok | ok (cabinet-hors l. 20) | une seule, en lecture | 4, à jour | ok ; B11 | ok |
| C1 `images-module-2/X1-inscription-close-menu-du-compte` | « Inscription close le 05/12/2027 », plus de cloche | J. Lambert | Télécharger mes données · Votre profil · Déconnexion | ok | menu du compte | B14 | « Votre profil » → B8 | B8 |
| C2 `images-module-03/N3.9-veille-et-mises-a-jour-vue-expert-comptable-declare` | ok | Jean P. | REF-5, identique | ok | aucune | à jour | « Impôts et taxes » → état d'après (M3) | ok |
| C3 `images-module-14/N14.2-tva-ca3-notee-vue-expert-comptable-declare` | B5 | Jean P. | REF-5 | ok | aucune, mais la page est inerte (B6) | à jour | clics sans effet (B6) | ok |
| C4 `images-module-14/E14.1-menu-du-compte-expert-comptable-declare` | ok | Jean P. | REF-5 ; le fond E14.1-charges garde l'ancien menu (B4) | ok | menu du compte | à jour | ok | ok |
| C5 `images-module-14/E14.1-fenetre-ajouter-une-charge-expert-comptable-declare` | dates en anglais sur la capture (B7) | Jean P. | REF-5 | ok | une seule | B7 | ok | ok |
| C6 `…-apres` | ok | Jean P. | REF-5 | ok | aucune | à jour | ok | ok |
| C7 à C10 (contrôles 0633) | « Satisfaisants 8 · Anomalies 0 », rachats « avec bon de rachat signé » ; 11 contrôles annoncés pour 7 montrés (B12) | Inès B. | ok | C8 a bien sa bande (l'attribut `aria-label` est placé avant `class`) | aucune | à jour | ok | ok ; le livre de police reste hors du cabinet |

Autres vérifications :
- **Marques de travail sur N17.12 et C4 à C6.** Elles se résument à la classe `piliqi-charges__rien--ajout` (cases vides « ajouter une charge ») : ce n'est pas un défaut.
- **« 2027-147 ».** Ce numéro ne reste que dans le livre de police de N. Lebrun et dans les fenêtres F21.1 : voir B9.
- **Captures.** Les 60 fichiers webp de W26b sont plus récents que leur HTML. `rapport-cumule.json` ne signale que le nom tronqué de X1 (B14), THEAD (sr-only, normal) et INPUT 200>20 sur E14.1 (normal).

## 3. Partie 2 : intégration v21

### 3.1 Décisions remises (31 W25, 38 « W26-avant », 37 TVA)

- **W25.** Les 31 décisions W25 remises n'ont pas été vérifiées une à une : leur liste n'a pas été retrouvée, car `ecarts-valeurs.json` a été réécrit à 01:49, après la remise.
  - Vérification indirecte : ce contrôle des valeurs, qui compare l'état d'avant W26 (`tmp-avant`) à l'état actuel, ne laisse aucun écart hors des décisions du lot. Le recalcul n'a donc perdu aucune décision d'avant W26, et les remises sont en place.
  - `controle-restauration-w26.py` rend 0 écart sur les lots d'avant W25 (12 740 entrées retrouvées), mais il ne dit rien des 31.
- **« W26-avant ».** Les `w20.json` contiennent 75 entrées « W26-avant » : 1 (13), 13 (14), 23 (16), 3 (17), 31 (18) et 4 (26), soit 38 + 37 TVA.
  - Les 37 cibles TVA visent toutes `17:R17.1-tva-a-preparer`, qui est le dossier 0427. Sur 8 pages visibles des dossiers 0702 et 0512, c'est faux : voir M4. Le navigateur le confirme sur 4 essais.
  - 27 onglets justes avant le lot ne figurent pas parmi les entrées remises : voir M2. Le navigateur confirme les 6 essais.
- **`controle-valeurs.py`** (copie `outils/controle-valeurs-copie.py`). Il trouve 98 écarts de valeur, tous voulus par le lot :
  - 89 décisions des 104 boutons de W26b (`decisions-w26b*.json`) ;
  - 8 onglets corrigés par W26a (« Conseil et IS » des pages 0702 sans signataire vers « ne prévoit pas le conseil » ; Juridique 0633 vers W26a-26 ; Paie 0731 vers le lien terminé) ;
  - 1 export passé en affichage (téléchargement).

  `rendre-valeurs.py` ne trouve plus rien à rendre.

### 3.2 Destinations changées par le nouveau calcul des liens

| Entrée | Avant | Après (moteur) | Clic dans `publie-tout` | Accueil à viser |
|---|---|---|---|---|
| « 0641 Mobile Express » (Claire D.) | 14:R14.1-journal-clotures | 18:R18.1-onglets-proprietaire-juridique-0641-claire-d (238 pages) | onglet Juridique (essais 21 et 25) | aucune Synthèse de Claire D. pour 0641 : à dessiner |
| « 0702 Maison Ferrand » (Claire D.) | 03:E3.11-dossier-fiche-fiscalite… | 18:R18.1-onglets-proprietaire-paie-0702-claire-d (199 pages) ; E3.11 depuis E3.4 | sans onglet actif (essai 22) | 13:N13.2-dossier-sans-signataire-proprietaire |
| « 0731 Café Rivoli » (Claire D.) | 13:N13.4-comptabilite-lien-termine | 18:R18.1-onglets-lien-termine (108 pages) | onglet Juridique (essai 24) | 16:R16.1-synthese-lien-termine |
| « 0633 Lebrun Mobile » (Claire D.) | 15:R15.1-echanges-sans-echange | 17:N17.1-cloture-etape-5-revision-sans-objet (172 pages) | onglet Contrôles (essai 23) | aucune Synthèse ordinaire de 0633 : à dessiner |

Une entrée « Dossier 0641 » doit ouvrir l'accueil du dossier ; or elle ouvre un onglet. Les quatre entrées sont fausses (M1).

Table des accueils à poser par décision fixe (M1 et M6) :

| Compte | Dossier | Accueil (onglet « Synthèse ») |
|---|---|---|
| Claire D. | 0702 | 13:N13.2-dossier-sans-signataire-proprietaire (accueil du dossier 0702, dessin sans barre d'onglets) ; une Synthèse à barre d'onglets reste à dessiner |
| Claire D. | 0731 | 16:R16.1-synthese-lien-termine |
| Claire D. | 0388 | 16:R16.1-synthese-client-non-lie |
| Claire D. | 0512 | 16:R16.1-synthese-lien-insuffisant |
| Claire D. | 0633, 0641, 0427, 0655, 0719 | à dessiner (pour 0633, il n'existe que l'état R16.1-synthese-societe-suspendue) |
| Inès B. | 0641 | 16:N16.1-dossier-mobile-express-vu-ib-ines-b |
| Inès B. | 0702 | 16:N16.1-dossier-maison-ferrand-vu-ib-ines-b |
| Inès B. | 0731 | 16:N16.1-dossier-cafe-rivoli-vu-ib-ines-b |
| Inès B. | 0655 | 16:R16.1-synthese-tenue-dans-piliqi |
| Inès B. | 0633, 0427, 0512 | à dessiner |
| Paul R. | 0427 | 16:R16.1-synthese-tenue-par-mon-cabinet (ou sa copie 18:F18.9-R16.1-…) |
| Paul R. | 0641 | 16:R16.1-synthese-tenue-hors-de-piliqi |
| Paul R. | 0655 | 16:N16.1-dossier-troc-multimedia-vu-pr-paul-r |
| Paul R. | 0702 | 16:R16.1-synthese-sans-signataire (et non 13:N13.2-dossier-sans-signataire-membre, sans barre d'onglets) |
| Paul R. | 0633, 0388, 0512, 0731 | à dessiner |
| Marc L., Sarah V. | tous leurs dossiers | aucune page « Synthèse » à leur nom : à dessiner, ou repli marqué « Autre exemple » vers la Synthèse d'un autre membre du même dossier |

Source : inventaires du moteur, pages du cabinet sans fenêtre ouverte dont l'onglet actif est « Synthèse » et dont l'entrée de dossier du menu est allumée. Pour Claire D., la seule Synthèse de 0633 est l'état particulier `16:R16.1-synthese-societe-suspendue`.

## 4. Essais dans le navigateur (Playwright, Chromium, 1280 px)

`publie-tout` a été servi en local (`python3 -I -m http.server 8765`, programme lancé pour cette relecture). Chaque essai suit la même méthode :
- ouvrir `page.html#p-NN-i` et recharger ;
- trouver l'élément par son texte exact dans sa zone (menu `.side`, fenêtre, contenu) ;
- cliquer, puis lire l'arrivée : compte, onglet actif, dossier, nombre de fenêtres ouvertes.

Les scripts sont dans `navigateur/essai.js` et `navigateur/essai-js-clic.js`, les essais dans `navigateur/essais.json` et `navigateur/essais2.json`, les résultats bruts dans `navigateur/resultats*.json`.

Sur 70 clics :
- 35 sont bons ;
- 33 sont faux, dont 3 sur un lien marqué « Autre exemple » ;
- 2 visent une entrée absente du menu, celui-ci étant l'ancien menu de Jean P. (B4).

Les deux clics de C3 n'ont abouti qu'en cliquant par script, parce que la page est inerte (B6).

| n° | groupe | page de départ | élément | lien | arrivée | à l'arrivée (onglet · dossier · compte · fenêtres) | verdict |
|---|---|---|---|---|---|---|---|
| 1 | W26b | 2:X1-inscription-close | « Télécharger mes données » | lien | 2:X1-inscription-close-telecharger-mes-donnees | — · — · J. LambertInscription close · SARL Garage Lambert · 2 | BON |
| 2 | W26b | 2:X1-inscription-close-telecharger-mes-donnees | « Fermer » | lien | 2:X1-inscription-close | — · — · J. LambertInscription close · SARL Garage Lambert · 0 | BON |
| 3 | W26b | 2:X1-inscription-close-telecharger-mes-donnees | « Annuler » | lien | 2:X1-inscription-close | — · — · J. LambertInscription close · SARL Garage Lambert · 0 | BON |
| 4 | W26b | 2:X1-inscription-close-telecharger-mes-donnees | « Télécharger » | affichage | 2:X1-inscription-close-telecharger-mes-donnees | — · — · J. LambertInscription close · SARL Garage Lambert · 2 | BON |
| 5 | W26b | 2:X1-inscription-close-telecharger-mes-donnees | « Afficher le mot de passe » | affichage | 2:X1-inscription-close-telecharger-mes-donnees | — · — · J. LambertInscription close · SARL Garage Lambert · 2 | BON |
| 6 | W26b | 17:N17.10-noter-un-depot-fenetre-expert-comptable-declare | « Enregistrer le dépôt » | lien | 17:N17.10-impots-et-taxes-depot-note-expert-comptable-declare | — · — · Jean P. · 0 | BON |
| 7 | W26b | 17:N17.10-impots-et-taxes-depot-note-expert-comptable-declare | « Noter un dépôt » | lien | 17:N17.10-noter-un-depot-fenetre-expert-comptable-declare | — · — · Jean P. · 2 | BON |
| 8 | W26b | 17:F17.12-R14.2-charges-collaboratrice | « Valider » | lien | 17:N17.12-charge-validee-collaboratrice | Charges · 0633 · Inès B. · 0 | BON |
| 9 | W26b | 17:N17.12-charge-validee-collaboratrice | « Corriger » | lien-partie | 14:R14.2-fenetre-corriger-une-charge | Charges · 0633 · Inès B. · 2 | BON |
| 10 | W26b | 14:R14.1-fenetre-poser-une-question-apres | « TK-NTE-2027-008041 » | lien | 14:R14.1-fenetre-encaissements-carte-troc-nantes | Ventes et achats · 0655 · Inès B. · 2 | BON |
| 11 | W26b | 14:R14.1-fenetre-encaissements-carte-troc-nantes | « Fermer » | lien | 14:R14.1-fenetre-poser-une-question-apres | Ventes et achats · 0655 · Inès B. · 0 | BON |
| 12 | W26b | 14:R14.1-fenetre-encaissements-carte-troc-nantes | « Remettre à traiter » | affichage | 14:R14.1-fenetre-encaissements-carte-troc-nantes | Ventes et achats · 0655 · Inès B. · 2 | BON |
| 13 | W26b | 14:R14.1-fenetre-encaissements-carte-troc-nantes | « Poser une question » | lien | 14:R14.1-fenetre-poser-une-question | Ventes et achats · 0655 · Inès B. · 2 | BON |
| 14 | W26b | 14:R14.1-fenetre-poser-une-question-apres | « DV-NTE-2027-0031 » | lien | 14:R14.1-fenetre-reglement-du-deposant | Ventes et achats · 0655 · Inès B. · 2 | BON |
| 15 | W26b | 14:R14.1-fenetre-reglement-du-deposant | « Fermer » | lien | 14:R14.1-fenetre-poser-une-question-apres | Ventes et achats · 0655 · Inès B. · 0 | BON |
| 16 | W26b | 14:R14.1-fenetre-reglement-du-deposant | « Marquer traitée » | affichage | 14:R14.1-fenetre-reglement-du-deposant | Ventes et achats · 0655 · Inès B. · 2 | BON |
| 17 | W26b | 14:R14.1-fenetre-reglement-du-deposant | « Poser une question » | lien | 14:R14.1-fenetre-poser-une-question | Ventes et achats · 0655 · Inès B. · 2 | BON |
| 18 | C1 | 2:X1-inscription-close-menu-du-compte | « Télécharger mes données » | lien | 2:X1-inscription-close-telecharger-mes-donnees | — · — · J. LambertInscription close · SARL Garage Lambert · 2 | BON |
| 19 | C1 | 2:X1-inscription-close-menu-du-compte | « Votre profil » | lien-exemple | 2:P3-profil-inscription-close | — · — · C. Ferrand · 0 | FAUX : autre compte : C. FerrandPropriétaire · SAS Maison Ferrand ; marqué « Autre exemple » |
| 20 | C1 | 2:X1-inscription-close-menu-du-compte | « Déconnexion » | lien | 2:C1-connexion | — · — · — · 0 | BON |
| 21 | menu-dossier | 03:E3.4-veille-du-cabinet-versions | « 0641 Mobile Express » | lien-partie | 18:R18.1-onglets-proprietaire-juridique-0641-claire-d | Juridique · 0641 · Claire D. · 0 | FAUX : onglet actif « Juridique » au lieu de « Synthèse » |
| 22 | menu-dossier | 03:E3.4-veille-du-cabinet-versions | « 0702 Maison Ferrand » | lien | 03:E3.11-dossier-fiche-fiscalite-reglages-de-la-societe | — · 0702 · Claire D. · 0 | FAUX : onglet actif « aucun » au lieu de « Synthèse » |
| 23 | menu-dossier | 03:E3.4-veille-du-cabinet-versions | « 0633 Lebrun Mobile » | lien-partie | 17:N17.1-cloture-etape-5-revision-sans-objet | Contrôles · 0633 · Claire D. · 0 | FAUX : onglet actif « Contrôles » au lieu de « Synthèse » |
| 24 | menu-dossier | 03:E3.4-veille-du-cabinet-versions | « 0731 Café Rivoli » | lien-partie | 18:R18.1-onglets-lien-termine | Juridique · 0731 · Claire D. · 0 | FAUX : onglet actif « Juridique » au lieu de « Synthèse » |
| 25 | menu-dossier | 25:R25.1-journal-du-cabinet-actes-de-l-editeur | « 0641 Mobile Express » | lien-partie | 18:R18.1-onglets-proprietaire-juridique-0641-claire-d | Juridique · 0641 · Claire D. · 0 | FAUX : onglet actif « Juridique » au lieu de « Synthèse » |
| 26 | menu-dossier | 25:R25.1-journal-du-cabinet-actes-de-l-editeur | « 0512 Hôtel des Tilleuls » | lien-partie | 18:R18.3-juridique-distribution | Juridique · 0512 · Claire D. · 0 | FAUX : onglet actif « Juridique » au lieu de « Synthèse » |
| 27 | menu-dossier | 16:R16.1-synthese-tenue-dans-piliqi | « 0641 Mobile Express » | lien | 16:N16.1-dossier-mobile-express-vu-ib-ines-b | Synthèse · 0641 · Inès B. · 0 | BON |
| 28 | menu-dossier | 16:R16.1-synthese-tenue-dans-piliqi | « 0702 Maison Ferrand » | lien | 16:N16.1-dossier-maison-ferrand-vu-ib-ines-b | Synthèse · 0702 · Inès B. · 0 | BON |
| 29 | menu-dossier | 16:R16.1-synthese-tenue-dans-piliqi | « 0633 Lebrun Mobile » | lien | 16:F16.17-banque-etat-de-rapprochement | Banque · 0633 · Inès B. · 0 | FAUX : onglet actif « Banque » au lieu de « Synthèse » |
| 30 | menu-dossier | 16:R16.1-synthese-tenue-dans-piliqi | « 0731 Café Rivoli » | lien | 16:N16.1-dossier-cafe-rivoli-vu-ib-ines-b | Synthèse · 0731 · Inès B. · 0 | BON |
| 31 | menu-dossier | 13:R13.2-accueil-chef-de-mission | « 0641 Mobile Express » | lien-partie | 14:R14.2-fenetre-ajouter-une-charge-signataire-apres | Charges · 0641 · Paul R. · 0 | FAUX : onglet actif « Charges » au lieu de « Synthèse » |
| 32 | menu-dossier | 13:R13.2-accueil-chef-de-mission | « 0702 Maison Ferrand » | lien | 13:N13.2-dossier-sans-signataire-membre | — · 0702 · Paul R. · 0 | FAUX : onglet actif « aucun » au lieu de « Synthèse » |
| 33 | menu-dossier | 13:R13.2-accueil-chef-de-mission | « 0633 Lebrun Mobile » | lien | 13:N13.4-comptabilite-tenue-dans-piliqi | Comptabilité · 0633 · Paul R. · 0 | FAUX : onglet actif « Comptabilité » au lieu de « Synthèse » |
| 34 | menu-dossier | 13:R13.2-accueil-chef-de-mission | « 0427 Atelier Morel » | lien-partie | 17:R17.1-tva-a-preparer | TVA · 0427 · Paul R. · 0 | FAUX : onglet actif « TVA » au lieu de « Synthèse » |
| 35 | impots | 14:E14.1-charges-expert-comptable | « Impôts et taxes » | — | (aucune) | — · — · — · 0 | INTROUVABLE : entrée absente du menu de la page (ancien menu, B4) |
| 36 | impots | 14:N14.3-bonjour-expert-comptable | « Impôts et taxes » | — | (aucune) | — · — · — · 0 | INTROUVABLE : entrée absente du menu de la page (ancien menu, B4) |
| 37 | impots | 2:P10-profil-expert-comptable | « Impôts et taxes » | lien-partie | 17:N17.10-impots-et-taxes-depot-note-expert-comptable-declare | — · — · Jean P. · 0 | FAUX : autre compte : Jean P.Expert-comptable · Cabinet Voisin |
| 38 | impots | 11:C11.1-fec-de-l-expert-comptable-declare | « Impôts et taxes » | lien-partie | 17:N17.10-impots-et-taxes-depot-note-expert-comptable-declare | — · — · Jean P. · 0 | FAUX : autre compte : Jean P.Expert-comptable · Cabinet Voisin |
| 39 | M2 | 13:N13.4-comptabilite-sans-signataire | « Charges » | lien-partie | 14:R14.2-charges-sans-report-du-credit | Charges · 0641 · Paul R. · 0 | FAUX : cible 14:R14.2-charges-sans-report-du-credit au lieu de 14:R14.2-charges-sans-signataire |
| 40 | M2 | 03:E3.11-dossier-fiche-fiscalite-reglages-de-la-societe | « Échanges » | lien-partie | 15:R15.1-echanges-cabinet-non-verifie | Échanges · 0427 · Claire D. · 0 | FAUX : cible 15:R15.1-echanges-cabinet-non-verifie au lieu de 15:R15.1-echanges-proprietaire-en-lecture |
| 41 | M2 | 14:R14.1-journal-clotures | « Mission » | lien-partie | 17:N17.16-fenetre-preparer-la-lettre-de-mission-apres | Mission · 0427 · Claire D. · 0 | FAUX : cible 17:N17.16-fenetre-preparer-la-lettre-de-mission-apres au lieu de 17:R17.4-mission-lettre-non-signee |
| 42 | M2 | 14:N14.4-lien-sans-tous-les-etablissements | « Écritures » | lien-partie | 13:N13.4-comptabilite-sans-signataire | Écritures · 0702 · Paul R. · 0 | FAUX : cible 13:N13.4-comptabilite-sans-signataire au lieu de 16:Q16.1-tenue-hors-de-piliqi-d-un-client-lie |
| 43 | M2 | 23:R23.2-banque-versement-du-prestataire-a-affecter | « Contrôles » | lien-partie | 17:N17.13-fenetre-viser-la-feuille-apres | Contrôles · 0427 · Inès B. · 0 | FAUX : cible 17:N17.13-fenetre-viser-la-feuille-apres au lieu de 17:R17.2-controles-collaboratrice-comptable |
| 44 | M2 | 16:R16.5-ecritures-copie-au-rattachement | « Ventes et achats » | lien-partie | 14:R14.1-cabinet-non-verifie | Ventes et achats · 0702 · Claire D. · 0 | FAUX : cible 14:R14.1-cabinet-non-verifie au lieu de 14:R14.1-case-close |
| 45 | M4 | 13:N13.4-comptabilite-sans-signataire | « TVA » | lien-partie | 17:R17.1-tva-a-preparer | TVA · 0427 · Paul R. · 0 | FAUX : cible 17:R17.1-tva-a-preparer au lieu de 17:R17.1-tva-sans-signataire |
| 46 | M4 | 14:R14.1-societe-suspendue | « TVA » | lien-partie | 17:R17.1-tva-a-preparer | TVA · 0427 · Paul R. · 0 | FAUX : cible 17:R17.1-tva-a-preparer au lieu de 17:R17.1-tva-societe-suspendue |
| 47 | M4 | 16:R16.1-synthese-sans-signataire | « TVA » | lien-partie | 17:R17.1-tva-a-preparer | TVA · 0427 · Paul R. · 0 | FAUX : cible 17:R17.1-tva-a-preparer au lieu de 17:R17.1-tva-sans-signataire |
| 48 | M4 | 16:R16.3-pieces-sans-signataire | « TVA » | lien-partie | 17:R17.1-tva-a-preparer | TVA · 0427 · Paul R. · 0 | FAUX : cible 17:R17.1-tva-a-preparer au lieu de 17:R17.1-tva-sans-signataire |
| 49 | W26a | 16:R16.1-synthese-tenue-dans-piliqi | « Paie et DSN » | lien-partie | 18:R18.1-onglets-role-sans-acces-paie-0655-ines-b | Paie et DSN · 0655 · Inès B. · 0 | BON |
| 50 | W26a | 16:R16.1-synthese-tenue-dans-piliqi | « Juridique » | lien-partie | 18:R18.1-onglets-role-sans-acces-juridique-0655-ines-b | Juridique · 0655 · Inès B. · 0 | BON |
| 51 | W26a | 16:R16.1-synthese-tenue-dans-piliqi | « Conseil et IS » | lien-partie | 18:R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice | Conseil et IS · 0512 · Inès B. · 0 | FAUX : dossier 0512 au lieu de 0655 |
| 52 | W26a | 17:R17.1-tva-a-preparer | « Paie et DSN » | lien-partie | 18:R18.1-onglets-role-sans-acces-paie-0427-paul-r | Paie et DSN · 0427 · Paul R. · 0 | BON |
| 53 | W26a | 17:R17.1-tva-a-preparer | « Juridique » | lien-partie | 18:R18.1-onglets-role-sans-acces-juridique-0427-paul-r | Juridique · 0427 · Paul R. · 0 | BON |
| 54 | W26a | 17:R17.1-tva-a-preparer | « Conseil et IS » | lien | 17:N17.2-liasse-preparee | Conseil et IS · 0427 · Paul R. · 0 | BON |
| 55 | W26a | 16:R16.1-synthese-lien-termine | « Juridique » | lien-partie | 18:R18.1-onglets-lien-termine | Juridique · 0731 · Claire D. · 0 | BON |
| 56 | W26a | 16:R16.1-synthese-lien-termine | « Paie et DSN » | lien-partie | 18:R18.1-onglets-lien-termine-paie-0731-claire-d | Paie et DSN · 0731 · Claire D. · 0 | BON |
| 57 | W26a | 18:R18.1-onglets-proprietaire-juridique-0641-claire-d | « Synthèse » | lien-partie | 16:R16.1-synthese-societe-suspendue | Synthèse · 0633 · Claire D. · 0 | FAUX : dossier 0633 au lieu de 0641 |
| 58 | W26a | 18:R18.1-onglets-proprietaire-juridique-0641-claire-d | « Paie et DSN » | lien | 18:R18.2-paie-et-dsn-proprietaire-sans-role | Paie et DSN · 0641 · Claire D. · 0 | BON |
| 59 | W26a | 18:R18.1-onglets-lettre-de-mission-sans-juridique | « Juridique » | affichage | 18:R18.1-onglets-lettre-de-mission-sans-juridique | Juridique · 0633 · Marc L. · 0 | BON : onglet actif de la page : pas de navigation attendue |
| 60 | W26a | 18:R18.1-onglets-lettre-de-mission-sans-juridique | « Synthèse » | lien-exemple | 18:F18.9-R16.1-synthese-tenue-par-mon-cabinet | Synthèse · 0427 · Paul R. · 0 | FAUX : autre compte : Paul R.Membre du cabinet ; dossier 0427 au lieu de 0633 ; marqué « Autre exemple » |
| 61 | impots | 14:N14.2-tva-ca3-notee-vue-expert-comptable-declare | « Impôts et taxes » | lien-partie | 17:N17.10-impots-et-taxes-depot-note-expert-comptable-declare | — · — · Jean P. · 0 | FAUX (élément couvert, clic par script, voir B6) : cible 17:N17.10-impots-et-taxes-depot-note-expert-comptable-declare au lieu de 17:N17.10-impots-et-taxes-expert-comptable-declare |
| 62 | impots | 03:N3.9-veille-et-mises-a-jour-vue-expert-comptable-declare | « Impôts et taxes » | lien-partie | 17:N17.10-impots-et-taxes-depot-note-expert-comptable-declare | — · — · Jean P. · 0 | FAUX : cible 17:N17.10-impots-et-taxes-depot-note-expert-comptable-declare au lieu de 17:N17.10-impots-et-taxes-expert-comptable-declare |
| 63 | C4 | 14:E14.1-menu-du-compte-expert-comptable-declare | « Pièces » | lien-partie | 16:N16.1-pieces-expert-comptable-declare-apres-jointure-p | — · — · Jean P. · 0 | BON |
| 64 | C3 | 14:N14.2-tva-ca3-notee-vue-expert-comptable-declare | « Contrôles » | lien-partie | 17:N17.9-controles-de-la-comptabilite-expert-comptable-declare | — · — · Jean P. · 0 | BON (élément couvert, clic par script, voir B6) |
| 65 | QW26a-1 | 18:R18.4-juridique-portefeuille-signataire | « Ouvrir » | lien-exemple | 18:R18.3-juridique-comptes-approuves | Juridique · 0427 · Marc L. · 0 | FAUX : autre compte : Marc L.Membre du cabinet ; marqué « Autre exemple » |
| 66 | QW26a-1 | 18:R18.1-onglets-sans-mission-juridique-0633-claire-d | « Synthèse » | lien-partie | 16:R16.1-synthese-societe-suspendue | Synthèse · 0633 · Claire D. · 0 | BON |
| 67 | QW26a-1 | 18:R18.1-onglets-sans-mission-juridique-0633-claire-d | « Paie et DSN » | lien | 18:R18.1-onglets-lettre-de-mission-sans-paie | Paie et DSN · 0633 · Claire D. · 0 | BON |
| 68 | W26a | 16:R16.1-synthese-lien-termine | « Conseil et IS » | lien-partie | 18:R18.1-conseil-et-is-dossier-non-lie | Conseil et IS · 0719 · Claire D. · 0 | FAUX : dossier 0719 au lieu de 0731 |
| 69 | W26a | 17:R17.1-tva-a-preparer | « 0731 Café Rivoli » | lien | 17:R17.1-tva-lien-termine | TVA · 0731 · Paul R. · 0 | FAUX : onglet actif « TVA » au lieu de « Synthèse » |
| 70 | W26a | 16:N16.1-dossier-mobile-express-vu-ib-ines-b | « Conseil et IS » | affichage | 16:N16.1-dossier-mobile-express-vu-ib-ines-b | Conseil et IS · 0641 · Inès B. · 0 | FAUX : aucune navigation |

Total : 70 clics ; BON 35 ; FAUX 33 ; entrée introuvable 2.

Ce que montrent les essais :
- **Liens de W26b (17 essais, tous bons).** Télécharger mes données, Fermer et Annuler vers le fond, Enregistrer le dépôt, Noter un dépôt, Valider → N17.12, Corriger, TK-NTE-2027-008041 et DV-NTE-2027-0031 → W26b-4 et W26b-5, Remettre à traiter et Marquer traitée en affichage, Poser une question.
- **C1.** Télécharger mes données et Déconnexion sont bons ; « Votre profil » est faux (B8).
- **Entrées de dossier (15 essais, dont l'essai 69).** 12 sont fausses : 0641 → Juridique, 0702 → fiche sans onglet, 0633 → Contrôles, Banque ou Comptabilité, 0731 → Juridique ou TVA, 0512 → Juridique, 0427 → TVA (M1, M6). Seules les entrées 0641, 0702 et 0731 d'Inès B. ouvrent la Synthèse.
- **« Impôts et taxes ».** Il ouvre l'état d'après « dépôt noté » pour Jean P., S. Marchetti et C. Martin (M3). Sur C3, le clic de souris n'a aucun effet (B6).
- **M2 et M4.** Les 10 essais confirment les défauts.
- **Onglets W26a.** Sont bons :
  - Paie et Juridique de 0655 pour Inès B. (refus de rôle) ;
  - Paie, Juridique et Conseil de 0427 pour Paul R. ;
  - Juridique et Paie de 0731 pour Claire D. (lien terminé) ;
  - Paie de 0641 pour Claire D. ;
  - Paie de W26a-26 → 0633 sans paie.

  Sont faux : les « Synthèse » et « Conseil et IS » listés en M7.

## 5. Partie 3 : QW26a-1 et QW26a-2

### 5.1 QW26a-1 : la lettre de mission de 0633 ne prévoit pas le juridique (décision de Claude, option recommandée)

W26a-26 (`images-module-18/R18.1-onglets-sans-mission-juridique-0633-claire-d`) est gardée. Elle est cohérente avec :
- `R18.1-onglets-lettre-de-mission-sans-juridique` (Marc L.) ;
- les refus de rôle W26a-5 (Inès B.) et W26a-8 (Paul R.), car le refus de rôle passe avant la mission (missions-du-cabinet.md l. 15) ;
- les données fixes l. 244 (lettre de 0633 : tenue et déclarations, sans comptes annuels, sans paie, rien sur le juridique).

Le navigateur confirme que Paie de W26a-26 mène à la page « 0633 sans paie ».

Pages à corriger :

1. **Portefeuille juridique (Q1)**
   - `images-module-18/R18.4-juridique-portefeuille-signataire.html`, `images-module-26b/F26.22-R18.4-juridique-portefeuille-signataire.html` : retirer « Dividendes payés le 02/12/2027 : déclaration 2777 au plus tard le 15/01/2028 · 0633 » ; écrire « IFU 2027 à déposer au plus tard le 15/02 · 0655 Troc Multimédia · rappel de janvier 2028 » ; retirer la ligne 0633 du tableau ; recapture.
   - `images-module-18/R18.4-juridique-portefeuille-juriste.html` (Marc L.) : retirer la ligne 2777, la ligne IFU et la ligne 0633 du tableau ; recapture.
   - Bande de ces trois pages : « Changé · 0633 retiré : sa lettre de mission ne prévoit pas le juridique (décision de Claude, option recommandée) (missions-du-cabinet.md l. 15) ».
2. **50 pages de l'« À faire » du cabinet (Q2).** La liste est dans `qw26a1-programmer-0633.txt`. Sur chaque page :
   - retirer « 0633 Programmer l'approbation des comptes 2027 · Ouvrir » ;
   - mettre le compteur « À faire » au nouveau nombre de lignes : `R13.1-accueil-proprietaire` et ses copies ont 44 lignes et un compteur à 44, qui passe à 43 ;
   - ajouter la même ligne « Changé » dans la bande ;
   - recapturer.
3. **Pages qui restent telles quelles.** Les lignes d'échéancier « 0633 Approbation des comptes 2027 · Planifié » (`images-module-03/E3.13-echeancier-sans-jour-de-depot`, `images-module-03/F3.15-echeancier-vers-le`) restent : chaque dossier a ses échéances juridiques (production-comptable-du-cabinet.md l. 31). La liste complète des 56 pages qui citent 0633 avec un mot du juridique est dans `qw26a1-pages.txt`. Une fois retirées les lignes des points 1 et 2, il ne reste que ces lignes d'échéancier et les pages de l'index.
4. **Fichiers du lot (Q3).** Déplacer les 5 lignes de W26a-26 de `travail/W26/a-commiter-en-attente.txt` vers `travail/W26/a-commiter.txt`. Dans la bande de W26a-26 et dans celle de `R18.1-onglets-lettre-de-mission-sans-juridique`, ajouter « (décision de Claude, option recommandée) ». Bande de `R18.1-onglets-lettre-de-mission-sans-juridique` (Q8) : « Le rôle de juriste reste nommé sur 0633 ; la lettre ne prévoyant pas le juridique, l'onglet le dit (décision de Claude, option recommandée) ».

Texte à mettre dans `images-module-1d/LISEZMOI-ECH-W26a.md` à la place de la l. 66 :

> - QW26a-1 : la lettre de mission de 0633 ne prévoit pas le juridique (décision de Claude, option recommandée). W26a-26 est gardée et commitée. Les pages qui le supposaient sont corrigées : R18.4 signataire et juriste et leur copie F26.22 (2777 retirée, IFU passé à 0655, ligne 0633 retirée du tableau), et les 50 « À faire » du cabinet (ligne « 0633 Programmer l'approbation des comptes 2027 » retirée). L'échéance « 0633 Approbation des comptes 2027 » reste à l'échéancier (production-comptable-du-cabinet.md l. 31).

### 5.2 QW26a-2 : ce qui est dessiné est gardé (décision de Claude, option recommandée)

La cohérence de chaque case a été vérifiée avec les autres pages et les données fixes. Le détail des cibles de chaque (compte, dossier, onglet) est dans `qw26a2-cellules.txt`.

| Case | Ce qui est dessiné | Cohérence | Correction |
|---|---|---|---|
| Paie 0512 (Claire D.) | aucune page 0512 | les liens mènent à 0633 « sans paie » ×5 et à 0427 « partage fermé » ×3 : autres dossiers (Q6) | sans lien jusqu'à une page 0512 ; LISEZMOI : « non dessinée » |
| Paie 0719 (Claire D.) | aucune page 0719 | liens vers le lien terminé de 0731 ×3 et 0427 ×1 (Q6) ; 0719 est un client non lié | sans lien, ou page « client non lié » sur le modèle de R18.1-conseil-et-is-dossier-non-lie |
| Paie 0731 | R18.1-onglets-lien-termine-paie-0731-claire-d | cohérent avec les autres onglets de 0731 ; la phrase « sa paie ne se lit plus ici » ne l'est pas avec l. 81 (Q7) | texte neutre (Q7) |
| Juridique 0655 (Claire D.) | R18.3-juridique-associe-unique-dirigeant | cohérent avec l. 164 (dividende de J. Masson, 2777) et R18.4 (0655 signataire) ; mais 4 liens mènent à la page de 0641 (Q6) | décision fixe vers R18.3-juridique-associe-unique-dirigeant |
| Juridique 0719 (Claire D.) | aucune page 0719 | 4 liens vers R18.1-onglets-lien-termine (0731), alors que 0719 n'est pas un lien terminé (Q6) | sans lien, ou page « client non lié » |
| Conseil 0641 (Claire D., Paul R., Inès B.) | aucune page 0641 ; liens vers la liasse de 0427 | **incohérent** : l. 139 ne donne pas le conseil à 0641, comme l. 123 pour 0702, dessiné « ne prévoit pas le conseil » (Q4) | page « ne prévoit pas le conseil » de 0641 ; d'ici là, sans lien |
| Conseil 0655 (Claire D., Paul R., Inès B.) | aucune page 0655 | **incohérent** : l. 110 (estimation de l'IS remise par le cabinet) ; Inès B. → page 0702 « ne prévoit pas le conseil » ×15 et page 0512 ×18 (Q5) | page « Conseil et IS » de 0655 à dessiner ; d'ici là, sans lien |
| Conseil 0731 (Claire D., Paul R., Inès B.) | aucune page « lien terminé » pour Conseil | Claire D. → dossier 0719 non lié ; Paul R. → page de Marc L. sur 0427 (Q6) | lien terminé, comme les autres onglets de 0731 |

Hors de la liste QW26a-2, la Paie 0655 de Claire D. mène à 0633 « ne prévoit pas la paie » ×3. Or la lettre de 0655 prévoit la paie (l. 81) : voir Q6.

Texte à mettre dans `images-module-1d/LISEZMOI-ECH-W26a.md` à la place de la l. 67 :

> - QW26a-2 : ce qui est dessiné est gardé (décision de Claude, option recommandée). Paie 0731, Juridique 0731 et Conseil 0731 : lien terminé, la lettre de mission n'est plus en cause. Juridique 0655 : prévu (R18.3-juridique-associe-unique-dirigeant ; données fixes l. 164). Conseil 0641 : non prévu (données fixes l. 139), comme 0702 (l. 123). Conseil 0655 : prévu (données fixes l. 110). Paie 0512, Paie et Juridique 0719 : pas de page ; l'onglet reste sans lien jusqu'à leur dessin.

## 6. Constats en détail

### B1 · important · Textes qui supposent un cabinet lié sur la page de Jean P., expert-comptable déclaré

- **Partie** : 1-W26b ; **origine** : hérité du fond F18.8-N17.10 (aussi sur 17:N17.10-impots-et-taxes-expert-comptable-declare et ses copies) et recopié dans la page nouvelle W26b-2
- **Page ou fichier** : images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html (W26b-2)
- **Preuve** : Texte de la page : « Ces échéances sont celles que le cabinet lié remet à la société ; vous les lisez et vous notez les dépôts que vous faites. » et, ligne CA3, « préparée par le cabinet en janvier (octobre à décembre), télétransmise après votre accord ». Or cabinets.md l. 16 : la télétransmission de la CA3 au titre du mandat n'existe qu'avec un cabinet lié, l'expert-comptable déclaré note les CA3 qu'il dépose hors de PILIQI ; cabinets.md l. 77 : déclarer un expert-comptable remplace le cabinet lié ; données fixes l. 110 : Jean P. note l'estimation quand Troc l'a déclaré.
- **Correction** : Phrase : « Ces échéances sont celles de la société ; vous les lisez et notez les dépôts que vous faites hors de PILIQI. » ; ligne CA3 : « Estimation à date · déposée par vous hors de PILIQI, à noter ». Même correction sur 17:N17.10-impots-et-taxes-expert-comptable-declare, 18:F18.8-N17.10-impots-et-taxes-expert-comptable-declare et leur copie de images-module-1d ; ligne « Changé » dans la bande avec cabinets.md l. 16 et l. 77.

### B2 · important · Dépôt noté le 12/05/2028 sur une page datée du début de décembre 2027

- **Partie** : 1-W26b ; **origine** : voulu par consignes-w26b.md l. 50 (recopie du modèle de J. Masson), mais l'incohérence n'est signalée nulle part
- **Page ou fichier** : images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html (W26b-2) et images-module-1d/images-module-17-N17.10-impots-et-taxes-depot-note.html (modèle J. Masson)
- **Preuve** : Texte de la page : « Liasse fiscale 2027 (2065 et annexes) Déposée le 12/05/2028 par Jean P. · accusé en pièce jointe Faite », à côté de « 15 déc. CFE 2027 (solde) … Dans 12 jours », de « Impôt sur les sociétés 2027 Estimation de Jean P., expert-comptable déclaré, du 02/12/2027 » et de « 19 janv. 2028 TVA du 4e trimestre (CA3) » : le jour de la page est le 03/12/2027, le dépôt noté est dans cinq mois. Le fond (17:N17.10-impots-et-taxes-expert-comptable-declare) dit « Télétransmise par le cabinet · délai jusqu’au 18/05/2028 en EDI ». consignes-w26b.md l. 50 : l'incohérence « est signalée à part » ; ni la bande, ni LISEZMOI-ECH-W26b.md ne la signalent.
- **Correction** : Ajouter à la bande de W26b-2 une ligne « Note · le dépôt du 12/05/2028 suit le modèle de J. Masson ; les autres lignes restent celles du 03/12/2027 : incohérence de date gardée, à redessiner avec une page datée après le dépôt » et la même phrase dans LISEZMOI-ECH-W26b.md ; dans un lot suivant, dater les deux pages après le 12/05/2028 (échéances de mai 2028) ou noter un dépôt antérieur au 03/12/2027.

### B3 · important · TVA estimée de novembre (4 916,00 €) qui ne concorde pas avec les charges à valider

- **Partie** : 1-W26b ; **origine** : préexistant (données fixes l. 226 et 12 pages), recopié par W26b-3 qui le signale en Note
- **Page ou fichier** : images-module-14/R14.2-charges-assistante, R14.2-charges-sans-report-du-credit, R14.2-charges-sans-signataire, R14.2-fenetre-ajouter-une-charge-assistante, R14.2-fenetre-ajouter-une-charge-sans-signataire, R14.2-fenetre-ajouter-une-charge-signataire, R14.2-renvoyer-une-charge ; images-module-17/F17.12-R14.2-charges-collaboratrice, F17.12-R14.2-renvoyer-une-charge, N17.12-charge-validee-collaboratrice (W26b-3), N17.12-modification-charge-formulaire-edition et -apres
- **Preuve** : Les deux charges à valider de novembre ont 37,00 € (Fret Express FE-27-4410) + 62,21 € (Place de marché PDM-COM-11-2027) = 99,21 € de TVA ; total du mois 806,01 € = 743,80 + 62,21 après validation. Réelle 5 287,00 € avant (5 250,00 € après) : l'estimation devrait être 5 287,00 − 99,21 = 5 187,79 € (et 5 250,00 − 62,21 = 5 187,79 € après), pas 4 916,00 € (écart de 371,00 €, données fixes l. 226 et l. 229). La bande de W26b-3 le note : « écart de 371 € pour 99,21 € de TVA à valider, à revoir à part ».
- **Correction** : Données fixes l. 226 et l. 229 : estimée 5 187,79 € ; trimestre estimé 4 720,00 + 5 187,79 = 9 907,79 € (déductible 17 884,21 €, collectée 27 792,00 €), écart avec la ligne réelle 99,21 € ; reporter ces chiffres sur les 12 pages, puis retirer la Note de W26b-3. (Autre voie : donner 371,00 € de TVA aux deux charges à valider, ce qui change leurs montants sur les mêmes pages.)

### B4 · important · Menu de Jean P. différent de REF-5 sur 129 pages : le menu change d'une page à l'autre

- **Partie** : 1-W26b ; **origine** : préexistant ; seules 5 pages (C2 à C6) ont reçu REF-5
- **Page ou fichier** : 129 pages de Jean P. (liste : relecture-finale/menus-jean-p-hors-ref5.txt), dont images-module-14/E14.1-charges-expert-comptable (fond de C4), images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare et N17.10-impots-et-taxes-expert-comptable-declare (parcours de W26b-2)
- **Preuve** : Comparaison du texte de <nav class="side"> avec images-module-1d/REF-5-menu-expert-comptable-declare.html : 11 pages gardent l'ancien menu « Factures reçues · Paie · Juridique » que REF-5 exclut (« Les factures reçues ne sont pas une entrée de menu ») ; 118 ont un menu intermédiaire sans « Échanges », « Impôts et taxes », « Pièces » ou « Contrôles ». Essai en navigateur : « Impôts et taxes » introuvable dans le menu de 14:E14.1-charges-expert-comptable et 14:N14.3-bonjour-expert-comptable (navigateur/resultats.json, essais 35 et 36).
- **Correction** : Remplacer le menu de gauche des 129 pages par celui de REF-5, à l'identique, en gardant l'entrée allumée de chaque page ; ligne « Changé » de la bande (ecrans.md l. 99 ; cabinets.md l. 83 et l. 84) ; recapture ; relier.py.

### B5 · important · Texte adressé au propriétaire sur la TVA vue par Jean P.

- **Partie** : 1-W26b ; **origine** : préexistant (texte du propriétaire recopié) ; page C3 corrigée par W26b pour son seul menu
- **Page ou fichier** : images-module-14/N14.2-tva-ca3-notee-vue-expert-comptable-declare.html (W26b-C3)
- **Preuve** : Sous le titre : « SARL Troc Multimédia · CA3 trimestrielle, préparée par le cabinet, déposée après votre accord. Vous voyez le même écran que votre comptable. » ; bandeau « Crédit de TVA saisi … à vérifier par votre comptable … Votre comptable le confirme ou le corrige ». Jean P. est le comptable, il n'y a pas de cabinet lié, et la CA3 se dépose hors de PILIQI (cabinets.md l. 16 ; la page dit elle-même « la CA3 a été déposée hors de PILIQI »).
- **Correction** : Sous-titre : « SARL Troc Multimédia · CA3 trimestrielle, déposée par vous hors de PILIQI et notée ici. » ; bandeau : « Crédit de TVA saisi par la société : -600,00 € (déclaration du 3e trimestre 2027), à vérifier » avec « Confirmer le crédit » et « Corriger » ; ligne « Changé » dans la bande.

### B6 · important · Pages entières inertes sans fenêtre : aucun bouton ni menu ne répond

- **Partie** : 1-W26b ; **origine** : préexistant (copie « avant » de C3 déjà inerte)
- **Page ou fichier** : images-module-14/N14.2-tva-ca3-notee-vue-expert-comptable-declare (C3), N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob-apres, N14.2-tva-apres-confirmer-credit-bandeau-verifier-reti ; images-module-17/N17.17-revision-vue-par-la-societe (et -aucune-revision, -lien-termine, -visee-niveau-3), N17.4-correction-credit-tva-depart-champ-edition-apres, N17.4-modification-credit-tva-depart-expert-comptable-apres, N17.7-comptes-arretes-apres-enregistrement-arrete-prop
- **Preuve** : <div class="pile-m__page" inert> sans couche pile-m__voile ni fenêtre sur ces 10 pages (état d'après où la fenêtre a été retirée). Dans publie-tout, un clic sur « Impôts et taxes » de C3 n'a aucun effet : document.elementFromPoint au centre de l'entrée rend DIV.pile-m (Playwright : délai de clic dépassé) ; le même clic par script mène bien à 17:N17.10 (navigateur/couvre.js, resultats3.json).
- **Correction** : Retirer l'attribut inert (et la structure pile-m si elle n'a plus de couche) sur ces 10 pages ; recapture ; contrôle à ajouter à la porte : pile-m__page inert sans pile-m__voile = erreur.

### B7 · important · Captures avec les champs de date en anglais : « 12/01/2027 » pour le 1er décembre

- **Partie** : 1-W26b ; **origine** : outil de capture (préexistant), visible sur C5
- **Page ou fichier** : images-module-14/E14.1-fenetre-ajouter-une-charge-expert-comptable-declare (C5) ; 163 pages qui ont un champ type=date ou type=month
- **Preuve** : Capture clair 1280 de C5 : « Date de la pièce 12/01/2027 » (valeur 2027-12-01, lue 12 janvier 2027 en français) pour la case « Loyer, décembre 2027 », « Date de paiement mm/dd/yyyy », « Mois de TVA December 2027 ». Le contexte de capture n'a pas de langue (dessin-p18/outils/capture.js l. 29 : newContext sans locale) : Chromium rend les champs natifs en en-US. ecrans.md : PILIQI est en français. Essai (navigateur/locale.js, locale2.js, locale/comparaison.png et comparaison2.png) : newContext({ locale: 'fr-FR' }) seul, et même avec --lang=fr-FR sans variable d'environnement, rendent encore « 12/01/2027 », « mm/dd/yyyy », « December 2027 » ; avec LANG=fr_FR.UTF-8 et LANGUAGE=fr_FR:fr passés à chromium.launch({ env }) et args ['--lang=fr-FR'], les champs rendent « 01/12/2027 », « dd/mm/yyyy », « décembre 2027 ».
- **Correction** : Dans les outils de capture (dessin-p18/outils/capture.js et copies) : chromium.launch({ args: ['--lang=fr-FR'], env: { ...process.env, LANG: 'fr_FR.UTF-8', LANGUAGE: 'fr_FR:fr' } }) et newContext({ …, locale: 'fr-FR', timezoneId: 'Europe/Paris' }) (essayé : la seule option locale ne suffit pas) ; le modèle vide reste « dd/mm/yyyy » : donner une valeur aux champs de date visibles ou l'accepter ; puis recapture de C5 et des pages à champ de date ou de mois (liste par grep 'type="date"\|type="month"').

### B8 · important · « Votre profil » de J. Lambert ouvre le profil de C. Ferrand, avec le menu complet de SAS Maison Ferrand

- **Partie** : 1-W26b ; **origine** : préexistant (page P3) ; lien choisi par W26b (W26b-liens-pages-corrigees.json)
- **Page ou fichier** : images-module-2/P3-profil-inscription-close.html, cible de « Votre profil » de images-module-2/X1-inscription-close-menu-du-compte (C1) et de X1-inscription-close
- **Preuve** : Essai en navigateur (resultats.json, essai 19) : arrivée sur 2:P3-profil-inscription-close, compte « C. Ferrand · Propriétaire · SAS Maison Ferrand », menu « Tableau de bord · Cabinet comptable · Comptes · … · Journal d'audit », texte « L'inscription de votre société est close ». inscription-et-verification.md l. 50 : un compte d'une inscription close ne voit qu'une page, avec trois entrées ; SAS Maison Ferrand est une société validée ailleurs dans la maquette. Le lien est marqué « Autre exemple » (lien-exemple), mais l'autre exemple n'est pas une inscription close cohérente. Le lien est marqué « Autre exemple » (règle 2 du moteur) : le défaut est la page cible elle-même, qui montre une inscription close avec le menu complet d'une société validée.
- **Correction** : Redessiner P3-profil-inscription-close pour J. Lambert, SARL Garage Lambert, sur l'en-tête de X1 (« Administration de la société », sans menu de gauche, sans cloche) : identifiant, mot de passe, double authentification, sans adresse de connexion ; bande avec inscription-et-verification.md l. 50 et connexion-et-securite.md l. 53.

### B9 · important · Rachat n° 2027-147 inscrit sans pièce d'identité, et fenêtre « Compléter la pièce d'identité », contraires à la règle que C7 à C10 appliquent

- **Partie** : 1-W26b ; **origine** : préexistant ; C7 à C10 appliquent maintenant la règle côté cabinet
- **Page ou fichier** : images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite, F21.1-198-livre-de-police-completer-la-piece-d-identite, F21.1-206-livre-de-police-completer-la-piece-d-identite, N21.1-cloture-livre-police-etablissement ; images-module-22/F21b.3-livre-de-police-phrase-du-cabinet, N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph, N21b.3-cloture-livre-police-etablissement-confirmation et -apres
- **Preuve** : livre-de-police-et-occasion.md l. 34 : « sans pièce d'identité produite, il est refusé : une pièce oubliée ne se complète pas après coup ». Ligne du livre sur F21.1-077, N21.1, F21b.3, N21b.3 (3 pages) et F21.1-206 : « 2027-147 26/11 16:42 Smartphone iPhone 13 mini … 280,00 € Virement Bon signé MULLER Gabriel Particulier 40 rue Duguesclin, 69006 Lyon Manquante Compléter » (ou « Pièce manquante ») ; fenêtre de F21.1-077 : « Compléter la pièce d’identité Rachat n° 2027-147 du 26/11/2027 à 16:42 280,00 € … Pièce d’identité Manquante » ; fenêtre de F21.1-198 (dossier Mobile Express, Claire D.) : « … 07/10/2027 à 15:50 120,00 € … Vendeur DAVID Amine Pièce d’identité Manquante ». F21.1-198 et F21.1-206 sont des pages « Correction proposée » d'un lot antérieur, dans l'espace du cabinet (Claire D.), qui montrent le livre avec les noms et les pièces des vendeurs, alors que la bande de C8 dit que le cabinet ne voit ni le livre ni la pièce. Les pages C7 à C10 ont retiré « pièce d'identité du vendeur non enregistrée » pour la même règle.
- **Correction** : Donner au rachat 2027-147 (et à celui de DAVID Amine du 07/10/2027) sa pièce d'identité (nature, numéro, date, autorité) sur ces pages, statut « Contrôlé » ; changer la fenêtre « Compléter la pièce d'identité » de F21.1-077, -198 et -206 en refus à l'inscription (« Le rachat ne s'enregistre pas sans la pièce d'identité du vendeur. »), ou déplacer ces pages dans scratchpad/retires/ si l'éditeur les a déjà tranchées ; F21.1-198 et F21.1-206 : vérifier avec cabinet-hors-des-etablissements.md l. 19 que le cabinet ne voit ni les noms ni les pièces ; recapture.

### M1 · important · Entrées de dossier du menu du cabinet qui ouvrent un onglet ou un état particulier au lieu de l'accueil du dossier

- **Partie** : 2-integration ; **origine** : introduit par W26 (W26a pour 0641/0702/0731/0633 Claire D., W26b pour 0633 Inès B.) ; la cible d'avant était déjà fausse
- **Page ou fichier** : menus « Mes dossiers » des pages de Claire D. (717 pages), Paul R. (43), Inès B. (10)
- **Preuve** : relecture-finale/ecarts-effectifs-avec-menus.json (copie de controle-effectif.py sans le filtre de la zone « menu ») : 238 × « 0641 Mobile Express » 14:R14.1-journal-clotures → 18:R18.1-onglets-proprietaire-juridique-0641-claire-d ; 199 × « 0702 Maison Ferrand » 03:E3.11-dossier-fiche-fiscalite-reglages-de-la-societe → 18:R18.1-onglets-proprietaire-paie-0702-claire-d ; 172 × « 0633 Lebrun Mobile » 15:R15.1-echanges-sans-echange → 17:N17.1-cloture-etape-5-revision-sans-objet ; 108 × « 0731 Café Rivoli » 13:N13.4-comptabilite-lien-termine → 18:R18.1-onglets-lien-termine ; 43 × « 0633 Lebrun Mobile » (Paul R.) 13:N13.4-comptabilite-tenue-dans-piliqi → 17:N17.12-fec-produit-dossier-telechargement-etat-fec-prod ; 10 × « 0633 Lebrun Mobile » (Inès B.) 14:R14.1-journal-encaissements → 17:N17.12-charge-validee-collaboratrice (état d'après un geste). Cause : relier.py, rang() — aucun titre de page ne commence par « 0641 Mobile Express », le critère « partie maison » (partie où l'entrée est le plus souvent active) départage ; les 56 pages W26a (partie 18) et les pages W26b de la partie 17 ont déplacé la partie maison.
- **Correction** : Ne pas rendre les cibles d'avant (fausses aussi). Poser une décision fixe par (compte, dossier) vers l'accueil du dossier (onglet « Synthèse ») : table « Accueils à poser » de constats.md, section 3.2. Là où aucune page « Synthèse » du compte n'existe (Claire D. : 0633, 0641, 0427, 0655, 0719 ; Inès B. : 0633, 0427, 0512 ; Paul R. : 0633, 0388, 0512, 0731 ; Marc L. et Sarah V. : tous leurs dossiers), page « Synthèse du dossier » à dessiner pour ce compte, sinon repli marqué « Autre exemple » vers la Synthèse d'un autre membre du même dossier. Dans relier.py, rang() : pour une entrée de dossier (libellé « NNNN Nom »), préférer une page dont l'onglet actif est « Synthèse » avant le critère « maison ».

### M2 · important · Onglets de dossier justes avant le lot devenus faux (autre dossier ou état d'après un geste), relevés par le contrôle de 01:44 mais non rendus

- **Partie** : 2-integration ; **origine** : introduit à l'intégration v21 (recalcul de relier.py et des inventaires)
- **Page ou fichier** : 27 onglets de dossier sur 25 pages (parties 03, 13, 14, 16, 17, 20, 23, 26)
- **Preuve** : relecture-finale/ecarts-classes.json, classe « bon→faux » (tests absolus : même compte, même dossier, onglet actif = libellé, pas de fenêtre, pas d'état d'après) ; tous présents dans travail/W26/ecarts-effectifs.json (01:44) et sans entrée « W26-avant ». Exemples : « Charges » des pages 0702 sans signataire (13:N13.4-comptabilite-sans-signataire, 16:R16.1-synthese-sans-signataire, 16:R16.3-pieces-sans-signataire, 16:F16.16-…, 17:R17.1-tva-sans-signataire, 17:F17.12-N13.4-…, 17:F17.12-F16.16-…, 17:N17.1-cloture-sans-signataire) 14:R14.2-charges-sans-signataire → 14:R14.2-charges-sans-report-du-credit (dossier 0641) ; « Échanges » de Claire D. sur 0702 (03:E3.11-…, 03:F3.15-…, 14:R14.1-cabinet-non-verifie, 26:F26.2-dossier-fiche-echeance-maison-ferrand, 26:F26.2-dossier-fiche-fiscalite-maison-ferrand) 15:R15.1-echanges-proprietaire-en-lecture → 15:R15.1-echanges-cabinet-non-verifie ; « Synthèse » et « Écritures » de 14:R14.2-charges-sans-report-du-credit, 14:R14.2-fenetre-ajouter-une-charge-signataire-apres, 14:N14.4-lien-sans-tous-les-etablissements → 16:Q16.2-tuiles-et-graphique-de-la-synthese et 13:N13.4-comptabilite-sans-signataire (autre dossier) ; « Mission » de 14:R14.1-journal-clotures, 20:N20.1-fil-comptable-clos, 20:N20.1-relance-envoyee-demande-comptable, 23:R23.1-ventes-et-achats-clotures-paiement-en-ligne → 17:N17.16-fenetre-preparer-la-lettre-de-mission-apres (état d'après) ; « Contrôles » de 23:R23.2-banque-versement-du-prestataire-a-affecter → 17:N17.13-fenetre-viser-la-feuille-apres ; « Ventes et achats » de 16:R16.5-ecritures-copie-au-rattachement, 17:R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union, 17:R17.4-mission-lettre-non-signee → 14:R14.1-cabinet-non-verifie.
- **Correction** : Poser pour ces 27 éléments une entrée « W26-avant » qui rend la cible d'avant (liste complète dans ecarts-classes.json, classe bon→faux, champ avant), puis relier.py et l'assemblage ; relancer onglets_absolus.py : 0 « bon→faux ».

### M3 · important · « Impôts et taxes » ouvre l'état d'après « dépôt noté » au lieu de la page de départ

- **Partie** : 2-integration ; **origine** : introduit par W26b (page W26b-2) ; le repli vers un autre compte existait avant
- **Page ou fichier** : entrée « Impôts et taxes » du menu de Jean P. (roles:REF-5 et pages de Jean P.), de S. Marchetti (17 pages) et de C. Martin (13 pages)
- **Preuve** : ecarts-effectifs-avec-menus.json : 31 × 17:N17.10-impots-et-taxes-expert-comptable-declare → 17:N17.10-impots-et-taxes-depot-note-expert-comptable-declare ; relier.py rang() : les deux titres commencent par « Impôts et taxes », même partie, même numéro d'écran : l'ordre de la galerie départage. Pour S. Marchetti (Maison Ferrand) et C. Martin (Mobile Express), le lien est un repli « |x » vers la page de Jean P. (Troc Multimédia), une autre société : préexistant. Essai en navigateur : « Impôts et taxes » de 2:P10-profil-expert-comptable (S. Marchetti, SAS Maison Ferrand) et de 11:C11.1-fec-de-l-expert-comptable-declare (C. Martin, SAS Mobile Express) arrive sur la page de Jean P. (SARL Troc Multimédia) par un lien « lien-partie », sans la marque « Autre exemple » : lien vers une autre société. Classé important et non bloquant parce que c'est une cible de lien de la maquette cliquable, préexistante, et que les pages elles-mêmes ne mêlent pas les sociétés ; à reclasser bloquant si tout lien non marqué vers une autre société doit l'être.
- **Correction** : Entrée fixe (w20 « W26-avant ») sur l'entrée « Impôts et taxes » des pages de Jean P. et de roles:REF-5 vers 17:N17.10-impots-et-taxes-expert-comptable-declare ; dans relier.py, ETAT_PARTICULIER : ajouter « noté|notée|validée|ajoutée|corrigée|supprimée » (états d'après) ; pour S. Marchetti et C. Martin, page « Impôts et taxes » de leur compte à dessiner, ou entrée laissée sans lien plutôt qu'une autre société.

### M4 · important · Onglet « TVA » rendu vers la TVA du dossier 0427 depuis d'autres dossiers

- **Partie** : 2-integration ; **origine** : rendu par W26 (« 37 onglets TVA remis ») ; faux aussi avant
- **Page ou fichier** : 8 pages visibles de Paul R. : 13:N13.4-comptabilite-sans-signataire, 14:R14.1-journal-ventes, 14:R14.1-societe-suspendue, 14:R14.2-charges-sans-signataire, 14:R14.2-fenetre-ajouter-une-charge-sans-signataire-apres, 16:R16.1-synthese-sans-signataire, 16:R16.3-pieces-sans-signataire, 16:F16.16-comptabilite-sans-signataire
- **Preuve** : w20.json de 13, 14, 16 : entrées « W26-avant » TVA → 17:R17.1-tva-a-preparer (0427 Atelier Morel) sur des pages des dossiers 0702 (sans signataire) et 0512 (société suspendue) ; onglets-absolus.json : « autre dossier : 0427 ».
- **Correction** : Cible de l'onglet « TVA » : 17:R17.1-tva-sans-signataire pour les pages 0702 sans signataire ; 17:R17.1-tva-societe-suspendue pour 14:R14.1-societe-suspendue ; 14:R14.1-journal-ventes : la TVA de son dossier (17:R17.1-tva-sans-signataire si 0702).

### M5 · important · Le contrôle des destinations ignore la zone « menu » : 802 changements d'entrées de menu jamais vus

- **Partie** : 2-integration ; **origine** : outil du lot
- **Page ou fichier** : travail/W26/controle-effectif.py l. 68
- **Preuve** : if j is None or k[0] in ('note', 'menu') … : continue ; sans ce filtre (outils/controle-effectif-menus.py) : 1 556 écarts dont 802 de menu ; les entrées de dossier changées (M1) et « Impôts et taxes » (M3) n'apparaissent pas dans ecarts-effectifs.json.
- **Correction** : Retirer 'menu' du filtre ; pour une entrée de dossier, juger la cible par les tests absolus (outils/onglets_absolus.py) plutôt que par l'égalité avec la cible d'avant, fausse elle aussi.

### M6 · important · Onglets de dossier et entrées « Mes dossiers » qui mènent à un autre compte, un autre dossier, un onglet ou un état d'après

- **Partie** : 2-integration ; **origine** : préexistant (aggravé par M1 à M4)
- **Page ou fichier** : toute la partie cabinet de la maquette cliquable
- **Preuve** : relecture-finale/onglets-absolus.json (4 936 liens visibles en défaut) : 980 onglets vers un autre compte, 1 802 vers un autre dossier, 621 sans destination, 239 vers un état d'après un geste, 30 vers une page à fenêtre ouverte ; entrées de dossier du menu : 1 657 vers une page dont l'onglet actif n'est pas « Synthèse » (dont 267 sans onglet actif reconnu), 171 vers un état d'après, 348 sans destination, 16 vers un autre compte. Exemples : « 0512 Hôtel des Tilleuls » de Claire D. → 18:R18.3-juridique-distribution (229 pages) ; « 0655 » de Claire D. → 16:R16.5-ecritures-copie-au-rattachement (243) ; « 0719 » → 09:R9.4-bilan-d-ouverture-du-dossier (241). Essai en navigateur : 12 entrées de dossier sur 15 cliquées arrivent sur un onglet ou un état particulier (navigateur/table-clics.md, essais 21 à 34 et 69).
- **Correction** : Table fixe (compte, dossier) → page « Synthèse » du compte (constats.md, section M1) appliquée à toutes les entrées « NNNN Nom » ; pour chaque onglet, n'accepter qu'une page du même compte, du même dossier et de l'onglet du libellé, sinon « sans lien » (pas de repli vers un autre dossier ni un état d'après) ; liste des (compte, dossier, onglet) sans page à verser dans les écrans à dessiner.

### M7 · important · Onglets cliqués dans publie-tout qui arrivent dans un autre dossier, un autre compte ou un état particulier

- **Partie** : 2-integration ; **origine** : introduit par W26a (onglets des pages nouvelles de la partie 18) ou rendu visible par lui
- **Page ou fichier** : 18:R18.1-onglets-proprietaire-juridique-0641-claire-d, 18:R18.1-onglets-lettre-de-mission-sans-juridique, 18:R18.1-onglets-sans-mission-juridique-0633-claire-d (W26a-26), 16:R16.1-synthese-tenue-dans-piliqi, 16:R16.1-synthese-lien-termine, 16:N16.1-dossier-mobile-express-vu-ib-ines-b
- **Preuve** : navigateur/resultats.json et resultats2.json (Chromium, 1280 px, publie-tout servi en local, plus récent que _reliure.json et que toutes les décisions) : « Synthèse » de R18.1-onglets-proprietaire-juridique-0641-claire-d (Claire D., 0641) → 16:R16.1-synthese-societe-suspendue (dossier 0633) ; « Synthèse » de R18.1-onglets-lettre-de-mission-sans-juridique (Marc L., 0633) → 18:F18.9-R16.1-synthese-tenue-par-mon-cabinet (Paul R., 0427) ; « Synthèse » de W26a-26 (Claire D., 0633) → R16.1-synthese-societe-suspendue (0633 montré suspendu, état particulier) ; « Conseil et IS » de R16.1-synthese-tenue-dans-piliqi (Inès B., 0655) → 18:R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice (0512) ; « Conseil et IS » de R16.1-synthese-lien-termine (Claire D., 0731) → 18:R18.1-conseil-et-is-dossier-non-lie (0719) ; « Conseil et IS » de N16.1-dossier-mobile-express-vu-ib-ines-b (Inès B., 0641) : aucun effet (affichage). Seul le lien de Marc L. vers Paul R. est marqué « Autre exemple » (règle 2 du moteur) ; il reste faux tant qu'aucune Synthèse de 0633 n'existe. Le « Ouvrir » du tableau de R18.4-juridique-portefeuille-signataire mène aussi, marqué « Autre exemple », à 18:R18.3-juridique-comptes-approuves (Marc L.) : permis, non compté.
- **Correction** : Décisions fixes : « Synthèse » de chaque page de la partie 18 vers la Synthèse du même compte et du même dossier (table M1) ; pour 0633, page « Synthèse » ordinaire à dessiner (Claire D., Marc L., Paul R., Inès B.) : la seule existante est l'état « société suspendue » ; « Conseil et IS » de 0655 (Inès B.) et de 0731 (Claire D.) : voir Q6 ; 0641 Inès B. : page à dessiner (Q6).

### Q1 · important · Portefeuille juridique qui suit les dividendes et l'approbation des comptes de 0633

- **Partie** : 3-QW26a-1 ; **origine** : préexistant (pages R18.4), contraire à la réponse QW26a-1 (la lettre de 0633 ne prévoit pas le juridique)
- **Page ou fichier** : images-module-18/R18.4-juridique-portefeuille-signataire (Claire D.), images-module-18/R18.4-juridique-portefeuille-juriste (Marc L.), images-module-26b/F26.22-R18.4-juridique-portefeuille-signataire (copie)
- **Preuve** : « À faire du juridique » : « Dividendes payés le 02/12/2027 : déclaration 2777 au plus tard le 15/01/2028 · 0633 Lebrun Mobile » et « IFU 2027 à déposer au plus tard le 15/02 · 0633 Lebrun Mobile · rappel de janvier 2028 » ; tableau « 0633 SAS Lebrun Mobile · N. Lebrun, président · Approuvés le 21/06/2027 … · À programmer avant le 30/06/2028 · Signataire (Juriste chez Marc L.) · Ouvrir ». Or R18.1-onglets-lettre-de-mission-sans-juridique et W26a-26 disent « La lettre de mission de ce dossier ne prévoit pas le juridique » ; missions-du-cabinet.md l. 15 : l'onglet ne s'ouvre que si la lettre prévoit la mission ; la page dit « Ce tableau ne liste que les dossiers où vous avez un rôle qui lit le juridique ».
- **Correction** : Sur les trois pages : retirer la ligne 2777 (aucun dossier à mission juridique ne convient : 0655 a déposé sa 2777 le 03/12/2027, données fixes l. 164 ; les dividendes de 0702 ne sont pas payés) ; sur la page du signataire et sa copie, changer la ligne IFU en « IFU 2027 à déposer au plus tard le 15/02 · 0655 Troc Multimédia · rappel de janvier 2028 » (dividende payé le 03/12/2027 à J. Masson, l. 164 ; 0655 a le juridique : R18.3-juridique-associe-unique-dirigeant) ; sur la page de Marc L., qui n'a pas 0655, retirer la ligne IFU ; retirer la ligne 0633 du tableau des trois pages ; bande : « Changé · 0633 retiré : sa lettre de mission ne prévoit pas le juridique (décision de Claude, option recommandée) (missions-du-cabinet.md l. 15) » ; recapture.

### Q2 · important · « 0633 Programmer l'approbation des comptes 2027 · Ouvrir » dans l'« À faire » du cabinet

- **Partie** : 3-QW26a-1 ; **origine** : préexistant, contraire à la réponse QW26a-1
- **Page ou fichier** : 50 pages, liste : relecture-finale/qw26a1-programmer-0633.txt (accueil et « À faire » du cabinet de Claire D. et leurs copies : images-module-03, 13, 15, 18, 1d, 21, 22, 24, 25, 26, 26b)
- **Preuve** : Programmer l'approbation se fait dans l'onglet « Juridique » (R18.3-juridique-fenetre-programmer), fermé pour 0633 dont la lettre ne prévoit pas le juridique (W26a-26). Les lignes de l'échéancier « 0633 Approbation des comptes 2027 · Planifié » (E3.13-echeancier-sans-jour-de-depot, F3.15-echeancier-vers-le) restent : production-comptable-du-cabinet.md l. 31 donne à chaque dossier ses échéances juridiques.
- **Correction** : Retirer la ligne « 0633 Programmer l'approbation des comptes 2027 · Ouvrir » des 50 pages. Sur images-module-13/R13.1-accueil-proprietaire et ses copies (liste de 44 lignes, compteur « À faire 44 »), le compteur passe à 43 ; sur les autres pages, compter les lignes de la liste après retrait et mettre le compteur à ce nombre. Bande « Changé · 0633 : pas de juridique dans sa lettre de mission (décision de Claude, option recommandée) (missions-du-cabinet.md l. 15) » ; recapture.

### Q4 · important · Conseil 0641 montré comme prévu alors que la lettre de 0641 ne le prévoit pas

- **Partie** : 3-QW26a-2 ; **origine** : liens W26a (case Conseil 0641 de QW26a-2)
- **Page ou fichier** : onglet « Conseil et IS » du dossier 0641 : Claire D. (vers 17:N17.2-liasse-preparee, 17:N17.2-liasse-deposee-et-notee, 0427), Paul R. (17:N17.2-liasse-preparee ×6, 0427), Inès B. (N16.1-dossier-mobile-express-vu-ib-ines-b : sans destination)
- **Preuve** : Données fixes l. 139 : la lettre de 0641 comprend le juridique annuel et la paie, pas de conseil ; l. 123 dit la même chose de 0702, dessiné « ne prévoit pas le conseil » (R18.1-onglets-lettre-de-mission-sans-conseil, W26a-31 ; R18.1-onglets-sans-mission-conseil-0702-ines-b). Les liens mènent au contenu de la liasse de 0427.
- **Correction** : Garder la règle des données fixes : décision fixe de « Conseil et IS » de 0641 (Claire D., Paul R., Inès B.) vers une page « La lettre de mission de ce dossier ne prévoit pas le conseil. » du dossier 0641 (à dessiner sur le modèle de R18.1-onglets-sans-mission-conseil-0702-ines-b) ; en attendant, sans lien ; LISEZMOI QW26a-2 : « Conseil 0641 : non prévu (données fixes l. 139) ».

### Q5 · important · Conseil 0655 : un lien dit « ne prévoit pas le conseil » alors que le cabinet remet l'estimation de l'IS de 0655

- **Partie** : 3-QW26a-2 ; **origine** : liens W26a (case Conseil 0655 de QW26a-2)
- **Page ou fichier** : onglet « Conseil et IS » du dossier 0655 : Inès B. (18:R18.1-onglets-sans-mission-conseil-0702-ines-b ×15, 18:R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice ×18), Claire D. (N17.2-liasse-deposee-et-notee, R18.1-conseil-et-is-estimation-remise : 0427), Paul R. (sans lien)
- **Preuve** : Données fixes l. 110 : l'estimation de l'IS de Troc 0655 est remise par le cabinet ; R16.1-synthese-tenue-dans-piliqi (Inès B., 0655) « Conseil et IS » → page de 0512 (essai en navigateur) ; 15 liens d'Inès B. mènent à la page « ne prévoit pas le conseil » de 0702 ; aucune page « Conseil et IS » de 0655 pour un compte du cabinet.
- **Correction** : Page « Conseil et IS » de 0655 à dessiner pour Inès B. (estimation de l'IS remise, l. 110) et pour Claire D. ; Paul R. : contenu ou refus selon son rôle sur 0655 ; d'ici là, sans lien ; LISEZMOI QW26a-2 : « Conseil 0655 : prévu (données fixes l. 110) ».

### Q6 · important · Cases de QW26a-2 sans page propre : l'onglet ouvre un autre dossier

- **Partie** : 3-QW26a-2 ; **origine** : liens W26a (cases Paie 0512, Paie et Juridique 0719, Juridique 0655, Conseil 0731) ; aussi Paie 0655 de Claire D.
- **Page ou fichier** : onglets du dossier dans les pages de Claire D. et de Paul R. (qw26a2-cellules.txt)
- **Preuve** : Paie 0512 (Claire D.) → R18.1-onglets-lettre-de-mission-sans-paie (0633) ×5 et R18.1-onglets-partage-ferme-paie (0427) ×3 ; Paie 0719 → R18.1-onglets-lien-termine-paie-0731-claire-d ×3 (0731) ; Juridique 0719 → R18.1-onglets-lien-termine ×4 (0731) alors que 0719 est un client non lié (R18.1-conseil-et-is-dossier-non-lie), pas un lien terminé ; Juridique 0655 (Claire D.) → R18.1-onglets-proprietaire-juridique-0641-claire-d ×4 (0641), alors que la page de 0655 existe (R18.3-juridique-associe-unique-dirigeant) ; Conseil 0731 → R18.1-conseil-et-is-dossier-non-lie (0719) ×3 (Claire D.) et R18.1-onglets-role-sans-acces-conseil-0427-marc-l ×2 (Paul R., autre compte, autre dossier) ; Paie 0655 de Claire D. → R18.1-onglets-lettre-de-mission-sans-paie (0633) ×3, alors que la lettre de 0655 prévoit la paie (données fixes l. 81).
- **Correction** : Décisions fixes : Juridique 0655 (Claire D.) → 18:R18.3-juridique-associe-unique-dirigeant ; Conseil 0731 (Claire D.) → page « lien terminé » de 0731 (à dessiner sur R18.1-onglets-lien-termine, ou R18.1-onglets-lien-termine lui-même si son texte vaut pour tous les onglets) ; Conseil 0731 (Paul R.) → R18.1-onglets-role-sans-acces-… de 0731 pour Paul R. (à dessiner) ; Paie 0512, Paie et Juridique 0719, Paie 0655 de Claire D. : sans lien jusqu'à leur page (pour 0719, page « client non lié » sur le modèle de R18.1-conseil-et-is-dossier-non-lie ; pour 0655, R18.2-paie-et-dsn-proprietaire-sans-role du dossier 0655).

### B10 · mineur · Citation de la bande qui ne dit pas ce qu'elle appuie (« mot de passe actuel »)

- **Partie** : 1-W26b ; **origine** : W26b-1
- **Page ou fichier** : images-module-2/X1-inscription-close-telecharger-mes-donnees.html (W26b-1)
- **Preuve** : Bande : « demande le format et le mot de passe actuel (inscription-et-verification.md l. 50) » ; l. 50 ne parle que de la page et de ses trois entrées ; aucune règle ne demande le mot de passe pour télécharger ses données (connexion-et-securite.md l. 53 le demande pour changer le profil ; l. 59 décrit le fichier) ; le champ vient de la fenêtre modèle images-module-1d/images-module-2b-P16-profil-telecharger-mes-donnees.
- **Correction** : « … demande le format et le mot de passe actuel, comme la fenêtre du profil P16 (connexion-et-securite.md l. 59 ; inscription-et-verification.md l. 50) ».

### B11 · mineur · Liens vers une fenêtre qui montre une autre pièce, sans la marque « Autre exemple »

- **Partie** : 1-W26b ; **origine** : liens de W26b (W26b-liens.json)
- **Page ou fichier** : N17.12-charge-validee-collaboratrice « Corriger » ; R14.1-fenetre-encaissements-carte-troc-nantes et R14.1-fenetre-reglement-du-deposant « Poser une question »
- **Preuve** : « Corriger » de la charge Fret Express (222,00 €, 37,00 € de TVA) ouvre 14:R14.2-fenetre-corriger-une-charge, qui corrige la charge « Loyer » de SCI du Commerce (2 760,00 €) ; « Poser une question » sur TK-NTE-2027-008041 et sur DV-NTE-2027-0031 ouvre 14:R14.1-fenetre-poser-une-question, qui porte sur F-2027-1011. Les liens sont marqués « lien » ou « lien-partie », pas « lien-exemple » (moteur/LISEZMOI.md : un lien « au plus proche » vers d'autres données est marqué « Autre exemple »).
- **Correction** : Poser au_plus_proche: true sur ces trois décisions (marque « Autre exemple »), ou dessiner les fenêtres pour la même pièce.

### B12 · mineur · Compteurs de contrôles (11) plus nombreux que les lignes montrées (7)

- **Partie** : 1-W26b ; **origine** : préexistant
- **Page ou fichier** : images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-controles (C7), images-module-16/F16.17-controles-ecart-du-rapprochement (C8), images-module-17/F17.7-F16.17-… (C9), F17.7-N13.4-… (C10)
- **Preuve** : « Satisfaisants 8 · À surveiller 3 · Anomalies 0 » = 11 contrôles ; la page en montre 7 (5 « ok », 2 « attention »). Avant : 7 + 3 + 1 = 11 pour les mêmes 7 lignes. Le passage d'une anomalie à « satisfaisant » est juste.
- **Correction** : Montrer les 11 contrôles, ou ajouter « 4 autres contrôles satisfaisants » repliés sous la liste.

### B13 · mineur · Fenêtres dessinées sur un fond d'après geste

- **Partie** : 1-W26b ; **origine** : W26b-4 et W26b-5
- **Page ou fichier** : images-module-14/R14.1-fenetre-encaissements-carte-troc-nantes (W26b-4), R14.1-fenetre-reglement-du-deposant (W26b-5)
- **Preuve** : Le fond est R14.1-fenetre-poser-une-question-apres, avec le bandeau « Question envoyée au client. » : la fenêtre s'ouvre donc juste après l'envoi d'une question sur une autre pièce.
- **Correction** : Fond sans bandeau : la page de départ du suivi des pièces (R14.1-suivi-des-pieces ou la page d'où vient le clic) ; recapture.

### B14 · mineur · Nom de la société tronqué dans l'en-tête

- **Partie** : 1-W26b ; **origine** : W26b-C1
- **Page ou fichier** : images-module-2/X1-inscription-close-menu-du-compte (C1), capture 390
- **Preuve** : rapport-cumule.json : SMALL tronqué « SARL Garage Lam… » ; le nom entier se lit dans le menu ouvert.
- **Correction** : Laisser le nom passer sur deux lignes à 390 px (white-space: normal) ou n'afficher que « J. Lambert » dans le bouton ; recapture.

### Q3 · mineur · QW26a-1 et QW26a-2 encore écrits comme des questions ; W26a-26 hors des fichiers à commiter

- **Partie** : 3-QW26a-1 ; **origine** : suite de la réponse QW26a-1
- **Page ou fichier** : images-module-1d/LISEZMOI-ECH-W26a.md l. 66 et l. 67 ; travail/W26/a-commiter-en-attente.txt ; images-module-18/R18.1-onglets-sans-mission-juridique-0633-claire-d (W26a-26) et R18.1-onglets-lettre-de-mission-sans-juridique
- **Preuve** : LISEZMOI l. 66 : « QW26a-1 : la lettre de mission de 0633 prévoit-elle le juridique ? … attend cette réponse avant d'être commitée » ; l. 67 : « QW26a-2 : … la prévoit-elle ? » ; les 5 fichiers de W26a-26 sont dans a-commiter-en-attente.txt.
- **Correction** : Déplacer les 5 lignes de W26a-26 de a-commiter-en-attente.txt vers a-commiter.txt ; remplacer LISEZMOI-ECH-W26a.md l. 66 et l. 67 par les deux textes de constats.md, section 5 (5.1 et 5.2), tels quels ; dans la bande de W26a-26 et de R18.1-onglets-lettre-de-mission-sans-juridique, ajouter « (décision de Claude, option recommandée) ».

### Q7 · mineur · « sa paie ne se lit plus ici » suppose une paie dans la mission de 0731 que les données fixes ne donnent pas

- **Partie** : 3-QW26a-2 ; **origine** : W26a (page R18.1-onglets-lien-termine-paie-0731-claire-d)
- **Page ou fichier** : images-module-18/R18.1-onglets-lien-termine-paie-0731-claire-d.html
- **Preuve** : Données fixes l. 81 : la paie est dans les lettres de 0427, 0641, 0655 et 0702 seulement. Le texte du lien terminé vaut quelle que soit la mission, mais « sa paie ne se lit plus ici » laisse croire qu'elle s'y lisait.
- **Correction** : « Le lien avec Café Rivoli a pris fin le … : rien de ce dossier ne se lit plus ici. » ; LISEZMOI QW26a-2 : « Paie 0731 : lien terminé, la lettre n'est plus en cause ».

### Q8 · mineur · Marc L. juriste de 0633 alors que la mission ne prévoit pas le juridique

- **Partie** : 3-QW26a-1 ; **origine** : données fixes l. 244
- **Page ou fichier** : maquette-et-cahier/en-cours (données fixes l. 244) et images-module-18/R18.1-onglets-lettre-de-mission-sans-juridique
- **Preuve** : Données fixes l. 244 : Marc L. est le juriste de 0633 ; la lettre ne prévoit pas le juridique (QW26a-1). La page R18.1-onglets-lettre-de-mission-sans-juridique (Marc L.) est cohérente (le rôle ouvre l'onglet, la mission le ferme), mais rien n'explique ce rôle sans mission.
- **Correction** : Phrase dans la bande de R18.1-onglets-lettre-de-mission-sans-juridique et dans le LISEZMOI : « Le rôle de juriste reste nommé sur 0633 ; la lettre ne prévoyant pas le juridique, l'onglet le dit (décision de Claude, option recommandée) ».

## 7. Fichiers de la relecture

Dossier : `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/`

- **Résultats**
  - `constats.md` (ce fichier)
  - `constats.json` (29 constats : id, partie, gravité, origine, page, titre, preuve, correction)
- **Listes de pages**
  - `menus-jean-p-hors-ref5.txt` (129 pages, B4)
  - `qw26a1-programmer-0633.txt` (50 pages, Q2)
  - `qw26a1-pages.txt` (56 pages qui lient 0633 au juridique)
  - `qw26a2-cellules.txt` (cibles de chaque compte, dossier et onglet)
- **Contrôles des liens et des valeurs**
  - `ecarts-effectifs-avec-menus.json` (contrôle effectif sans le filtre « menu », M1 et M5)
  - `onglets-absolus.json` (4 936 liens en défaut, M6)
  - `ecarts-classes.json` (M2)
  - `ecarts-valeurs-relecture.json` (98 écarts de valeur, tous voulus)
  - `comptes-pages.json`
- **Navigateur**
  - scripts : `navigateur/essai.js`, `navigateur/essai-js-clic.js`, `navigateur/couvre.js`, `navigateur/locale.js`, `navigateur/locale2.js`
  - essai de la langue des champs de date : `navigateur/locale/comparaison.png`, `navigateur/locale/comparaison2.png` (B7)
  - essais : `navigateur/essais.json`, `navigateur/essais2.json`, `navigateur/essais3.json`
  - résultats : `navigateur/resultats.json`, `navigateur/resultats2.json`, `navigateur/resultats3.json`, `navigateur/table-clics.md`
- **Outils** : `outils/` (t.py, ajout.py, controle-valeurs-copie.py, controle-effectif-menus.py, onglets_absolus.py, classer_ecarts.py) ; `outils/constat-B15-retire.json` garde un constat retiré : le lien est marqué « Autre exemple » et permis.
- **Planches** : `planches/` (captures clair et sombre, 1280 et 390, des 15 pages de W26b).
