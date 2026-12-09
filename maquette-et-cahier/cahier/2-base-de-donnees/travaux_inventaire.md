# `travaux_inventaire`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M10-01 à EF-M10-10 ; plan, module 17 : mêmes types, mêmes comptes et même calcul que `travaux_inventaire_societe` (module 11, seconde partie), stock du client lu par LP-39 (décision de l'éditeur du 09/12/2026) ; quatrième contrôle du plan comptable, D2 (aucune TVA sous les trois régimes sans TVA, refusée par les gestes du module 17)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TravailInventaire · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M10-01 à EF-M10-10 ; plan, module 17 : mêmes types, mêmes comptes et même calcul que `travaux_inventaire_societe` (module 11, seconde partie), stock du client lu par LP-39 (décision de l'éditeur du 09/12/2026)
- Rôle : Un travail d'inventaire de fin d'exercice du dossier d'un client.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `type` | varchar(30) | non | — | fnp, fae, avoir_a_recevoir, avoir_a_etablir, cca, pca, charge_a_payer, produit_a_recevoir, provision, depreciation_stock, depreciation_creance, reclassement_creance, stock ou impot (les congés payés sont une charge à payer en `4282` et `4382`, EF-M10-08) |
| `objet` | varchar(255) | non | — |  |
| `compte_bilan` | varchar(20) | non | — | compte de bilan, les mêmes que `travaux_inventaire_societe` |
| `compte_resultat` | varchar(20) | oui | — | compte de charge, de produit ou de dotation ; vide pour un reclassement |
| `compte_aux_num` | varchar(40) | oui | — | compte auxiliaire du dossier (fournisseur d'une facture non parvenue ou d'un avoir à recevoir, client d'une facture ou d'un avoir à établir ou d'une créance) |
| `compte_aux_lib` | varchar(255) | oui | — | nom du tiers, figé |
| `montant` | bigint | non | — | centimes, comme `travaux_inventaire_societe.montant` (pour une facture non parvenue, un avoir à recevoir et une charge constatée d'avance, le hors taxe plus la TVA non déductible) ; pour un stock `37`, la valeur à la date de clôture des stocks des établissements que le lien ouvre, lue par LP-39 et figée à la validation ; pour un stock `31` à `35`, la valeur de l'état d'inventaire que le cabinet saisit (proposition de QE21, en attente) |
| `montant_tva` | bigint | non | 0 | centimes, comme `travaux_inventaire_societe.montant_tva` : TVA déductible d'une facture non parvenue ou d'un avoir à recevoir (`44586`), au prorata de déduction du client ; TVA d'une facture ou d'un avoir à établir (`44587`) (RG-M10-01) ; 0 pour l'un et l'autre quand le client est en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée au dernier jour de l'exercice : `inventaire.saisir` et `inventaire.valider` (module 17) refusent tout autre montant, le régime d'un client lié se lisant dans ses réglages fiscaux communs par LP-37 (aucun déclencheur de cette table ne lit la société du client) |
| `periode_debut` | date | oui | — |  |
| `periode_fin` | date | oui | — |  |
| `prorata` | varchar(5) | oui | — | jours ou mois (EF-M10-02, paramètre du dossier) |
| `base_prorata` | bigint | oui | — | centimes, au sens de `montant` : le hors taxe plus la TVA non déductible pour une charge, le hors taxe pour un produit |
| `suite_de_id` | bigint | oui | — | même provision ou dépréciation à la clôture de l'exercice précédent du dossier |
| `variation` | bigint | oui | — | centimes, signé : `montant` moins celui de la suite, ou moins `montant_ouverture`, ou moins zéro ; dotation si positif, reprise si négatif |
| `montant_ouverture` | bigint | oui | — | centimes : solde d'ouverture d'une provision ou d'une dépréciation venue des à-nouveaux du dossier sans travail de l'exercice précédent du dossier (premier exercice du dossier tenu dans PILIQI) ; vide sinon |
| `piece_dossier_id` | bigint | oui | — |  |
| `statut` | varchar(15) | non | propose | propose, a_decider, valide ou ecarte (EF-M10-07) |
| `ecriture_id` | bigint | oui | — |  |
| `extourne_ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - travaux_inventaire_une_suite : (societe_id, suite_de_id) où suite_de_id IS NOT NULL AND statut IN ('propose', 'a_decider', 'valide')
  - travaux_inventaire_un_stock_par_exercice : (societe_id, dossier_id, exercice_id, compte_bilan) où type = 'stock' AND statut IN ('propose', 'a_decider', 'valide')
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
  - (societe_id, suite_de_id) → travaux_inventaire (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
  - (societe_id, extourne_ecriture_id) → ecritures (societe_id, id)
- Contraintes : 
  - `travaux_inventaire_type_connu` : `type IN ('fnp', 'fae', 'avoir_a_recevoir', 'avoir_a_etablir', 'cca', 'pca', 'charge_a_payer', 'produit_a_recevoir', 'provision', 'depreciation_stock', 'depreciation_creance', 'reclassement_creance', 'stock', 'impot')`
  - `travaux_inventaire_comptes_de_son_type` : `(type <> 'fnp' OR (compte_bilan = '408' AND compte_resultat ~ '^6[0-6][0-9]{1,18}$')) AND (type <> 'fae' OR (compte_bilan = '418' AND compte_resultat ~ '^70[0-9]{1,18}$')) AND (type <> 'avoir_a_recevoir' OR (compte_bilan = '4098' AND compte_resultat ~ '^6[0-5][0-9]{1,18}$')) AND (type <> 'avoir_a_etablir' OR (compte_bilan = '4198' AND compte_resultat ~ '^70[0-9]{1,18}$')) AND (type <> 'cca' OR (compte_bilan = '486' AND compte_resultat ~ '^6[0-6][0-9]{1,18}$')) AND (type <> 'pca' OR (compte_bilan = '487' AND compte_resultat ~ '^7[0-6][0-9]{1,18}$')) AND (type <> 'charge_a_payer' OR (compte_bilan IN ('4282', '4284', '4286', '4382', '4386', '44811', '44812', '4681', '1688') AND (compte_bilan <> '4284' OR compte_resultat ~ '^691[0-9]{0,17}$') AND (compte_bilan = '4284' OR compte_resultat ~ '^6[0-6][0-9]{1,18}$'))) AND (type <> 'produit_a_recevoir' OR (compte_bilan IN ('2768', '439', '4482', '4672') AND compte_resultat ~ '^7[0-6][0-9]{1,18}$')) AND (type <> 'provision' OR (compte_bilan ~ '^15[0-9]{1,18}$' AND compte_resultat IN ('6815', '6865', '6875'))) AND (type <> 'depreciation_stock' OR (compte_bilan ~ '^39[0-9]{0,18}$' AND compte_resultat = '6817')) AND (type <> 'depreciation_creance' OR (compte_bilan ~ '^491[0-9]{0,17}$' AND compte_resultat = '6817')) AND (type <> 'reclassement_creance' OR (compte_bilan IN ('416', '462') AND compte_resultat IS NULL)) AND (type <> 'stock' OR (compte_bilan = '31' AND compte_resultat = '6031') OR (compte_bilan = '32' AND compte_resultat = '6032') OR (compte_bilan = '33' AND compte_resultat = '7133') OR (compte_bilan = '34' AND compte_resultat = '7134') OR (compte_bilan = '35' AND compte_resultat = '7135') OR (compte_bilan = '37' AND compte_resultat = '6037')) AND (type <> 'impot' OR (compte_bilan = '444' AND compte_resultat ~ '^695[0-9]{0,17}$')) AND (compte_resultat IS NOT NULL OR type = 'reclassement_creance')`
  - `travaux_inventaire_montants` : `montant >= 0 AND montant_tva >= 0 AND (montant_tva = 0 OR type IN ('fnp', 'fae', 'avoir_a_recevoir', 'avoir_a_etablir')) AND (montant > 0 OR type IN ('provision', 'depreciation_stock', 'depreciation_creance', 'stock'))`
  - `travaux_inventaire_prorata_entier` : `(periode_debut IS NULL) = (periode_fin IS NULL) AND (periode_fin IS NULL) = (prorata IS NULL) AND (prorata IS NULL) = (base_prorata IS NULL) AND (prorata IS NULL OR (prorata IN ('jours', 'mois') AND (type = 'cca' OR type = 'pca') AND periode_debut <= periode_fin AND base_prorata >= montant))`
  - `travaux_inventaire_variation_des_provisions` : `(type = 'provision' OR type = 'depreciation_stock' OR type = 'depreciation_creance') = (variation IS NOT NULL) AND (suite_de_id IS NULL OR variation IS NOT NULL) AND (montant_ouverture IS NULL OR (variation IS NOT NULL AND suite_de_id IS NULL AND montant_ouverture > 0))`
  - `travaux_inventaire_statut_connu` : `statut IN ('propose', 'a_decider', 'valide', 'ecarte') AND (ecriture_id IS NULL OR statut = 'valide') AND (extourne_ecriture_id IS NULL OR ecriture_id IS NOT NULL)`
- Déclencheurs : 
  - `travaux_inventaire_suite_de_l_exercice_precedent`
  - `travaux_inventaire_ecriture_de_son_travail`
- Ce que font ses déclencheurs : 
  - `travaux_inventaire_suite_de_l_exercice_precedent` : refuse une suite qui n'est pas un travail validé du même dossier, de l'exercice qui précède celui du travail, de même type et même compte de bilan ; refuse une `variation` différente de `montant` moins celui de la suite, ou, sans suite, de `montant` moins `montant_ouverture` (zéro s'il est vide) ; refuse un `montant_ouverture` quand l'exercice précédent du dossier a un travail validé de même type et même compte de bilan, ou dont la somme, pour un compte de bilan, dépasse le solde de ce compte dans les à-nouveaux de l'exercice du dossier.
  - `travaux_inventaire_ecriture_de_son_travail` : refuse une écriture qui n'est pas une écriture validée du dossier et de l'exercice du travail, datée de son dernier jour ; une extourne qui n'est pas datée du premier jour de l'exercice suivant du dossier, ou qui s'attache à un travail de provision, de dépréciation, de stock ou d'impôt (RG-M10-02) ; une écriture dont le total des débits n'est pas `montant` plus `montant_tva` (fnp, fae, avoir_a_recevoir, avoir_a_etablir), `montant` (cca, pca, charge_a_payer, produit_a_recevoir, reclassement_creance, impot) ou la valeur absolue de `variation` (provision, dépréciation).
- L'écriture de chaque type se calcule par `base/calculs/inventaire.js` (module 11, seconde partie), la même fonction que pour la société, avec la même variation par compte de stock ; le cabinet ne lit jamais les écritures de la société, et son travail de stock `37` lit les stocks du client par LP-39 à la date de clôture, sans les compter ni les changer : le cabinet n'écrit rien dans le stock (décision de l'éditeur du 9 décembre 2026, commit 99d0e18a).
- PILIQI ne propose aucune suite d'une provision ou d'une dépréciation dont le `montant` validé est zéro (proposition de QE22, en attente) ; il ne propose aucun travail de stock `31` à `35` (proposition de QE21, en attente).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'travaux_inventaire' where not exists (select 1 from pg_constraint c where c.conrelid = 'travaux_inventaire'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from travaux_inventaire t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join travaux_inventaire r on r.id = t.suite_de_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join ecritures r on r.id = t.extourne_ecriture_id where r.societe_id <> t.societe_id;
```
