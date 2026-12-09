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
