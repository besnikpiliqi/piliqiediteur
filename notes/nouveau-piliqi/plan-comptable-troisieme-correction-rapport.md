# Troisième correction du plan comptable : rapport

Travail fait dans la copie `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/copie/maquette-et-cahier/` (branche `travail-modules-etapes`, à partir du commit `0a441796`). Aucun commit, aucun push. `CLAUDE.md`, `.claude/` et le `stash@{0}` de la copie n'ont pas été touchés : le stash est toujours là. Aucun test PHP n'a été lancé.

**La partie 6, à la fin, remplace tout ce que les parties 1 à 5 disent de QE18 et de QE25** : le coordinateur les a tranchées, et elles ne sont plus des questions.

**La partie 7, la dernière, ajoute LP-67 et met `rp6.md` à jour** ; sa section 7.1 dit ce qu'elle change dans les parties 1 à 6 (numéros de ligne du plan, nombre de lectures permises, choix et phrases proposés au coordinateur).

Les numéros de ligne des parties 1 à 5 sont ceux du commit `bcf58751` ; ceux de la partie 6 sont ceux des fichiers tels qu'ils sont maintenant. « Plan » désigne `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, et `cahier/2` le dossier `cahier/2-base-de-donnees/`.

Fichiers modifiés :
- le plan ;
- `cahier/1-cahier-des-charges.md` ;
- `cahier/4-a-faire-verifier-par-un-professionnel.md` ;
- `cahier/5-plan-de-construction.md` ;
- dans `cahier/2`, 16 fichiers :
  - `0-index.md` ;
  - `0-controle-verifier-isolation.md` ;
  - `partie-07-achats-et-stock.md` ;
  - `partie-10-charges-et-tva.md` ;
  - `ca3_societe.md` (nouveau) ;
  - `charges.md` ;
  - `credits_de_tva.md` ;
  - `documents_remis.md` ;
  - `ecritures_societe.md` ;
  - `exercices_comptables.md` ;
  - `factures_achat.md` ;
  - `immobilisations_societe.md` ;
  - `lignes_facture.md` ;
  - `taux_factures_achat.md` ;
  - `travaux_inventaire.md` ;
  - `travaux_inventaire_societe.md` ;
- `maquette/outils/verifier.py` (`TABLES_ATTENDUES` = 231) ;
- trois fichiers régénérés : `maquette/demo/base/schema.js`, `maquette/piliqi-demo.html` et `maquette/piliqi-demo-publique.html`.

---

## 1. Les défauts, un par un

### B1. La CA3 notée n'avait pas de table

**Ce qui change**

Nouvelle table de la société `ca3_societe` (`cahier/2/ca3_societe.md`, 93 lignes, partie 10, modèle `Ca3Societe` avec `BelongsToSociete`). Elle est en ajout seul : une note ne se modifie ni ne s'efface. Une erreur se corrige par une nouvelle note qui désigne celle qu'elle remplace, avec un motif. La note qui vaut est celle que nulle autre ne remplace.

Colonnes :
- `formulaire` : ca3, ca12a, ca12 ou ca12e ;
- `cadence`, `periode_debut`, `periode_fin` ;
- `ligne_27`, `tva_nette_due`, `acomptes_imputes` ;
- `depose_le` ;
- l'accusé : chemin, taille, empreinte ;
- `remplace_id` et `motif` ;
- l'auteur figé.

Unicités :
- une seule première note par formulaire et par période ;
- une seule correction par note.

Clés composées :
- `(societe_id, remplace_id)` → `ca3_societe` ;
- `(societe_id, saisi_par)` → `users`.

Huit contraintes :
- formulaire connu ;
- cadence de son formulaire ;
- période dans l'ordre ;
- dernière CA12 ;
- montants : la ligne 27 et la TVA nette due ne sont jamais toutes deux non nulles ;
- accusé joint ;
- correction motivée ;
- auteur connu.

Sept déclencheurs : les trois de l'ajout seul, et quatre nommés.
- `declaration_de_son_regime` : un formulaire que le régime de la société ne prévoit pas est refusé.
- `note_valable` :
  - les montants sont en euros entiers ;
  - le dépôt n'est pas après le jour de la note ;
  - une correction garde le même formulaire et la même période.
- `societe_active` : une société suspendue, résiliée, révoquée ou close ne note plus rien, même pour une période antérieure.
- `compte_qui_note` :
  - seuls le propriétaire et l'expert-comptable déclaré qui voit la TVA peuvent noter ;
  - une société qui a un cabinet lié ne note pas.

**Isolation**

La table est ajoutée à `app:verifier-isolation` (`0-controle-verifier-isolation.md`, ligne 113, `ca3_societe` SOCIETE 7), avec la vérification « Chaînes » : une correction garde son formulaire et sa période.

**Ce qui change ailleurs**

- `credits_de_tva` ne garde que les crédits de départ (`credits_de_tva.md`, ligne 59).
- LP-64 lit désormais `ca3_societe` (plan, ligne 383).
- Plan, module 10 :
  - tables mises en service (10 + 2), ligne 1984 ;
  - déclencheurs nommés, 22 (`charges_societe_active` compris, voir la partie 2), ligne 2013 ;
  - gestes `ca3.noter` et `ca3.corriger` (double authentification, jeton, journal d'audit), ligne 2071.
- Plan, module 11, écriture de liquidation, ligne 2312. Elle se lit de la dernière note, datée de son dépôt. Une correction génère à sa propre date l'extourne de l'écriture remplacée, puis la sienne : un mois figé ne change jamais.
- `cahier/5` :
  - L35 (ligne 1526) ;
  - L37 (lignes 1587 et 1593) ;
  - L64 (ligne 2173) : une période sans CA3 bloque la clôture.
- Comptes : `cahier/2/0-index.md`, `partie-10-charges-et-tva.md`, `verifier.py`, § 6.1 du plan.

**La CA3 déposée par le cabinet**

La règle réserve la note à la société sans cabinet lié. `charges-et-tva.md` dit : « CA3 notée : une société sans cabinet lié, un cabinet d'expertise comptable pour sa propre TVA compris, note chaque CA3 qu'elle a déposée hors de PILIQI ». La page TVA de la société montre aussi « sans cabinet lié, les CA3 notées de l'année et le bouton qui en note une ». D'où le refus de `ca3_societe_compte_qui_note` pour une société qui a un cabinet lié : ce n'est pas un ajout de ma part.

Aucune règle ne permet aujourd'hui à la société de lire la CA3 du dossier pour en tirer une écriture, ni de la recopier avec ses montants :
- seuls son fichier et son accusé reviennent dans la société (`documents_remis`, comme un livrable remis, `cabinets.md`) ;
- « Mon cabinet » (LP-49) ne montre que les déclarations en préparation et leur accord, en lecture, tant que le lien est actif, et rien n'en reste à la fin du lien.

Je n'ai donc rien inventé :
- la phrase de règle nécessaire est en partie 3 ;
- le point est marqué « en attente » (QE18) aux lignes 2246, 2312 et 3805 du plan, dans `cahier/5` (lignes 1526 et 1593) et dans `ca3_societe.md`.

D'ici la réponse, ces périodes n'ont pas d'écriture de liquidation et bloquent la clôture.

**Tests**

Plan, ligne 2115 (module 10) :
- une note, puis ses corrections ;
- refusés : modification, effacement, deuxième première note, deux corrections de la même note, correction d'un autre formulaire ou d'une autre période ;
- montants : limite de 100 centimes permise, 150 refusée ;
- refusés aussi :
  - une date de dépôt hors de ses bornes ;
  - un accusé vide ;
  - une cadence fausse ;
  - un formulaire hors de son régime ;
  - une société suspendue ;
  - le mauvais compte ;
  - une société avec un cabinet lié.

Plan, ligne 2436 (module 11) : la liquidation, la correction, l'export d'un mois figé identique octet pour octet, une note au-delà de la borne, la période déposée par le cabinet.

Isolation (ligne 2438) et concurrence (ligne 2439) : deux corrections, ou deux premières notes, lancées ensemble ; une seule passe.

`cahier/5`, L35 et L37.

### B2. La copie au rattachement (LP-66) pouvait copier d'autres établissements

**Ce qui change**

J'ai appliqué le sens le plus sûr. La copie ne prend que :
- les écritures, générées comprises, des établissements de la déclaration et de la société sans établissement ;
- les lettrages dont toutes les lignes sont copiées ;
- les immobilisations sans établissement ou d'un établissement de la déclaration ;
- les charges de « Toute la société » et des établissements de la déclaration ;
- les déclarations de TVA de la société (CA3 notées, crédits de départ, remboursements).

Une écriture de la société qui cite un établissement hors de la déclaration n'est pas copiée : une affectation bancaire d'une de ses factures, le `411` d'un de ses clients, un reclassement, une facture à établir, une ligne de cession, des à-nouveaux de ses clients.

Ne sont jamais copiés : un FEC archivé dont `CodeEtbt` cite un autre établissement, les comptes annuels et la liasse, sauf quand la déclaration couvre tous les établissements.

Le point est marqué « en attente de la réponse de l'éditeur à Q1 » (QE17) à trois endroits du plan :
- LP-66, ligne 418 ;
- le texte de la copie au module 16, ligne 2897 (l'ancienne ligne 2875) ;
- le tableau des questions, ligne 3804.

LP-66 renvoie maintenant à LP-64 pour les CA3 notées et à LP-35 pour les crédits de départ (M3).

**Tests**

Plan, ligne 2926 (l'ancienne ligne 2901), avec les trois cas du contrôle :
- une écriture générée d'une facture de B et l'affectation qui la solde (`411` du client de B, son `CompAuxLib`) ne sont pas copiées ;
- un lettrage A+B n'est pas copié, un lettrage des seules lignes de A l'est ;
- un FEC archivé dont `CodeEtbt` cite B n'est pas copié ;
- avec une déclaration de tous les établissements, tout est copié.

`cahier/5` ne décrivait pas encore cette copie. Je l'ai ajoutée lot par lot, chaque fois dans le lot qui crée la table de destination, avec les cas de B2 :
- L58, ligne 2104 : écritures, lettrages, charges, avec les deux premiers cas de B2 et la marque QE17 (ligne 2103) ;
- L60, ligne 2128 : CA3 notées, crédits de départ et remboursements, seule la dernière note d'une période étant copiée ;
- L61, ligne 2139 : immobilisations ; une immobilisation de B n'est pas copiée ;
- L64, ligne 2173 : clôtures ;
- L65, ligne 2185 : FEC archivé ; le FEC dont `CodeEtbt` cite B n'est pas copié, et il est copié avec la même empreinte quand tous les établissements sont déclarés ;
- L66, ligne 2197 : liasse ;
- L67, ligne 2209 : comptes annuels.

Le test du module 16 du plan (ligne 2926) dit que le cas du FEC, des comptes annuels et de la liasse se joue au module 17. Le test du module 17 (ligne 3004) reprend les cas de B2 : immobilisation de B, FEC, comptes annuels, liasse, dernière note de CA3.

### A1. Des comptes absents du PCG 2026 dans les listes fermées

**Ce qui change**

J'ai retiré `4287`, `4387`, `4486`, `4487` et `4687`, qui ne sont pas dans le PCG 2026. Les listes sont maintenant :
- charges à payer : `4282`, `4284`, `4286`, `4382`, `4386`, `44811`, `44812`, `4681`, `1688`. `4284` va seulement avec `691`, et `691` seulement avec `4284` ;
- produits à recevoir : `2768`, `439`, `4482`, `4672`.

`4672` et `4681` sont des subdivisions de PILIQI de `467` et `468` (page 140), soumises à CS1.

**Où**
- `travaux_inventaire_societe.md`, ligne 80 ;
- `travaux_inventaire.md`, ligne 63 ;
- `ecritures_societe.md`, ligne 78 (comptes de rattachement) ;
- plan, lignes 2279, 2281 et 2366 ;
- `cahier/1`, lignes 763 et 764 ;
- `cahier/5`, L62 (lignes 2150 et 2151) et L64 (ligne 2173).

**Tests**

Plan, ligne 2430 :
- chaque compte retiré est refusé ;
- chaque compte de la liste est permis ;
- `4284` sans `691` est refusé, et l'inverse aussi ;
- un compte de résultat vide hors reclassement est refusé.

Vérification : une recherche de `4287`, `4387`, `4486`, `4487` et `4687` dans tout `maquette-et-cahier/` (fichiers md, js, py et html) ne trouve que trois lignes : `cahier/4` (ligne 2301) et le plan (lignes 2281 et 2430). Toutes disent que ces comptes sont absents du PCG 2026 et refusés. Rien dans `schema.js` ni dans les pages de démonstration.

### A2. Le dossier du cabinet redotait une provision reprise d'ailleurs

**Ce qui change**

Nouvelle colonne `travaux_inventaire.montant_ouverture` (ligne 40). La contrainte `travaux_inventaire_variation_des_provisions` (ligne 66) et la phrase du déclencheur (ligne 72) calculent la variation contre le solde d'ouverture quand il n'y a pas de travail précédent. Même calcul que la société, sans redotation.

Plan, module 17, ligne 2956 ; `cahier/5`, L62, ligne 2150.

**Tests**

Plan, ligne 3006 :
- le cas 42 rejoué dans un dossier ouvert depuis des à-nouveaux importés (provision ramenée de 5 000,00 € à 3 000,00 €) ;
- refusés : un `montant_ouverture` quand l'exercice précédent du dossier a un travail validé de même type et de même compte, ou au-delà du solde du compte dans les à-nouveaux du dossier (limite : égal, permis), et une `variation` autre que `montant` moins `montant_ouverture`.

### A3. Aucune ligne de stock proposée, et `37` gardait son solde

**Ce qui change**

PILIQI propose une ligne `37` pour chaque établissement qui a suivi un stock pendant l'exercice, même fermé ou cédé (plan, ligne 2359 ; `travaux_inventaire_societe.md`, ligne 103).

La clôture est refusée tant que :
- un compte de stock a un solde sans ligne validée ;
- ou un établissement qui a suivi un stock n'a pas de ligne `37` validée.

Où : plan, ligne 2365 ; `exercices_comptables_cloture_dans_l_ordre`, ligne 80 de `exercices_comptables.md` ; `cahier/5`, L64, ligne 2173.

La lecture du stock suit la nouvelle règle 99d0e18a (voir la partie 2).

**Tests**

Cas 49 (plan, ligne 2374) : `37` à 3 100,00 € et l'établissement fermé. La clôture est refusée, puis permise après la ligne à zéro (`6037` débit 3 100,00). Voir aussi la ligne 2432 du plan et L64 de `cahier/5`.

### A4. Le stock ne connaissait que les marchandises

Proposition de Q5, marquée « en attente de l'éditeur », QE21.

**Ce qui change**

Six paires de comptes de stock (PCG 2026, pages 137, 138, 143 et 147) :

| Compte de stock | Compte de variation |
|---|---|
| `31` | `6031` |
| `32` | `6032` |
| `33` | `7133` |
| `34` | `7134` |
| `35` | `7135` |
| `37` | `6037` |

- L'unicité passe à une ligne par établissement, par exercice et par compte de stock.
- La variation s'écrit compte par compte.
- Seule la ligne `37` est proposée depuis « Stock à une date ». Les lignes `31` à `35` se saisissent avec leur état d'inventaire en pièce, par le propriétaire ou l'expert-comptable déclaré (le cabinet, dans son dossier).

**Où**
- `travaux_inventaire_societe.md` : ligne 80, unicité ligne 62 ;
- `travaux_inventaire.md` : ligne 63, unicité ligne 52 ;
- plan, lignes 2359 et 2360 ;
- `cahier/1`, ligne 765 ;
- plan, partie 5, QE21 (ligne 3808).

**Tests**

Cas 50 (`31` de 500,00 € à 800,00 €). Plan, ligne 2432 :
- refusés : `31` avec `6037`, `37` avec `7135`, un compte hors de la liste, deux lignes du même compte ;
- permises : deux lignes de comptes différents.

### A5. La TVA non déductible oubliée dans la base

**Ce qui change**

Pour une facture non parvenue, un avoir à recevoir et une charge constatée d'avance :
- `montant` = hors taxe + TVA non déductible ;
- `montant_tva` = la seule TVA déductible (`44586`), au prorata de la société ;
- `base_prorata` est la base au même sens.

Ce qui est refusé :
- un `montant_tva` non nul pour une société en franchise ;
- une `base_prorata` au-delà de ce que la charge porte au compte du travail.

**Où**
- `travaux_inventaire_societe.md` : lignes 37, 38 et 42, contrainte `montants` ligne 82, déclencheur ligne 96 ;
- plan, ligne 2360 ;
- `cahier/1`, lignes 757 et 761.

Le point de droit correspondant (P5) est dans CS1.

**Tests**

Cas 20 bis (plan, ligne 2374) : un abonnement de logiciel de 1 200,00 € TTC, une charge constatée d'avance de 900,00 € pour une société en franchise, rejoué pour chaque régime. Plan, ligne 2431 : limite égale permise, un centime de plus refusé.

### A6. La clôture passait sans à-nouveaux quand l'exercice précédent n'avait pas été clos dans PILIQI

**Ce qui change**

La clôture exige des à-nouveaux validés. Il y a deux exceptions :
- l'exercice précédent a été clos dans PILIQI ;
- le propriétaire a déclaré le premier exercice « sans comptabilité antérieure ».

Pour cette déclaration :
- nouvelles colonnes `exercices_comptables.sans_comptabilite_anterieure`, avec son auteur et sa date (lignes 33 à 36) ;
- clé composée vers `users` ;
- contrainte `sans_comptabilite_avec_son_auteur` ;
- déclencheur `premier_exercice_sans_comptabilite_anterieure` (ligne 81), qui refuse la déclaration sur un exercice qui n'est pas le premier, par un autre compte, après la première étape de la clôture, ou avec des à-nouveaux validés ;
- contrôle de nuit « Compte cité ».

Où : plan, ligne 2365 ; `exercices_comptables_cloture_dans_l_ordre` ; `cahier/5`, L53 (ligne 2049) et L64 (ligne 2173).

**Tests**

Plan, ligne 2433 ; `cahier/5`, L53 et L64.

### A7. Les à-nouveaux venus d'une balance n'étaient pas rapprochés

Proposition de Q8, marquée « en attente de l'éditeur », QE24.

**Ce qui change**

Depuis une balance, PILIQI propose les soldes des comptes qu'il continue de mouvementer, calculés au premier jour : `411` et `4117` par auxiliaire, `44585…` par territoire et par taux, `4191`, `401` par auxiliaire, `530`. La validation est refusée tant qu'un de ces comptes diffère. Une différence avec la balance va en `471`, avec son motif.

Pour un FEC remis, les à-nouveaux se rapprochent de la même façon tant que l'éditeur n'a pas répondu (QE24). LP-39 ne change pas avant la réponse.

Où : plan, ligne 2368 ; `cahier/5`, L64, ligne 2173.

**Tests**

Plan, ligne 2434 : un écart d'un centime est refusé, l'égalité est permise ; `471` et la clôture ; le cas du contrôle (`44571` de décembre saisi en un seul compte), refusé.

### A8. L64 utilisait `documents_remis`, que crée L67

**Ce qui change**

Le chemin du FEC remis vers les à-nouveaux est déplacé en L67 : son cas 42 et son test y vont, ainsi que la branche de `exercices_comptables_cloture_dans_l_ordre` qui lit `documents_remis`.

Où : `cahier/5`, L64 (ligne 2173) et L67 (ligne 2209) ; plan, ligne 2368.

**Tests**

En L67 (ligne 2209), le cas 42 depuis un FEC remis. Le test d'ouverture du plan note L67 pour ce chemin.

### A9. Rien n'empêchait un FEC remis pour un exercice repris

**Ce qui change**

Nouveau déclencheur `documents_remis_fec_d_un_exercice_tenu_par_le_cabinet` (`documents_remis.md`, lignes 57 et 59). Il refuse un document de nature `fec` dont l'exercice n'est pas en « Tenue par mon cabinet ». Il verrouille la ligne de `exercices_comptables` que la reprise verrouille aussi : la remise et la reprise ne peuvent donc pas se croiser.

Plan, module 15, ligne 2810 (déclencheurs, 9) ; `cahier/5`, L67.

**Tests**

`cahier/5`, L67 : une remise pour un exercice repris refusée en base ; la remise et la reprise lancées ensemble, une seule passe (groupe `concurrence`).

### A10. Annuler une ligne de stock annulait tout et bloquait ensuite

Proposition de Q7, marquée « en attente de l'éditeur », QE23.

**Ce qui change**

Toutes les lignes de stock de l'exercice s'annulent ensemble. Leur écriture de variation s'extourne une seule fois, et PILIQI repropose les lignes. L'annulation d'une seule ligne est refusée.

À la clôture, seules s'extournent les écritures « à extourner » qui n'ont pas déjà leur extourne : un travail annulé n'est pas extourné deux fois.

Où :
- plan, ligne 2358 ;
- `travaux_inventaire_societe.md` : phrase de `valide_ni_change_ni_efface` (ligne 94) et ligne 102 ;
- `ecritures_societe.md`, ligne 82 ;
- `cahier/5`, L64 (ligne 2173).

**Tests**

Cas 51 (plan, ligne 2374). Plan, ligne 2435 : l'annulation d'une seule ligne refusée, la clôture après annulation avec une seule extourne. Concurrence à la ligne 2439 : l'annulation et la clôture lancées ensemble, l'une attend l'autre.

### M1. Une provision à zéro se reproposait chaque année

Proposition de Q6, marquée « en attente de l'éditeur », QE22.

**Ce qui change**

Une provision ou une dépréciation validée à zéro n'a plus de suite proposée.

Où : plan, ligne 2359 ; `travaux_inventaire_societe.md`, ligne 104 ; `travaux_inventaire.md`, ligne 75.

**Tests**

Plan, ligne 2435. En miroir dans le dossier : plan, ligne 3006.

### M2. « Le contrôle ne lit aucune autre société » était faux

**Ce qui change**

La phrase dit maintenant que le contrôle lit, en plus des tables du lien, le seul état de vérification et d'activité du cabinet lié, celui de « Mon cabinet » (LP-48), et rien d'autre d'une autre société.

Où : plan, ligne 2225 ; `exercices_comptables.md`, phrase de `cabinet_lie_avec_les_acces_exiges` (ligne 79) ; `cahier/5`, L53, ligne 2049.

**Tests**

`cahier/5`, L53 : un cabinet non vérifié, puis suspendu, est refusé ; aucune requête ne lit une autre colonne de la société du cabinet.

### M3. LP-66 renvoyait à LP-35 pour les CA3 notées

LP-66 cite maintenant LP-64 pour les CA3 notées et LP-35 pour les crédits de départ (plan, ligne 418).

### M4. Les listes fermées étaient trop étroites

**Ce qui change**

- Les factures non parvenues et les charges constatées d'avance admettent `^6[0-6]`, donc `66`.
- Les produits constatés d'avance admettent `^7[0-6]`, donc `76`.
- Deux types nouveaux, « à extourner » :
  - `avoir_a_recevoir` : `4098` débit, `609…` (ou `6…` au plus `65`) crédit, `44586` crédit ;
  - `avoir_a_etablir` : `709…` (ou `70`) débit, `44587` débit, `4198` crédit.
- Les avoirs sont ajoutés à la liste de rattachement de `ecritures_societe.md`.

`4084`, une facture non parvenue d'immobilisation, reste hors de PILIQI : la liste fermée la refuse, et la question est posée dans CS1 avec une proposition.

**Où**
- `travaux_inventaire_societe.md` : lignes 26, 28, 79 à 82 et 105 ;
- `travaux_inventaire.md` : lignes 26 et 62 à 64 ;
- `cahier/1`, lignes 759 et 760 ;
- `cahier/4`, ligne 2345.

**Tests**

Cas 48 (avoir à recevoir de 100,00 € HT : `4098` débit 120,00, `6097` crédit 100,00, `44586` crédit 20,00, extourné au 01/01/2027). Plan, ligne 2430 :
- un avoir à établir sans client, refusé ;
- un avoir à recevoir avec le client d'un établissement, refusé ;
- `66` et `76` permis ;
- `4084` refusé.

### M5. Le nom de la case de cession

**Ce qui change**

Le libellé de la règle est repris partout : « Cession d'un bien d'investissement de la société ».
- `lignes_facture.md`, ligne 40, dit qu'une seule colonne sert aux trois usages : l'écriture en `757`, les cumuls de la franchise et le prorata.
- `immobilisations_societe.md`, ligne 39.
- Le plan, 4 fois ; `cahier/5`, 2 fois ; `cahier/4`, 1 fois.

Aucune occurrence de l'ancien libellé ne reste.

### M6. La table EF-M10 de `cahier/1` contredisait le plan

**Ce qui change**

`cahier/1`, lignes 755 à 769, est alignée sur le plan :
- les factures non parvenues et les charges constatées d'avance, TVA non déductible comprise ;
- les avoirs à recevoir et à établir ;
- les congés payés avec `44811`, extournés (P2) ;
- les comptes divers du PCG 2026 ;
- les stocks par paire ;
- la créance douteuse : « Oui pour le reclassement (question P1 de `cahier/4`, CS1) ; la dépréciation, non ».

### P1 à P6, dans CS1

Ils sont dans `cahier/4`, lignes 2339 à 2344, chacun avec ma proposition, sans rien trancher :
- P1 : extourne du reclassement en `416` ;
- P2 : extourne des congés payés ;
- P3 : cession exonérée d'un bien qui n'a pas ouvert droit à déduction ;
- P4 : rappel au douzième mois d'un premier exercice de 18 mois ;
- P5 : `44586` ne porte que la part déductible ;
- P6 : la CA3 au-delà de la borne, question maintenue.

J'y ai ajouté les questions nées de cette correction (lignes 2345 à 2350) :
- `4084` ;
- les dettes en devise à la clôture (`476`, `477`, `1515`) ;
- les droits de douane payés par un transitaire ;
- `4673`, avec la sortie « autre » en `658` ;
- les subdivisions `4672`, `4673` et `4681`.

La phrase « Pourquoi » (ligne 2301), les points 6 et 9 (lignes 2310 et 2313) et l'« État » (ligne 2352) sont mis à jour.

### Ce que j'ai trouvé et corrigé en chemin

- **Deux trous de logique à trois valeurs dans les contraintes.** Une contrainte où une valeur vide rend un résultat vide passe toujours.
  - `variation = 0` laissait passer une variation vide : c'est maintenant `variation IS NOT NULL AND variation = 0`.
  - Un `compte_resultat` vide passait pour tout type : il est maintenant exigé, sauf pour le reclassement.
  - Les deux tables sont corrigées.
- **Un mauvais renvoi de cas.** La ligne de la régularisation de la TVA étrangère (plan, ligne 2307) renvoyait au cas 45 (importation) au lieu du cas 44 (acquisition), où l'exemple se trouve.
- **Les comptes du § 6.1 sont refaits et vérifiés colonne par colonne.**
  - Ligne du module 5 : `| 5 | 11 | 19 | 42 | 24 | 26 (21) |`.
  - Ligne du module 10 : `| 10 | 10 | 25 | 28 | 37 | 29 (17) |`.
  - Ligne du module 11 : `| 11 | 12 | 33 | 65 | 61 | 58 (37) |`.
  - Ligne du module 15 : `| 15 | 8 | 13 | 53 | 9 | 12 (6) |`.
  - Total : 231 tables, 410 unicités, 779 clés, 336 contrôles, 481 déclencheurs dont 189 nommés, soit 2 006 règles (plan, lignes 3905 et 3907). Les sommes des colonnes ont été recalculées par script et donnent ces totaux.
- **Le nombre de lectures permises ne change pas : 66.** Aucune LP nouvelle. LP-64 change seulement de table.

### Comptes nouveaux et leur page dans le PCG 2026

Chaque compte a été vérifié dans `troisieme-controle/sources/pcg2026.txt`. Les pages sont celles du PDF.

| Compte | Libellé du PCG 2026 | Page |
|---|---|---|
| `1515` | Provisions pour pertes de change (question CS1 seulement) | 134 |
| `31` | Matières premières et fournitures | 137 |
| `32` | Autres approvisionnements | 137 |
| `33` | En-cours de production de biens | 138 |
| `34` | En-cours de production de services | 138 |
| `35` | Stocks de produits | 138 |
| `4084` | Fournisseurs d'immobilisations (laissé hors de PILIQI, question CS1) | 138 |
| `4098` | Rabais, remises, ristournes à obtenir et autres avoirs non encore reçus | 139 |
| `4198` | Rabais, remises, ristournes à accorder et autres avoirs à établir | 139 |
| `4284` | Dettes provisionnées pour participation des salariés aux résultats | 139 |
| `439` | Organismes sociaux - Produits à recevoir | 139 |
| `44811` | Charges fiscales sur congés à payer | 140 |
| `44812` | Charges à payer | 140 |
| `4482` | État - Produits à recevoir | 140 |
| `447` | Autres impôts, taxes et versements assimilés (droits de douane) | 140 |
| `467` | Divers comptes débiteurs et produits à recevoir (parent de `4672` et `4673`) | 140 |
| `468` | Divers comptes créditeurs et charges à payer (parent de `4681`) | 140 |
| `476` | Différence de conversion - Actif (question CS1 seulement) | 140 |
| `477` | Différences de conversion - Passif (question CS1 seulement) | 141 |
| `608` | Compte réservé au regroupement des frais accessoires incorporés aux achats (frais d'approche) | 142 |
| `609` | Rabais, remises et ristournes obtenus sur achats, même ventilation que `60` (d'où `6097`) | 142 |
| `6031` | Variation des stocks de matières premières et fournitures | 143 |
| `6032` | Variation des stocks des autres approvisionnements | 143 |
| `656` | Pertes de change sur créances et dettes commerciales | 145 |
| `658` | Pénalités et autres charges | 145 |
| `691` | Participation des salariés aux résultats | 146 |
| `709` | Rabais, remises et ristournes accordés (d'où `7097`) | 147 |
| `7133` | Variation des en-cours de production de biens | 147 |
| `7134` | Variation des en-cours de production de services | 147 |
| `7135` | Variation des stocks de produits | 147 |
| `756` | Gains de change sur créances et dettes commerciales | 148 |

Les droits de douane font partie du coût d'acquisition (PCG 2026, page 21).

Les subdivisions de PILIQI sont soumises à CS1 :
- `4672` « Produits à recevoir divers » et `4673` « TVA étrangère à régulariser », sous `467` ;
- `4681` « Charges à payer diverses », sous `468`.

---

## 2. Les règles G (4a189e28) et la règle du stock (99d0e18a)

### Ce que j'ai reporté

| Règle | Ce qui est reporté | Où | Tests |
|---|---|---|---|
| Ticket transformé en facture | Avoir d'annulation au `411` comptoir, facture au `411` du client, imputation `411` contre `411` (jamais un encaissement). Biens à la date du ticket, services le jour du geste : la TVA de la période ne change pas. Aucun mouvement de stock. | Plan, ligne 2299 ; `cahier/5`, L37 (ligne 1586) | Cas 43 ; plan, ligne 2437 |
| Paiement en ligne | `5118` débit, `411` crédit, pour la somme entière ; l'inverse à la contestation. Les frais du prestataire, une charge, s'écrivent une seule fois (affectation du versement, ou facture de frais lettrée en `401`). | Plan, lignes 2304 et 2318 ; `cahier/5`, L57 (ligne 2093) | Cas 14 ; plan, ligne 2437 |
| Acquisition intracommunautaire | `factures_achat.nature_achat` ; `taux_factures_achat.tva_autoliquidee`. Écriture `607`/`401` HT, puis `44566`/`4452` à l'exigibilité, sans effet sur le coût du stock. Refusée en franchise et pour un fournisseur établi en France (`factures_achat_achat_hors_de_france`). La TVA d'un autre État membre va en `4673`, puis se régularise. | `factures_achat.md` (lignes 46 à 60, 87 à 97) ; `taux_factures_achat.md` (lignes 28 et 44) ; plan, lignes 2305 et 2307 ; plan, module 5 (ligne 1475) ; `cahier/5`, L17 (ligne 916) | Cas 44 ; plan, ligne 2437 ; L17 |
| Importation | Droits et TVA recopiés de la déclaration en douane (`douane_numero`, `douane_date`, `douane_droits`, `douane_tva`), datés de la déclaration : `607`/`447` pour les droits, `44566`/`44573` pour la TVA. Liste « Dédouanement à compléter ». | Mêmes fichiers | Cas 45 |
| Frais d'approche | Facture de frais rattachée à son achat (`rattachee_a_id`), en `608`, entrant dans le coût du stock | `factures_achat.md` ; plan, ligne 2305 | L17 |
| Monnaie étrangère | `taux_change` à huit décimales, sa source (BCE, arrêté du CIBS, douane), `total_ttc_devise`. `Montantdevise` et `Idevise` au FEC. Écart de change en `656` ou `756` au règlement qui solde. | `factures_achat.md` ; plan, lignes 2305 et 2318 | Cas 46 ; une facture en devise sans taux ne se valide pas |
| Avoir d'un fournisseur sur une charge | `charges.nature_correction` admet `avoir_fournisseur`, rattaché, sans modifier la charge. TVA déductible réduite dans la proportion de la charge. Jamais plus que ce qui reste. | `charges.md` (lignes 58, 89 et 103) ; plan, ligne 2311 | Cas 47 ; plan, lignes 2115 et 2437 (égal permis, un centime de plus refusé) |
| Société suspendue ou résiliée | Plus aucune CA3 notée, même pour une période antérieure. Plus aucune charge ajoutée ni changée (dépôt, validation, renvoi, correction, avoir d'un fournisseur), par quelque compte que ce soit, cabinet lié compris. Nouveau crédit de départ à la levée. | `ca3_societe_societe_active` ; nouveau déclencheur nommé `charges_societe_active` (`charges.md`, lignes 97 et 98) ; plan, module 10 (nettoyage ligne 1999, déclencheurs, 22) ; plan, lignes 2071 et 2115 ; `cahier/5`, L34 et L35 | Plan, ligne 2115 : chaque geste refusé en base, pour chaque statut, par chaque compte, puis permis après la levée ; `cahier/5`, L34 |

Pour les charges, j'ai ajouté un déclencheur en base, comme pour la CA3. Les charges portent la TVA déductible, et le cabinet lié les valide depuis son propre espace : un refus au seul niveau des gestes de la société ne couvrirait pas ce chemin. Cela ajoute un déclencheur nommé au module 10 : le § 6.1 et ses totaux sont mis à jour (voir la partie 1).

Une limite reste : la règle arrête toute CA3 dès la suspension, mais une période sans CA3 bloque la clôture. Un exercice qui couvre une suspension ne se clôturerait donc jamais. C'est la question QE25 (partie 4).

### Les règles G qui ne touchent ni les écritures, ni la TVA, ni la clôture

- **Preuves de la livraison intracommunautaire** (« Établie par », annulation tracée, deux éléments non contradictoires) : ce sont des pièces justificatives de l'exonération. L'écriture de la vente exonérée ne change pas.
- **Faux ticket Z retiré** : c'est la caisse, sans écriture nouvelle.
- **Devis sans date passée** et **devis jamais payé en ligne** : un devis n'a pas d'écriture.
- **Détaxe et PABLO** (avoir sur un ticket qui porte un bordereau, bordereau annulé) : c'est la procédure du bordereau. Les écritures du visa et du remboursement au voyageur étaient déjà au plan (lignes 2293 et 2294) et ne changent pas.
- **Pas de carte cadeau ni de bon d'achat** : il n'y a rien à écrire.
- **E-reporting des opérations internationales** : c'est la facture électronique, pas la comptabilité.
- **Paiement en plusieurs modes à la caisse** : il était déjà couvert par la ligne « Encaissement d'un mode ».

### La règle du stock (99d0e18a)

La phrase « le cabinet ne lit jamais la valeur du stock » et le dépôt d'un état du stock par le propriétaire sont retirés.

- Le cabinet lit, sans case, par LP-39, le stock des établissements que le lien ouvre, à la date de clôture. L'expert-comptable déclaré voit de même le stock des établissements de sa déclaration.
- Ils ne comptent ni ne changent jamais le stock : le stock de clôture du dossier se lit à la date de clôture, et rien ne s'écrit dans le stock.
- La ligne `37` se propose depuis cette lecture.
- Les lignes `31` à `35` se saisissent avec leur état d'inventaire (QE21).

Où : `travaux_inventaire.md` (puce de la règle) ; plan, module 17 (ligne 2956) et module 11 (ligne 2359) ; `cahier/5`, L62 (ligne 2150).

Tests : plan, ligne 3006, et `cahier/5`, L62 :
- le dossier rejoue les cas 49 et 50 ;
- le travail de stock d'un client en « Tenue par mon cabinet » vaut la somme des stocks lus par LP-39 à la date de clôture, et aucun mouvement de stock du client ne naît ;
- un travail de stock pour un établissement que le lien n'ouvre pas est impossible.

---

## 3. Règles proposées au coordinateur

**QE18 : la CA3 déposée par le cabinet lié.**

Fichiers visés : `charges-et-tva.md`, section « Déclaration de TVA (CA3) », et `cabinets.md`, livrables remis.

Texte prêt à écrire, si l'éditeur accepte la proposition :

> Quand le cabinet lié télétransmet la CA3 de la société, sa déclaration déposée (formulaire, période, ligne 27, TVA nette due, date de dépôt, accusé) se copie dans la société au dépôt (`ca3_societe`), comme un livrable remis, et lui reste à la fin du lien ; la reprise d'un exercice après le retrait d'un accès, le lien continuant, ne change pas qui dépose la CA3.

Effet tant qu'elle n'est pas écrite : les périodes déposées par le cabinet n'ont pas d'écriture de liquidation dans la comptabilité de la société, et bloquent sa clôture.

**QE17 : la copie au rattachement d'une déclaration qui n'ouvre qu'une sélection d'établissements.**

Le sens appliqué restreint la phrase actuelle de `cabinets.md` (« une copie de tout le travail … »). Fichier visé : `cabinets.md`, paragraphe du rattachement ; la même phrase va dans `isolation-et-lectures.md`, à la lecture de la copie. Texte prêt, si l'éditeur accepte :

> Quand la déclaration n'ouvre qu'une sélection d'établissements, la copie ne prend que les écritures, les lettrages dont toutes les lignes sont copiées, les immobilisations et les charges de ces établissements et de la société sans établissement, jamais une écriture de la société qui cite un autre établissement ; les comptes annuels, la liasse et les FEC archivés ne se copient que quand la déclaration couvre tous les établissements de la société.

**QE25.** Si l'éditeur répond à QE25 comme proposé, il faudrait aussi une phrase dans `charges-et-tva.md`, section « Société suspendue, résiliée, révoquée ou close » :

> Après la levée d'une suspension, le propriétaire note les CA3 que la société a déposées hors de PILIQI pendant la suspension ; une société résiliée, révoquée ou close ne clôture plus d'exercice dans PILIQI.

---

## 4. Les questions à l'éditeur qui restent

Elles sont toutes dans la partie 5 du plan (lignes 3804 à 3812), chacune avec sa proposition, appliquée en attendant et marquée « en attente ».

- **QE17 (Q1).** Quand une société n'ouvre à son cabinet que certains de ses établissements, faut-il lui copier toute la comptabilité, ou seulement celle de ces établissements ?
  - Proposition, appliquée : seulement ces établissements et la société elle-même.
  - Jamais un FEC, des comptes annuels ou une liasse qui montrent un autre établissement.
- **QE18 (Q2).** Où garder la CA3 que le cabinet dépose pour la société, pour que la comptabilité de la société l'enregistre ?
  - Proposition : sa copie dans la société au dépôt (voir la partie 3).
  - D'ici là, ces périodes bloquent la clôture.
- **QE19 (Q3).** Un cabinet suspendu laisse un exercice « tenu par mon cabinet » sans personne pour le tenir.
  - Proposition : une alerte dans l'« À faire » du propriétaire, qui lui propose de reprendre la tenue, sans reprise automatique.
- **QE20 (Q4).** Le propriétaire peut-il reprendre la tenue d'un exercice sans rien retirer à son cabinet (qui garde la paie, par exemple) ?
  - Proposition : un geste « Reprendre cet exercice dans PILIQI ».
  - À trancher, car la règle ne prévoit que deux causes de reprise.
- **QE21 (Q5).** Comment saisir les stocks qui ne sont pas des marchandises (matières premières, en-cours, produits finis) ?
  - Proposition, appliquée : une ligne saisie à la main avec son état d'inventaire en pièce.
  - Seules les marchandises (`37`) se proposent d'elles-mêmes.
- **QE22 (Q6).** Une provision ramenée à zéro doit-elle encore revenir l'année suivante ?
  - Proposition, appliquée : non.
- **QE23 (Q7).** Annuler une ligne de stock annule-t-il tout le stock de l'exercice ?
  - Proposition, appliquée : oui. Toutes les lignes s'annulent ensemble, puis PILIQI les repropose.
- **QE24 (Q8).** Le cabinet doit-il utiliser les mêmes codes de clients et de fournisseurs que PILIQI, pour que l'exercice suivant s'ouvre sans rapprochement ?
  - Proposition : oui, mais non appliquée, car LP-39 ne change qu'avec la réponse.
  - D'ici là, les soldes repris se rapprochent comme ceux d'une balance.
- **QE25 (nouvelle).** Une société suspendue ne peut plus noter de CA3, même ancienne, mais une période sans CA3 bloque la clôture. Un exercice qui couvre une suspension ne se fermerait donc jamais.
  - Proposition : après la levée de la suspension, le propriétaire note les CA3 déposées hors de PILIQI pendant ce temps.
  - Une société résiliée ne clôture plus dans PILIQI.

Les points de droit P1 à P6 et les autres questions comptables restent dans CS1 (`cahier/4`), pour un professionnel (voir la fin de la partie 1).

---

## 5. Les sorties des contrôles

Tous lancés depuis `maquette-et-cahier/`, après la dernière modification.

| Contrôle | Code de retour | Sortie |
|---|---|---|
| `python3 -B maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js` | 0 | « 254 tables lues, 238 hors partie 18, 231 générées (6 techniques de la partie 17 écartées … ; 1 supprimée écartée : controles_livre_cabinet) » ; `schema.js` de 538 917 octets |
| `python3 -B maquette/demo/build.py` (C0 à C18) | 0 | `piliqi-demo.html`, 3 465 442 octets |
| `python3 -B maquette/demo/build.py --publique` | 0 | `piliqi-demo-publique.html`, 3 465 441 octets |
| `python3 -B maquette/outils/verifier.py` | 0 | 28 lignes, toutes des notes : C8 (clés de S pas encore migrées), C11 (règles de la branche anciennes), C16 (fichiers de modules pas encore écrits). Aucune erreur. |
| `node --test 'maquette/tests/base/*.test.js'` | 0 | 2 844 tests, 2 844 réussis, 0 échec, 0 annulé, 0 sauté |

Ces sorties sont celles du dernier passage, fait après la dernière modification (le déclencheur `charges_societe_active` et la copie LP-66 dans les lots de `cahier/5`). Le `stash@{0}` de la copie est toujours là.

---

## 6. QE18 et QE25 tranchés

Le coordinateur a tranché les deux questions (commit `99068fcb` du dépôt principal : `charges-et-tva.md` et `cabinets.md`). Je les ai appliquées dans la même copie, sans commit ni push. `CLAUDE.md`, `.claude/` et le `stash@{0}` n'ont pas été touchés : le stash est toujours là. Aucun test PHP n'a été lancé.

Les numéros de ligne sont ceux des fichiers tels qu'ils sont maintenant. Le point de départ est le commit `bcf58751` (parties 1 à 5).

### 6.1 Ce que cette partie remplace dans les parties 1 à 5

- Partie 1, B1 : les marques « en attente » de QE18 sont retirées. La CA3 du cabinet lié a maintenant sa copie dans `ca3_societe`, et ces périodes ne bloquent plus la clôture.
- Partie 2, ligne « Société suspendue ou résiliée » : « Nouveau crédit de départ à la levée » ne vaut plus. Après la levée, la société note les CA3 qu'elle a déposées pendant la suspension (6.3).
- Partie 2, paragraphe « Une limite reste » : la limite est levée par QE25.
- Partie 3 : les phrases proposées pour QE18 et QE25 sont remplacées par le texte du coordinateur. La copie se fait à l'accusé de la DGFiP, pas au dépôt.
- Partie 4 : QE18 et QE25 ne sont plus des questions. Restent QE17 et QE19 à QE24.
- Partie 5 : les sorties des contrôles sont remplacées par celles du 6.9.

### 6.2 QE18 : la copie de la CA3 du cabinet lié

La règle : à l'accusé de la DGFiP, PILIQI copie dans la société la CA3 que le cabinet lié a télétransmise pour elle. La comptabilité de la société en tire l'écriture de liquidation. La copie reste à la société à la fin du lien. Ce n'est pas un geste du cabinet.

**La table `ca3_societe`** (`cahier/2-base-de-donnees/ca3_societe.md`) :

| Ligne | Ce qui change |
|---|---|
| 8, 16, 17 | « Ce qui change », source et rôle : notes et copies. La ligne 203 de `0-index.md` et la ligne 13 de `partie-10-charges-et-tva.md` sont mises à jour avec elle. |
| 31, 32 | `depose_le` : pour une copie, la date de dépôt écrite dans l'accusé, jamais l'instant où PILIQI le reçoit. `accuse_chemin` : le fichier de l'accusé, copié dans la société. |
| 35, 36 | `remplace_id` vise une ligne (note ou copie). Pour une copie qui remplace une ligne, le motif est un texte de PILIQI : « CA3 télétransmise de nouveau par le cabinet lié, accusé du JJ/MM/AAAA ». `ca3_societe_correction_motivee` ne change donc pas. |
| 37 à 39 | `saisi_par`, `saisi_par_nom` et `saisi_comme` peuvent être vides : vides pour une copie, que fait PILIQI. |
| 40 à 43 | Nouvelles colonnes : `source` (notee ou deposee_par_le_cabinet), `lien_id`, `transmission_source_id` (pour mémoire, sans clé vers la société du cabinet, comme `documents_remis.source_id`) et `accuse_le`. |
| 51 | Nouvelle unicité `ca3_societe_une_copie_par_transmission` : une transmission n'est copiée qu'une fois. |
| 56 | Nouvelle clé composée (societe_id, lien_id) → liens_cabinet (societe_id, id). |
| 66 | Nouvelle contrainte `ca3_societe_source_et_auteur`. Une note a un auteur et aucune colonne de copie. Une copie a un lien, une transmission et un instant d'accusé, et aucun auteur. `ca3_societe_auteur_connu` reste tel quel : un `saisi_comme` vide passe (logique à trois valeurs). |
| 76 | `ca3_societe_declaration_de_son_regime` vaut pour une note comme pour une copie. |
| 77 | `ca3_societe_note_valable` refuse une copie qui remplace une copie dont l'accusé est postérieur. Le dernier accusé gagne, quel que soit l'ordre d'arrivée. |
| 78 | `ca3_societe_societe_active` refuse toujours toute note. Il laisse passer une copie, quel que soit l'état de la société (6.4, point 2). |
| 79 | `ca3_societe_compte_qui_note` : pour une copie, il refuse un lien qui n'a jamais été actif. Une société qui a un cabinet lié ne note toujours pas, sauf après la levée d'une suspension (6.3). |
| 81 à 88 | Les puces de la copie : déclencheur, ce qui est copié, transaction à part, reprise sans doublon, alerte, ordre des accusés, fin du lien, et quand une note peut remplacer une copie. La puce « attend la réponse de l'éditeur (QE18) » est retirée. |
| 82 | L'écriture de liquidation de chaque ligne est générée dans un exercice que tient la société (tenue piliqi, ou exercice repris). Jamais dans un exercice en tenue cabinet_lie non repris : le FEC remis par le cabinet y porte déjà la liquidation. |
| 90 | Chaque copie s'inscrit au journal d'audit de la société au nom de PILIQI. LP-64 lit les notes et les copies. |
| 101, 102 | Contrôle de la nuit : le lien de la copie est de la même société. |
| 108, 109 | Contrôle de la nuit : aucune copie ne remplace une copie dont l'accusé est postérieur. |

Ce que fait la tâche (`declaration.accuse_recu`, origine `systeme`) :
- Elle copie seulement à l'accusé d'acceptation. Une transmission envoyee, deposee ou rejetee ne copie rien.
- Correspondance des données : 3310-CA3 donne ca3, 3517-AGR-SD donne ca12a, 3517-S donne ca12 ou ca12e selon la période. La ligne 27 et la TVA nette due viennent des cases 27 et 28 de `valeurs_declaration`. Les acomptes imputés d'une déclaration annuelle viennent de leurs cases, relues dans la notice au lot L60.
- Elle travaille dans sa propre transaction, après celle qui enregistre l'accusé dans le cabinet :
  - elle lit la transmission, sa déclaration et ses cases dans la société du cabinet, filtrées par cette société et par l'identifiant de la transmission ;
  - elle écrit dans la société cliente du lien du dossier, filtrée par elle.
- Elle se rejoue sans doublon. Un conflit d'unicité sur la même période se rejoue en relisant la période.
- Un accusé antérieur à celui de la dernière copie de la période n'est pas copié. La tâche finit alors sans alerte.
- Tout autre refus de la base lève une alerte dans l'« À faire » du propriétaire de la société et du chef de mission du dossier.

**Le plan** (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`) :

| Ligne | Ce qui change |
|---|---|
| 383 | LP-64 lit les notes et les copies. Une copie montre « déposée par le cabinet lié » et l'instant de l'accusé, jamais le nom d'un compte du cabinet. |
| 418 | LP-66 ne copie que les notes (`source` notee), jamais la copie de la CA3 d'un cabinet lié (6.4, point 5). |
| 1996, 1999 | Module 10 : nouveaux nombres de `ca3_societe` (5 unicités, 4 clés, 9 contrôles, 7 déclencheurs dont 4 nommés). Le nettoyage cite les colonnes de la copie, mises en service au module 17. |
| 2247 | Reprise d'un exercice : les CA3 du cabinet ont déjà leur copie, et leur écriture se génère avec l'exercice repris. La marque QE18 et « le propriétaire note chacune après la fin du lien » sont retirées. |
| 2313 | Écriture `TV` : sa source est la note ou la copie, générée seulement dans un exercice que tient la société. « Pas d'écriture tant que l'éditeur n'a pas répondu à QE18 » est retiré. Une CA3 notée ou copiée au-delà de la borne ne génère pas d'écriture. |
| 2437 | Test du module 11 retourné : une période déposée par le cabinet a sa copie et son écriture, et ne bloque plus la clôture. |
| 2443 | QE18 et QE25 retirées des questions du module 11. |
| 2900 | Module 17, copie au rattachement : seulement les notes, jamais une copie. |
| 2972, 2973 | Module 17, gestes : `declaration.transmettre` est refusé dès la suspension de la société cliente. Nouvelle tâche `declaration.accuse_recu`, qui fait la copie. |
| 3007, 3010 | Module 17 : tests de la copie et test en navigateur (6.5). |
| 3790, 3818 | Partie 5 : en-tête réécrit, ligne QE18 retirée (elle était à l'ancienne ligne 3805), QE18 ajoutée aux « Questions retirées ». |

**`cahier/5-plan-de-construction.md`** :

| Ligne | Ce qui change |
|---|---|
| 1526 | L35 : « (QE18) » et « la chaîne repart d'un nouveau crédit de départ » sont retirés. La copie se fait en L60, la note après la levée en L83. |
| 1587 | L37 : l'écriture se lit de la ligne (note ou copie). La marque « Attend le choix de l'éditeur : la CA3 déposée par le cabinet lié (QE18) », à l'ancienne ligne 1593, est retirée. |
| 2127 | L60, part de la société : colonnes, branches des déclencheurs, tâche `declaration.accuse_recu` et ses tests. La copie au rattachement exclut la copie d'un cabinet lié précédent. |
| 2172 | L64 : « (QE18, QE25) » est retiré. Une période sans note ni copie bloque toujours la clôture. |

### 6.3 QE25 : les CA3 notées après la levée d'une suspension

La règle :
- si la suspension est levée, PILIQI reprend au mois en cours ;
- la société note, comme une CA3 notée et même avec un cabinet lié, chaque CA3 qu'elle a déposée hors de PILIQI pendant la suspension ;
- la dernière CA3 notée ancre la chaîne du crédit ;
- tant que ces CA3 ne sont pas notées, la TVA de la reprise est une estimation sans crédit reporté, et l'exercice qui couvre la suspension ne se clôture pas ;
- une société résiliée, révoquée ou close ne clôture plus d'exercice dans PILIQI.

**Pourquoi une table nouvelle, `suspensions_societe`.** Pour savoir quelles CA3 sont « déposées pendant la suspension », il faut les dates de la suspension et de sa levée. Aucune table ne les garde :
- `societes.statut` change en place ;
- `periodes_abonnement` aussi : son `suspendu_le` n'a pas de date de levée et n'a pas d'historique.

J'ai donc ajouté une table, en ajout seul hors la pose unique de la levée. C'est un ajout de structure de ma part, à valider avec la partie 1 de `cahier/2`.

| Fichier, ligne | Ce qui change |
|---|---|
| `cahier/2-base-de-donnees/suspensions_societe.md` (nouveau, 60 lignes) | Partie 1, niveau société (`BelongsToSociete`), lot L83. Colonnes `motif`, `suspendue_le`, `levee_le`. Unicités (uuid), (societe_id, id) et une seule suspension ouverte par société. Clé `societe_id → societes`. Contraintes `suspensions_societe_motif_connu` et `suspensions_societe_levee_apres_la_suspension`. Déclencheurs `sans_suppression` et le déclencheur nommé `suspensions_societe_seule_la_levee`, comme `documents_remis_seule_la_lecture` : il fige le motif et l'instant de suspension et ne permet la levée qu'une fois, la société redevenue active. Une résiliation, une révocation ou une fermeture ne lèvent pas la suspension. Contrôle de la nuit : une société suspendue a sa suspension ouverte, une société active n'en a aucune. |
| `0-index.md`, lignes 11, 13, 89 | Ligne de la table ; 255 lignes, 148 nouvelles ; le script lit 255 tables, 239 hors de la partie 18, et en génère 232. |
| `partie-01-socle.md`, ligne 27 | Ligne de la table. |
| `0-controle-verifier-isolation.md`, lignes 239, 314 | `suspensions_societe` SOCIETE 3 ; ajoutée aux « Chaînes ». |
| `maquette/outils/verifier.py`, ligne 34 | `TABLES_ATTENDUES` = 232. |
| `ca3_societe.md`, lignes 79 et 89 | Branche de la levée de `ca3_societe_compte_qui_note` (6.4, point 1). Pendant la suspension, toute note reste refusée par `ca3_societe_societe_active`, ligne 78. |
| `exercices_comptables.md`, ligne 80 | `exercices_comptables_cloture_dans_l_ordre` refuse toute étape d'une société suspendue, résiliée, révoquée ou close. |
| Plan, ligne 2071 | `ca3.noter` après la levée, avec les bornes. La chaîne ne se calcule jamais à travers la suspension. « Après la levée … nouveau crédit de départ (`credit_tva.declarer`) » et « QE25 (partie 5) » sont retirés. |
| Plan, ligne 2116 | Tests de la note après la levée (6.5). |
| Plan, ligne 2366 | Clôture : chaque période a sa CA3 déposée ou notée, celles de la suspension comprises. Aucune étape pour une société suspendue, résiliée, révoquée ou close. |
| Plan, ligne 2437 | Tests de la clôture (6.5). |
| Plan, lignes 3527 à 3588 | Module 24 : 7 tables ; `suspensions_societe` ; « 19 unicités, 15 clés, 27 contrôles, 25 déclencheurs, dont 7 nommés » ; nettoyage ; déclencheurs nommés ; gestes de suspension et de levée ; tests ; `cahier/6` et `cahier/5` à 7 tables. |
| Plan, lignes 3790, 3818 | Ligne QE25 retirée (elle était à l'ancienne ligne 3812) ; QE25 ajoutée aux « Questions retirées ». Le module 10 n'a plus de question : « Aucune pour les modules 1 à 10 ». |
| Plan, lignes 3892, 3906, 3909, 3911 | § 6.1 (6.7). |
| `cahier/5`, lignes 316, 320 | 255 lignes, 148 nouvelles ; la partie 1 passe à 25 tables, `suspensions_societe` en L83. |
| `cahier/5`, ligne 2172 | L64 : refus en base de la clôture d'une société suspendue, résiliée, révoquée ou close ; tests. |
| `cahier/5`, lignes 2481, 2490, 2496, 2497 | L83 : entrée, ce que le lot écrit, tests, vérification de l'isolation. |
| Plan, ligne 3638 ; `cahier/5`, L84, ligne 2515 | Module 25 : `editeur.suspendre_societe` ouvre la ligne de `suspensions_societe` (motif editeur), et `editeur.lever_suspension` la lève, dans la transaction du geste. Test en L84. |

Le crédit de départ n'est plus la voie de la reprise. Il était dit en deux endroits, tous deux retirés : plan, ligne 2071, et `cahier/5`, ligne 1526. Le texte du module 24 (plan, ligne 3562) le dit maintenant.

### 6.4 Choix à confirmer par le coordinateur

1. **Quelles CA3 se notent avec un cabinet lié après la levée.** La règle dit « déposée hors de PILIQI pendant la suspension » ; ta consigne dit « pour les périodes de la suspension seulement ». Chacune, prise seule, laisse une période qu'on ne peut jamais déclarer. Exemple : suspension du 15/03 au 20/05, au mensuel.
   - La CA3 de février est déposée hors de PILIQI le 19/03. Février finit avant la suspension : un test sur la période la refuse.
   - La CA3 d'avril, période entière de la suspension, est déposée le 25/05, après la levée. Un test sur la date de dépôt la refuse, et PILIQI, qui reprend au mois en cours, ne la prépare pas.
   - Dans les deux cas, l'exercice ne se clôturerait jamais.
   - J'ai donc permis la note quand l'une ou l'autre condition est vraie :
     - la date de dépôt tombe entre le jour de la suspension et le jour de la levée, bornes comprises ;
     - ou la période finit entre le jour de la suspension et la veille de la levée, bornes comprises.
   - La période de la reprise (mai, ici) reste au cabinet, qui la télétransmet.
   - La règle reste dans `ca3_societe_compte_qui_note`, sans colonne de plus.
2. **Une copie passe quel que soit l'état de la société.**
   - La télétransmission est refusée dès la suspension, mais l'accusé d'une CA3 télétransmise juste avant peut arriver après.
   - Si la copie était refusée, cette période ne serait jamais déclarée : déposée dans PILIQI avant la suspension, elle n'entre pas dans les CA3 à noter après la levée.
   - La règle ne range pas la copie parmi les gestes interdits (préparer, accepter, télétransmettre, noter).
3. **Copie et note sur la même période.**
   - Une copie remplace la dernière ligne de sa période, note ou copie.
   - Une note ne remplace une copie que dans une société qui n'a plus de cabinet lié.
   - Avec un cabinet lié, même après la levée, une période qui a une copie ne se note pas.
4. **Deux accusés de la même période.** La copie du dernier accusé gagne, dans les deux ordres d'arrivée. Un accusé plus ancien qui arrive après n'est pas copié, sans alerte. La base le garantit aussi.
5. **LP-66 ne copie pas, dans le dossier d'un nouveau cabinet, la copie de la CA3 d'un cabinet lié précédent.**
   - Ce n'est pas le travail de l'expert-comptable déclaré, et c'est le sens le plus sûr pour l'isolation.
   - Le nouveau dossier a quand même les notes et les crédits de départ.
6. **Une société suspendue ne clôture pas non plus.** Elle est en lecture seule jusqu'à la levée, comme le dit le module 24. Le refus en base couvre donc suspendue, résiliée, révoquée et close.
7. **Un point à surveiller, sans changement de ma part.** Une copie dont l'écart avec `TvaDeLaPeriode` dépasse la borne se traite comme une note : aucune écriture, une alerte, la clôture bloquée. Avec un cabinet lié, la société ne peut pas la corriger par une note. Seule une nouvelle télétransmission du cabinet, ou une note après la fin du lien, lève le blocage. Ce cas peut arriver quand le cabinet déclare des ventes faites hors de PILIQI.

### 6.5 Tests écrits

**QE18**, plan, module 17, ligne 3007, et `cahier/5`, L60, ligne 2127 :
- **la copie à l'accusé** :
  - une CA3 acceptée est copiée avec son formulaire, sa période, sa ligne 27, sa TVA nette due, la date de dépôt de l'accusé et le fichier de l'accusé ;
  - une CA12A est copiée avec ses acomptes imputés ;
  - la copie déclare la période et ancre la chaîne du crédit ;
  - son écriture est générée en tenue piliqi, aucune en tenue cabinet_lie non reprise, puis générée à la reprise ;
  - une copie au-delà de la borne ne génère aucune écriture, lève l'alerte et bloque la clôture ;
- **rien sans accusé** : envoyee, deposee et rejetee ne copient rien, et la période reste sans CA3 ;
- **refusés en base** :
  - une copie sans lien, sans transmission ou sans instant d'accusé ;
  - une copie avec un auteur, une note sans auteur ;
  - une copie d'un lien jamais actif ;
  - une note d'une période copiée tant que le lien est actif ;
  - une copie qui remplacerait une copie d'accusé postérieur ;
- **isolation** :
  - la copie ne s'écrit que dans la société cliente du lien, jamais dans le cabinet ni dans une autre société ;
  - une copie qui citerait le lien d'une autre société est refusée par la clé composée ;
  - LP-64 la lit par qui voit la TVA, jamais un administrateur sans la TVA ni un compte du cabinet depuis l'espace de la société ;
  - LP-66 ne la recopie pas ;
- **état de la société** : un accusé reçu après la suspension est copié ; une télétransmission après la suspension est refusée ;
- **fin du lien** : la copie reste et LP-64 la lit ; une note qui la corrige, avec un motif, est permise ;
- **même accusé reçu deux fois** : une seule copie ;
- **concurrence** (groupe `concurrence`) : deux accusés de la même période (10/06 et 12/06) traités ensemble, puis dans un ordre, puis dans l'autre. À la fin, la copie du 12/06 est la dernière ligne de la période, sans alerte ;
- **navigateur** : la CA3 télétransmise, son accusé, puis sa copie sur la page TVA, marquée « déposée par le cabinet lié » ;
- **module 11** (plan, ligne 2437) : la période déposée par le cabinet ne bloque plus la clôture.

**QE25**, plan, module 10, ligne 2116 ; module 24, ligne 3582 ; `cahier/5`, L83, ligne 2496 :
- **la note après la levée**, société au mensuel avec un cabinet lié, suspendue le 15/03 et réactivée le 20/05 :
  - toute note est refusée avant la levée, même pour janvier ;
  - par la date de dépôt : la CA3 de février déposée le 14/03 est refusée, le 15/03 et le 20/05 permises, le 21/05 refusée ;
  - par la période : la CA3 d'avril déposée le 25/05 est permise ;
  - borne basse de la période : suspendue le 31/03, mars déposé après la levée est permis ; suspendue le 01/04, il est refusé ;
  - borne haute de la période : réactivée le 01/05, avril est permis ; réactivée le 30/04, il est refusé ;
  - une période qui a une copie du cabinet : note refusée ;
  - une société sans cabinet lié note toute période ;
  - une société suspendue puis résiliée : aucune note ;
- **isolation** : la suspension levée d'une autre société n'ouvre aucune note ;
- **chaîne du crédit** :
  - février noté avec 500 € de ligne 27, mars et avril non notés : la TVA de mai est une estimation sans crédit reporté ;
  - avril noté avec 1 200 € : mai reporte 1 200 € ;
- **concurrence** : deux notes de la même période lancées ensemble, une seule passe ;
- **`suspensions_societe`** :
  - la suspension s'ouvre au geste qui suspend ;
  - une seconde suspension ouverte est refusée, une suspension d'une société non suspendue aussi ;
  - la levée est posée par la réactivation ; une levée avant que la société soit active est refusée ;
  - une levée, un motif ou un instant changé est refusé, une ligne effacée aussi, une levée qui n'est pas après la suspension aussi ;
  - la suspension d'une société résiliée reste ouverte ;
  - le contrôle de la nuit relève une société suspendue sans suspension ouverte et une société active avec une suspension ouverte ;
  - deux suspensions lancées ensemble : une seule s'ouvre ;
- **la clôture** (plan, ligne 2437 ; `cahier/5`, L64, ligne 2172) :
  - un exercice qui couvre une suspension levée est refusé tant qu'une période de la suspension n'a pas de CA3, puis permis après sa note ;
  - une société résiliée, révoquée, close, puis suspendue : chaque étape est refusée en base, tout le reste levé ;
  - la même société réactivée : la clôture est permise.

### 6.6 Corrigé en chemin

- **`0-controle-verifier-isolation.md`, ligne 108** : `charges` passe de 6 à 7 déclencheurs. C'est une correction de mon propre commit `bcf58751` : j'y avais ajouté `charges_societe_active` sans mettre ce compte à jour. Ce n'est pas lié à QE18 ni à QE25.
- **Personne ne suspend une société avant L83.** J'ai vérifié que les commandes `editeur:*` gardées par L01, L09, L26 et L46 n'écrivent jamais `societes.statut` à « suspendue » :
  - `cahier/8-reprise-du-code-existant/0-liste-de-reference.txt`, lignes 11 à 27 ;
  - le code actuel, `app/Console/Commands/Editeur/` ; `StatutSociete::Suspendue` n'y est que lu.
  - La suspension n'existe donc qu'à partir de L83 (abonnement) et de L84 (éditeur). `suspensions_societe` naît en L83, et aucune société déjà suspendue n'est à reprendre dans la table.
- **Plan, module 24, ligne 3535** : le texte disait « 21 déclencheurs, dont 5 nommés », alors que `cahier/2` et le § 6.1 en comptaient déjà 22 (6). Le sixième, `lignes_facture_editeur_taux_du_territoire_du_siege`, manquait à la liste des déclencheurs nommés à écrire (ligne 3542). Avec `suspensions_societe`, le compte est maintenant 25 (7).

### 6.7 Nombres recomptés

`scripts4/compte4.py`, par rapport à `bcf58751` (unicités, clés, contrôles, déclencheurs, nommés) :
- `ca3_societe` : (4, 3, 8, 7, 4) devient (5, 4, 9, 7, 4) ;
- `suspensions_societe` : nouvelle, (3, 1, 2, 3, 1).

Le § 6.1 du plan est recalculé par script sur ses 26 lignes :

| Ligne | Avant | Maintenant |
|---|---|---|
| Module 10 | 10, 25, 28, 37, 29 (17) | 10, 26, 29, 38, 29 (17) |
| Module 24 | 6, 16, 14, 25, 22 (6) | 7, 19, 15, 27, 25 (7) |
| Total | 231, 410, 779, 336, 481 (189) | 232, 414, 781, 339, 484 (190) |

La phrase qui suit le tableau dit 232 tables et 2 018 règles.

Trouvé, hors du travail demandé, non corrigé : le plan dit que ces nombres sont calculés sur `cahier/2`. Or un recomptage direct des 232 tables générées donne 417 unicités, 772 clés, 359 contrôles et 506 déclencheurs (209 nommés). Le § 6.1 donne 414, 781, 339 et 484 (190). L'écart existait déjà avant ce travail (413, 770, 356 et 503 (208) contre 410, 779, 336 et 481 (189)). Mes ajouts font bouger les deux côtés des mêmes nombres. « Recalculé » veut donc dire ici : les sommes des lignes du § 6.1, pas un accord avec `cahier/2`.

### 6.8 Proposé au coordinateur : `isolation-et-lectures.md`

Je ne touche pas à `.claude/`. Deux lignes y manquent pour la copie.

- **Ligne 65**, à remplacer :
  > les CA3 de la société, notées par elle ou copiées à l'accusé de la CA3 que le cabinet lié a télétransmise pour elle, données de la société, lues dans son espace par qui y voit sa TVA (voir « Charges et TVA ») ;
- **Sous « Liens entre cabinets et sociétés »**, à ajouter :
  > à l'accusé de la DGFiP d'une CA3 que le cabinet lié a télétransmise pour un client, la transmission, sa déclaration et ses cases (période, ligne 27, TVA nette due, acomptes imputés, date de dépôt, accusé), lues dans le cabinet, filtrées par lui et par la transmission, et copiées dans la société cliente du lien, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet ;

`suspensions_societe` ne se lit que dans sa société : rien à ajouter pour elle.

### 6.9 Sorties des contrôles

Tous lancés depuis `maquette-et-cahier/`, après la dernière modification. Journaux complets dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/qe-controles/`.

| Contrôle | Code de retour | Sortie |
|---|---|---|
| `python3 -B maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js` | 0 | « 255 tables lues, 239 hors partie 18, 232 générées (6 techniques de la partie 17 écartées … ; 1 supprimée écartée : controles_livre_cabinet) » ; `schema.js` de 541 565 octets |
| `python3 -B maquette/demo/build.py` | 0 | `piliqi-demo.html`, 3 468 090 octets |
| `python3 -B maquette/demo/build.py --publique` | 0 | `piliqi-demo-publique.html`, 3 468 089 octets |
| `python3 -B maquette/outils/verifier.py` | 0 | 28 lignes, toutes des notes (C8 : 1, C11 : 1, C16 : 26), aucune erreur |
| `node --test 'maquette/tests/base/*.test.js'` | 0 | 2 844 tests, 2 844 réussis, 0 échec, 0 annulé, 0 sauté |

Fichiers changés depuis `bcf58751` :
- le plan ;
- `cahier/5-plan-de-construction.md` ;
- dans `cahier/2` :
  - `ca3_societe.md` ;
  - `suspensions_societe.md` (nouveau) ;
  - `0-index.md` ;
  - `0-controle-verifier-isolation.md` ;
  - `partie-01-socle.md` ;
  - `partie-10-charges-et-tva.md` ;
  - `exercices_comptables.md` ;
- `maquette/outils/verifier.py` ;
- trois fichiers régénérés : `schema.js`, `piliqi-demo.html` et `piliqi-demo-publique.html`.

---

## 7. LP-67 et la mise à jour de `rp6.md`

Le coordinateur a écrit les règles d'isolation (commit `a6594f62` du dépôt principal) et accepté le choix 1 de QE25. J'ai travaillé dans la même copie, sans commit ni push. `CLAUDE.md`, `.claude/` et le `stash@{0}` n'ont pas été touchés : le stash est toujours là (`stash@{0}: On travail-modules-etapes: travail-modules-etapes`). Aucun test PHP n'a été lancé.

Les numéros de ligne de cette partie sont ceux des fichiers tels qu'ils sont maintenant.

### 7.1 Ce qui change dans les parties 1 à 6

- **Numéros de ligne du plan.** Deux lignes sont ajoutées au plan : la ligne LP-67 de la table 1.7 (ligne 419) et la puce LP-67 des lectures permises du module 17 (ligne 2967). Un numéro du plan cité dans la partie 6 :
  - jusqu'à 418, ne change pas ;
  - de 419 à 2965, augmente de 1 (par exemple, les gestes `ca3.noter` et `ca3.corriger` passent de 2071 à 2072, leurs tests de 2116 à 2117) ;
  - à partir de 2966, augmente de 2 (par exemple, `declaration.accuse_recu` passe de 2973 à 2975, les tests de la copie de 3007 à 3009).
- **Nombre de lectures permises.** La partie 1 (« Ce que j'ai trouvé et corrigé en chemin ») dit « Le nombre de lectures permises ne change pas : 66 ». C'est maintenant 67, avec LP-67.
- **Choix 1 de 6.4 : accepté.** `charges-et-tva.md` dit maintenant « chaque CA3 qu'elle a déposée hors de PILIQI pendant la suspension, ou pour une période finie pendant elle ». Le plan, `cahier/5` et `cahier/2` disent la même chose (7.4). Il n'est plus à confirmer.
- **6.8 : écrit.** Le coordinateur a remplacé la ligne 65 de `isolation-et-lectures.md` et ajouté la nouvelle lecture sous « Liens entre cabinets et sociétés » (commit `a6594f62`) ; il a aussi complété LP-37. Plus rien n'attend le coordinateur dans cette règle, hors la phrase de QE17, qui attend l'éditeur (partie 3).

### 7.2 LP-67 dans le plan, `cahier/5` et `cahier/2`

La nouvelle entrée de la règle est la 67e entrée feuille, rangée juste après la copie au rattachement (LP-66). Elle prend le numéro LP-67, puisque le numéro d'une entrée ne change jamais.

Plan :
- ligne 419, la ligne LP-67 de la table 1.7, entre LP-66 et LP-56 :
  > | LP-67 | `LP.ca3DuCabinetACopier()` | À l'accusé de la DGFiP d'une CA3 que le cabinet lié a télétransmise pour un client, par la tâche `declaration.accuse_recu` (origine systeme, lot L60), jamais par un geste du cabinet : la transmission (`transmissions_edi`), sa déclaration (`declarations_fiscales`) et ses cases (`valeurs_declaration` : période, ligne 27, TVA nette due, acomptes imputés, date de dépôt, accusé), lues dans le cabinet, filtrées par lui et par la transmission, et copiées dans la société cliente du lien (`ca3_societe`, `source` deposee_par_le_cabinet), depuis son contexte. | 17 |
- ligne 399, LP-37 : « , dont les dates et la tenue de chaque exercice qu'il lui confie » ajouté après « les autorisations qu'il accorde au cabinet », comme dans la règle ;
- ligne 2229 (module 11, « Tenue par mon cabinet ») : « phrase de la règle à compléter par le coordinateur » devient « phrase de la règle complétée par le coordinateur le 09/12/2026 », avec la phrase ;
- ligne 68 (fichiers) : « LP-01 à LP-67 » ;
- ligne 355 (numérotation) : LP-67 est l'entrée ajoutée le 09/12/2026 juste après LP-66, rangée entre LP-66 et LP-56 ;
- ligne 2967 (module 17, lectures permises) : une puce LP-67 ;
- renvois depuis chaque endroit qui décrit la copie à l'accusé :
  - ligne 2975, geste `declaration.accuse_recu` : « la tâche lit, par LP-67 seule, la société du cabinet… » ;
  - ligne 3009, tests du module 17 : « (LP-67 ; QE18 tranchée ; L60) », et un test d'isolation de LP-67 : elle ne rend que la période, la ligne 27, la TVA nette due, les acomptes imputés, la date de dépôt et l'accusé de la transmission traitée, filtrés par le cabinet qui l'a envoyée et par elle, jamais une transmission d'un autre cabinet ni d'un autre dossier, et aucun geste du cabinet ne l'appelle : appelée hors de la tâche `declaration.accuse_recu` (origine systeme), elle lève `Introuvable` ;
  - ligne 383 (LP-64), ligne 2248 (reprise, déclarations de TVA) et ligne 2314 (inventaire des écritures, journal `TV`) : « LP-67 » ajouté là où elles citent la copie ;
- § 6.5, ligne 4017 : « 67 lectures, LP-01 à LP-67 » ; ligne 4034 : `| 17 | 2 | LP-41, LP-67 |`.

`cahier/5`, L60, ligne 2127 :
- la tâche « lit, par LP-67 seule (`isolation-et-lectures.md`, « Liens entre cabinets et sociétés »), la transmission… » ;
- le même test d'isolation de LP-67 dans la liste des tests.

`cahier/2/ca3_societe.md`, ligne 83 : la tâche copie la CA3 « par LP-67 (`isolation-et-lectures.md`, « Liens entre cabinets et sociétés ») ».

La fonction `LP.ca3DuCabinetACopier()` n'est pas écrite : elle est du module 17, pas encore livré (`MODULE_ATTEINT = 1`), et C10 ne la demande pas encore.

### 7.3 `verifier.py` et son test

- `maquette/outils/verifier.py`, ligne 40 : `LECTURES_PERMISES_DE_LA_REGLE = 67`.
- `maquette/tests/base/verifier.test.js`, test de C10 (ligne 178), messages attendus :
  - ligne 211, une ligne de la table en moins : « a 66 lignes ; la règle isolation-et-lectures.md en a 67 » ;
  - ligne 214, compte faux : « a 67 lignes ; la règle isolation-et-lectures.md en a 66 » ;
  - ligne 215, compte faux : « (verifier.py en attend 66) ».

### 7.4 QE25 : la phrase de la règle partout

La note après la levée dit maintenant, à chaque endroit, « déposée hors de PILIQI pendant la suspension, ou pour une période finie pendant elle » :
- plan, ligne 2072 (module 10, gestes `ca3.noter` et `ca3.corriger`), avant la définition exacte, qui ne change pas : une date de dépôt entre le jour de la suspension et le jour de la levée, ou une période qui finit entre le jour de la suspension et la veille de la levée, bornes comprises ;
- plan, ligne 3564 (module 25, suspension et résiliation) ;
- plan, ligne 3820 (partie 5, questions retirées, QE25) ;
- `cahier/5`, L83, ligne 2490 ;
- `cahier/2/ca3_societe.md`, ligne 79 (phrase de `ca3_societe_compte_qui_note`) et ligne 89 ;
- `cahier/2/suspensions_societe.md`, ligne 46.

Les tests (plan, ligne 2117) couvraient déjà les deux conditions et ne changent pas.

### 7.5 `rp6.md`

Fichier : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/rp6.md`. La version de la seconde correction est gardée dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/rp6.seconde-correction.md`.

Il dit maintenant ce que dit le plan (module 11, seconde partie), dans la même forme : des puces courtes de règle, et chaque proposition en attente de l'éditeur dans la partie « À écrire après la réponse de l'éditeur ».

Ce qui est ajouté ou changé dans le texte de règle :
- **Comptes du PCG 2026** : la version consolidée au 1er janvier 2026 ; jamais un compte absent du PCG 2026 (ni `4287`, `4387`, `4486`, `4487`, `4687`) ; les comptes de chaque type d'inventaire, ceux du PCG 2026 ; les subdivisions `4672`, `4673` et `4681` ; les comptes des achats (`608`, `447`, `656` et `756`).
- **Stocks** : la ligne `37` proposée pour chaque établissement qui a suivi un stock, fermé ou cédé compris ; la clôture refusée tant qu'un compte de stock a un solde sans ligne validée. Les stocks `31` à `35` sont dans la partie en attente (QE21).
- **Base des charges constatées d'avance** : le hors-taxe plus la TVA non déductible, pour la facture non parvenue, l'avoir à recevoir et la charge constatée d'avance ; seule la TVA déductible en `44586`.
- **Avoirs à recevoir et à établir** (`4098`, `4198`) parmi les travaux d'inventaire et les écritures « à extourner ».
- **Clôture sans à-nouveaux** : refusée, sauf après une clôture dans PILIQI ou pour le premier exercice déclaré sans comptabilité antérieure.
- **Rapprochement d'une balance saisie** : les soldes que PILIQI propose (`411`, `4117`, `44585…`, `4191`, `401`, `530`), la validation refusée tant que l'un diffère, la différence en `471`.
- **FEC remis et reprise** : jamais de FEC remis pour un exercice repris, refusé en base ; la reprise jamais une fois le FEC remis ; depuis un FEC remis, PILIQI propose l'inverse des écritures de rattachement du dernier jour.
- **Annulation** : une écriture déjà extournée ne l'est pas une seconde fois à la clôture. L'annulation de tout le stock ensemble est dans la partie en attente (QE23).
- **Provision à zéro** : dans la partie en attente (QE22).
- **CA3 copiée à l'accusé** : la copie par PILIQI, son écriture comme une note, aucune dans un exercice tenu par le cabinet sauf après sa reprise. La reprise ne demande plus au propriétaire de noter les CA3 que le cabinet a déposées : elles sont déjà copiées.
- **CA3 notées après une suspension** : la phrase de la règle, avec « ou pour une période finie pendant elle » ; l'exercice qui couvre la suspension ne se clôture qu'ensuite.
- **Refus de clôture** d'une société suspendue, résiliée, révoquée ou close, aussi en base.
- **Stock lu par le cabinet** : sans case, à la date de clôture, sans jamais compter ni changer le stock ; aucun état du stock déposé par le propriétaire.
- En chemin, alignés sur le plan :
  - le libellé « Cession d'un bien d'investissement de la société » (M5), dans le texte et dans QE14 ;
  - « autre que ses à-nouveaux et leurs extournes » pour le passage depuis la tenue dans PILIQI ;
  - une ligne de cession ne sert qu'à une sortie, et son avoir débite `757` ;
  - la liquidation datée de son dépôt, et une déclaration qui en remplace une autre extourne l'écriture remplacée ;
  - une provision venue d'à-nouveaux extérieurs ne dépasse pas le solde de son compte dans les à-nouveaux.
- **« Autres phrases de règle » retirée** : LP-37 est écrit, et la phrase « C10 reste à 66 » était devenue fausse.

Partie « À écrire après la réponse de l'éditeur » : QE8 (« aucun autre compte », qui est sa proposition, y passe), QE14, QE15, QE16, QE19, QE20, QE21, QE22, QE23 et QE24, chacune avec sa phrase. Une ligne dit que QE17 va dans `cabinets.md` et `isolation-et-lectures.md`, pas dans ce fichier.

Taille. Sans locale UTF-8, `wc -m` compte des octets : c'est ce que disait la version précédente (« 2 649 »). Mesures du résultat, `comptabilite.md` du dépôt principal suivi d'une ligne vide et du texte entre les deux `---` (fichiers dans `qe-controles/` : `rp6-bloc.md`, `comptabilite-avec-rp6.md`) :

| Fichier | `LC_ALL=C.UTF-8 wc -m` (caractères) | `wc -m` sans locale (octets) |
|---|---|---|
| `comptabilite.md` aujourd'hui | 2 562 | 2 649 |
| texte de `rp6.md` | 17 822 | 18 483 |
| `comptabilite.md` avec ce texte | 20 385 | 21 133 |

Les deux comptes restent sous 40 000.

Trouvé, non corrigé : l'introduction de la partie 5 du plan (ligne 3792) dit que les propositions de QE17 et QE19 à QE24 sont « appliquées en attendant la réponse ». Ce n'est pas vrai pour QE24, dont la ligne dit « non appliqué », ni pour QE19 et QE20, qu'aucun texte de module ne reprend. Je n'ai pas tranché s'il faut les appliquer ; `rp6.md` dit l'état réel.

### 7.6 Sorties des contrôles

Tous lancés depuis `maquette-et-cahier/`, après la dernière modification. Journaux dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/qe-controles/` (fichiers `p7-*.log` et `lp67-essais-c10.log`).

| Contrôle | Code de retour | Sortie |
|---|---|---|
| `python3 -B maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js` | 0 | « 255 tables lues, 239 hors partie 18, 232 générées … » ; `schema.js` de 541 565 octets (seule son empreinte `version` change, à cause du texte de `ca3_societe.md` et `suspensions_societe.md`) |
| `python3 -B maquette/demo/build.py` | 1 | s'arrête sur C10 seul (« la règle isolation-et-lectures.md a maintenant 66 entrées feuilles de lectures permises (verifier.py en attend 67) ») et n'écrit rien |
| `python3 -B maquette/demo/build.py --publique` | 1 | même arrêt, sur C10 seul |
| `python3 -B maquette/outils/verifier.py` | 1 | C10 seul en échec, même message ; 28 notes, les mêmes qu'avant |
| `node --test 'maquette/tests/base/*.test.js'` | 1 | 2 844 tests, 2 843 réussis, 1 échec : le test de C10 (`verifier.test.js`, ligne 178), à sa première assertion (`telle_quelle`), pour la même cause |

**C10 est le seul échec**, comme prévu : la copie de `.claude/rules/isolation-et-lectures.md` a encore 66 entrées, celle du dépôt principal en a 67.

Preuve que tout passe avec la règle du dépôt principal, lue sans rien changer dans `.claude/` :
- `verifier.verifier()`, avec le seul chemin de `isolation-et-lectures.md` pointé sur `/home/user/piliqiediteur/.claude/rules/isolation-et-lectures.md` : code 0, aucun échec, les 28 mêmes notes (`p7-verifier-regle-principale.log`) ; la règle compte 67 entrées feuilles.
- Les deux pages, construites de la même façon par `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-lp67/construire_avec_la_regle_principale.py` (il lance `build.py` de la copie, avec ce seul chemin changé) : code 0 ; `piliqi-demo.html` de 3 468 090 octets, `piliqi-demo-publique.html` de 3 468 089 octets. Ce sont les deux pages qui sont dans la copie maintenant, avec le nouveau `schema.js`.
- Les cinq essais du test Node de C10, rejoués en Python avec cette règle par `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-lp67/essais_c10.py` : ses six assertions sont vraies (« telle quelle » sans échec ; ligne en moins, « a 66 lignes … en a 67 » ; ligne en double ; marque doublée ; compte faux, « a 67 lignes … en a 66 » et « en attend 66 ») (`lp67-essais-c10.log`).

Trouvé à la fusion, hors du travail demandé, non corrigé : C16 (le registre des règles, `cahier/7-tests-de-piliqi/registre.md`). Avec tout `.claude/rules/` et `CLAUDE.md` du dépôt principal (et non plus la seule règle d'isolation), `verifier.verifier()` ne trouve plus d'échec de C10, mais 213 échecs de C16 (`p7-verifier-regles-principales.log`) :
- 118 puces des règles du dépôt principal n'ont pas leur ligne dans le registre, dont 48 de `inscription-et-verification.md`, 10 de `paiements-et-avoirs.md`, 9 de `documents-de-vente.md`, 7 de `achats-et-stock.md` et 7 de `territoires-et-ventes-hors-de-france.md` ;
- 95 extraits du registre ne désignent plus aucune puce, la règle ayant changé.

Ce sont les règles écrites depuis la base de la copie (règles G, QE18, QE25, nouveau fichier d'inscription…). Ce travail en touche trois :
- `isolation-et-lectures.md`, ligne 65 (LP-64 réécrite) : l'extrait de la ligne 993 du registre (« les CA3 notées par la société, données de ») ne désigne plus rien, et la nouvelle puce n'a pas de ligne ; à faire : la ligne 993 avec l'extrait de la nouvelle puce, `module-10-charges-et-tva.md` ; `module-17-production-comptable-2.md`, L35 ; L60, action ;
- `isolation-et-lectures.md`, ligne 110 (LP-67) : une ligne de niveau 3 à ajouter après la ligne 1037 (copie au rattachement), `module-17-production-comptable-2.md`, L60, action ;
- `charges-et-tva.md`, lignes 42, 98, 114 et 123 (QE18 et QE25) et `cabinets.md`, ligne 18 : leurs lignes à ajouter, et les extraits des lignes 400 et 456 du registre à refaire.

Je ne l'ai pas fait : les extraits se recopient par `maquette/outils/registre_cahier7.py`, jamais à la main, depuis les règles de la copie, qui sont encore les anciennes ; changer le registre maintenant ferait échouer C16 dans la copie. C'est à faire à la fusion, une fois les règles recopiées. Les commandes du tableau ne passeront donc telles quelles qu'après la recopie des règles et la mise à jour du registre.

Fichiers changés dans cette partie :
- le plan ;
- `cahier/5-plan-de-construction.md` ;
- `cahier/2/ca3_societe.md` et `cahier/2/suspensions_societe.md` ;
- `maquette/outils/verifier.py` ;
- `maquette/tests/base/verifier.test.js` ;
- trois fichiers régénérés : `schema.js`, `piliqi-demo.html` et `piliqi-demo-publique.html` ;
- hors de la copie : `rp6.md` et ce rapport.

## 8. Quatrième contrôle : D1 à D7 et Q1 à Q5

Rapport du contrôle : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/quatrieme-controle/rapport.md`. Le coordinateur a tranché ses cinq questions et élargi la règle de Q5 (commit `41d367f7` du dépôt principal, `charges-et-tva.md`).

J'ai travaillé dans la même copie, sur `aaecdc1b`, sans commit ni push. `CLAUDE.md`, `.claude/` et `stash@{0}` n'ont pas été touchés ; le stash est toujours là (`stash@{0}: On travail-modules-etapes: travail-modules-etapes`). Aucun test PHP n'a été lancé. Les fichiers d'avant ce travail sont gardés dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/avant-qc4/`.

Les numéros de ligne de cette partie sont ceux des fichiers tels qu'ils sont maintenant.

### 8.1 Ce qui change dans les parties 1 à 7

- **Numéros de ligne du plan.** Une seule ligne est ajoutée : le cas de référence 17 quinquies (ligne 2350). Un numéro cité dans les parties 6 et 7 :
  - jusqu'à 2349, ne change pas ;
  - à partir de 2350, augmente de 1. Par exemple : la règle des à-nouveaux venus d'ailleurs passe de 2370 à 2371, la puce LP-67 du module 17 de 2967 à 2968, `declaration.accuse_recu` de 2975 à 2976, les tests de la copie de 3009 à 3010, le § 6.5 de 4017 à 4018 et de 4034 à 4035.
- **Numéros de ligne de `cahier/2/ca3_societe.md`.** Une ligne est ajoutée : la colonne `ligne_26` (ligne 28). À partir de la ligne 28, un numéro augmente de 1 : par exemple, la phrase de `ca3_societe_compte_qui_note` passe de 79 à 80, la copie par LP-67 de 83 à 84, la note après la levée de 89 à 90.
- **QE25.** La phrase du choix 1 (« pendant la suspension, ou pour une période finie pendant elle », 7.1 et 7.4) est remplacée partout par celle de Q5 (8.10). La définition exacte de 7.4 (une date de dépôt entre la suspension et la levée, ou une période qui finit pendant la suspension) ne vaut plus, et les tests de la ligne 2117 changent.
- **6.7.** Le « trouvé, non corrigé » (le § 6.1 ne suit pas `cahier/2`) est corrigé (8.5).
- **7.5.** La liste du rapprochement d'une balance (`411`, `4117`, `44585…`, `4191`, `401`, `530`) est remplacée par la liste de D1 (8.2). La taille de `rp6.md` change (8.13).

### 8.2 D1 : les comptes rapprochés après une balance (et Q4)

Le défaut : la liste des comptes que PILIQI propose et impose au centime était fermée et courte. Le `44571` d'une balance n'était donc jamais rapproché, et le test du cas du troisième contrôle (« `44571` de décembre saisi en un seul compte, refusé ») ne pouvait pas passer.

La règle dit maintenant (plan, ligne 2371) : PILIQI propose lui-même le solde de **chaque compte que ses écritures générées mouvementent, à la maille où elles le mouvementent**, calculé au premier jour depuis ses documents, ses déclarations de TVA notées ou copiées (`ca3_societe`) et ses affectations bancaires. Puis la liste écrite :
- **tiers** : `411` et `4117` par client, `4191`, `401`, `404` et `4216` à l'auxiliaire du fournisseur ou du compte, `165` (dépôts de garantie gardés), `4671` et `4471` (débours et taxe de séjour non reversés), `4673` (TVA étrangère à régulariser) ;
- **TVA** :
  - `44571…` et `44585…` par territoire et par taux ;
  - `44572` et `44582` (TGCA) ;
  - `4452`, `44573`, `44574`, `44562` et `44566`, pour les périodes dont la déclaration n'est pas encore déposée, lus de `TvaDeLaPeriode` ;
  - `44567` : la ligne 27 de la dernière déclaration déposée avant le premier jour, ou le crédit de départ ;
  - `44551` (TVA nette déclarée et non payée), `44581` (acomptes du régime simplifié agricole non imputés), `44583` (remboursement demandé et non reçu, Q1) ;
- **trésorerie** : `530`, `5112` et `5115` à `5118`, chacun par établissement, et `58` (virements internes en cours).

Ne se rapprochent pas, chacun avec sa raison écrite :
- `512…` : son solde se rapproche du relevé de la banque, et celui d'avant l'arrivée de la société n'est dans aucun document de PILIQI ;
- `4711` : la société le classe par des écritures saisies, et il est soldé à la clôture ;
- `447` : PILIQI le crédite à l'importation, et la société le solde par une écriture saisie ;
- les comptes d'immobilisations (`2…`) : PILIQI les débite à la validation d'une charge d'immobilisation, mais seules des écritures enregistrées (sortie, dotation) les mouvementent ensuite.

La validation reste refusée tant qu'un compte de la liste diffère, au centime, du solde proposé. Une différence avec la balance se porte en `471`, avec son motif.

**Q4** : `44562` et `44566` sont dans la liste, comme les autres comptes de TVA déductible.

Comptes ajoutés au-delà de la liste du coordinateur, au nom de « tous les comptes que PILIQI mouvemente » : `44572`, `44582`, `5112`, `44583`, `44551`, `44581`, `404`, `4216`, `165`, `4673` et `58`. Chacun est mouvementé par une écriture générée du plan. Le coordinateur peut en retirer un s'il le juge hors de sa décision.

Même liste ailleurs :
- `cahier/5`, L64 (ligne 2172) : la même liste, les mêmes comptes écartés, et les tests par famille (`44571`, `5116`, `44567`, `44583`, et les comptes non rapprochés) ;
- `cahier/5`, L67 (ligne 2208) : le chemin du FEC remis rapproche « comme depuis une balance (la liste de L64, étendue par D1 du quatrième contrôle) » ;
- `rp6.md`, ligne 93.

Tests (plan, ligne 2437, et `cahier/5`, L64) :
- un test par compte de la liste, sur une société qui l'a mouvementé : validation refusée quand il diffère d'un centime, permise quand il est égal ;
- un test par famille :
  - `44571` saisi en un seul compte au lieu de `4457111` et `4457112`, refusé : **le test du cas du troisième contrôle devient vrai** ;
  - `5116` saisi pour la société au lieu de chaque établissement, refusé ;
  - `44567` à un autre montant que la ligne 27 de la dernière déclaration déposée, refusé ; égal, permis ;
  - la retenue de garantie d'un client (`4117`) saisie à son `411`, refusée (le `4117` que demandait le contrôle) ;
  - `44583` d'un remboursement demandé et non reçu : égal, permis ; à zéro, refusé ;
  - `512101`, `4711`, `447` et `2183` saisis à tout montant, permis (non rapprochés) ;
- après la validation, `44571…` et `44585…` reviennent à zéro à la liquidation des CA3 suivantes, et chaque auxiliaire client se lettre.

### 8.3 D2 : aucune TVA en franchise, au remboursement forfaitaire agricole ni en activité exonérée (et Q3)

Le défaut : le déclencheur ne refusait un `montant_tva` non nul qu'en franchise en base. Une facture non parvenue d'un exploitant au remboursement forfaitaire agricole pouvait débiter `44586` de 5 000 centimes, jamais déductibles.

`cahier/2/travaux_inventaire_societe.md` :
- ligne 37 (`montant`) : la TVA non déductible, ajoutée au hors-taxe, est toute la TVA en franchise en base, **au remboursement forfaitaire agricole** ou en activité exonérée, au régime en vigueur au dernier jour de l'exercice ;
- ligne 38 (`montant_tva`) : 0 pour `44586` comme pour `44587` sous ces trois régimes ;
- ligne 96, `travaux_inventaire_societe_pieces_de_son_travail` : refuse un `montant_tva` non nul pour les types `fnp`, `avoir_a_recevoir`, `fae` et `avoir_a_etablir` quand le régime de la société est `franchise_en_base`, `remboursement_forfaitaire_agricole` ou `activite_exoneree`. **Q3** : le régime est la ligne de `regimes_tva_societe` dont la `date_effet` est la plus récente au plus tard le dernier jour de l'exercice, au calendrier du siège ;
- ligne 8 (« Ce qui change ») et `0-index.md`, ligne 214 : mis d'accord.

Dossier du cabinet, `cahier/2/travaux_inventaire.md`, ligne 33 (et `0-index.md`, ligne 273) : 0 sous les trois régimes. Le refus est dans les gestes `inventaire.saisir` et `inventaire.valider` (module 17), pas dans un déclencheur. **C'est un écart avec la correction proposée** (« son pendant du dossier ») : un déclencheur de `travaux_inventaire` tourne dans le cabinet et ne peut pas lire la société du client. Le geste lit le régime d'un client lié par LP-37 (filtrée par le lien actif), et celui d'un dossier sans client lié dans `parametres_fiscaux_dossier` (paramètre `regime_tva`).

Textes :
- plan, ligne 2363 : l'écriture de chaque type dit « toute la TVA en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée », pour `44586` comme pour `44587`, avec le régime au dernier jour de l'exercice et le refus en base ;
- plan, ligne 2978 (module 17) : le refus des gestes du dossier, comme ci-dessus ;
- `cahier/5`, L62 (lignes 2149 et 2150) : la même chose pour le dossier et pour la société ;
- `rp6.md`, ligne 78.

Tests :
- plan, ligne 2434 (société) :
  - un test par régime et par compte : une facture non parvenue avec 50,00 € en `44586` et une facture à établir avec 200,00 € en `44587` (cas 35 et 36), permises au réel normal et au régime simplifié agricole, refusées en franchise en base, au remboursement forfaitaire agricole et en activité exonérée ; un avoir à recevoir et un avoir à établir de même ;
  - le régime lu au dernier jour de l'exercice, des deux côtés : une franchise en vigueur le 31/12, refusé ; la même franchise en vigueur le 01/01 suivant, permis ; une franchise qui cesse le 31/12 (réel normal le 31/12), permis ;
- plan, ligne 3012, et `cahier/5`, L62 (dossier) : un client lié au réel normal, permis ; un client lié sous chacun des trois régimes, refusé ; le régime d'un client d'un autre cabinet ou d'un lien terminé jamais lu ; un dossier sans client lié en franchise, refusé.

### 8.4 D3 : la ligne 26 et la liquidation d'un remboursement demandé (et Q1)

Le défaut : `ca3_societe` n'avait pas de colonne pour la ligne 26. Quand la société demandait un remboursement, l'écriture de liquidation était déséquilibrée du montant demandé, donc jamais générée, et la clôture restait bloquée.

`cahier/2/ca3_societe.md` :
- ligne 28, nouvelle colonne `ligne_26` (bigint, non nul, 0 par défaut) : le remboursement de crédit de TVA demandé, en centimes et en euros entiers. Pour une déclaration annuelle, c'est la part de son excédent dont elle demande le remboursement. Il sort de la chaîne du crédit ;
- ligne 29 : `ligne_27` est la ligne 25 moins la ligne 26 ;
- ligne 63, `ca3_societe_montants` : `ligne_26 >= 0` et `(ligne_26 = 0 OR tva_nette_due = 0)` ajoutés ;
- ligne 78, `ca3_societe_note_valable` : `ligne_26` aussi en euros entiers ;
- ligne 81 : la ligne 26 se note, comme la ligne 27 ;
- ligne 85 : la copie à l'accusé reprend les cases 26, 27 et 28 ; une case absente vaut 0 (QE18) ;
- lignes 8 et 17, et `0-index.md`, ligne 203 : mis d'accord.

Liquidation (plan, module 11) :
- ligne 2314 : `44567` débit du crédit de la période (ligne 25, soit la ligne 26 plus la ligne 27), puis, quand un remboursement est demandé, `44583` débit et `44567` crédit de la ligne 26. L'écriture s'équilibre sans écart ;
- ligne 2315 : plus d'écriture à part pour le remboursement demandé. Le remboursement reçu solde `44583` par l'opération bancaire affectée (`512…` débit, `44583` crédit) ;
- ligne 2316 (CA12A) : `44583` débit et `44567` crédit de la part demandée ;
- ligne 2350, nouveau cas **17 quinquies** :
  - TVA collectée 2 000,00, déductible 5 000,00, crédit de la période 3 000,00 (ligne 25) ;
  - dont 1 000,00 € demandés (ligne 26, au-dessus du minimum de 760 € d'une demande sur une CA3) et 2 000,00 € reportés (ligne 27) ;
  - écriture : `4457111` débit 2 000,00, `44567` débit 3 000,00, `44566` crédit 5 000,00, `44583` débit 1 000,00, `44567` crédit 1 000,00 ; `44567` reste débiteur de 2 000,00, que la CA3 suivante reporte ;
  - virement reçu : `512101` débit 1 000,00, `44583` crédit 1 000,00 ;
  - la même CA3 notée sans sa ligne 26 : écart de 1 000,00 €, aucune écriture, alerte, clôture bloquée.

Ailleurs :
- plan, ligne 383 (LP-64) et ligne 419 (LP-67) : la ligne 26 parmi ce qui se lit ou se copie ;
- plan, ligne 2000 (module 10) et ligne 2072 (`ca3.noter`) : la ligne 26 se note ;
- plan, ligne 2976 (`declaration.accuse_recu`) : la copie des cases 26, 27 et 28 ;
- `cahier/5`, L35 (ligne 1526), L37 (ligne 1575, « 17 à 17 quinquies ») et L60 (ligne 2127) ;
- `rp6.md`, ligne 65 et la liste des comptes (`44583`).

Tests :
- plan, ligne 2116 : une ligne 26 et une TVA nette due toutes deux non nulles, refusées ; une ligne 26 négative, refusée ; les euros entiers, des deux côtés (100 centimes permis, 150 refusés), pour la ligne 26 comme pour la ligne 27 ; une ligne 26 non nulle avec une ligne 27 non nulle, permise (le cas 17 quinquies) ; la chaîne du crédit part de la ligne 27, jamais de la ligne 26 ;
- plan, ligne 2439 : le cas 17 quinquies ; une CA12A avec un excédent de 1 500 € dont 600 € demandés (`44567` débit 1 500,00, `44583` débit 600,00, `44567` crédit 600,00) ;
- plan, ligne 3010, et `cahier/5`, L60 : la copie à l'accusé avec sa ligne 26 ;
- plan, ligne 2437 : `44583` rapproché après une balance (8.2).

### 8.5 D4 : les nombres du § 6.1

Le défaut : le plan dit que les nombres du § 6.1 sont calculés sur `cahier/2`, mais onze lignes reprenaient un compte plus ancien.

Ce qui change :
- § 6.1 (lignes 3886 à 3913) : les lignes des modules 1, 2, 5, 9, 10, 11, 12, 13, 15, 16 et 17 prennent les nombres du recomptage direct. Total : **232 tables, 417 unicités, 772 clés, 359 contrôles, 506 déclencheurs, dont 212 nommés**, soit 2 054 règles (ligne 3914). Ce sont les nombres du contrôle ;
- ligne 3880 : la méthode du recomptage est écrite (le lecteur de `generer_schema.py`, ce qui compte comme une unicité et comme un déclencheur nommé, l'attribution des tables à un seul module) ;
- lignes « Avant nettoyage » des modules, mises d'accord avec le § 6.1 :

| Ligne | Module | Avant | Maintenant |
|---|---|---|---|
| 1049 | 1 | 36 u, 36 k, 5 c, 32 (10) d | 39 u, 36 k, 25 c, 45 (23) d |
| 1241 | 2 | 23 k | 22 k |
| 1465 | 5 | 18 c, 25 (20) d | 24 c, 26 (21) d |
| 1605 | 6 | 17 c | 18 c |
| 1922 | 9 | 8 k | 7 k |
| 1997 | 10, hors `ca3_societe` | 22 (13) d | 24 (16) d |
| 2460 | 12 | 35 k | 33 k |
| 2571 | 13 | 15 (9) d | 18 (12) d |
| 2718 | 14 | 4 (2) d | 5 (3) d |
| 2797 | 15 | 12 u, 53 k, 11 (5) d | 13 u, 52 k, 15 (9) d |
| 2865 | 16 | 99 k, 16 (7) d | 97 k, 17 (8) d |
| 2955 | 17 | 32 u, 88 k, 7 c, 16 (2) d | 35 u, 89 k, 13 c, 19 (5) d |

(u : unicités, k : clés, c : contrôles, d : déclencheurs, entre parenthèses les nommés.)

Les lignes des modules 5, 6, 13, 14, 15 et 17 ne suivaient même pas leur propre ligne du § 6.1 : elles disent maintenant la même chose. La seconde partie du module 11 (ligne 2391 : 31 u, 60 k, 57 c, 57 (35) d) donne, avec les deux tables de la première partie (2 u, 5 k, 4 c, 2 (2) d), les 33, 65, 61 et 59 (37) du § 6.1.

Le recomptage : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-qc4/compter_6_1.py`, lancé depuis la copie (`python3 -B ../../outils-qc4/compter_6_1.py . --json ../../outils-qc4/compte.json`). Il lit `cahier/2` par le lecteur même de `generer_schema.py` et rattache chaque table au module qui la met en service. Trois tables sont citées par deux modules ; je les attribue au module qui les met en service : `lignes_inventaire_ouverture` au module 5, `fiches_stock` et `lignes_fiche_stock` au module 19, le module 11 ne faisant que les changer. Ses 26 lignes sont celles du § 6.1, une à une (`qe-controles/qc4-recomptage.log`).

**Définition retenue pour les déclencheurs nommés : 212**, ceux dont `famille_du_declencheur` (de `generer_schema.py`) ne reconnaît pas la famille. Pourquoi :
- c'est la règle que le plan lui-même écrit (1.5) : un déclencheur nommé est celui qui n'est pas d'une famille ;
- c'est celle du générateur, qui produit `schema.js` : le nombre suit donc ce que la maquette code vraiment, et un script peut le recompter sans jugement ;
- les deux autres définitions ne tiennent pas : 241 (`compte4.py`) compte comme nommées des familles que le générateur reconnaît (`garde_*`, `effacement_apres_expiration`, `suppression_apres_conservation`) ; 115 compte des phrases « Ce que font ses déclencheurs », pas des déclencheurs.

Non changé, signalé : les listes « Déclencheurs nommés à écrire » des modules ne sont pas recomptées. Par exemple, le module 14 en écrit 2, alors que 3 de ses déclencheurs sont nommés (question (e), 8.12). Le contrôle proposait aussi un contrôle de `verifier.py` qui compare le § 6.1 au lecteur : je ne l'ai pas écrit, ce n'était pas demandé.

### 8.6 D5 : les subdivisions de PILIQI dans `rp6.md`

`rp6.md` :
- ligne 50 : le PCG 2026 « et la liste écrite des subdivisions de PILIQI, chacune avec son compte parent » ;
- ligne 52 : les comptes sous `44571` (`445711`…), subdivisions de PILIQI ;
- ligne 53 : `44585` (subdivision de PILIQI de `4458`) ;
- ligne 54 : `44582` (subdivision de PILIQI de `4458`), puis `44572` (de `4457`) ;
- ligne 55 : `4452` ; `44573` et `44574` (subdivisions de PILIQI de `4457`) ; le remboursement de crédit en `44583`, qui est au PCG 2026 ;
- ligne 56 : « Autres subdivisions de PILIQI, avec les précédentes dans la liste écrite ».

Le descriptif du FEC (ligne 102) liste les subdivisions de PILIQI, donc aussi celles-ci.

### 8.7 D6 : la borne de la dernière CA12 et de la dernière CA12E (et Q2)

`cahier/2/ca3_societe.md` :
- ligne 62, `ca3_societe_derniere_ca12` : la CA12 commence entre le 01/01/2026 et le 31/12/2026 et finit le 31/12/2026 ; la CA12E commence entre le 01/01/2026 et le 31/12/2026 (et non plus le 02/01) et finit entre le 01/01/2027 et le 30/11/2027 ;
- ligne 77, `ca3_societe_declaration_de_son_regime`, la date exacte (Q2) :
  - la CA12 couvre le 01/01/2026 au 31/12/2026, ou, pour une société créée en 2026, le jour de sa création au 31/12/2026 ;
  - la CA12E couvre le jour de la création jusqu'à la fin du premier exercice, ou l'exercice ouvert en 2026 ;
  - le jour de la création est le premier jour du premier exercice (`exercices_comptables`) quand il s'ouvre en 2026. Aucune colonne de `societes` ne garde la date de création (question (c), 8.12).

Ailleurs : `cahier/5`, L35 (ligne 1526) ; `rp6.md` ne cite pas ces bornes.

Tests (plan, ligne 2116) :
- une CA12E du 01/01/2026 au 31/03/2027 (premier exercice ouvert le 01/01/2026), permise ; du 31/12/2025 au 31/03/2027, refusée ;
- une société dont le premier exercice s'ouvre le 15/03/2026 : sa CA12 du 15/03/2026 au 31/12/2026, permise ; du 01/01/2026 ou du 16/03/2026, refusée ;
- une société dont le premier exercice s'ouvre avant 2026 : sa CA12 du 01/01/2026, permise ; du 02/01/2026, refusée ;
- une CA12E sur les dates de l'exercice ouvert en 2026, permise ; décalée d'un jour, refusée.

### 8.8 D7 : la ligne `37` sans établissement qui ait suivi un stock

Le cas : une société dont les à-nouveaux portent un solde en `37`, sans qu'aucun établissement ait suivi de stock pendant l'exercice. PILIQI ne propose aucune ligne `37`, et la clôture est refusée tant que le compte n'a pas de ligne validée.

Ce qui est écrit (`cahier/2/travaux_inventaire_societe.md`, ligne 103 ; plan, ligne 2362 ; `cahier/5`, L62, ligne 2150 ; `rp6.md`, ligne 81) : le compte qui tient la comptabilité saisit la ligne `37` par `inventaire_societe.saisir` :
- sur l'établissement de la société qu'il choisit (clé composée vers `etablissements (societe_id, id)`) ;
- avec l'état du stock en pièce (`piece_date` au dernier jour) ;
- à la valeur de cet état, zéro compris ;
- puis il la valide avec l'étape « stock ».

La clôture (plan, ligne 2368 ; `cahier/5`, L64) renvoie à ce chemin.

Test (plan, ligne 2435) : des à-nouveaux de 3 100,00 € en `37`, aucun établissement qui ait suivi un stock :
- aucune ligne proposée, clôture refusée ;
- la ligne saisie à 2 800,00 € avec l'état du stock, validée : `6037` débit 3 100,00, `37` crédit 3 100,00, `37` débit 2 800,00, `6037` crédit 2 800,00, clôture permise ;
- la même ligne sur un établissement d'une autre société, refusée (clé composée) ; par un administrateur, refusée ; une seconde ligne `37` du même établissement, refusée.

### 8.9 Q1 à Q4 : où chacune est appliquée

- **Q1** (la ligne 26 se note et se copie ; la liquidation débite `44583` et crédite `44567` ; le reçu solde `44583` par la banque) : 8.4. La copie à l'accusé (QE18) reprend la case 26 : `ca3_societe.md`, ligne 85 ; plan, lignes 419 et 2976 ; `cahier/5`, L60.
- **Q2** (la CA12 de 2026 d'une société créée en cours d'année couvre de sa création au 31/12 ; la CA12E, de sa création à la fin du premier exercice) : 8.7.
- **Q3** (pour une facture non parvenue, le régime en vigueur au dernier jour de l'exercice) : 8.3, pour la société en base et pour le dossier dans les gestes.
- **Q4** (`44562` et `44566` se rapprochent aussi) : 8.2.

### 8.10 Q5 : la note après la levée d'une suspension

Le texte de la règle (commit `41d367f7`), repris mot pour mot : « la société note, comme une CA3 notée et même avec un cabinet lié, chaque CA3 qu'elle a déposée hors de PILIQI pour une période finie avant la levée et qui n'a dans PILIQI ni CA3 télétransmise ni copie (voir « CA3 notée ») ».

Ce qui remplace la fenêtre « dépôt pendant la suspension, ou période finie pendant elle » :
- `cahier/2/ca3_societe.md`, ligne 80, `ca3_societe_compte_qui_note`, branche de la levée :
  - la `periode_fin` de la note est au plus tard la veille du jour de la dernière levée, au calendrier du siège, quelle que soit la date du dépôt ;
  - une période qui a déjà une copie est refusée ;
- `ca3_societe.md`, ligne 90 : le texte de la règle, et « une télétransmission du cabinet encore sans accusé au moment de la note n'est pas visible de la société, et sa copie, à l'accusé, remplace la note » ;
- `ca3_societe.md`, ligne 8, et `0-index.md`, ligne 203 : « pour une période finie avant la levée » ;
- `cahier/2/suspensions_societe.md`, ligne 46 : le même critère ; la page TVA dit « les périodes finies avant la levée encore à noter (sans CA3 déposée, notée ou copiée) » ; ligne 16 : la source ;
- plan, ligne 2072 (`ca3.noter`), ligne 2368 (clôture : l'exercice qui couvre une suspension ne se clôture pas tant qu'une période finie avant la levée n'a pas de CA3), lignes 3542, 3565 et 3585 (module 24) et ligne 3821 (QE25) ;
- `cahier/5`, L83 (lignes 2490 et 2496) et L64 (ligne 2172) ;
- `rp6.md`, ligne 88 : le critère de Q5, et l'exercice qui couvre la suspension ne se clôture qu'ensuite.

Ce que la base voit, et ce qu'elle ne voit pas :
- elle vérifie la fin de la période et l'absence de copie dans la société ;
- elle ne voit pas « ni CA3 télétransmise » : une société ne lit pas les tables du cabinet (`transmissions_edi`), et aucune lecture permise ne l'ouvre. Le trou se limite à une télétransmission encore sans accusé (envoyée ou déposée). Sa copie, à l'accusé, remplace la note (règle déjà écrite, `ca3_societe.md`, ligne 82 : « une copie remplace la dernière ligne de sa période, note ou copie »), sans conflit d'unicité ;
- je lis une transmission rejetée comme n'étant pas une « CA3 télétransmise » : la société peut alors noter la période. C'est une lecture, pas une règle écrite.

Tests (plan, ligne 2117, et module 24, ligne 3585, bornes de part et d'autre de la veille de la levée ; `cahier/5`, L83, ligne 2496), une société au mensuel avec un cabinet lié, suspendue le 15/03 et réactivée le 20/05 :
- pendant la suspension, toute note refusée ;
- après la levée, la période seule compte : février déposé le 14/03, le 15/03, le 20/05 ou le 25/05, permis ; janvier, sans copie, permis ;
- bornes de la période : avril (fini le 30/04), permis ; mai (fini le 31/05), refusé ; réactivée le 01/05, avril permis ; réactivée le 30/04, avril refusé ;
- le cas de Q5 : suspendue le 05/03, réactivée le 20/05, février déposé hors de PILIQI le 25/05, permis (refusé par l'ancienne fenêtre) ;
- une période qui a une copie, même d'un accusé reçu pendant la suspension, refusée ;
- une note de mars, puis la copie de mars à l'accusé : la copie remplace la note ;
- deux suspensions levées, le 10/02 puis le 20/05 : la dernière levée compte ;
- une société sans cabinet lié note toute période ; une société suspendue puis résiliée, aucune note ; la levée d'une autre société n'ouvre aucune note ;
- la chaîne du crédit et la concurrence, comme avant.

### 8.11 Écarts avec la consigne, à confirmer

Là où je n'ai pas fait mot pour mot ce que disait la consigne :
- **D2, dossier du cabinet** : le refus est dans les gestes `inventaire.saisir` et `inventaire.valider`, pas dans un déclencheur de `travaux_inventaire` : un déclencheur du cabinet ne peut pas lire la société du client. Le régime se lit par LP-37, ou dans `parametres_fiscaux_dossier` sans client lié (8.3). Pour la société, le refus est bien dans le déclencheur.
- **D1** : onze comptes ajoutés au-delà de la liste du coordinateur (`44572`, `44582`, `5112`, `44583`, `44551`, `44581`, `404`, `4216`, `165`, `4673`, `58`), au nom de « tous les comptes que PILIQI mouvemente » ; quatre familles écartées, chacune avec sa raison (`512…`, `4711`, `447`, `2…`) (8.2).
- **Q5** : la base ne fait pas respecter « ni CA3 télétransmise ». Une société ne lit pas les tables du cabinet. Le trou se limite à une télétransmission sans accusé, dont la copie remplace la note à l'accusé. Je lis une transmission rejetée comme n'étant pas une « CA3 télétransmise » (8.10).
- **Q2** : le jour de la création d'une société est pris au premier jour de son premier exercice, quand il s'ouvre en 2026. J'ai cherché une date de création dans `cahier/2` : aucune colonne de `societes`, `demandes_inscription`, `verifications_societe` ni `ecarts_sirene` ne la garde ; seul `dossiers_cabinet.date_creation` existe, pour le dossier d'un cabinet (8.7).

### 8.12 Points à trancher par le coordinateur

Je n'en ai tranché aucun. Ils ne sont pas dans la partie 5 du plan.

- **(a)** Après la levée, le cabinet peut-il encore préparer et télétransmettre, dans PILIQI, une période finie avant la levée ? Le module 17 ne l'écrit pas (« PILIQI reprend au mois en cours »). La règle de Q5 parle d'une CA3 télétransmise, ce qui laisse penser que oui.
- **(b)** Un remboursement refusé ou accordé en partie : quelle écriture ? Je propose `44567` débit, `44583` crédit de la part refusée, rendue au crédit à reporter. Le plan dit seulement qu'aucune règle ne la donne (ligne 2315). Quel lien avec `remboursements_credit_tva`, qui garde le même montant à un autre endroit ?
- **(c)** PILIQI n'a pas de colonne pour la date de création d'une société (8.11). Faut-il en ajouter une, lue au répertoire Sirene à l'inscription, au lieu du premier jour du premier exercice ?
- **(d)** Les valeurs de `parametres_fiscaux_dossier.regime_tva` (dossier sans client lié, D2) ne sont contrôlées nulle part.
- **(e)** Les listes « Déclencheurs nommés à écrire » des modules ne suivent pas les nombres recomptés (module 14 : 2 écrits, 3 nommés).
- **Phrases des règles** (non modifiées, `.claude/` n'est pas à moi) :
  - `charges-et-tva.md`, ligne 114 : « (période, ligne 26, ligne 27, TVA nette due, date de dépôt, accusé) » ;
  - `charges-et-tva.md`, ligne 120 : « sa période, sa ligne 26 (remboursement demandé), sa ligne 27 (crédit à reporter), sa TVA nette due, sa date de dépôt et l'accusé » ;
  - `isolation-et-lectures.md`, ligne 110 (LP-67) : ajouter « ligne 26 ». Le nombre d'entrées ne change pas (67).
- **C16**, toujours à faire à la fusion (7.6) : ces phrases, une fois écrites, demandent leurs lignes du registre.

### 8.13 `rp6.md`

Fichier : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/rp6.md`. La version d'avant est gardée dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/avant-qc4/rp6.md`.

Ce qui change :
- ligne 5 : la mise à jour cite le quatrième contrôle ;
- lignes 50 à 56 : les subdivisions de PILIQI (D5) et `44583` ;
- ligne 65 : la liquidation, ligne 26 en `44583` débit et `44567` crédit, le reçu soldé par la banque (D3, Q1) ;
- ligne 78 : aucune TVA en `44586` ni en `44587` sous les trois régimes, au régime du dernier jour (D2, Q3) ;
- ligne 81 : la ligne `37` saisie sans établissement qui ait suivi un stock (D7) ;
- ligne 88 : le critère de Q5 ;
- ligne 93 : la liste de D1, « jamais `512…`, `4711`, `447` ni les comptes d'immobilisations ».

Taille, le texte entre les deux `---`, sans ses lignes vides de bord, puis `comptabilite.md` du dépôt principal suivi d'une ligne vide et de ce texte (fichiers `qe-controles/qc4-rp6-bloc.md` et `qe-controles/qc4-comptabilite-avec-rp6.md`) :

| Fichier | `LC_ALL=C.UTF-8 wc -m` (caractères) | `wc -c` (octets) |
|---|---|---|
| `comptabilite.md` aujourd'hui | 2 562 | 2 649 |
| texte de `rp6.md` | 19 219 | 19 924 |
| `comptabilite.md` avec ce texte | 21 782 | 22 574 |

Les deux comptes restent sous 40 000. L'en-tête de `rp6.md` (ligne 3) dit ces nombres.

### 8.14 Sorties des contrôles

Tous lancés depuis `maquette-et-cahier/`, après la dernière modification. Journaux dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/qe-controles/` (fichiers `qc4-*.log`).

| Contrôle | Code de retour | Sortie |
|---|---|---|
| `python3 -B maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js` | 0 | « 255 tables lues, 239 hors partie 18, 232 générées … » ; `schema.js` de 541 707 octets, avec `ligne_26` et les deux contraintes changées |
| `python3 -B maquette/demo/build.py` | 1 | s'arrête sur C10 seul (« la règle isolation-et-lectures.md a maintenant 66 entrées feuilles de lectures permises (verifier.py en attend 67) ») et n'écrit rien |
| `python3 -B maquette/demo/build.py --publique` | 1 | même arrêt, sur C10 seul (`qc4-build-copie-publique.log`) |
| `python3 -B maquette/outils/verifier.py` | 1 | C10 seul en échec, même message ; 28 notes, les mêmes qu'avant |
| `node --test 'maquette/tests/base/*.test.js'` | 1 | 2 844 tests, 2 843 réussis, 1 échec : le test de C10 (`verifier.test.js`), pour la même cause |
| `python3 -B ../../outils-qc4/compter_6_1.py . --json ../../outils-qc4/compte.json` | 0 | les 26 lignes du § 6.1, une à une ; total 232, 417, 772, 359, 506 (212), 2 054 règles |

**C10 est le seul échec**, comme avant : la copie de `isolation-et-lectures.md` a 66 entrées, celle du dépôt principal 67.

Recherche des textes périmés, sur toute la copie (`maquette-et-cahier/`, fichiers `.md`, `.js` et `.py`) et sur `rp6.md` : « finie pendant elle », « pendant la suspension, ou », « date de dépôt entre », « hors de PILIQI pendant la suspension », « franchise en base de TVA à la date de clôture », « 0 en franchise en base », `2026-01-02`, `02/01/2026`, l'ancienne liste fermée de D1 et l'ancienne écriture de la ligne 2315. Un seul résultat : « 02/01/2026 » à la ligne 2116 du plan, qui est le nouveau test refusé de Q2. `exercices_comptables.md`, ligne 80 (`cloture_dans_l_ordre`), cité par le contrôle sous D7, n'a pas à changer : il refuse déjà la clôture tant qu'un compte de stock qui a un solde n'a pas de ligne validée, ce que la saisie de D7 donne.

Preuve avec la règle du dépôt principal, sans rien changer dans `.claude/` :
- `verifier.verifier()`, avec le seul chemin de `isolation-et-lectures.md` pointé sur `/home/user/piliqiediteur/.claude/rules/isolation-et-lectures.md` (`/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-qc4/verifier_regle_principale.py`) : code 0, « échecs : 0 », les 28 mêmes notes (`qc4-verifier-regle-principale.log`) ;
- les deux pages, par `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-lp67/construire_avec_la_regle_principale.py`, sans et avec `--publique` : code 0 ; `piliqi-demo.html` de 3 468 232 octets, `piliqi-demo-publique.html` de 3 468 231 octets. Ce sont les deux pages qui sont dans la copie maintenant (`qc4-build.log`, `qc4-build-publique.log`) ;
- les essais du test Node de C10, rejoués par `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-lp67/essais_c10.py` : ses six assertions sont vraies (`qc4-essais-c10.log`).

Fichiers changés dans cette partie :
- le plan ;
- `cahier/5-plan-de-construction.md` ;
- `cahier/2` : `0-index.md`, `ca3_societe.md`, `suspensions_societe.md`, `travaux_inventaire.md` et `travaux_inventaire_societe.md` ;
- trois fichiers régénérés : `schema.js`, `piliqi-demo.html` et `piliqi-demo-publique.html` ;
- hors de la copie : `rp6.md` et ce rapport.

## 9. Correction 4b du plan comptable

Consigne : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/consigne-correction-4b.md`. Elle reporte dans la copie les règles que le coordinateur a écrites dans le dépôt principal (commits `7ea68524` et `82287542`).

J'ai travaillé dans la même copie, sur `05723d18`, sans commit ni push. `CLAUDE.md`, `.claude/` et `stash@{0}` n'ont pas été touchés ; le stash est toujours là (`stash@{0}: On travail-modules-etapes: travail-modules-etapes`). Aucun test PHP n'a été lancé.

Chaque changement est fait par un script gardé, qui vérifie que chaque texte remplacé existe une fois et une seule : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-4b/` (`e1_cahier2.py` à `e9_comptes.py`). Les fichiers d'avant sont gardés dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/avant-4b/`.

Les numéros de ligne de cette partie sont ceux des fichiers tels qu'ils sont maintenant. « Le plan » est `PLAN-BASE-DANS-LE-NAVIGATEUR.md`.

### 9.1 (a) Reprise après la levée d'une suspension

« PILIQI reprend au mois en cours » a disparu de toute la copie et de `rp6.md` (recherche en 9.11). La règle réécrite dit maintenant ceci, partout où l'ancienne idée était :
- après la levée, chaque période qui n'a dans PILIQI ni CA3 déposée, ni note, ni copie se prépare de nouveau comme avant la suspension ;
- si la société l'a déjà déclarée hors de PILIQI, elle la note, même avec un cabinet lié, pour une période finie avant la levée ;
- une transmission rejetée ne compte pas comme une CA3 déposée ;
- tant qu'une période finie avant la levée n'est ni déclarée ni notée, la TVA des périodes qui la suivent est une estimation sans crédit reporté, et l'exercice qui la couvre ne se clôture pas.

Où :
- `cahier/2` :
  - `ca3_societe.md` : ligne 90 ;
  - `suspensions_societe.md` : ligne 46.
- Le plan :
  - module 10, ligne 2093 : le geste `ca3.noter` ;
  - module 10, ligne 2139 : les tests de la reprise ;
  - module 11 : clôture (ligne 2393), test de la clôture (ligne 2511) ;
  - module 17, ligne 3052 : nouvelle puce « suspension et levée » sur les gestes du dossier (préparation, valeur, envoi au client, accord, télétransmission) ;
  - module 17, ligne 3087 : tests de la reprise ;
  - module 24 : ligne 3642 (« la réactivation reprend au mois en cours » retirée, nouvelle phrase « Après la levée »), ligne 3662 (tests), ligne 4161 (tableau) ;
  - partie 5, ligne 3898 : le texte de QE25 dans « Questions retirées ».
- `cahier/5` :
  - L35, ligne 1528 : la note après la levée ;
  - L60, ligne 2130 : la reprise côté cabinet et ses tests ;
  - L64, ligne 2175 : le blocage de la clôture et son test ;
  - L83, ligne 2492 : « la réactivation reprend au mois en cours » retirée ;
  - L83, ligne 2493 : la nouvelle règle ;
  - L83, ligne 2499 : les tests.
- `rp6.md` : ligne 89.

Tests écrits, avec les bornes des deux côtés. Exemple : une société au mensuel, suspendue le 15/03 et réactivée le 20/05.
- Le 19/05, la préparation, la valeur, l'envoi, l'accord et la télétransmission de mars sont chacun refusés. Le 20/05, mars, finie avant la levée et sans CA3, se prépare, s'envoie, s'accorde et se télétransmet : permis, et sa copie arrive à l'accusé (plan, ligne 3087 ; `cahier/5`, L60 et L83).
- Mars déjà copiée : préparation refusée. Mars déjà notée par la société : préparation, envoi et télétransmission refusés, une fois écrite la lecture proposée en 9.10, point 2.
- Une transmission rejetée : préparation de nouveau permise, et note de la société permise (plan, lignes 2139 et 3087).
- Pendant la suspension, tout est refusé, même pour une période antérieure (plan, ligne 3052).
- La chaîne du crédit et l'estimation (plan, lignes 2139 et 3087 ; `cahier/5`, ligne 2499).
- La clôture : refusée tant qu'une période finie avant la levée n'a pas de CA3, permise après sa note ou sa copie, refusée encore après une transmission rejetée (plan, ligne 2511 ; `cahier/5`, ligne 2175).

**Lecture de la chaîne du crédit.** J'ai pris la lecture littérale de la règle : tant qu'une période finie avant la levée n'est ni déclarée ni notée, chaque période qui la suit et qui n'a pas encore sa CA3 est une estimation sans crédit reporté. Une période déjà déclarée garde le montant de sa déclaration. Une fois chaque période finie avant la levée déclarée ou notée, la ligne 22 suit de nouveau la ligne 27 de la déclaration déposée juste avant.

Ma première version faisait repartir la chaîne dès qu'une période suivante avait sa CA3. Je l'ai retirée, sur le conseil du relecteur : elle ne suit pas le texte. Elle reste en 9.10, point 1.

Deux tests changent pour cette raison (règle réécrite) :
- plan, module 10, ligne 2139. Avant : « avril noté avec 1 200 € de ligne 27, mai reporte 1 200 € », avec mars non noté. Maintenant : mars toujours ni déclaré ni noté, mai reste une estimation sans crédit reporté ; mars noté ensuite, mai reporte 1 200 €. Le même test change dans `cahier/5`, L83, ligne 2499 ;
- plan, module 10, ligne 2139. Avril copié avec 800 € de ligne 27 : avril garde le montant de sa CA3, et mai reste une estimation tant que mars n'est ni déclaré ni noté ; mars noté ensuite, mai reporte 800 €.

### 9.2 (b) Décision sur un remboursement demandé

`cahier/2`, `remboursements_credit_tva.md` :
- ligne 27 : `etat` passe en `varchar(20)`. Ses quatre valeurs sont demandee, accordee, accordee_en_partie et refusee ;
- lignes 30 à 37 : la décision. Ses colonnes sont `montant_verse`, `montant_impute`, `compte_dette_imputee` (`444`, `44551` ou `447`), `montant_refuse_forme`, `montant_refuse_fond`, `decision_par`, `decision_par_nom` et `decision_comme`. La date était déjà `decidee_le` ;
- ligne 52 : la clé composée `(societe_id, decision_par) → users (societe_id, id)` ;
- lignes 57 à 63 : les contrôles :
  - `etat_connu` ;
  - `decision_complete` : rien avant la décision, tout à la décision ;
  - `decision_egale_a_la_demande` : chaque part est positive ou nulle, et leur somme est égale au montant demandé ;
  - `etat_de_sa_decision` ;
  - `dette_imputee` ;
  - `decision_par_connu` ;
- ligne 69 et ligne 72 : le déclencheur nommé `remboursements_credit_tva_decision_une_seule_fois`. Il refuse quatre choses :
  - un changement de la demande ;
  - une seconde décision ;
  - une décision datée avant la demande ou après le jour de la note ;
  - une décision dans une société suspendue, résiliée, révoquée ou close ;
- ligne 73 : le retour sur la ligne 22 et les écritures ;
- lignes 84 et 85 : le contrôle de la nuit du compte cité.

Qui note la décision : le propriétaire, ou l'expert-comptable déclaré qui voit la TVA de la société. Le geste demande la double authentification et un jeton, et s'inscrit au journal d'audit de la société (plan, ligne 2095 : `remboursement_credit_tva.noter_decision`, qui remplace `noter_recu`). Le cabinet lié ne la note pas, ce qui évite une clé simple vers `users` (écart en 9.9). L'isolation est celle du reste de la table : une clé composée par société, lue et écrite dans la société seule.

Le retour sur la ligne 22 : la part refusée en la forme revient sur la ligne 22 de la première déclaration de la société (note ou copie de `ca3_societe`) dont la date de dépôt est **postérieure** à la date de la décision, une seule fois. La part refusée au fond ne revient jamais.

Écritures. Le plan les écrit au module 11 : lignes 2302 (comptes), 2339 (ligne « Décision » du tableau), 2375 (cas 17 sexies) et 2396 (balance). `cahier/5` les écrit en L60, ligne 2130, et `rp6.md` à la ligne 66 :
- liquidation : déjà faite (`44583` débit, `44567` crédit de la ligne 26) ;
- versement reçu : `512…` débit, `44583` crédit, par l'opération bancaire affectée ;
- refus en la forme : `44567` débit, `44583` crédit ;
- refus au fond : `6352` « Taxe sur le chiffre d'affaires non récupérables » débit, `44583` crédit. Ce compte est cherché dans `/tmp/claude-0/s/776445562285/scratchpad/pcg2026.txt` : page 144, lignes 7348 à 7354, sous `635` « Autres impôts, taxes et versements assimilés (administrations des impôts) ». C'est une proposition (9.10, point 3) ;
- part imputée : le compte de la dette réglée débit (`444`, `44551` ou `447`), `44583` crédit.

Cas 17 sexies (plan, ligne 2375) : une décision du 15/03 sur 1 000,00 €, demandés le 12/02 par la CA3 de janvier (période 2026-01). La date de la demande est maintenant écrite dans le cas et dans les tests, pour que les dates de février (14/03, 15/03, 16/03) ne se lisent pas comme celles de la demande.
- Les parts : 400,00 versés, 200,00 imputés sur `44551`, 300,00 refusés en la forme et 100,00 au fond.
- L'écriture : `44551` D 200,00, `44567` D 300,00, `6352` D 100,00, `44583` C 600,00.
- Le virement du 22/03 : `512101` D 400,00, `44583` C 400,00.

Tests (plan, ligne 2140 ; `cahier/5`, L35, ligne 1529) :
- chaque décision : versée en entier, en partie, refusée en entier en la forme, refusée en entier au fond ;
- les montants des deux côtés de l'égalité : une somme de 999,99 € ou de 1 000,01 € est refusée, de 1 000,00 € permise ;
- une part négative, un état qui ne suit pas ses montants, un compte de dette faux : refusés ;
- les dates : la veille de la demande refusée, le jour de la demande permis ; le lendemain du jour de la note refusé, le jour même permis ;
- le retour sur la ligne 22, avec une demande du 12/02 (CA3 de janvier) et une décision du 15/03 :
  - la CA3 de février déposée le 14/03 ou le 15/03 ne porte pas les 300 € ; déposée le 16/03, elle les porte ;
  - février déposée le 15/03 : la CA3 de mars, déposée le 18/04, les porte, une seule fois ; celle d'avril ne les porte plus ;
- une demande de 500 € sous le seuil de 760 €, refusée en la forme : elle revient de même ;
- le refus au fond ne revient jamais ;
- une décision notée tard (datée du 15/03, notée le 20/04, après la note de mars) : les 300 € reviennent sur la ligne 22 de mars (9.10, point 4) ;
- une autre société : sa demande est introuvable, et un `decision_par` d'une autre société est refusé en base (clé composée) ;
- la concurrence : deux décisions de la même demande, une seule passe.

Écritures testées : cas 17 sexies, et une part imputée sur `444` puis sur `447` (plan, ligne 2511 ; `cahier/5`, L60, ligne 2130). Balance : `44583` égal au reste après la décision, sans le virement (400,00 €), est permis ; à 1 000,00 €, il est refusé (plan, ligne 2509).

Sources citées :
- notice 3310-CA3, ligne 22 ;
- CGI, ann. II, art. 242-0 E ;
- impots.gouv.fr, « Quelles sont les suites d'une demande de remboursement de crédit de TVA ? » (le rejet sous le seuil de 760 €).

### 9.3 (c) Date de création lue au répertoire Sirene, et bornes de la dernière CA12

- `cahier/2`, `societes.md`, ligne 30 : la colonne `date_creation date`, nulle quand le répertoire n'en donne pas. Seules l'inscription et la revérification l'écrivent. « Ce qui change » (ligne 8) et « État » (ligne 15) le disent, ainsi que `0-index.md`, ligne 69. La base ne peut pas savoir quel geste écrit, donc seuls les gestes protègent la colonne (9.9).
- `ca3_societe.md` :
  - ligne 62 : `ca3_societe_derniere_ca12` borne seulement la CA12 à 2026, au début comme à la fin ;
  - ligne 77 : `ca3_societe_declaration_de_son_regime` lit `societes.date_creation`, ou le 01/01/2026 sans date de création, et la veille du régime qui suit quand il prend effet en 2026.
- Plan :
  - ligne 582 : `Services.insee.unite` rend la date de création ;
  - module 1, ligne 1055 : le nettoyage de `societes` et le factice des tests (une clé `date_creation` par SIREN, absente pour l'un d'eux) ;
  - module 2 : le geste (ligne 1277) et son test (ligne 1307) ;
  - module 10, ligne 2138 : les bornes de la CA12.
- `cahier/5`, L09 : la lecture au répertoire (ligne 635) et son test (ligne 648) ; L35, ligne 1528 : les bornes de la CA12.

Tests demandés, tous écrits (plan, ligne 2138 ; `cahier/5`, ligne 1528) :
- une société ancienne, dont le premier exercice dans PILIQI s'ouvre le 15/03/2026 : la CA12 du 01/01/2026 est permise, celle du 15/03/2026 refusée ;
- une société créée le 15/03/2026 : la CA12 du 15/03 est permise, celles du 14/03 et du 16/03 refusées ;
- un régime daté du 01/10/2026 : une fin le 30/09 est permise, le 01/10 refusée.

Tests changés pour (c), et pourquoi :
- « une société dont le premier exercice s'ouvre le 15/03/2026 (créée ce jour-là) : CA12 du 15/03 permise, du 01/01 refusée » devient deux tests. La borne n'est plus le premier exercice, mais la date de création lue au répertoire : la société ancienne commence au 01/01/2026, la société créée le 15/03/2026 au 15/03 ;
- « premier exercice avant 2026 : CA12 du 01/01/2026 permise, du 02/01/2026 refusée » devient « société sans date de création au répertoire » : c'est maintenant l'absence de date qui donne le 01/01/2026 ;
- tests ajoutés : le régime daté du 01/10/2026, et une CA12 qui finit en 2027, refusée en base par `ca3_societe_derniere_ca12` ;
- la CA12E ne change pas : du 01/01/2026 au 31/03/2027 permise, du 31/12/2025 refusée. Elle ne dépend plus de Q2.

### 9.4 (d) Valeurs de `parametres_fiscaux_dossier.regime_tva`

- `cahier/2`, `parametres_fiscaux_dossier.md`, ligne 39 : `parametres_fiscaux_dossier_regime_tva_connu`. Pour le paramètre `regime_tva`, la valeur doit être l'une des cinq du régime de TVA d'une société (`regimes_tva_societe_regime_connu`). Les lignes 8, 16 et 25 et `0-index.md` (ligne 245) le disent aussi.
- Plan, module 16 : le nettoyage (ligne 2945) et le test (ligne 2999). Sont permises les cinq valeurs. Sont refusées `reel_simplifie`, `franchise`, une valeur vide et une valeur en majuscules. Un autre paramètre, à une valeur hors de cette liste, reste permis.
- `cahier/5`, L53 : ligne 2049 (le test) et ligne 2048 (la recette R21, voir 9.10, point 5).

### 9.5 (e) Listes « Déclencheurs nommés à écrire »

Script gardé : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-qc4/listes_declencheurs_nommes.py`. Il compare la liste de chaque module aux déclencheurs nommés des tables du module. La définition est celle du § 6.1 : la famille n'est pas reconnue par `famille_du_declencheur`. L'attribution des tables est celle de `compter_6_1.py`.

Je l'ai corrigé avant de toucher aux listes :
- un texte entre parenthèses n'est jamais un nom ;
- une liste en ligne s'arrête au premier « ; » ;
- une puce peut porter deux noms (« `a` et `b` ») ;
- un nom renommé par son module se lit par une table écrite dans le script (`RENOMMES`) ;
- un nom absent de tout `cahier/2` est compté « ajouté par le module » ;
- une puce « à nommer » est relevée à part.

Le titre d'une liste dit « (N) », ou « (N de `cahier/2`, et M que ce module y ajoute) ».

Avant : 12 modules en écart (`qe-controles/4b-listes-avant.log`). Après : les 26 modules d'accord, total 213 (`qe-controles/4b-listes-apres.log`, avec le détail dans `outils-qc4/listes-apres.json`).

Ce qui a changé, module par module (lignes du plan) :

| Module | Ligne | Avant | Maintenant |
|---|---|---|---|
| 1 | 1094 | 13, liste à plat | 23, rangés par table ; les 10 qui manquaient ajoutés, marqués « déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b » : `users_administrateur_avec_une_portee`, `affectations_dans_un_etablissement_ouvert`, `affectations_portee_de_l_administrateur`, `autorisations_societe_parametres_avec_tous`, `etablissements_siret_du_siren`, `etablissements_delais_relance_forme`, `etablissements_ferme_en_lecture_seule`, `etablissements_cede_ne_se_rouvre_pas`, `etablissements_adresse_du_repertoire`, `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` ; les marques « nouveau » retirées, les noms étant déjà dans `cahier/2` |
| 5 | 1500 | 20 | 21 : `factures_achat_achat_hors_de_france` ajouté |
| 6 | 1643 | sans nombre | « 2 de `cahier/2`, et 2 que ce module y ajoute, avec leurs équivalents sur `lignes_avoir` » ; les équivalents sur `lignes_avoir` n'ont pas de nom dans le plan : marqués « à nommer », sans nom inventé (9.10, point 6) |
| 9 | 1953 | « **Déclencheur nommé** » | titre commun « Déclencheurs nommés à écrire (1) » |
| 10 | 2033 | 22 | « 21 de `cahier/2`, et 3 que ce module y ajoute » : `credits_de_tva_figee` ajouté ; les 3 absents de `cahier/2` marqués comme tels (`lignes_de_charge_affectation_d_une_societe_mixte`, `lignes_de_charge_sans_tva_hors_des_territoires`, `prorata_deduction_fige_une_fois_confirme`) ; « nouveau » retiré des quatre de `ca3_societe` et de `charges_societe_active`, déjà dans `cahier/2` |
| 11 | 2418 | aucune liste | nouvelle liste de 37 : les 2 de la première partie (`telechargements_documents`) et les 35 de la seconde, rangés par table |
| 12 | 2547 | 19 | 19 ; le nom renommé garde sa note : `livres_police_d_une_societe_commerce` dans `cahier/2`, que ce module renomme |
| 13 | 2679 | 14 | « 12 de `cahier/2`, et 4 que ce module y ajoute ». `liens_cabinet_comptes_des_deux_societes` est rangé avec les autres. `liens_cabinet_tous_les_etablissements_d_un_exercice_tenu_par_le_cabinet` et `autorisations_cabinet_case_d_un_exercice_tenu_par_le_cabinet` sont ajoutés |
| 14 | 2796 | 2 | 3 : `partages_dossier_banque_d_un_exercice_tenu_par_le_cabinet` ajouté |

Les listes des modules 17 et 24 étaient justes : l'ancien script les lisait mal (noms entre parenthèses, branche de `ca3_societe_compte_qui_note` après « ; et »).

### 9.6 Phrases de 8.12 (ligne 26 de `charges-et-tva.md` et de LP-67)

J'ai cherché dans toute la copie chaque texte qui cite ces deux phrases. Le plan les citait déjà avec la ligne 26 : ligne 419 pour LP-67, ligne 2018 pour la CA3 notée, et la partie sur LP-67 (ligne 3087). Un seul texte disait encore que la règle ne nomme pas la ligne 26 : `cahier/2`, `ca3_societe.md`, ligne 81. Il dit maintenant que la règle la nomme (« CA3 notée », la copie à l'accusé et LP-67, phrases écrites le 09/12/2026).

### 9.7 Nombres du § 6.1

Je les ai recomptés par `compter_6_1.py` (`qe-controles/4b-recomptage.log`), sans rien calculer à la main :

| Ligne du plan | Avant | Maintenant |
|---|---|---|
| 3972 (module 10) | 26 u, 29 k, 38 c, 31 (20) d | 26 u, 30 k, 43 c, 32 (21) d |
| 3978 (module 16) | 34 u, 97 k, 21 c, 17 (8) d | 34 u, 97 k, 22 c, 17 (8) d |
| 3989 (total) | 417, 772, 359, 506 (212) | 417, 773, 365, 507 (213) |
| 3991 (phrase) | 2 054 règles | 2 062 règles, avec ce qui a changé |
| 2015 (module 10, avant nettoyage, hors `ca3_societe`) | 21 u, 25 k, 29 c, 24 (16) d | 21 u, 26 k, 34 c, 25 (17) d |
| 2939 (module 16) | 21 contrôles | 22 contrôles |

213 = 212 + `remboursements_credit_tva_decision_une_seule_fois`. Dans `0-controle-verifier-isolation.md`, ligne 112, `remboursements_credit_tva` attend maintenant 5 déclencheurs.

### 9.8 `rp6.md`

Fichier : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/rp6.md`. La version d'avant est gardée dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/avant-4b/rp6.md`.

Ce qui change :
- ligne 5 : la mise à jour cite la correction 4b, et dit que `6352` est une proposition ;
- ligne 66 : nouvelle puce, l'écriture de la décision (part imputée, refus en la forme, refus au fond, versement) ;
- ligne 89 : la reprise après la levée, et le blocage de la clôture ;
- ligne 94 : la balance lit aussi les décisions sur un remboursement ; `444` rejoint « jamais `512…`, `4711`, `444`, `447` ni les comptes d'immobilisations ».

Taille du texte entre les deux `---`, sans ses lignes vides de bord (`outils-4b/rp6-corps.txt`), puis `comptabilite.md` du dépôt principal suivi d'une ligne vide et de ce texte :

| Fichier | `LC_ALL=C.UTF-8 wc -m` (caractères) | `wc -c` (octets) |
|---|---|---|
| `comptabilite.md` aujourd'hui | 2 562 | 2 649 |
| texte de `rp6.md` | 20 244 | 21 008 |
| `comptabilite.md` avec ce texte | 22 807 | 23 658 |

Les deux comptes restent sous 40 000. L'en-tête de `rp6.md` (ligne 3) dit ces nombres.

### 9.9 Écarts avec la consigne, à confirmer

1. La décision est notée par le propriétaire ou par l'expert-comptable déclaré qui voit la TVA, jamais par le cabinet lié. Ainsi `decision_par` reste une clé composée par société, et la liste des clés simples vers `users` (quatorze) ne change pas.
2. Comptes de la dette imputée : seulement `444`, `44551` et `447`, un seul par décision. Une décision qui solde deux dettes différentes ne se note pas.
3. Nouvel état `accordee_en_partie` : la consigne ne nomme pas les états.
4. « Après la décision » veut dire une date de dépôt strictement postérieure. Une déclaration déposée le jour même de la décision ne porte pas la part refusée.
5. `noter_recu` est remplacé par `noter_decision`. Le virement reçu passe par l'opération bancaire affectée (`512…` débit, `44583` crédit).
6. `444` rejoint les comptes que la balance ne rapproche pas : plan, ligne 2396 ; `cahier/5`, ligne 2175 ; `rp6.md`, ligne 94. La décision le débite maintenant, alors que les écritures de l'impôt, saisies ou d'inventaire, le mouvementent aussi. Cela change la liste de D1 que le coordinateur avait confirmée. Les décisions sont aussi ajoutées aux sources du solde proposé, pour `44583`, `44567` et `44551`.
7. La date de création n'est protégée que par les gestes : aucun contrôle de la base ne peut savoir quel geste l'écrit.
8. « Le régime qui la suit » : je le lis comme la première ligne de `regimes_tva_societe` datée en 2026, après le premier jour de la CA12.
9. CA12A, CA12 et CA12E n'entrent pas dans `remboursements_credit_tva`, comme avant : sa garde `remboursements_credit_tva_d_une_societe_au_reel` ne change pas.

### 9.10 Points à trancher par le coordinateur

1. **La chaîne du crédit après la levée.** J'applique la lecture littérale (9.1). L'autre lecture possible : dès qu'une période suivante a sa CA3 déposée, notée ou copiée, sa ligne 27 sert de point de départ, même si une période plus ancienne n'est pas encore déclarée. Avec la lecture littérale, une société qui a déclaré avril hors de PILIQI, mais pas encore noté mars, voit mai sans crédit reporté.
2. **Le cabinet et la CA3 notée par la société.** Aucune lecture permise ne donne au cabinet les CA3 que la société a notées. Il ne peut donc pas refuser de préparer une période déjà notée. Je propose une lecture permise : « le seul fait qu'une CA3 notée de la société existe pour la période, par le lien actif ». En attendant, L60 ne code pas ce refus (plan, ligne 3052 ; `cahier/5`, ligne 2130). La lecture de l'état de suspension de la société cliente par le cabinet n'est pas non plus nommée par une lecture permise ; ce point existait déjà.
3. **Le compte du refus au fond.** Je propose `6352` « Taxe sur le chiffre d'affaires non récupérables » (PCG 2026, page 144). Le libellé convient : la TVA d'un crédit refusé au fond devient une charge. Je n'ai trouvé aucun texte qui le dise pour ce cas, d'où la question.
4. **Une décision notée tard.** Exemple : une décision datée du 15/03, notée le 20/04, après la note de mars (déposée le 18/04). Mon texte met la part refusée en la forme sur la ligne 22 de mars, qui était déjà notée. L'écriture de mars, calculée à chaque lecture (D20), change donc. Aucune règle ne dit quelle déclaration porte alors la part, ni si un exercice déjà clos peut changer ainsi. L'autre choix : la première déclaration déposée ou notée après le jour de la note.
5. **R21 et le contrôle (d).** Avec `parametres_fiscaux_dossier_regime_tva_connu`, le régime simplifié d'imposition n'a pas de valeur. La recette R21 (« dossier au régime simplifié jusqu'au 31/12/2026 ») et l'exception de EF-M01-03 (un exercice décalé ouvert en 2026 reste au régime simplifié jusqu'à sa clôture) ne peuvent plus se paramétrer ainsi. **R21 ne se joue plus telle qu'elle est écrite.** J'ai gardé le contrôle, puisque la consigne le demande, et je l'ai marqué dans le plan (ligne 2999) et dans `cahier/5` (L53, ligne 2048). Le dossier pourrait suivre la société : `reel_normal`, et la dernière CA12 ou CA12E bornée par les dates de l'exercice. Aucun texte ne le dit pour le dossier.
6. **Les équivalents sur `lignes_avoir` au module 6.** Le plan demande les équivalents, sur `lignes_avoir`, de `lignes_facture_motif_declare` et de `lignes_facture_mode_consommation_en_restauration`, sans leur donner de nom. Ils sont marqués « à nommer ».
7. **La ligne 22 que prépare le cabinet** ne voit pas la décision notée dans la société : aucune lecture permise ne la lui ouvre (plan, ligne 2095 ; `cahier/5`, L60, ligne 2127).
8. **Le lien entre `remboursements_credit_tva` et `ca3_societe.ligne_26`** reste ouvert, comme en 8.12.

### 9.11 Sorties des contrôles

Tous lancés depuis `maquette-et-cahier/`, après la dernière modification. Les journaux sont dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/qe-controles/` (fichiers `4b-*.log`).

| Contrôle | Code de retour | Sortie |
|---|---|---|
| `python3 -B maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js` | 0 | « 255 tables lues, 239 hors partie 18, 232 générées … » ; `schema.js` de 544 322 octets |
| `python3 -B maquette/demo/build.py` | 1 | s'arrête sur C10 seul (« la règle isolation-et-lectures.md a maintenant 66 entrées feuilles de lectures permises (verifier.py en attend 67) ») et n'écrit rien |
| `python3 -B maquette/demo/build.py --publique` | 1 | même arrêt, sur C10 seul |
| `python3 -B maquette/outils/verifier.py` | 1 | C10 seul en échec, même message ; 28 notes, identiques ligne à ligne à celles de `qc4-verifier.log` |
| `node --test 'maquette/tests/base/*.test.js'` | 1 | 2 844 tests, 2 843 réussis, 1 échec : le test de C10 (`verifier.test.js`), pour la même cause |
| `python3 -B ../../outils-qc4/verifier_regle_principale.py` | 0 | « échecs : 0 » |
| `python3 -B ../../outils-lp67/construire_avec_la_regle_principale.py .` | 0 | `piliqi-demo.html` de 3 470 847 octets |
| `python3 -B ../../outils-lp67/construire_avec_la_regle_principale.py . --publique` | 0 | `piliqi-demo-publique.html` de 3 470 846 octets |
| `python3 -B outils-lp67/essais_c10.py copie/maquette-et-cahier` (depuis `modules-etapes`) | 0 | ses six assertions sont vraies |
| `python3 -B ../../outils-qc4/compter_6_1.py . --json ../../outils-qc4/compte.json` | 0 | les 26 lignes du § 6.1, une à une ; total 232, 417, 773, 365, 507 (213), 2 062 règles |
| `python3 -B ../../outils-qc4/listes_declencheurs_nommes.py .` | 0 | les 26 modules d'accord ; total 213 |

**C10 est le seul échec**, comme avant : la copie de `isolation-et-lectures.md` a 66 entrées, celle du dépôt principal 67.

Textes périmés cherchés dans toute la copie (fichiers `.md`, `.js` et `.py`) et dans `rp6.md`. Aucun ne reste :
- « reprend au mois en cours », « reprise au mois en cours » ;
- « Q2 du quatrième », « D6 et Q2 », « premier jour de son premier exercice » ;
- « ancre de nouveau », « la dernière ancrant », « la TVA de la reprise », « précède la reprise » ;
- « sans CA3 télétransmise ni copie » ;
- « question au coordinateur, quatrième contrôle ».

« noter_recu » ne reste qu'une fois, dans la phrase qui dit que `noter_decision` le remplace (plan, ligne 2095). Les « mois en cours » qui restent parlent d'autre chose : les charges et le tableau de bord.

Fichiers changés dans cette partie :
- le plan ;
- `cahier/5-plan-de-construction.md` ;
- `cahier/2` : `0-index.md`, `0-controle-verifier-isolation.md`, `ca3_societe.md`, `parametres_fiscaux_dossier.md`, `remboursements_credit_tva.md`, `societes.md` et `suspensions_societe.md` ;
- trois fichiers régénérés : `schema.js`, `piliqi-demo.html` et `piliqi-demo-publique.html` ;
- hors de la copie :
  - `rp6.md` et ce rapport ;
  - `outils-qc4/listes_declencheurs_nommes.py` ;
  - les scripts de `outils-4b/`.

## 10. Correction 4c du plan comptable

Consigne : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/consigne-correction-4c.md`. Elle reporte dans la copie les décisions du coordinateur sur les points 9.10 et sur l'écart 9.9.6. Les règles sont dans le dépôt principal (commit `6b912890`).

J'ai travaillé dans la même copie, sur `d3776514`, sans commit ni push. `CLAUDE.md`, `.claude/` et `stash@{0}` n'ont pas été touchés ; le stash est toujours là (`stash@{0}: On travail-modules-etapes: travail-modules-etapes`). Aucun test PHP n'a été lancé.

Chaque changement est fait par un script gardé, qui vérifie que chaque texte remplacé existe une fois et une seule : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-4c/` (`f1_ca3_societe.py` à `f9_garde_au_reel.py`). Seul `cahier/2-base-de-donnees/remboursements_credit_tva.md` a été réécrit en entier. Les fichiers d'avant sont gardés dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/avant-4c/`.

Les numéros de ligne de cette partie sont ceux des fichiers tels qu'ils sont maintenant. « Le plan » est `PLAN-BASE-DANS-LE-NAVIGATEUR.md`.

### 10.1 Décision 1 : la chaîne repart après la levée

Le texte dit maintenant, partout : tant qu'une période finie avant la levée n'est ni déclarée dans PILIQI ni notée, les périodes qui la suivent, jusqu'à la première déclarée ou notée, sont des estimations sans crédit reporté. La ligne 27 de cette première période ancre de nouveau la chaîne. L'exercice qui couvre la période non déclarée ne se clôture toujours pas.

Où :
- plan : module 10, `ca3.noter` (ligne 2097) ; module 11, clôture (ligne 2397) ; module 24 (ligne 3653, et son test, ligne 3673) ;
- `cahier/2` : `ca3_societe.md`, ligne 92 ; `suspensions_societe.md`, ligne 46 ;
- `cahier/5` : L35, ligne 1528 ; L64, ligne 2175 ; L83, ligne 2493 ;
- `rp6.md`, ligne 89 : la clôture reste refusée, même quand une période déclarée après la période manquante ancre de nouveau la chaîne.

Les deux tests de 9.1 sont remis dans le sens de la règle (plan, ligne 2142 ; `cahier/5`, L83, ligne 2499) :
- « avril copié avec 800 € de ligne 27 » : mai reporte maintenant les 800 € d'avril, même si mars n'est pas noté. Avant, mai restait sans crédit tant que mars n'était pas noté ;
- « février noté avec 500 € » : avril et mai restent sans crédit, jamais les 500 € de février ; avec avril noté et une ligne 27 à 0, mai part de 0.

Les trois tests demandés sont écrits (plan, ligne 2142 ; `cahier/5`, ligne 2499) :
- avril déclaré hors de PILIQI et noté, avec 1 200 € de ligne 27, mars pas encore noté : mai part de 1 200 € ;
- mars non noté et avril non déclaré : avril et mai sans crédit reporté ;
- la clôture de l'exercice refusée tant que mars n'est pas noté, même avec avril et mai déclarés, permise après sa note (aussi plan, ligne 2515 ; `cahier/5`, ligne 2175).

Le module 17 suit la même règle : plan, ligne 3098 ; `cahier/5`, L60, ligne 2130.

« ancre de nouveau » revient donc dans la copie (11 fois, `rp6.md` compris). La partie 9.11 l'avait mis parmi les textes périmés retirés. Il revient exprès, avec le sens de la décision 1.

### 10.2 Décision 2 : LP-68

- Table 1.7, ligne 400 : LP-68, `LP.preparationCa3PourCabinet()`, module 17, rangée entre LP-37 et LP-38, comme dans la règle. Elle rend :
  - l'état de la société : active, suspendue ou résiliée ;
  - pour une période, le seul fait d'une note (un booléen), sans aucun montant, ni date de dépôt, ni accusé, ni auteur ;
  - pour chaque demande portée par une copie d'une CA3 de ce cabinet : la période, la date de la décision, l'instant de sa note et ses quatre parts ; jamais le compte de la dette ni l'auteur de la décision.
- Numérotation : lignes 68 et 355 ; § 6.5, lignes 4106 et 4123 (« 68 lectures » ; module 17 : 3 lectures).
- Aucune fonction JS pour LP-68. C10 n'exige une fonction que pour un module livré (`MODULE_ATTEINT = 1`) et refuse celle d'un module qui ne l'est pas encore.
- `maquette/outils/verifier.py`, ligne 40 : `LECTURES_PERMISES_DE_LA_REGLE = 68`.
- `maquette/tests/base/verifier.test.js`, lignes 211, 214 et 215 : « a 67 lignes … en a 68 », « a 68 lignes … en a 67 », « en attend 67 ».
- `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-lp67/essais_c10.py` : les messages attendus se calculent maintenant depuis `LECTURES_PERMISES_DE_LA_REGLE`, au lieu d'être écrits en dur.
- Module 17 :
  - lectures permises : ligne 3050 ;
  - refus pendant la suspension, l'état lu par LP-68 : ligne 3058 ;
  - refus de préparer, d'envoyer ou de télétransmettre une période déjà notée, codé par L60 : ligne 3058 ;
  - la ligne 22 du cabinet, qui reprend la part refusée en la forme : ligne 3059 ;
  - `cahier/5`, L60 : « Calculs », ligne 2127, et ligne 2130.
- Tests (plan, lignes 3092 et 3093 ; `cahier/5`, ligne 2130) :
  - chaque lecture permise au collaborateur comptable et au chef de mission de l'équipe du dossier ;
  - refusées, en `Introuvable` : un autre cabinet, un lien terminé, un membre hors de l'équipe, le propriétaire du cabinet hors de l'équipe, un assistant, un membre en consultation ;
  - les seuls champs rendus vérifiés : aucun montant d'une CA3 notée ;
  - une société suspendue rend son état, et la préparation est refusée ;
  - la ligne 22 du cabinet : décision notée le 20/04 à 10 h ; une CA3 préparée le 19/04 ne porte pas la part, même encore en préparation ; la première préparée après la note la porte, une seule fois ; limites à 9 h 59 et 10 h 01.
- « ne code pas ce refus », « une fois la lecture proposée écrite » et « point soumis au coordinateur » ont disparu de toute la copie (10.10).

### 10.3 Décision 3 : `6352`

- `rp6.md`, ligne 5 : `6352` est dit confirmé par le coordinateur ; ligne 66 : « (aucun texte ne le dit pour ce cas) ».
- La ligne à faire vérifier par un professionnel est en 10.11.

### 10.4 Décision 4 : la part refusée en la forme

- Nouvelle colonne `remboursements_credit_tva.decision_notee_le` (`cahier/2`, ligne 31), l'instant de la note de la décision. Elle compte dans `remboursements_credit_tva_decision_complete` (8 colonnes, ligne 63). `remboursements_credit_tva_decision_une_seule_fois` (ligne 79) refuse un autre instant que celui de la transaction qui note, et ne la laisse jamais changer.
- Textes : `remboursements_credit_tva.md`, lignes 35 et 81 ; plan, `noter_decision` (ligne 2098), table des écritures (ligne 2343), cas 17 sexies (ligne 2379), test du module 11 (ligne 2515) ; `cahier/5`, lignes 1511, 1529, 2127 et 2130 ; `rp6.md`, ligne 66.
- « La première CA3 que PILIQI prépare après la note » :
  - avec un cabinet lié : la première CA3 de la société que le cabinet prépare après cet instant (`declarations_fiscales.created_at`), la décision lue par LP-68 ;
  - sans cabinet lié (ma lecture, 10.9) : la chaîne calculée de la société la met sur la première période qui suit celle de la demande et qui n'a, à l'instant de la note, aucune CA3 déposée, notée ni copiée.
  
  Une CA3 notée avant la note de la décision ne la porte donc jamais, et son écriture de liquidation ne change pas. L'écriture de la décision reste datée de la décision (`44567` débit, `44583` crédit) et ne dépend d'aucune CA3.
- Tests (plan, ligne 2144 ; `cahier/5`, ligne 1529). Décision du 15/03 notée le 20/04 à 10 h, mars noté le 18/04 avec sa ligne 27 tapée sans les 300 € :
  - mars ne change pas, et son écriture de liquidation non plus ;
  - avril, préparé après la note, porte la part ; sa note du 15/05 garde ses montants tapés ;
  - la TVA d'avril lue le 19/04 ne la porte pas ;
  - mai ne la porte plus (une seule fois) ;
  - une correction de mars après la note ne la porte pas ;
  - limites : mars noté à 9 h 59 min 59 s, avril la porte ; à 10 h 00 min 01 s, mars la porte.
  
  Côté cabinet, les tests de la CA3 préparée le 19/04 sont en 10.2.
- Le cas 17 sexies (ligne 2379) a maintenant des instants de note explicites : décision notée le 16/03 à 9 h, mars la porte ; notée le 20/04, avril la porte ; l'écriture du 15/03 est la même dans les deux cas.

### 10.5 Décision 5 : R21 et EF-M01-03

- `cahier/1` : EF-M01-03 (ligne 428) et R21 (ligne 1429). Un dossier au régime simplifié jusqu'au 31/12/2026, ou jusqu'à la clôture en 2027 de son exercice ouvert en 2026, se paramètre comme une société : réel normal à compter du lendemain, et la dernière CA12 ou CA12E bornée par les dates de son exercice. Les identifiants et la forme du tableau ne changent pas.
- Plan, module 16, test du contrôle (d) (ligne 3003) : `regime_tva` reel_normal daté du 01/01/2027, ou du lendemain de la clôture (01/04/2027 pour une clôture au 31/03/2027), permis ; `reel_simplifie` refusé.
- Plan, module 17 : le déclencheur `declarations_fiscales_derniere_ca12_du_dossier` (nettoyage, ligne 3041 ; liste, ligne 3043, « 5 de `cahier/2`, et 1 que ce module y ajoute » ; tests, ligne 3095). Il borne le formulaire `3517-S` d'un dossier sans client lié comme `ca3_societe_declaration_de_son_regime` borne la CA12 d'une société :
  - début le 01/01/2026, ou la date de création de l'entreprise du dossier (`dossiers_cabinet.date_creation`) quand elle tombe en 2026 ;
  - fin le 31/12/2026, ou la veille du `regime_tva` daté en 2026 ;
  - la CA12E sur les dates de l'exercice du dossier ouvert en 2026 (`exercices_dossier`).
  
  Pour un client lié, la base du cabinet ne lit pas la société (comme D2 et Q3) : `declaration.preparer` applique les mêmes bornes avec LP-37, et la copie à l'accusé passe de nouveau par `ca3_societe_declaration_de_son_regime`.
- `cahier/5`, L53 (lignes 2048 et 2049), L60 (lignes 2128 et 2130).

### 10.6 Décision 6 : noms sur `lignes_avoir`

Plan, module 6 : `lignes_avoir_motif_declare` et `lignes_avoir_mode_consommation_en_restauration`, dans le nettoyage (lignes 1630 et 1631) et dans la liste (titre ligne 1644, « 2 de `cahier/2`, et 4 que ce module y ajoute » ; lignes 1649 et 1650). Le script des listes les compte comme ajoutés par le module.

### 10.7 Décision 8 : la demande naît de la ligne 26

`cahier/2`, `remboursements_credit_tva.md` :
- colonne `ca3_societe_id` (ligne 24), unicité `(societe_id, ca3_societe_id)` (ligne 50), clé composée `(societe_id, ca3_societe_id) → ca3_societe (societe_id, id)` (ligne 54) ; l'unicité `(societe_id, cadence, periode)` reste ;
- `cadence` admet `annuelle` (ligne 58), pour une déclaration annuelle ;
- `etat` admet `annulee` (ligne 61), et les contrôles de la décision l'écrivent avec `etat IN ('demandee', 'annulee')` (lignes 62 à 65) ;
- `saisi_par`, `saisi_par_nom` et `saisi_comme` : l'auteur de la note, vides pour une copie, contrôle `remboursements_credit_tva_auteur_de_sa_declaration` (ligne 68) ;
- nouveau déclencheur `remboursements_credit_tva_de_sa_declaration` (lignes 75 et 78) :
  - à l'insertion : la déclaration actuelle, son montant, sa cadence, sa période, sa date de dépôt et son auteur ;
  - ensuite : la demande ne change de déclaration que pour celle qui la remplace, et la suit ;
- `remboursements_credit_tva_decision_une_seule_fois` amendé (ligne 79) ;
- contrôle de la nuit (lignes 90 à 100) : la référence vers `ca3_societe`, et deux contrôles « Chaînes » (chaque déclaration actuelle de ligne 26 positive a sa demande du même montant ; chaque demande cite la déclaration actuelle de sa période).

`cahier/2`, `ca3_societe.md` : nouveau déclencheur de contrainte, différé à la fin de la transaction, `ca3_societe_sa_demande_de_remboursement` (lignes 76 et 82). Il exige une et une seule demande pour chaque ligne actuelle de ligne 26 positive, et fait suivre la demande quand une ligne en remplace une autre. Il refuse le remplacement quand la demande a déjà une décision et que la ligne 26 change. Voir aussi les lignes 8, 17 et 90.

Autres fichiers de `cahier/2` :
- `0-controle-verifier-isolation.md`, lignes 112 et 113 : 6 déclencheurs pour `remboursements_credit_tva`, 8 pour `ca3_societe` ; ligne 314 : `remboursements_credit_tva` parmi les tables qui ont des contrôles « Chaînes » ;
- `0-index.md`, lignes 202 et 203.

Gestes :
- `remboursement_credit_tva.demander` est retiré (plan, ligne 2097) ;
- `ca3.noter` et `ca3.corriger` écrivent la demande ou la font suivre (plan, ligne 2097) ;
- la tâche `declaration.accuse_recu` fait de même pour une copie (plan, ligne 3060).

Tests :
- notes : plan, ligne 2143 ; `cahier/5`, lignes 1528 et 1529 ;
- copies : plan, ligne 3094 ; `cahier/5`, ligne 2130 ;
- refusés en base : une note de ligne 26 positive sans demande ; une demande d'un autre montant (999,99 € ou 1 000,01 € pour 1 000 €), d'une autre période, d'une autre cadence, d'une autre date ou d'un autre auteur ; une seconde demande ; une demande qui cite une déclaration remplacée, ou celle d'une autre société ;
- suivis permis : 1 000 → 800 → 0 (annulee, décision refusée) → 1 000 (de nouveau demandee) ;
- après une décision : la même ligne 26, permise ; une autre (999 € ou 1 001 €), refusée ;
- concurrence (groupe `concurrence`), après la levée d'une suspension, pour une période finie avant la levée : une note et une copie de la même période lancées ensemble ; une seule première ligne passe, avec une seule demande.

### 10.8 Décisions 7 et 9

- 7 : couverte par LP-68 (10.2).
- 9 : `444` hors du rapprochement est confirmé ; rien à changer.

### 10.9 Écarts avec la consigne, à confirmer

1. **Les déclarations annuelles portent maintenant une demande.** Je lis « chaque déclaration de la société dont la ligne 26 est positive » comme toute ligne de `ca3_societe` : CA3, CA12A, CA12 et CA12E, d'où la cadence `annuelle`. Cela défait mon écart 9.9.9 (« CA12A, CA12 et CA12E n'entrent pas dans `remboursements_credit_tva` »). Cela change aussi `remboursements_credit_tva_d_une_societe_au_reel` (ligne 80) : une CA12A est du régime simplifié agricole, pas du réel. C'est un changement de comportement, pas une simple précision. Sans lui, le contrôle de la nuit « chaque ligne 26 positive a sa demande » échouerait sur chaque CA12A qui demande un remboursement. Aucun test de 4b ne refusait la cadence annuelle. Si le coordinateur limite la règle aux CA3 seules, il faut retirer `annuelle`, garder la garde telle quelle et limiter les deux contrôles à `formulaire = 'ca3'`.
2. **L'état `annulee`.** Une correction ou une copie dont la ligne 26 est à 0 laisse la demande sans montant. Je l'annule, sans l'effacer, et une décision sur elle est refusée. Elle redevient `demandee` si une déclaration suivante de la période a de nouveau une ligne 26.
3. **« Chaque déclaration » veut dire la déclaration que nulle autre ne remplace.** Une déclaration remplacée n'a plus sa demande, puisque la demande suit celle qui reste.
4. **`periode` est le premier mois de `periode_debut`**, AAAA-MM, pour une CA3 trimestrielle et pour une déclaration annuelle aussi ; `demandee_le` suit la date de dépôt tant qu'aucune décision n'est notée.
5. **Ma lecture de « sans cabinet lié »** : la CA3 que PILIQI prépare est l'estimation de la première période sans CA3 à l'instant de la note (10.4).
6. **LP-68 rend « date et parts » ainsi** : la date de la décision, l'instant de sa note et la période de la demande, en plus des parts. Sans l'instant de la note, le cabinet ne peut pas appliquer la décision 4.
7. **LP-68 n'a que sa ligne dans la table 1.7**, sans fonction JS : C10 refuse une fonction d'un module qui n'est pas encore livré.
8. **La clé simple `saisi_par → users (id)` n'a plus d'objet.** Aucun compte du cabinet n'y est plus écrit. Je la garde, avec sa garde, car `isolation.test.js` compte « quatorze » clés simples déclarées (ligne 641). Sa raison dans `cahier/2` le dit (ligne 55), ainsi que le plan (ligne 2022). Pour la retirer, il faut passer à une clé composée, retirer la clé et sa garde de la liste des quatorze (`0-controle-verifier-isolation.md`, ligne 345 ; `isolation.test.js`) et mettre à jour le module 10.

### 10.10 Ce que la correction 4c remplace dans la partie 9

- 9.1 : les deux tests de la chaîne (lecture littérale) sont remis dans l'autre sens (10.1).
- 9.9.4 (« une date de dépôt strictement postérieure ») ne vaut plus : la part suit l'instant de la note (10.4).
- 9.9.9 est défait (10.9, point 1).
- 9.11 : « ancre de nouveau » revient exprès (10.1).
- Points de 9.10 fermés :
  1. la chaîne : plan, ligne 2097 ; tests, ligne 2142 ;
  2. le cabinet et la CA3 notée : LP-68, plan, lignes 400 et 3058 ;
  3. `6352` : `rp6.md`, lignes 5 et 66 ;
  4. la décision notée tard : plan, lignes 2098 et 2144 ;
  5. R21 : `cahier/1`, lignes 428 et 1429 ; plan, lignes 3003, 3041 et 3095 ;
  6. les noms sur `lignes_avoir` : plan, lignes 1644 et 1649 ;
  7. la ligne 22 du cabinet : plan, ligne 3059 ; `cahier/5`, ligne 2127 ;
  8. le lien entre la demande et la ligne 26 : 10.7.

Tests retirés ou remplacés, et pourquoi. Aucun n'est affaibli : chacun testait une règle qui a changé.
- « la CA3 de février déposée le 14/03 ou le 15/03 ne porte pas les 300 € ; déposée le 16/03, elle les porte » (plan, module 10 ; `cahier/5`, L35 ; cas 17 sexies ; `cahier/5`, L60) : ce test suivait la date de dépôt. La décision 4 suit l'instant de la note. Il est remplacé par les tests de 10.4, avec leurs limites à la seconde.
- « février déposée le 15/03 : mars, déposée le 18/04, porte les 300 € » : remplacé par le cas 17 sexies avec la note du 16/03 à 9 h.
- « décision notée le 20/04, après la note de mars : les 300 € reviennent sur la ligne 22 de mars (D20) » : il contredit la décision 4. Il devient « mars ne change pas, avril les porte ».
- « une correction de la note de mars la porte de même, une seule fois » : il devient « une correction de mars après la note ne la porte pas ; avril la porte ».
- Les deux tests de la chaîne de 4b : remis en 10.1.
- `remboursement_credit_tva.demander` : le geste est retiré ; il n'avait pas de test à lui. Les tests de la demande (10.7) le remplacent.
- « la demande changée (montant, période), refusée » devient « la demande changée (période, cadence, ou montant hors du suivi de sa déclaration), refusée », car le montant suit maintenant la déclaration. Tout autre changement reste refusé.

### 10.11 À faire vérifier par un professionnel

- Le compte `6352` « Taxe sur le chiffre d'affaires non récupérables » (PCG 2026, page 144) pour la part d'un remboursement de crédit de TVA refusée au fond. Aucun texte ne le dit pour ce cas. Où : plan, lignes 2343 et 2379 ; `cahier/5`, ligne 2130 ; `rp6.md`, ligne 66.

### 10.12 Cas à trancher par le coordinateur

1. **Remplacement refusé après une décision (décision 8).** Une correction ou une copie qui change la ligne 26 d'une période dont la demande a déjà une décision est refusée en base.
   - Pour une note, le geste affiche l'erreur.
   - Pour une copie, la tâche `declaration.accuse_recu` échoue à chaque essai et lève l'alerte dans l'« À faire » du propriétaire et du chef de mission.
   
   La CA3 acceptée par la DGFiP n'arrive alors jamais dans la société, et la période garde l'ancienne ligne. Que doit faire PILIQI ? (plan, lignes 3060 et 3094 ; `ca3_societe.md`, ligne 82)
2. **Part refusée en la forme quand la société dépose déjà sa déclaration avec elle (décision 4, sans cabinet lié).** Exemple : décision du 15/03 qui refuse 300 € en la forme, notée le 20/04. Dans la réalité, la société porte les 300 € sur la déclaration qui suit la décision, donc mars, déposée le 18/04, avec une ligne 27 tapée de 1 300 € au lieu de 1 000 €.
   - Mars est noté le 18/04. PILIQI calcule sa ligne 22 sans les 300 €, puisque la décision n'est pas encore notée. L'écart est de 300 €, au-delà de la borne : pas d'écriture, une alerte, la clôture bloquée.
   - Le 20/04, PILIQI met les 300 € sur avril. La ligne 22 d'avril vaut alors la ligne 27 de mars (1 300 €) plus 300 € : la part compte deux fois. La note réelle d'avril ne la porte pas, donc un nouvel écart de 300 € la bloque.
   - Aucune correction ne règle le cas, puisqu'une correction de mars faite après la note ne porte pas la part. L'exercice ne se clôture pas.
   
   Mes tests supposent que la ligne 27 de mars est tapée sans les 300 € (plan, ligne 2144).
3. **Même problème avec la décision 1.** Avril est noté avant mars, avec une ligne 27 réelle qui reprend le crédit de mars (par exemple 1 500 €, dont 1 000 € venus de mars). PILIQI calcule la ligne 22 d'avril à 0, puisque mars n'est ni déclaré ni noté. L'écart dépasse la borne : pas d'écriture, une alerte. Une fois mars noté, la ligne 22 d'avril vaut sa ligne 27, et l'écart disparaît. Deux choix possibles :
   - l'écriture d'avril se génère à ce moment-là, alors que les écritures « ne se recalculent jamais » ;
   - avril reste bloqué jusqu'à une correction de sa note qui ne change rien d'autre.
   
   La règle ne dit pas lequel. Mes tests ne vérifient que la chaîne, pas cette liquidation.
4. **La part refusée en la forme avec un cabinet lié.** Le cabinet la met sur la première CA3 qu'il prépare après la note. La chaîne de la société la met sur la première période sans CA3 à cet instant. La société ne voit pas quand le cabinet a préparé : LP-67 ne copie ni cet instant ni la case 22. Exemple : le cabinet prépare mars le 19/04, et la décision est notée le 20/04.
   - Le cabinet la met sur avril.
   - La société la met sur mars, qui n'avait pas encore de copie le 20/04.
   - Les liquidations des copies de mars et d'avril montrent chacune un écart de 300 € au-delà de la borne : la clôture est bloquée.
   
   Proposition : LP-67 copie aussi l'instant où le cabinet a préparé la déclaration, ou sa case 22.
5. **Demande portée par une note, avec un cabinet lié** (après la levée d'une suspension). LP-68 ne rend que les décisions des demandes portées par une copie de ce cabinet. Aucune CA3 du cabinet ne reprendra donc la part refusée en la forme d'une demande portée par une note.
6. **Le rythme de la CA3 d'un dossier (R21).** `parametres_fiscaux_dossier` n'a aucune valeur qui dise « mensuel » ou « trimestriel ». Ses paramètres sont `regime_benefices`, `imposition`, `regime_tva`, `exigibilite_tva`, `categorie_comptable` et `option`, et `regime_tva` n'a que les cinq régimes. « CA3 trimestrielle dès le 1er trimestre 2027 » ne se paramètre donc pas avec les tables telles qu'elles sont écrites. Je n'ai pas inventé de paramètre.
7. **`dossiers_cabinet.date_creation`.** Le nouveau déclencheur la lit. La colonne existe, sans rôle écrit. Seul EF-M01-01 dit que la date de création vient de l'API Sirene à la création du dossier. Aucun geste du plan ne l'écrit nommément. Sans date, la borne est le 01/01/2026.
8. **La clé simple `saisi_par`** : la garder ou la retirer (10.9, point 8).

### 10.13 Comptes et listes

- § 6.1 du plan :
  - ligne du module 10 (ligne 3983) : 10 tables, 27 unicités, 31 clés, 44 contrôles, 34 déclencheurs, dont 23 nommés ;
  - total : 418, 774, 366, 509 (215), soit 2 067 règles ;
  - phrase de la ligne 4002.
- Module 10 :
  - « Avant nettoyage » (ligne 2017) : 22, 27, 35, 26 (18), plus `ca3_societe` : 5, 4, 9, 8 (5) ;
  - titre de la liste (ligne 2035) : « 23 de `cahier/2`, et 3 que ce module y ajoute ».
- Script des listes (`outils-qc4/listes_declencheurs_nommes.py`) : les 26 modules d'accord ; total 215.

### 10.14 Sorties des contrôles

Tous lancés depuis `maquette-et-cahier/`, après la dernière modification. Les journaux sont dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/qe-controles/` (fichiers `4c-*.log`).

| Contrôle | Code de retour | Sortie |
|---|---|---|
| `python3 -B maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js` | 0 | « 255 tables lues, 239 hors partie 18, 232 générées … » ; `schema.js` de 545 325 octets |
| `python3 -B maquette/demo/build.py` | 1 | s'arrête sur C10 seul (« la règle isolation-et-lectures.md a maintenant 66 entrées feuilles de lectures permises (verifier.py en attend 68) ») et n'écrit rien |
| `python3 -B maquette/demo/build.py --publique` | 1 | même arrêt, sur C10 seul |
| `python3 -B maquette/outils/verifier.py` | 1 | C10 seul en échec, même message ; 28 notes, identiques à celles de `4b-verifier.log` |
| `node --test 'maquette/tests/base/*.test.js'` | 1 | 2 844 tests, 2 843 réussis, 1 échec : le test de C10 (`verifier.test.js`), pour la même cause |
| `python3 -B ../../outils-qc4/verifier_regle_principale.py` | 0 | « échecs : 0 » |
| `python3 -B ../../outils-lp67/construire_avec_la_regle_principale.py .` | 0 | `piliqi-demo.html` de 3 471 850 octets |
| `python3 -B ../../outils-lp67/construire_avec_la_regle_principale.py . --publique` | 0 | `piliqi-demo-publique.html` de 3 471 849 octets |
| `python3 -B outils-lp67/essais_c10.py copie/maquette-et-cahier` (depuis `modules-etapes`) | 0 | ses six assertions sont vraies, avec 67 et 68 |
| `python3 -B ../../outils-qc4/compter_6_1.py . --json ../../outils-qc4/compte.json` | 0 | les 26 lignes du § 6.1 ; total 232, 418, 774, 366, 509 (215), 2 067 règles |
| `python3 -B outils-qc4/listes_declencheurs_nommes.py copie/maquette-et-cahier` (depuis `modules-etapes`) | 0 | les 26 modules d'accord ; total 215 |

**C10 est le seul échec**, comme en 4b : la copie de `isolation-et-lectures.md` a 66 entrées, celle du dépôt principal 68. Avec la règle principale, C10 passe.

Textes périmés cherchés dans toute la copie (fichiers `.md`, `.js` et `.py`) et dans `rp6.md`. Aucun ne reste :
- « point soumis au coordinateur », « ne code pas ce refus », « lecture proposée », « qu'aucune lecture permise » ;
- « première déclaration déposée, notée ou copiée », « postérieure à `decidee_le` » ;
- « chaque période déjà déclarée gardant », « mai reste une estimation », « mai reste sans crédit » ;
- « ne se joue plus », « à nommer par ce module ».

`remboursement_credit_tva.demander` ne reste que deux fois, pour dire que le geste est retiré (plan, ligne 2097 ; `cahier/5`, ligne 1529).

Fichiers changés dans cette partie :
- le plan ;
- `cahier/1-cahier-des-charges.md` et `cahier/5-plan-de-construction.md` ;
- `cahier/2` : `0-controle-verifier-isolation.md`, `0-index.md`, `ca3_societe.md`, `remboursements_credit_tva.md` et `suspensions_societe.md` ;
- `maquette/outils/verifier.py` et `maquette/tests/base/verifier.test.js` ;
- trois fichiers régénérés : `schema.js`, `piliqi-demo.html` et `piliqi-demo-publique.html` ;
- hors de la copie :
  - `rp6.md` (20 458 caractères et 21 233 octets ; le fichier de règles passerait à 23 021 caractères et 23 883 octets, sous 40 000) et ce rapport ;
  - `outils-lp67/essais_c10.py` ;
  - les scripts de `outils-4c/`.

## 11. Correction 4d du plan comptable

Consigne : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/consigne-correction-4d.md`. Elle reporte dans la copie les décisions du coordinateur sur les points 10.12 et confirme les quatre écarts de 10.9. Les règles sont dans le dépôt principal (commits `a4377fa4` et `96c40b0a`).

J'ai travaillé dans la même copie, sur `dba405ca`, sans commit ni push. `CLAUDE.md`, `.claude/` et `stash@{0}` n'ont pas été touchés ; le stash est toujours là (`stash@{0}: On travail-modules-etapes: travail-modules-etapes`). Aucun test PHP n'a été lancé. Je n'ai ouvert aucun autre chantier.

Chaque changement est fait par un script gardé, qui vérifie que chaque texte remplacé existe une fois et une seule : `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/outils-4d/` (`g1` à `g4` pour `cahier/2`, `p1` à `p4` pour le plan, `c1` pour `cahier/5`, `c2` pour `cahier/1`, `r1` pour `rp6.md`). Seul `cahier/2-base-de-donnees/remboursements_credit_tva.md` a été réécrit en entier. Les fichiers d'avant sont gardés dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/avant-4d/`.

Les numéros de ligne de cette partie sont ceux des fichiers tels qu'ils sont maintenant. « Le plan » est `PLAN-BASE-DANS-LE-NAVIGATEUR.md`.

### 11.1 Décision 1 : une copie n'est jamais refusée

Quand la ligne 26 d'une période change (une note corrigée, ou une copie qui remplace une note), la demande de cette période devient `annulee`, avec sa décision si elle en a une. Les deux restent en historique, lisibles dans l'espace de la société. Une nouvelle demande naît du nouveau montant, sans décision, quand ce montant est positif. Avec la même ligne 26, la demande suit la déclaration et garde sa décision.

Où :
- `cahier/2`, `remboursements_credit_tva.md` :
  - `montant` ne change plus jamais ; `annulee` est un état final ;
  - l'unicité de la période ne compte que les demandes non annulées : `remboursements_credit_tva_une_demande_par_periode : (societe_id, cadence, periode) où etat <> 'annulee'` (ligne 50) ;
  - `remboursements_credit_tva_decision_datee` et `remboursements_credit_tva_decision_egale_a_la_demande` laissent une demande annulée garder sa décision (lignes 63 et 65) ;
  - phrases des déclencheurs `remboursements_credit_tva_de_sa_declaration` et `remboursements_credit_tva_decision_une_seule_fois` (lignes 78 et 79), et de la demande annulée (ligne 82) ;
  - la seconde requête « Chaînes » du contrôle de la nuit dit maintenant : la demande non annulée suit la ligne qui reste, et une demande annulée a sa remplaçante quand la nouvelle ligne 26 est positive.
- `cahier/2`, `ca3_societe.md`, ligne 82 : `ca3_societe_sa_demande_de_remboursement` annule ou fait suivre ; il ne refuse plus rien.
- Le plan : `ca3.noter` et `ca3.corriger` (ligne 2096) ; tests de la demande (ligne 2142) ; `declaration.accuse_recu` (ligne 3063) ; test de la demande d'une copie (ligne 3097).
- `cahier/5` : L35, lignes 1511, 1528 et 1529 ; L60, ligne 2131.

Les deux tests demandés sont écrits (plan, ligne 3097 ; `cahier/5`, ligne 2131) :
- une copie dont la ligne 26 diffère de celle d'une demande décidée (999 € ou 1 001 € pour 1 000 €) passe, sans alerte ; l'ancienne demande et sa décision restent lisibles, annulées ; la nouvelle n'a pas de décision ;
- une copie de même ligne 26 garde la demande et sa décision.

Les mêmes tests existent pour une note corrigée (plan, ligne 2142).

### 11.2 Décisions 2 et 4 : la décision dit la période de son report

Nouvelle colonne `remboursements_credit_tva.report_periode` (`char(7)`, AAAA-MM, nulle permise ; `remboursements_credit_tva.md`, ligne 32). Nouveau contrôle `remboursements_credit_tva_periode_du_report` (ligne 70) : la période est lisible, et elle est remplie si et seulement si la part refusée en la forme est positive.

`remboursements_credit_tva_decision_une_seule_fois` (ligne 79) refuse comme période du report :
- une période qui ne commence pas une déclaration que le régime de la société prévoit ;
- une période qui ne commence pas après la période de la demande ;
- une période dont la dernière ligne de `ca3_societe`, lue dans la société de la ligne seule, est une copie ;
- au module 11, une période notée dont l'écriture de liquidation est déjà générée.

Il laisse passer une période sans ligne, ou dont la dernière ligne est une note.

La branche du module 11 se code en L37, qui génère les liquidations des notes, avec son test (`cahier/5`, ligne 1590). L35 (ligne 1529) et L60 (ligne 2131) renvoient à L37.

Le geste `remboursement_credit_tva.noter_decision` (plan, ligne 2097) :
- l'écran propose d'office la première période qui suit celle de la demande et n'est pas encore déclarée ;
- la chaîne de la société ajoute la part à la ligne 22 de cette seule période, une seule fois ; l'instant de la note ne choisit plus aucune CA3 ;
- avec un cabinet lié, la tâche `declaration.reprendre_apres_decision` (origine `systeme`, plan, ligne 3062) remet à reprendre la CA3 de cette période quand elle est préparée et pas encore télétransmise : statut `en_preparation`, accord effacé, et un « À faire » pour l'équipe du dossier et pour le propriétaire de la société. Une CA3 déjà télétransmise ne change pas, et la tâche lève une alerte ;
- `declaration.transmettre` est refusé quand la ligne 22 de la CA3 n'est plus celle que donnent la chaîne et les décisions (ligne 3059) ;
- `declaration.preparer` lit cette seule période (ligne 3061).

Les tests demandés sont écrits :
- l'exemple de 10.12-2 (plan, ligne 2143 ; cas 17 sexies, ligne 2379 ; `cahier/5`, L35, ligne 1529, et L60, ligne 2131) : mars noté le 18/04 avec une ligne 27 de 1 300 €, la décision notée le 20/04 avec la période mars. Jusqu'au 20/04, la liquidation de mars attend. Une fois la décision notée, mars n'a plus d'écart et son écriture se génère une seule fois. Avril ne porte pas la part ;
- l'exemple de 10.12-4 (plan, ligne 3096 ; `cahier/5`, ligne 2131) : le cabinet a préparé mars le 19/04, et le propriétaire a donné son accord le 19/04. La décision est notée le 20/04 avec la période mars. La préparation revient à reprendre, l'accord tombe, et la télétransmission est refusée d'ici là. Préparée de nouveau, mars porte les 300 € une seule fois, et sa copie se liquide sans écart ;
- une période copiée choisie : refusée (plan, ligne 2143). La consigne dit « déposée ou copiée » : voir 11.10, point 4, et 11.11, point 3 ;
- une autre société : la décision d'une demande d'une autre société est introuvable, et une copie ou une note de mars dans une autre société ne change rien au choix de mars (plan, ligne 2143) ;
- aussi : la période exigée ou refusée selon la part ; la période de la demande refusée, la suivante permise ; au trimestriel, 2026-05 refusée, 2026-04 permise ; la décision notée le 16/03 avec mars, pas encore déclarée ; mars noté sans la part et liquidé, puis la décision avec mars refusée, avril permise ; la période proposée d'office ; mai jamais ; l'écriture de la décision la même quelle que soit la période.

### 11.3 Décision 3 : une liquidation attend ce dont elle dépend

L'écriture de liquidation d'une déclaration se génère une seule fois, quand chaque période d'avant est déclarée ou notée et que sa ligne 22 s'accorde à la chaîne, décisions de remboursement comprises. Une période d'avant ni déclarée ni notée fait attendre chaque période qui la suit, même quand une période déclarée après elle ancre de nouveau la chaîne du crédit (11.10, point 8). D'ici là, il n'y a ni écriture ni alerte d'écart, seulement l'« À faire » du propriétaire qui dit ce qui manque :
- « La CA3 de mars 2026 est à noter : la liquidation d'avril l'attend. » ;
- « Une décision sur le remboursement demandé pour janvier 2026 est à noter : la liquidation de mars l'attend. »

Une fois générée, l'écriture ne se recalcule jamais. Générée après le figement du mois de son dépôt, elle s'inscrit au premier jour de la première période non figée, avec « survenu le … ». Une déclaration qui en remplace une dont l'écriture attend encore n'a rien à extourner.

Où :
- le plan : ligne « CA3 déposée ou notée » de l'inventaire (ligne 2341) ; clôture (ligne 2397) ; tests (ligne 2515) ;
- `cahier/2`, `ca3_societe.md`, ligne 86 ;
- `cahier/5` : L37, ligne 1590 ; L60, ligne 2131 ; L64, ligne 2176 ;
- `rp6.md`, lignes 68 à 70 et 87.

Les tests de 10.12-3 sont écrits (plan, ligne 2515 ; `cahier/5`, lignes 1590 et 2131) :
- avril noté avant mars : avril sans écriture ni alerte d'écart, avec son « À faire » ; la clôture est refusée ;
- mars noté ensuite : l'écriture de mars, puis celle d'avril, se génèrent une seule fois ;
- une correction de mars faite ensuite : l'extourne de mars et sa nouvelle écriture ; celle d'avril ne se régénère pas ;
- une correction d'avril pendant qu'il attend : rien à extourner ;
- après la levée d'une suspension, mars ni déclaré ni noté, avril noté, qui ancre de nouveau la chaîne, et mai noté : avril et mai attendent tous deux mars ; mars noté, les trois écritures se génèrent, une seule fois chacune (plan, ligne 2515 ; `cahier/5`, lignes 1590 et 2131).

### 11.4 Décision 5 : LP-68 rend aussi les demandes notées

LP-68 rend chaque demande non annulée de la société, portée par une CA3 que ce cabinet a télétransmise ou par une note de la société, avec sa décision : la période et le montant de la demande, la date de la décision, l'instant de sa note, ses quatre parts et la période de son report. Elle ne rend jamais `demandee_le`, le compte de la dette ni l'auteur.

Où :
- table 1.7, ligne 400 ;
- module 17 : texte (ligne 3052) et tests de lecture (ligne 3095) ;
- `cahier/5`, L60, ligne 2131.

Tests : une demande portée par une note est rendue avec sa décision ; une demande sans décision rend sa période et son montant seuls ; jamais une demande annulée ; les refus (autre cabinet, lien terminé, membre hors de l'équipe, assistant, consultation) restent.

### 11.5 Décision 6 : le rythme de la CA3 d'un dossier

`parametres_fiscaux_dossier` a une nouvelle colonne `rythme_ca3` (`varchar(12)`, nulle permise ; ligne 26). Nouveau contrôle `parametres_fiscaux_dossier_rythme_du_reel` (ligne 41) : le rythme est rempli si et seulement si la ligne est `regime_tva` au réel normal, et vaut `mensuel` ou `trimestriel`. La table reste en ajout seul, avec ses trois déclencheurs : un changement de rythme ajoute une ligne `regime_tva` datée (ligne 46). Le rythme d'un client lié se lit dans la société, par LP-37.

Où :
- le plan, module 16 : nettoyage (ligne 2950), geste `parametres_fiscaux_dossier.regler` (ligne 2968), tests (ligne 3005) ;
- le plan, module 17 : `declaration.preparer` prépare au rythme en vigueur (ligne 3056) ; tests de R21 (ligne 3098) ;
- `cahier/1` : EF-M01-03 (ligne 428) ; R21 (ligne 1429), « paramétré au réel normal trimestriel à compter du 01/01/2027 » ;
- `cahier/5` : L53, lignes 2049 et 2050 ; L60, lignes 2128 et 2129.

Tests : reel_normal avec un rythme, permis ; sans rythme, refusé ; un rythme sur une autre ligne, refusé ; `MENSUEL`, `annuel` ou vide, refusés ; R21 : reel_normal trimestriel du 01/01/2027, puis reel_normal mensuel du 01/04/2027, permis ; la CA3 du premier trimestre 2027 préparée, une CA3 mensuelle de janvier 2027 refusée ; avril 2027 permise, le deuxième trimestre 2027 refusé ; un client lié lit le rythme de la société ; isolation.

### 11.6 Décision 7 : la date de création du dossier

Le geste qui crée le dossier est `dossier.creer` (plan, module 13, ligne 2721). Il lit la date au répertoire Sirene (`Services.insee.unite(siren)`, `dateCreationUniteLegale`). Elle est nulle quand le répertoire n'en donne pas, et pour un foyer fiscal. Elle n'est jamais copiée de la société cliente. Chaque relecture du répertoire pour ce dossier la relit.

Où :
- `cahier/2`, `dossiers_cabinet.md`, ligne 29 ;
- `cahier/1`, EF-M01-01 (ligne 426) ;
- `cahier/5`, L48, ligne 1897.

Test (plan, ligne 2775 ; `cahier/5`, ligne 1897) : le répertoire donne le 15/03/2026, la date vaut le 15/03/2026 ; sans date, nulle ; un SIREN inscrit dont la société a une autre date : la date du répertoire, et le même résultat que pour un SIREN libre ; un foyer fiscal : nulle.

### 11.7 Décision 8 : la clé simple `saisi_par` est retirée

`saisi_par` devient la clé composée `(societe_id, saisi_par) → users (societe_id, id)` (`remboursements_credit_tva.md`, lignes 56 et 77). Son déclencheur de garde, `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet`, est retiré.

Où :
- `0-controle-verifier-isolation.md` : la table passe à 5 déclencheurs (ligne 112) ; la clé est retirée de la liste des clés simples exceptées ; il en reste treize ;
- le plan : l'exemple de 1.3 (ligne 164) est maintenant `journal_audit.auteur_id` ; « 13 clés aujourd'hui » en 1.3 (ligne 183 ; c'était « 14 ») ; module 10 (lignes 2022 et 2055) ;
- `cahier/7-tests-de-piliqi/module-01-socle.md` : « treize » et « 13 » (lignes 4234, 11132 et 11151).

**L'inventaire de `isolation.test.js` change avec le schéma. Aucun test n'est affaibli.** L'entrée de la clé est retirée de `CLES_SIMPLES_DECLAREES`, et « quatorze » devient « treize » dans le commentaire et dans les titres des deux tests (lignes 27, 640 et 653). Les deux tests comparent toujours la liste exacte (`assert.deepEqual`) : une clé simple de trop ou de moins dans le schéma les fait échouer, comme avant. `cles-de-la-societe.test.js` (ligne 248) ne change que son message. Les tests du déclencheur retiré partent avec lui.

### 11.8 Écarts de 10.9 confirmés

Les quatre écarts sont maintenant la règle :
- les déclarations annuelles portent une demande (cadence `annuelle`) ;
- l'état `annulee` ;
- la période du report, choisie par la décision, remplace ma lecture « sans cabinet lié » ;
- LP-68 rend la date, l'instant de la note et la période.

### 11.9 Tests remplacés, et pourquoi

Aucun test n'est affaibli : chacun testait une règle qui a changé.
- Les tests de 4c qui suivaient l'instant de la note de la décision (limites à 9 h 59 min 59 s et à 10 h 00 min 01 s ; « la TVA d'avril lue le 19/04 » ; « mars ne change pas, avril les porte ») : remplacés par les tests de la période du report (11.2). Plan, ligne 2143 ; `cahier/5`, ligne 1529.
- Le cas 17 sexies (« décision notée le 16/03 à 9 h » ; « notée le 20/04 : avril les porte ») : remplacé par la période mars, choisie le 16/03 puis le 20/04. Plan, ligne 2379 ; `cahier/5`, ligne 2131.
- Les tests de 4c de la ligne 22 du cabinet (« la première CA3 préparée après la note », limites à 9 h 59 et à 10 h 01) : remplacés par les tests de la préparation qui revient à reprendre (11.2). Plan, ligne 3096 ; `cahier/5`, ligne 2131.
- Les tests de 4c où la demande suivait chaque nouveau montant (« à 800 €, 800,00 € » ; « redevient demandee ») : remplacés par l'annulation et la nouvelle demande (11.1). Plan, ligne 2142 ; `cahier/5`, ligne 1529.
- « après une décision, une correction d'une autre ligne 26 refusée », et la copie refusée avec son alerte : remplacés par « permise ; l'ancienne demande et sa décision annulées ; la nouvelle sans décision » (décision 1).
- « la demande changée (montant hors du suivi de sa déclaration), refusée » devient « le montant d'une demande changé, refusé » : le montant ne change plus jamais. Le test est plus strict.
- Les tests du déclencheur de garde de `saisi_par`, retiré avec lui (11.7).

### 11.10 Mes lectures, à confirmer

1. **« La ligne 22 s'accorde à la chaîne. »** La ligne 22 ne se note pas. Je la vérifie donc par l'écart de la liquidation. Un écart au-delà de la borne attend tant qu'une demande d'une période d'avant, non annulée, n'a pas de décision notée. Sinon, c'est l'alerte habituelle. Plan, ligne 2341 ; `ca3_societe.md`, ligne 86.
2. **Une liquidation qui attend bloque la clôture.** Plan, ligne 2397 ; `cahier/5`, ligne 2176 ; `rp6.md`, ligne 87.
3. **« Une période déjà notée, dont la ligne 27 la comprend. »** Une période notée dont l'écriture de liquidation est déjà générée n'a pas la part dans sa ligne 27 : sinon son écart l'aurait fait attendre. Elle est donc refusée comme période du report. C'est la branche du module 11 de `remboursements_credit_tva_decision_une_seule_fois`.
4. **« Déposée » se lit, dans la société, comme « copiée ».** La société ne dépose pas de CA3 dans PILIQI : la CA3 que le cabinet lié dépose y arrive en copie à l'accusé. La base refuse donc une période copiée. Voir 11.11, point 3, pour la CA3 télétransmise dont l'accusé n'est pas encore arrivé.
5. **`rythme_ca3` est une colonne de la ligne `regime_tva`**, comme `regimes_tva_societe.rythme_ca3`, pas un paramètre à part.
6. **La tâche `declaration.reprendre_apres_decision`** est une tâche système, lancée après la transaction de la décision, avec le lien et la période du report, que LP-68 rend déjà au cabinet. Elle écrit dans le dossier du lien seul. La règle dit que la préparation « revient à reprendre », sans dire qui le fait.
7. **LP-68 ne rend pas une demande annulée.** La règle (`isolation-et-lectures.md`, commit `a4377fa4`) dit « chaque remboursement demandé par une CA3 de la société, télétransmise par le cabinet ou notée », sans exclure les demandes annulées. Je les exclus : la part refusée en la forme d'une demande annulée ne revient plus sur aucune ligne 22, et le cabinet n'a rien à en faire. Plan, lignes 400, 3052 et 3095.
8. **« Chaque période d'avant »** : chaque période de la société que PILIQI connaît avant celle de la déclaration. Une période manquante fait attendre toutes celles qui la suivent, même après une période qui ancre de nouveau la chaîne (décision 1 de 4c). Test : mai attend mars comme avril (11.3).

### 11.11 Cas à trancher par le coordinateur

1. **L'écriture d'une décision dont la demande est annulée.** La règle garde la décision en historique, et rien d'enregistré ne se recalcule. Son écriture reste donc. Exemple : une demande de 1 000 €, puis une décision : 400 versés, 200 imputés, 300 refusés en la forme, 100 au fond. Ensuite, la ligne 26 passe à 999 €.
   - La liquidation corrigée extourne `44583` débit 1 000 et passe `44583` débit 999.
   - L'écriture de l'ancienne décision reste : `44583` crédit 600, `44567` débit 300.
   - Le virement de 400 a déjà crédité `44583`.
   - `44583` est alors créditeur de 1 €. Quand la décision de la nouvelle demande est notée, ses parts s'ajoutent : `44567` est débité deux fois de la part refusée en la forme, et `44583` crédité deux fois.
   
   Proposition : l'annulation génère, à sa date, l'extourne de l'écriture de la décision annulée, comme une correction extourne la liquidation qu'elle remplace. Rien ne se recalcule : c'est une écriture nouvelle. Plan, lignes 2343 et 2515 ; `remboursements_credit_tva.md`, ligne 82.
2. **LP-68 et la copie d'un cabinet précédent.** La consigne dit « télétransmise par lui ou notée », la règle « télétransmise par le cabinet ou notée ». Je l'ai lu comme « par ce cabinet ». Une demande portée par la copie d'un cabinet lié précédent n'est alors ni l'une ni l'autre. Le nouveau cabinet ne la lit donc pas. Sa CA3 de la période du report n'aura pas la part, alors que la chaîne de la société l'a. Sa copie aura un écart de cette part : alerte, clôture bloquée. Faut-il rendre toute demande non annulée de la société ? Plan, lignes 400 et 3095.
3. **CA3 télétransmise, accusé pas encore reçu.** La société ne voit pas une télétransmission avant sa copie. Une décision notée pendant ce temps avec cette période passe donc. La tâche trouve la CA3 déjà télétransmise : elle ne la change pas et lève l'alerte. Quand la copie arrive, sa ligne 22 n'a pas la part : écart, alerte, clôture bloquée. Faut-il que le geste refuse cette période, en lisant l'état de la télétransmission ? Ce serait une nouvelle lecture permise. Ou faut-il garder l'alerte, la société choisissant alors une autre période ? Mais la décision ne se change plus. Plan, lignes 2097 et 3062.
4. **Aucun geste ne relit encore le répertoire pour un dossier.** La date se relit « à chaque relecture du répertoire pour ce dossier », mais aucun geste du plan ne fait cette relecture. Je l'ai écrit tel quel, sans créer de geste. Plan, ligne 2721.

### 11.12 À faire vérifier par un professionnel

Rien de nouveau. Le compte `6352` de 10.11 reste à faire vérifier.

### 11.13 `rp6.md`

- Ligne 5 : la correction 4d est citée.
- Ligne 66 : la part refusée en la forme revient sur la ligne 22 de la période que dit la décision. C'est soit une période déjà notée, dont la ligne 27 la comprend, soit une période pas encore déclarée. Jamais une période copiée, ni une période notée dont la liquidation est déjà générée. Une demande annulée garde l'écriture déjà générée de sa décision (voir 11.11, point 1).
- Lignes 68 à 70 : la liquidation qui attend, générée une seule fois, jamais recalculée ; l'alerte seulement quand rien ne manque ; rien à extourner pour une ligne qui attend encore.
- Ligne 87 : une liquidation qui attend bloque la clôture.
- Le texte à coller fait 21 796 caractères (22 658 octets). Le fichier de règles passerait de 2 562 à 24 359 caractères (de 2 649 à 25 308 octets), sous 40 000. Ligne 3 mise à jour.
- Les lignes 66 à 70 et 87 portent aussi mes lectures de 11.10 (points 1 à 3 et 8) et le cas 11.11, point 1. Si le coordinateur en refuse une, `rp6.md` change avec elle.

### 11.14 Comptes et listes

- § 6.1 du plan :
  - module 10 (ligne 3986) : 10 tables, 27 unicités, 31 clés, 45 contrôles, 33 déclencheurs, dont 22 nommés ;
  - module 16 (ligne 3992) : 24 tables, 34, 97, 23, 17 (8) ;
  - total (ligne 4003) : 418, 774, 368, 508 (214), soit 2 068 règles ;
  - phrase de la ligne 4005.
- Module 10 :
  - « Avant nettoyage » (ligne 2017) : 22, 27, 36, 25 (17), plus `ca3_societe` : 5, 4, 9, 8 (5) ;
  - titre de la liste (ligne 2035) : « 22 de `cahier/2`, et 3 que ce module y ajoute ».
- Module 16, ligne 2944 : 23 contrôles, `parametres_fiscaux_dossier_rythme_du_reel` compris.
- Les 26 lignes du § 6.1 sont égales à celles que calcule le script.
- Script des listes (`outils-qc4/listes_declencheurs_nommes.py`) : les 26 modules d'accord ; total 214.

### 11.15 Sorties des contrôles

Tous lancés depuis `maquette-et-cahier/`, après la dernière modification. Les journaux sont dans `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/qe-controles/` (fichiers `4d-*.log`).

| Contrôle | Code de retour | Sortie |
|---|---|---|
| `python3 -B maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js` | 0 | « 255 tables lues, 239 hors partie 18, 232 générées … » ; `schema.js` de 545 644 octets |
| `python3 -B maquette/demo/build.py` | 1 | s'arrête sur C10 seul (« la règle isolation-et-lectures.md a maintenant 66 entrées feuilles de lectures permises (verifier.py en attend 68) ») et n'écrit rien |
| `python3 -B maquette/demo/build.py --publique` | 1 | même arrêt, sur C10 seul |
| `python3 -B maquette/outils/verifier.py` | 1 | C10 seul en échec, même message ; 28 notes ; le journal est identique à `4c-verifier.log` |
| `node --test 'maquette/tests/base/*.test.js'` | 1 | 2 844 tests, 2 843 réussis, 1 échec : le test de C10 (`verifier.test.js`), pour la même cause |
| `python3 -B ../../outils-qc4/verifier_regle_principale.py` | 0 | « échecs : 0 » |
| `python3 -B ../../outils-lp67/construire_avec_la_regle_principale.py .` | 0 | `piliqi-demo.html` de 3 472 169 octets |
| `python3 -B ../../outils-lp67/construire_avec_la_regle_principale.py . --publique` | 0 | `piliqi-demo-publique.html` de 3 472 168 octets |
| `python3 -B outils-lp67/essais_c10.py copie/maquette-et-cahier` (depuis `modules-etapes`) | 0 | ses six assertions sont vraies, avec 67 et 68 |
| `python3 -B outils-qc4/compter_6_1.py copie/maquette-et-cahier/ --json qe-controles/4d-compte.json` (depuis `modules-etapes`) | 0 | les 26 lignes du § 6.1 ; total 232, 418, 774, 368, 508 (214), 2 068 règles |
| `python3 -B outils-qc4/listes_declencheurs_nommes.py copie/maquette-et-cahier` (depuis `modules-etapes`) | 0 | les 26 modules d'accord ; total 214 |

**C10 est le seul échec**, comme en 4b et 4c : la copie de `isolation-et-lectures.md` a 66 entrées, celle du dépôt principal 68. Avec la règle principale, C10 passe.

Aucun dossier `__pycache__` dans la copie.

Textes périmés cherchés dans toute la copie (fichiers `.md`, `.js`, `.py` et `.html`) et dans `rp6.md`. Aucun ne reste :
- « première CA3 que PILIQI prépare après », « première préparée après la note », « préparée avant la note », « sans CA3 à l'instant », « à l'instant de la note », « lue le 19/04 » ;
- « redevient demandee », « qui changerait le montant », « refusée quand elle changerait » ;
- « cas soumis au coordinateur », « point soumis », « à confirmer par le coordinateur » ;
- « quatorze » et « 14 clés » pour les clés simples (la dernière, plan, ligne 183, corrigée en « 13 clés »).

Ce qui reste, exprès :
- « 9 h 59 » et « 10 h 01 » ne restent que pour dire que ces tests de 4c sont remplacés (plan, lignes 2143 et 3096 ; `cahier/5`, lignes 1529 et 2131) ;
- `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet` ne reste que pour dire qu'il est retiré (plan, ligne 2022).

Fichiers changés dans cette partie :
- le plan ;
- `cahier/1-cahier-des-charges.md` et `cahier/5-plan-de-construction.md` ;
- `cahier/2` : `0-controle-verifier-isolation.md`, `0-index.md`, `ca3_societe.md`, `dossiers_cabinet.md`, `parametres_fiscaux_dossier.md` et `remboursements_credit_tva.md` ;
- `cahier/7-tests-de-piliqi/module-01-socle.md` ;
- `maquette/tests/base/isolation.test.js` et `maquette/tests/base/cles-de-la-societe.test.js` ;
- trois fichiers régénérés : `schema.js`, `piliqi-demo.html` et `piliqi-demo-publique.html` ;
- hors de la copie : `rp6.md`, ce rapport, et les scripts de `outils-4d/`.
