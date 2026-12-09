# Troisième correction du plan comptable : rapport

Travail fait dans la copie `/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/copie/maquette-et-cahier/` (branche `travail-modules-etapes`, à partir du commit `0a441796`). Aucun commit, aucun push. `CLAUDE.md`, `.claude/` et le `stash@{0}` de la copie n'ont pas été touchés : le stash est toujours là. Aucun test PHP n'a été lancé.

Les numéros de ligne ci-dessous sont ceux des fichiers tels qu'ils sont maintenant. « Plan » désigne `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, et `cahier/2` le dossier `cahier/2-base-de-donnees/`.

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
