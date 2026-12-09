# Quatrième contrôle : relecture de la troisième correction du plan comptable

Relu : `git diff 0a441796 aaecdc1b -- maquette-et-cahier/` dans la copie `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/copie` (branche `travail-modules-etapes`, HEAD `aaecdc1bf98893d9e264e53d9b3530ed036ffdb3`, 27 fichiers), et `quatrieme-controle/rp6-a-relire.md`.

Les références « plan, ligne N » renvoient à `maquette-et-cahier/PLAN-BASE-DANS-LE-NAVIGATEUR.md` de la copie, et `cahier/2/x.md` à `maquette-et-cahier/cahier/2-base-de-donnees/x.md`.

## Verdict

**Pas prêt à fusionner.**

Aucun défaut bloquant, mais quatre défauts à corriger avant la fusion :
- D1 : A7 n'est corrigé qu'à moitié. Le cas même du troisième contrôle (`44571` de décembre saisi en un seul compte) passe encore, alors que le test du plan dit qu'il est refusé.
- D2 : A5 est incomplet. La TVA d'une facture non parvenue ou à établir n'est refusée en base qu'en franchise en base. Le remboursement forfaitaire agricole est oublié partout, et l'activité exonérée n'est refusée qu'en texte.
- D3 : l'écriture de liquidation d'une CA3 qui demande un remboursement (ligne 26) est fausse. Elle laisse un écart égal au remboursement, ne se génère donc jamais et bloque la clôture. Le défaut est antérieur au diff, mais la ligne est réécrite par lui et la nouvelle table `ca3_societe` ne garde pas la ligne 26.
- D4 : les nombres du § 6.1 ne sont pas ceux de `cahier/2`. Le recomptage direct est juste, aux nommés près.

Les autres corrections du troisième contrôle (B1, B2, A1 à A4, A6, A8 à A10, M1 à M6), QE18, QE25, `suspensions_societe`, `charges_societe_active` et LP-67 sont justes, avec leurs tests.

## Conditions du contrôle

- Rien n'a été modifié dans la copie : ni fichier, ni commit, ni stash, ni push.
  - `git status --porcelain=v1 --ignored` est vide avant et après (`status-avant.txt`, `status-apres.txt`, identiques).
  - HEAD est inchangé.
  - `stash@{0}` (« On travail-modules-etapes: travail-modules-etapes ») est toujours là.
- Seuls fichiers écrits, tous dans `quatrieme-controle/` :
  - ce rapport ;
  - les journaux `verifier.log` et `node.log` ;
  - les diffs `diff.txt`, `plan-wdiff.txt`, `cahier2-wdiff.txt` et `cahier5-wdiff.txt` ;
  - mes scripts de recomptage dans `outils/` (lancés avec `python3 -B`, ils lisent `cahier/2` par le lecteur de `generer_schema.py`, sans rien écrire dans la copie) ;
  - `par-table.json` et `attribution.json`.
- `python3 -B maquette/outils/verifier.py` : un seul échec, C10 (66 entrées feuilles dans la règle de la branche, 67 attendues avec LP-67), comme prévu. Les autres lignes sont des notes. C1 passe : `schema.js` est bien celui que donne `cahier/2`.
- `node --test 'maquette/tests/base/*.test.js'` : 2 844 tests, 2 843 passent. Le seul échec est le test C10 (n° 1746), comme prévu.
- Aucun test PHP lancé.

## Défauts

### D1 · À corriger · A7 corrigé à moitié : `44571…` et les autres comptes calculés manquent au rapprochement d'une balance

**Où** (le même trou à chaque endroit) :
- plan, ligne 2370 (règle des à-nouveaux venus d'ailleurs) ;
- plan, ligne 2436 (test A7) ;
- `cahier/5`, L64 (ligne 2172) et, par QE24, L67 (ligne 2208, « rapproche les soldes des comptes qu'il tient comme depuis une balance ») ;
- `rp6-a-relire.md`, ligne 93.

**Ce qui est faux.**

La liste des soldes que PILIQI propose et impose au centime est fermée : `411` et `4117` par client, `44585…`, `4191`, `401` par fournisseur, `530`.

Or l'exemple même de A7 (troisième contrôle, rapport, lignes 327 à 331) porte sur `44571`. Ses autres comptes nommés manquent aussi : `44567` et `5115` à `5118`.

Il manque d'autres comptes que les écritures générées de l'exercice suivant soldent par territoire, par taux ou par mode :
- `44571…` (`4457111`…) ;
- `4452`, `44573` et `44574`, débités par la liquidation de la CA3 de décembre ;
- `44562` et `44566`, crédités par elle ;
- `44567` (ligne 22) ;
- `5115` à `5118`, crédités par la remise du mode ;
- `4471` (taxe de séjour) et `4671` (débours), soldés par leur reversement.

Preuve, en centimes :
- la balance du 31/12/2026 porte `44571` crédit 100 000 ;
- la validation compare seulement `411`, `4117`, `44585…`, `4191`, `401` et `530` : elle passe ;
- en janvier 2027, la liquidation de la CA3 de décembre débite `4457111` de 100 000 (plan, ligne 2314) ;
- `44571` reste créditeur de 100 000 et `4457111` débiteur de 100 000, pour toujours.

Le test du plan (ligne 2436) affirme pourtant : « le cas du troisième contrôle : `44571` de décembre saisi en un seul compte, refusé ». Avec la règle écrite, ce test ne peut pas passer. Le texte se contredit.

Écart secondaire : la ligne 2370, L64 et rp6 citent `4117`, mais pas le test de la ligne 2436.

**Correction.**
- Écrire la liste complète des comptes que PILIQI continue de mouvementer et dont il calcule le solde au premier jour :
  - `411` et `4117` par client, `401` par fournisseur, `4191` ;
  - `44571…` et `44585…` par territoire et par taux (et `44572`, `44582` pour la TGCA) ;
  - `4452`, `44573`, `44574`, `44562`, `44566` et `44567`, soldes de la TVA des périodes non encore liquidées, lus de `TvaDeLaPeriode` et de la dernière ligne 27 de `ca3_societe` ;
  - `530` par établissement, et `5112`, `5115` à `5118` par établissement et par mode ;
  - `4471` et `4671`.
- Ou dire, plus simplement : « tout compte que les écritures générées mouvementent, à la maille où elles le mouvementent ».
- Reporter la même liste au plan (lignes 2370 et 2436), à `cahier/5` (L64, L67) et à rp6 (ligne 93).
- Ajouter `4117` au test.
- Écrire un test par famille de comptes : `44571`, `5116` et `44567` saisis en un seul compte, chacun refusé.

### D2 · À corriger · A5 incomplet : la TVA d'une facture non parvenue ou à établir sans droit à déduction ou sans TVA

**Où.**
- `cahier/2/travaux_inventaire_societe.md` :
  - ligne 37 (`montant`) et ligne 38 (`montant_tva`) ;
  - ligne 96, déclencheur `travaux_inventaire_societe_pieces_de_son_travail`, qui refuse un `montant_tva` non nul « en franchise en base de TVA à la date de clôture » seulement.
- `cahier/2/travaux_inventaire.md`, ligne 33.
- Plan, ligne 2362.
- `rp6-a-relire.md`, ligne 78.

**Ce qui est faux.**
1. Le remboursement forfaitaire agricole n'est cité nulle part. Les règles de l'éditeur le traitent pourtant comme la franchise :
   - `charges-et-tva.md`, ligne 64 : « En franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA, aucune charge n'a de TVA déductible » ;
   - `societe-et-etablissements.md`, ligne 67 : « aucune TVA sur ses ventes » ;
   - `cahier/2/regimes_tva_societe.md`, ligne 47 : « se traite comme la franchise en base ».
2. L'activité exonérée est dans le texte de `montant_tva` pour `44586`, mais le déclencheur ne la refuse pas. Pour `44587` (facture ou avoir à établir), le texte dit seulement « 0 en franchise en base ». Une activité exonérée n'a pourtant aucune TVA sur ses ventes (`prix-et-tva.md`, « Sous le régime « activité exonérée de TVA », aucune ligne ne porte de TVA »).

Preuve, en centimes, pour un exploitant au remboursement forfaitaire agricole :
- la facture non parvenue d'électricité du cas 35 est saisie avec `montant` 25 000 et `montant_tva` 5 000 ;
- la base accepte ;
- l'écriture débite `44586` de 5 000, une TVA que la société ne déduira jamais ;
- la charge de l'exercice est sous-évaluée de 5 000.

De même, une facture à établir d'une société en activité exonérée peut créditer `44587`.

**Correction.**
- Dans `travaux_inventaire_societe_pieces_de_son_travail` et son pendant du dossier, refuser `montant_tva <> 0` pour les types `fnp`, `avoir_a_recevoir`, `fae` et `avoir_a_etablir` quand le régime de la société en vigueur à la date de clôture (`regimes_tva_societe.regime`) est `franchise_en_base`, `remboursement_forfaitaire_agricole` ou `activite_exoneree`.
- Récrire les textes (colonnes, plan ligne 2362, rp6 ligne 78) : « toute la TVA en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée ».
- Ajouter un test par régime et par compte (`44586`, `44587`), cas permis au réel normal, refusé sinon.

### D3 · À corriger (antérieur au diff, rendu actif par `ca3_societe`) · Liquidation d'une CA3 qui demande un remboursement de crédit (ligne 26)

**Où.**
- Plan, ligne 2314 (écriture de liquidation) et ligne 2315 (« Remboursement de crédit de TVA demandé | TV | `44583` débit ; `44567` crédit »).
- `cahier/2/ca3_societe.md`, lignes 28 et 29 : seules la ligne 27 et la TVA nette due se notent ou se copient, pas la ligne 26.
- `rp6-a-relire.md`, ligne 65.

**Ce qui est faux.**

La liquidation :
- débite `44567` du seul « crédit à reporter (ligne 27) » ;
- ne débite jamais `44583` ;
- ne lit pas `remboursements_credit_tva`.

Or ligne 27 = ligne 25 − ligne 26. Quand la société demande un remboursement, l'écriture est déséquilibrée du montant de la ligne 26, qui dépasse toujours la borne de 0,50 € par ligne arrondie : le remboursement minimum est de 150 € ou de 760 €. La CA3 ne génère donc aucune écriture, et la clôture de l'exercice reste bloquée.

Même forcée, l'écriture serait fausse : la ligne 2315 crédite encore `44567` du remboursement, déjà retiré de la ligne 27.

Preuve, en centimes, d'après le cas 17 ter :
- TVA collectée 20 000, déductible 50 000, donc un crédit de 30 000 (ligne 25) ;
- remboursement demandé 10 000 (ligne 26), donc ligne 27 = 20 000 ;
- liquidation écrite : `4457111` débit 20 000, `44567` débit 20 000, `44566` crédit 50 000 ;
- l'écart est de 10 000, bien au-delà de la borne : aucune écriture.
- Si l'on ajoutait la ligne 2315 à une écriture forcée, `44567` finirait débiteur de 10 000, au lieu de 20 000.

Le défaut existait avant (ligne 2298 de `0a441796`). Mais ce diff réécrit la ligne 2314, crée `ca3_societe` comme seule source de l'écriture, et cette table n'a pas de colonne pour la ligne 26. La même question se pose pour l'excédent remboursé d'une déclaration annuelle (CA12A, CA12, CA12E).

**Correction proposée** (écriture usuelle du remboursement demandé) :
- ajouter à `ca3_societe` une colonne `ligne_26` (centimes, euros entiers), notée et copiée (case 26 de `valeurs_declaration`) ;
- dans la liquidation, débiter `44583` de la ligne 26 et `44567` de la ligne 27, sans écart ;
- retirer la ligne 2315, ou la garder seulement pour le refus (`44567` débit, `44583` crédit) ; l'encaissement passe par l'affectation bancaire (`512` débit, `44583` crédit) ;
- étendre `ca3_societe_montants` : `ligne_26 >= 0 AND (ligne_26 = 0 OR tva_nette_due = 0)` ;
- ajouter un cas de référence (17 quinquies, avec les chiffres ci-dessus) et son test.

Voir aussi la question Q1.

### D4 · À corriger · Les nombres du § 6.1 ne sont pas ceux de `cahier/2`

**Où.**
- Plan, ligne 3879 : « Les nombres de cette partie sont calculés par script, sur ce fichier et sur `cahier/2` tel qu'il est aujourd'hui ».
- Tableau des lignes 3883 à 3910 et phrase de la ligne 3913 (2 018 règles).

**Recomptage direct.**

J'ai recompté par le lecteur même de `generer_schema.py` (`outils/recompte.py`, `outils/total.py`) les 232 tables générées : 255 lues, 239 hors partie 18, 6 techniques écartées et `controles_livre_cabinet` écartée.

| | § 6.1 | `cahier/2` |
| --- | --- | --- |
| Tables | 232 | 232 |
| Unicités (lignes listées, clé primaire comprise quand elle est écrite) | 414 | **417** |
| Clés | 781 | **772** |
| Contrôles | 339 | **359** |
| Déclencheurs | 484 | **506** |
| dont nommés (règle de famille du générateur, `famille_du_declencheur`, plan 1.5) | 190 | **212** |
| Règles | 2 018 | **2 054** |

Sur ces nombres, le recomptage direct est juste, et le § 6.1 est faux.

Les nommés dépendent de la définition :
- 212 par la règle du générateur ;
- 241 par l'expression de `scripts4/compte4.py`, qui compte comme nommés les familles `garde_*`, `effacement_apres_expiration` et `suppression_apres_conservation` ;
- 115 par les phrases « Ce que font ses déclencheurs ».

Le 209 de la correction ne se retrouve par aucune des trois. Le seul nombre défendable est 212, celui de la règle du plan.

**D'où vient l'écart.**

Chaque ligne du § 6.1 est la somme de ses lignes de module, et les sommes du tableau sont justes (232, 414, 781, 339, 484 (190)). Mais onze lignes reprennent un compte « Avant nettoyage » plus ancien que `cahier/2`. Recomptage par module (tables attribuées d'après « Tables mises en service » de chaque module, `outils/par_module.py`) :

| Module | § 6.1 | `cahier/2` |
| --- | --- | --- |
| 1 | 36 u, 5 c, 32 (10) d | 39 u, 25 c, 45 (23) d |
| 2 | 23 k | 22 k |
| 5 | 42 k | 40 k |
| 9 | 8 k | 7 k |
| 10 | 29 (17) d | 31 (20) d |
| 11 | 58 (37) d | 59 (37) d |
| 12 | 35 k | 33 k |
| 13 | 17 (11) d | 18 (12) d |
| 15 | 53 k, 12 (6) d | 52 k, 15 (9) d |
| 16 | 99 k, 16 (7) d | 97 k, 17 (8) d |
| 17 | 18 (4) d | 19 (5) d |

(u : unicités, k : clés, c : contrôles, d : déclencheurs (nommés).) Les modules 3, 4, 6, 7, 8, 14 et 18 à 26 sont justes. Les écarts additionnés redonnent exactement 417, 772, 359, 506 (212).

**Ce que ce diff a ajouté est juste.** J'ai comparé table par table `0a441796` et `aaecdc1b` (`outils/detail.py`) :
- module 5 : `factures_achat` + 2 clés, + 4 contrôles, + 1 déclencheur nommé ; `taux_factures_achat` + 1 contrôle ;
- module 10 : `ca3_societe` 5/4/9/7 (4) et `charges` + 1 nommé ;
- module 11 : `exercices_comptables` + 1 clé, + 1 contrôle, + 1 nommé ;
- module 15 : `documents_remis` + 1 nommé ;
- module 24 : `suspensions_societe` 3/1/2/3 (1).

Ce sont exactement les incréments des lignes du § 6.1. L'écart venait d'avant (à `0a441796`, le § 6.1 disait 230 tables, 406, 773, 322 et 470 (181)). La phrase du module 10 (ligne 1997, « 22 déclencheurs, dont 13 nommés » pour ses neuf tables hors `ca3_societe`) hérite du même décalage : `cahier/2` en compte 24 (16).

**Correction.**
- Recalculer les 26 lignes du § 6.1 par script sur `cahier/2`, avec une attribution écrite table → module (trois tables, `lignes_inventaire_ouverture`, `fiches_stock` et `lignes_fiche_stock`, sont citées par deux modules), et les sommes ligne 3913.
- Ou bien récrire la ligne 3879 pour dire que ce sont les comptes « avant nettoyage » des modules, pas un compte de `cahier/2`.
- Un contrôle de `verifier.py` qui compare le § 6.1 au lecteur de `generer_schema.py` empêcherait la dérive.

### D5 · Mineur · rp6 cite des comptes absents du PCG 2026 sans dire que ce sont des subdivisions

**Où** : `rp6-a-relire.md`, lignes 50 à 56.

**Ce qui est faux.**

La ligne 50 dit « jamais un compte absent du PCG 2026 ». Les lignes 53 à 55 citent pourtant `44585`, `44582`, `44572`, `44573` et `44574`, qui n'y sont pas :
- le PCG 2026, page 139 (`pcg2026.txt`, lignes 7040 à 7125), ne donne sous `4457` que `44571` et `44578` ;
- sous `4458`, il ne donne que `44581`, `44583`, `44584`, `44586` et `44587`.

Le plan les écrit bien comme subdivisions de PILIQI, avec leur parent (lignes 2277 à 2279). rp6 ne dit donc pas exactement ce que dit le plan. Et sa liste « Autres subdivisions » (ligne 56) les oublie, alors que le descriptif du FEC doit lister toutes les subdivisions.

**Correction.**
- Ligne 53 : écrire « `44585` (subdivision de PILIQI de `4458`) ».
- Ligne 54 : écrire « `44582` (de `4458`) et `44572` (de `4457`) ».
- Ligne 55 : écrire « `44573` et `44574` (de `4457`) ».
- Ou bien les ajouter à la liste « Autres subdivisions ».

### D6 · Mineur · Bornes de la dernière CA12E

**Où** : `cahier/2/ca3_societe.md`, ligne 61, `ca3_societe_derniere_ca12`. La partie `ca12e` exige `periode_debut BETWEEN '2026-01-02' AND '2026-12-31'`.

**Ce qui est faux.** Un premier exercice ouvert le 01/01/2026 et clos en 2027 est permis (premier exercice de plus de douze mois). Il relève de la règle « exercice ouvert en 2026 et clos entre janvier et novembre 2027 » (`tva-exigible-et-regimes.md`, « Fin du régime simplifié »). Sa CA12E est pourtant refusée. La borne du 2 janvier ne sert à rien pour distinguer la CA12 de 2026, puisque `periode_fin` en 2027 le fait déjà.

**Correction** : `periode_debut BETWEEN '2026-01-01' AND '2026-12-31'`, et un test à la limite (01/01/2026–31/03/2027 permis ; 31/12/2025 refusé).

### D7 · Mineur · Stock `37` venu d'une balance, sans établissement qui a suivi un stock

**Où.**
- `cahier/2/travaux_inventaire_societe.md`, ligne 103.
- `exercices_comptables.md`, ligne 80 (`cloture_dans_l_ordre`).
- Plan, lignes 2361, 2367 et 2434.

**Ce qui manque.** La clôture exige une ligne de stock validée pour chaque compte de stock qui a un solde à l'ouverture. Prenons une société dont la balance d'ouverture porte un solde en `37`, mais dont aucun établissement n'a suivi de stock dans PILIQI pendant l'exercice. Elle n'a aucune ligne `37` proposée. Les textes ne prévoient la saisie à la main que pour `31` à `35`.

La base ne refuse pas une ligne `37` saisie (`inventaire_societe.saisir` est générique). Ce n'est donc pas un blocage, mais un chemin non écrit.

**Correction** : écrire que, sans proposition, la ligne `37` se saisit par `inventaire_societe.saisir` sur l'établissement que choisit le compte qui tient la comptabilité, avec son état du stock en pièce. Ajouter le test.

## Points vérifiés sans défaut

- **B1 (`ca3_societe`).**
  - Ajout seul, en trois déclencheurs de famille.
  - La ligne valable est celle que nulle autre ne remplace.
  - `une_correction` et `une_premiere_note` règlent les deux courses.
  - `une_copie_par_transmission` rend la copie rejouable sans doublon.
  - Clés composées vers la société, la ligne remplacée, `users` et `liens_cabinet`.
  - Euros entiers contrôlés par déclencheur.
  - Contrôle de la nuit complet (portée, références, compte cité, deux chaînes).
  - La liquidation générée depuis la note, l'extourne à la correction, un mois figé jamais changé : juste et testé (plan, ligne 2438 ; `cahier/5`, L35 et L60).
- **QE18 (copie de la CA3 du cabinet).**
  - Copie par la tâche `declaration.accuse_recu`, origine `systeme`, par LP-67 (plan, ligne 419), jamais par un geste du cabinet.
  - Lecture filtrée par la société du cabinet et l'identifiant de la transmission, écriture filtrée par la société cliente, dans sa propre transaction.
  - Le dernier accusé vaut, quel que soit l'ordre d'arrivée (`note_valable` et la chaîne de la nuit).
  - La décision est écrite dans la règle de la branche principale (`charges-et-tva.md`, ligne 114, « décision de Claude ») : rp6 n'invente rien.
- **QE25 (notes après la levée).**
  - La branche de `ca3_societe_compte_qui_note` suit mot pour mot `charges-et-tva.md`, ligne 123 (« décision de Claude ») : dépôt entre la suspension et la levée, ou période finie entre la suspension et la veille de la levée, bornes comprises.
  - Une période qui a déjà une copie est refusée.
  - Un cas limite n'est couvert ni par la règle ni par le diff : voir Q5.
- **`suspensions_societe`.**
  - Une suspension en cours au plus par société : l'unicité `une_en_cours` règle la course.
  - Levée après la suspension.
  - Seule la levée change.
  - Sans suppression ; contrôle de la nuit dans les deux sens.
  - Clé `societe_id` de portée `SOCIETE` (3 requêtes dans `0-controle-verifier-isolation.md`).
- **`charges_societe_active`, `ca3_societe_societe_active` et la branche « société suspendue » de `cloture_dans_l_ordre`.**
  - Justes contre `charges-et-tva.md` (lignes 42, 98 et 123).
  - Concurrence : le déclencheur lit `societes.statut` sans verrou, mais la suspension ne lit rien de ce que la note, la charge ou l'étape de clôture écrivent. Une course entre les deux équivaut donc à l'ordre « écriture, puis suspension », sans anomalie.
- **LP-67** : limitée à la transmission acceptée du lien, de la société du dossier ; écriture seulement dans la société cliente ; inscrite à la table 1.7 et à la règle (C10 attend son report dans la règle de la branche, comme prévu).
- **B2 / LP-66** : la copie au rattachement limitée aux établissements de la déclaration, les comptes annuels copiés seulement quand elle les couvre tous (QE17 en attente, marquée), testé (L67).
- **A1 et M4** : chaque compte des listes fermées est au PCG 2026, du bon côté et au bon journal. J'ai vérifié dans `pcg2026.txt` :
  - inventaire : `408`, `418`, `4098`, `4198`, `486`, `487`, `4282`, `4284`, `4286`, `4382`, `4386`, `44811`, `44812`, `1688`, `2768`, `439`, `4482`, `416`, `462`, `444`, `691` ;
  - stocks : `31` à `35` et `37`, avec `6031`, `6032`, `7133`, `7134`, `7135` et `6037` ;
  - achats et change : `608`, `447`, `656`, `756` ;
  - TVA : `4452`, `44562`, `44566`, `44567`, `44571`, `44581`, `44583`, `44586`, `44587` ;
  - autres : `4191`, `4117`, `165`, `5112`, `7097`, `6098` ;
  - `6097` relève de la ventilation de `609` « même ventilation que celle du compte 60 ».
  - `4672`, `4681`, `4673`, `530`, `5115` à `5118`, `4216`, `4471`, `4671` et `4711` sont des subdivisions de comptes du PCG, sans terminaison 8 ni 9 en classe 4.
  - `4284` ne va qu'avec `691`, et l'inverse aussi.
  - Expressions `^6[0-6]` et `^7[0-6]` justes.
- **A2** : `montant_ouverture` dans `travaux_inventaire` et `travaux_inventaire_societe`, borné par le solde des à-nouveaux.
- **A3, A4, A10** : une ligne `37` par établissement qui a suivi un stock, fermé ou cédé compris. Les paires de stock sont contrôlées. Le stock est unique par compte, établissement et exercice. L'annulation se fait de toutes les lignes ensemble (QE23 marquée).
- **A6** : `sans_comptabilite_anterieure`, ses trois colonnes, sa clé composée, son contrôle et son déclencheur. La clôture sans à-nouveaux n'est permise que dans les deux cas écrits.
- **A8 et A9.**
  - Le chemin du FEC remis passe en L67, qui crée `documents_remis`.
  - `documents_remis_fec_d_un_exercice_tenu_par_le_cabinet` refuse un FEC pour un exercice repris ou d'une autre tenue, sous le verrou de la ligne de `exercices_comptables` que prend la reprise : la course entre la remise et la reprise donne un seul gagnant, testé dans le groupe `concurrence`.
- **M1, M2, M3, M5, M6.**
  - M1 : une suite à zéro n'est plus reproposée (QE22 marquée).
  - M2 : le contrôle lit l'état de vérification du cabinet par « Mon cabinet ».
  - M3 : LP-66 cite LP-64 pour les notes et LP-35 pour le crédit de départ.
  - M5 : le libellé « Cession d'un bien d'investissement de la société » est partout.
  - M6 : la table EF-M10 de `cahier/1` (lignes 757 à 766) est alignée.
- **Règles G des achats hors de France** :
  - `factures_achat` : 4 contrôles, 2 clés, 1 déclencheur ;
  - `taux_factures_achat.tva_autoliquidee` ;
  - au remboursement forfaitaire agricole et en activité exonérée, aucune ligne `4452` ni `44573` (plan, ligne 2439).
- **Cas de référence recalculés en centimes** : 17 à 17 quater, 20 bis, 21, 35 et 43 à 51. Chaque écriture est équilibrée, et chaque compte de rattachement revient à zéro au premier jour.
- **Ordre des lots** :
  - L35 lit `liens_cabinet` et `comptes_expert_comptable`, qui existent déjà dans le code (« État : existe ») ;
  - `exercices_comptables` est créée en L53, avant L60 et L64 qui la lisent ;
  - `documents_remis` est créée en L67, où va le chemin du FEC remis.
- **Isolation** :
  - chaque nouvelle référence est une clé composée (`societe_id`, …), sauf `transmission_source_id`, gardée pour mémoire sans clé vers la société du cabinet, ce que dit sa colonne ;
  - le nombre de requêtes de la nuit est cohérent avec `0-controle-verifier-isolation.md` : `ca3_societe` 7, `suspensions_societe` 3, `charges` 7, `exercices_comptables` 9, `documents_remis` 4, `factures_achat` 5.
- **`rp6-a-relire.md`** (sauf D1, D2 et D5) :
  - il suit le plan ;
  - il ne contredit pas les règles de la branche principale ;
  - les points en attente (QE8, QE14 à QE16, QE19 à QE24) sont dans sa dernière partie ;
  - QE17 est renvoyée à `cabinets.md` et `isolation-et-lectures.md` ;
  - QE18 et QE25 sont des décisions de Claude déjà écrites dans `charges-et-tva.md`.
- **Tableaux du § 6.5** : 67 lectures, LP-67 au module 17.

## Questions

Pour l'éditeur ou un professionnel :

- **Q1 (D3).** Le remboursement demandé d'un crédit de TVA : l'écriture usuelle (`44583` débit de la ligne 26 dans la liquidation ; au refus, `44567` débit, `44583` crédit ; à l'encaissement, `512` débit, `44583` crédit) convient-elle ? Faut-il noter la ligne 26 dans `ca3_societe`, alors que la règle dit que les remboursements « n'y sont pas » (dans la chaîne du report) tant que la page TVA révisée n'existe pas ?
- **Q2 (D6, voisine).** `ca3_societe_derniere_ca12` impose à la CA12 de 2026 la période du 01/01/2026 au 31/12/2026. Pour une société créée en cours d'année 2026, son exercice étant civil, la CA12 couvre-t-elle l'année entière, ou la période qui commence à son début d'activité ? À relire dans la notice 3517-S au lot qui la code.
- **Q3 (D2).** Le régime qui décide de la TVA d'une facture non parvenue est-il celui de la date de clôture, comme aujourd'hui, ou celui de la date de la livraison, quand le régime change dans l'exercice (sortie de la franchise en cours d'année) ?
- **Q4 (D1).** Après une balance saisie, faut-il aussi rapprocher les comptes de TVA déductible (`44562`, `44566`), qui ne sont pas ventilés et que la liquidation solde au total, ou se contenter des comptes ventilés (par territoire, taux, mode ou tiers) ?
- **Q5 (QE25, cas limite).** Prenons une société avec un cabinet lié, suspendue le 05/03 et levée le 20/05. Sa CA3 de février a fini avant la suspension et n'a été déposée, hors de PILIQI, que le 25/05, après la levée.
  - La note est refusée : le dépôt est après la levée, et la période a fini avant la suspension (`ca3_societe_compte_qui_note`, comme `charges-et-tva.md`, ligne 123).
  - Le cabinet ne peut la télétransmettre que si son circuit rouvre une période d'avant la suspension, alors que la règle dit « PILIQI reprend au mois en cours ».
  - Sans l'un ou l'autre, février n'a ni CA3 notée ni copie, et l'exercice ne se clôture jamais.
  - Faut-il étendre la note après la levée à toute période restée sans CA3 à la suspension, ou ouvrir ces périodes au circuit du cabinet ?
