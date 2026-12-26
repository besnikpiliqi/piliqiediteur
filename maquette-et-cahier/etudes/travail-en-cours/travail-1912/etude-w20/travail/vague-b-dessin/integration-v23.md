# Intégration de la vague B (WBa à WBj) dans la maquette cliquable, version 23 (non publiée)

Maquette au commit 5f688aff. Rien n'est commité, poussé ni publié. Un seul fichier suivi de la maquette change :
`maquette-et-cahier/en-cours/images-module-24/index.html` (galerie : les écrans nouveaux de la partie 24 dessinés dans
`images-module-1d`), seul inscrit dans `a-commiter-integration.txt`.

Sauvegardes d'avant : `maquette-cliquable/sauvegardes-moteur/vague-b/` (avant l'intégration) et `vague-b/reprise/`
(décisions, `w20.json`, `_reliure.json` et relevé des liens à la reprise après la pause). Outils : `integration/`
(à côté de ce fichier).

## Étapes

1. `retrait_n513.py` : la page N5.13 « formule légère » sort du moteur ; le bouton qui y menait ouvre la page N5.13 qui
   reste (la proposition, fenêtre ouverte).
2. `galeries_wb.py` et `ecrans_wb.py` : 42 écrans nouveaux ajoutés aux galeries et au moteur.
3. `integrer.py` galeries, preparer, telechargements, suite, manuel, corrigees, appliquer (`o-appliquer.txt`),
   puis `outils/refaire-parties.sh`, `refaire-tout.sh` (`o-refaire-tout.txt` : « RÉSULTAT : OK » pour les 36 parties ;
   la ligne « INSTABLE : 33 parties » compare, comme en version 22, à une sauvegarde ancienne).
4. `liens_wb.py --ecrire` : liens posés à la main (100 dans la table). `maintenir.py --ecrire` : les décisions de la
   version 22 restent. `menus_fix.py --ecrire` : 126 entrées de menu des écrans nouveaux et de l'abonnement.
5. Reprise : `menus_reprise.py --ecrire` (22 éléments, voir « Décisions »), `relier_et_refaire.sh 23 24 25` jusqu'à
   reliure stable, `liens_v23.py` (relevé `liens-v23.json`), `moteur/assembler.py ../publie-tout`, puis `essai.html`.
   L'ancien `publie-tout` est déplacé dans `scratchpad/retires/` avant chaque assemblage.

Ne pas relancer `liens_wb.py --ecrire` seul : il remet à `relier.py` les menus des écrans nouveaux, que
`menus_fix.py` puis `menus_reprise.py` posent ensuite. Ne pas relancer `reindexer_wb.py --ecrire` sans refaire la suite.

## Contrôles

- `etat.py` : 0 élément « à décider », 0 erreur de décision.
- `maintenir.py` (sans `--ecrire`) : un seul écart avec la version 22, voulu (la page retirée).
- `travail/W25/controle-restauration.py` : 0 écart, code 0 (`o-controle-restauration-5.txt`).
- `reprise_ctrl.py` : les 126 entrées de `menus_fix.py` sont écrites telles quelles.
- Porte `verif/porte-vague-b.py` (sha256 inchangé, 36e6954c…) : A à F à 0, « Reste à dessiner » 0, **G à 23**, code 1.
  La section G ne peut pas descendre à 0 : la porte inscrit dans « Reste à relier » chaque entrée de
  `lots/WB-liens.json`, sans lire si le lien est posé (lignes 1533 à 1550 ; les 5 liens posés y figurent aussi), et sa
  section B exige que ces entrées restent. Ses 23 lignes sont toutes des entrées de `WB-liens.json` : aucune ne signale
  un lien du moteur vers la page retirée. Ni la porte ni `WB-liens.json` n'ont été touchés.

## Liens (relevé des liens effectifs, version 22 -> version 23)

| Mesure | v22 | v23 |
|---|---|---|
| pages relevées | 3 646 | 3 687 |
| éléments au total | 159 658 | 160 954 |
| éléments menant à une page | 127 591 | 128 524 |
| gestes d'affichage | 30 599 | 30 937 |
| sans effet | 972 | 975 |
| « à dessiner » | 232 | 252 |
| sans cible | 264 | 266 |

Compte de `relier.py` (v22 -> v23) : menus reliés, même compte 36 547 -> 36 692 ; même sorte 12 993 -> 13 342 ; même
côté 3 580 -> 3 633 ; contenu relié, même compte 20 651 -> 20 680 ; même sorte 3 707 -> 3 803 ; même côté 3 956 -> 3 981.

Assemblage : 36 parties, 3 711 pages (3 670 en v22 : 42 nouvelles, 1 retirée), 201 fichiers, 79,5 Mo.

## Les 23 liens de `WB-liens.json`

5 sont portés par un bouton de leur page de départ (N5.13 ; les deux « Télécharger le PDF » des factures de PILIQI ;
l'onglet « Commissions » ; le motif « Avoir d'une commission remboursée »). Les 18 autres visent un état d'un écran :
aucun bouton de leur page de départ n'a exactement ce sens, aucun n'est relié, aucune page n'est redessinée
(décision de Claude, option recommandée). `N25.7-a-traiter-gestes-a-approuver` n'a pas d'onglet « Commissions » ;
« Joindre la pièce » de la fiche d'achat garde sa cible (le refus faute de place est un autre état).

Détail de chacun et de ce qui l'ouvre : `integration/o-verif-wb-liens-2.txt`.

| Page de départ | Écran visé |
|---|---|
| 24:N24.1-abonnement-actif | N24.1-abonnement-forfait-seul |
| 24:N24.1-abonnement-actif | N24.1-abonnement-place-a-80 |
| 24:N24.1-abonnement-actif | N24.1-abonnement-place-au-dela |
| 24:N24.10-changer-votre-formule-fenetre | N24.10-changer-vos-fonctions-plafond-atteint |
| 24:N24.10-changer-votre-formule-fenetre | N24.10-retirer-stockage-place-au-dela |
| 24:N24.10-changer-votre-formule-fenetre | N24.10-retirer-votre-comptable |
| 24:N24.11-premieres-etapes-votre-formule | N24.11-premieres-etapes-micro-entrepreneur |
| 25:N25.7-a-traiter-gestes-a-approuver | 25:N25.7-a-traiter-commissions |
| 07:E7.2-fiche-devis-envoye-envois | C10-devis-sans-devis-en-ligne |
| 24:E24.4-menu-societe-abonnement | C11-societe-au-forfait-seul |
| 1:B-autorisations-vendeur | C12-autorisations-hors-abonnement |
| 10:E10.1-charges-entete-et-tva-du-mois | C20-charges-apres-retrait |
| 03:E3.10-tva-societe-jour-de-depot-non-saisi | C21-tva-apres-retrait |
| 11:E11.6-comptabilite-tenue-dans-piliqi | C22-comptabilite-apres-retrait |
| 05:E5.6-fiche-achat | C23-depot-refuse-place-pleine |
| 10:E10.1-ajouter-une-charge-carburant | C23b-depot-refuse-place-pleine-espace-de-la-societe |
| 10:E10.4-tresorerie | C25-tresorerie-sans-tva |
| 10:E10.1-charges-entete-et-tva-du-mois | C27-charge-en-attente-de-sa-piece |

## Écrans ouverts seulement par « Tous les écrans »

13 des 42 écrans nouveaux s'atteignent par des gestes depuis une page d'avant ; 29 non (`atteignables_wb.py`,
`o-atteignables.txt`).

Sans aucun lien entrant (21) : N24.10-changer-vos-fonctions-plafond-atteint, N24.10-changer-vos-fonctions-comptabilite-grisee,
N24.11-premieres-etapes-micro-entrepreneur, N24.10-retirer-stockage-place-au-dela, N24.10-retirer-votre-comptable,
N24.14-designer-un-cabinet-sans-votre-comptable, N24.6-facture-complementaire-des-commissions,
EM24.17-email-place-des-documents-a-80, EM24.18-email-place-des-documents-pleine, N23.1-compte-branche-cayenne,
N23.1-compte-branche-sans-commission, N23.6-fenetre-brancher-case-cochee, N25.16-commissions-refus-approbation,
C08-fonction-non-prise-proprietaire, C08b-fonction-non-prise-autre-compte, C11-societe-au-forfait-seul,
C12-autorisations-hors-abonnement, C22-comptabilite-apres-retrait, C23-depot-refuse-place-pleine,
W30-alerte-fin-de-stockage, C25-tresorerie-sans-tva.

Liés seulement entre écrans eux-mêmes non atteints (8) : N24.1-abonnement-forfait-seul,
N24.10-changer-vos-fonctions-charges-ajoutee, N24.10-ajouter-une-fonction-fenetre,
N24.14-demande-de-rattachement-sans-votre-comptable, C10-devis-sans-devis-en-ligne, C11b-etablissement-au-forfait-seul,
C20-charges-apres-retrait, C21-tva-apres-retrait.

## Essais (`maquette-cliquable/essai-v23/`)

Passe complète (`integration/essais.sh`, sortie `o-essais.txt`) :

- `essai-tout.js` : erreurs aucune. `essai-fenetres.js` : erreurs aucune (1 054 pages à fenêtre).
- `essai-menu.js` : 0 erreur JavaScript ; 8 clics sur « ⋯ » expirent, sur les mêmes pages qu'en version 22.
- `essai-gestes.js` : 181 réagissent, 118 rien, 81 introuvables, 0 erreur (comme en version 22). `essai-entete.js` : 0 erreur.
- Liens dans le voile : la liste échouait (appel sans dossier), puis, appel corrigé, 1 erreur sur `essai.html` comme sur
  `page.html` (« Revenir au modèle » de C12). Après la correction (partie 24 refaite, assemblage), ce seul essai est
  relancé (`voile-reprise.txt`) : 263 liens du voile et 6 de la palette, 0 erreur, sur les deux pages.
- La passe complète porte sur l'assemblage d'avant cette correction : entre les deux, un seul fichier diffère,
  `donnees/24.json` (`diff -rq` des deux dossiers).

## Publication (listes écrites, rien de publié, sans `--publie`)

- `a-publier-v23.json` : 15 fichiers changés depuis la version 22 en ligne (13 parties, 1 style, le manifeste),
  29 907 775 octets (29,9 Mo). `publie-tout` : 200 fichiers listés, 79,5 Mo.
- `a-publier-v23-1.json` : 8 fichiers, 15,7 Mo. `a-publier-v23-2.json` : 8 fichiers, 14,2 Mo, dont `index.html` et
  `manifeste.json`. `publie-tout/index.html` est la copie de `publie-tout/page.html`, la page de l'artefact : sa taille
  est comptée dans la liste 2 (décision de Claude, option recommandée). Envoyer la liste 1 puis, aussitôt, la liste 2.
- `a-retirer-v23.json` : la seule page servie qui disparaît, `05:N5.13-…-formule-legere`. Elle vit dans
  `donnees/05.json`, republié sans elle : aucun fichier en ligne n'est à supprimer (entrée sans clé `path`, pour
  qu'aucun envoi ne retire ce fichier).
- 57 feuilles de style de l'état publié ne sont pas produites, comme en version 22 : elles restent en ligne sans être lues.

## Décisions

- Les liens posés à la main et leur raison sont dans la table de `liens_wb.py` (chacun marqué « Vague B » dans `w20.json`).
- Menus : une entrée d'un écran nouveau mène à la page de la même société dans la même partie (`menus_fix.py`)
  (décision de Claude, option recommandée).
- Les trois pages des commissions d'Opérateur B : « Sociétés », « Récupérations », « Ouvertures », « Attestations »,
  « Violations et demandes » et « Journal de l'éditeur » menaient nulle part ; elles reprennent les cibles des pages
  d'avant du même compte (18 entrées). « Déconnexion » de la page du refus d'approbation mène à la connexion ; la carte
  de la société de C08 et C08b reste sur place (décision de Claude, option recommandée).
- Sur la page du refus d'approbation (compte limité, Opérateur F), « À traiter » et la carte du compte restent sans
  cible : ce sont les 2 éléments « sans cible » de plus qu'en version 22 (décision de Claude, option recommandée).
- « Revenir au modèle » de C12 : geste d'affichage. Ce lien, caché tant qu'aucune case ne change, avait été relié « comme
  sur la page de départ » à la page d'une autre société ; l'essai des liens dans le voile échouait dessus (clic
  impossible) (décision de Claude, option recommandée).
- `essais.sh` appelait `essai-liens-voile-liste.py` sans le dossier à lire : l'appel est corrigé.

## Restes : écrans à dessiner (20 boutons de plus)

- `25:N25.7-a-traiter-commissions` : « Marquer traitée » (4 boutons), la file après ce geste.
- `24:C11b-etablissement-au-forfait-seul` : « Ouvrir la caisse », « Voir le stock bas », « Voir les commandes »,
  « Reprendre l'inventaire » de l'Atelier Lemoine.
- `24:C12-autorisations-hors-abonnement` : « Retirer de l'établissement » (2 boutons).
- `24:C20-charges-apres-retrait` : « Voir la pièce » (6 boutons).
- Carte de l'établissement en tête du menu : C10, C11b, `23:N23.1-compte-branche-cayenne` et
  `…-sans-commission` (4 boutons).

## Porte, section G, après la vérification

G reste à 23 : ni la porte ni `lots/WB-liens.json` ne changent, et aucun lien n'est posé pour vider la liste
(décision de Claude, option recommandée). À trancher par qui tient la porte, non appliqué : qu'elle cesse de compter un
lien posé (G passerait à 18), et qu'il soit dit si les 18 états d'écran restent sans bouton (décision de Claude, option
recommandée : oui, sans redessiner) ; 13 de ces 18 n'ont que « Tous les écrans » comme accès. Détail : `corrections-integration-v23.md`.

`fenetres`, `gestes` et `entete` sont rejoués sur l'assemblage final, 0 erreur (`essai-v23/reprise-corrections/`).
