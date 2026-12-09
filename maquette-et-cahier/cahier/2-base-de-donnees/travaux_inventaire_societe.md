# `travaux_inventaire_societe`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Plan, module 11, seconde partie (étape 5), « Inventaire » ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/1, EF-M10-01 à EF-M10-09, RG-M10-01 à RG-M10-03 ; cahier/4, CS1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TravailInventaireSociete · BelongsToSociete
- État : nouvelle
- Source : Plan, module 11, seconde partie (étape 5), « Inventaire » ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/1, EF-M10-01 à EF-M10-09, RG-M10-01 à RG-M10-03 ; cahier/4, CS1
- Rôle : Un travail d'inventaire d'un exercice de la société tenu dans PILIQI (facture non parvenue, facture à établir, charge ou produit constaté d'avance, charge à payer, produit à recevoir, provision, dépréciation, stock de clôture d'un établissement, reclassement d'une créance, impôt sur les bénéfices) ; sa validation écrit son écriture d'inventaire au journal `IN` de `ecritures_societe`.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société de la ligne |
| `exercice_id` | bigint | non | — | exercice dont la clôture porte ce travail |
| `etablissement_id` | bigint | oui | — | établissement du stock, de sa dépréciation, du client d'une facture à établir, de la facture d'un produit constaté d'avance ou d'une créance ; vide pour un travail de la société |
| `type` | varchar(30) | non | — | fnp, fae, cca, pca, charge_a_payer, produit_a_recevoir, provision, depreciation_stock, depreciation_creance, reclassement_creance, stock ou impot |
| `objet` | varchar(255) | non | — | libellé du travail, repris dans son écriture |
| `compte_bilan` | varchar(20) | non | — | compte de bilan : `408`, `418`, `486`, `487`, une dette ou une créance à payer ou à recevoir, `15…`, `39…`, `491…`, `416` ou `462`, `37`, `444` |
| `compte_resultat` | varchar(20) | oui | — | compte de charge ou de produit ; pour une provision ou une dépréciation, le compte de dotation (`6815`, `6865`, `6875` ou `6817`), la reprise allant au compte `78…` de même suffixe ; vide pour un reclassement |
| `fournisseur_id` | bigint | oui | — | fiche du fournisseur d'une facture non parvenue (auxiliaire `F` et son uuid court) |
| `fournisseur_nom` | varchar(120) | oui | — | nom du fournisseur d'une facture non parvenue sans fiche, comme celui d'une charge (auxiliaire `FC` et le SHA-256 de sa clé) ; ni fiche ni nom : `FC-DIVERS` |
| `client_id` | bigint | oui | — | client d'une facture à établir, d'un reclassement ou d'une dépréciation de créance (auxiliaire `C` et son uuid court) |
| `facture_id` | bigint | oui | — | facture émise d'un produit constaté d'avance, ou dont le reste dû est reclassé ou déprécié |
| `charge_id` | bigint | oui | — | charge validée d'une charge constatée d'avance |
| `piece_ref` | varchar(60) | non | — | référence de la pièce justificative (PCG, art. 1032-1) : bon de livraison, contrat, état du stock, courrier d'un litige |
| `piece_date` | date | non | — |  |
| `montant` | bigint | non | — | centimes : hors taxe d'une facture non parvenue ou à établir (RG-M10-01) ; part constatée d'avance, hors taxe ; charge à payer, produit à recevoir, impôt ; solde d'une provision ou d'une dépréciation à la clôture ; reste dû TTC reclassé ; valeur du stock de l'établissement à la date de clôture |
| `montant_tva` | bigint | non | 0 | centimes : TVA d'une facture non parvenue (`44586`) ou à établir (`44587`) ; 0 pour tout autre travail |
| `periode_debut` | date | oui | — | début de la période couverte par la pièce d'une charge ou d'un produit constaté d'avance |
| `periode_fin` | date | oui | — | fin de cette période |
| `prorata` | varchar(5) | oui | — | jours ou mois (EF-M10-02) |
| `base_prorata` | bigint | oui | — | centimes : hors taxe de la pièce à partager entre les exercices |
| `suite_de_id` | bigint | oui | — | même provision ou même dépréciation à la clôture de l'exercice précédent |
| `variation` | bigint | oui | — | centimes, signé : `montant` moins celui de la suite, ou moins `montant_ouverture`, ou moins zéro ; positif, une dotation ; négatif, une reprise ; calculé une fois à la validation |
| `montant_ouverture` | bigint | oui | — | centimes : solde d'ouverture d'une provision ou d'une dépréciation venue d'à-nouveaux extérieurs (FEC remis, balance), sans travail de l'exercice précédent ; vide sinon |
| `statut` | varchar(15) | non | propose | propose, valide, ecarte ou annule |
| `ecriture_id` | bigint | oui | — | écriture d'inventaire écrite à la validation ; pour un stock, l'écriture de variation de l'exercice, commune à ses lignes de stock |
| `saisi_par` | bigint | non | — | compte auteur, ou le propriétaire pour un travail que PILIQI propose |
| `saisi_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `valide_le` | timestamptz | oui | — |  |
| `valide_par` | bigint | oui | — |  |
| `valide_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `annule_le` | timestamptz | oui | — | annulation avant la clôture : son écriture est extournée le même jour |
| `annule_par` | bigint | oui | — |  |
| `annule_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - travaux_inventaire_societe_un_stock_par_etablissement : (societe_id, exercice_id, etablissement_id) où type = 'stock' AND statut IN ('propose', 'valide')
  - travaux_inventaire_societe_une_suite : (societe_id, suite_de_id) où suite_de_id IS NOT NULL AND statut IN ('propose', 'valide')
  - travaux_inventaire_societe_une_ecriture : (societe_id, ecriture_id) où ecriture_id IS NOT NULL AND type <> 'stock'
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, exercice_id) → exercices_comptables (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, fournisseur_id) → fournisseurs (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
  - (societe_id, charge_id) → charges (societe_id, id)
  - (societe_id, suite_de_id) → travaux_inventaire_societe (societe_id, id)
  - (societe_id, ecriture_id) → ecritures_societe (societe_id, id)
  - (societe_id, saisi_par) → users (societe_id, id)
  - (societe_id, valide_par) → users (societe_id, id)
  - (societe_id, annule_par) → users (societe_id, id)
- Contraintes : 
  - `travaux_inventaire_societe_type_connu` : `type IN ('fnp', 'fae', 'cca', 'pca', 'charge_a_payer', 'produit_a_recevoir', 'provision', 'depreciation_stock', 'depreciation_creance', 'reclassement_creance', 'stock', 'impot')`
  - `travaux_inventaire_societe_comptes_de_son_type` : `(type <> 'fnp' OR (compte_bilan = '408' AND compte_resultat ~ '^6[0-5][0-9]{1,18}$')) AND (type <> 'fae' OR (compte_bilan = '418' AND compte_resultat ~ '^70[0-9]{1,18}$')) AND (type <> 'cca' OR (compte_bilan = '486' AND compte_resultat ~ '^6[0-5][0-9]{1,18}$')) AND (type <> 'pca' OR (compte_bilan = '487' AND compte_resultat ~ '^7[0-5][0-9]{1,18}$')) AND (type <> 'charge_a_payer' OR (compte_bilan IN ('4282', '4286', '4382', '4386', '4486', '1688') AND compte_resultat ~ '^6[0-6][0-9]{1,18}$')) AND (type <> 'produit_a_recevoir' OR (compte_bilan IN ('2768', '4287', '4387', '4487', '4687') AND compte_resultat ~ '^7[0-6][0-9]{1,18}$')) AND (type <> 'provision' OR (compte_bilan ~ '^15[0-9]{1,18}$' AND compte_resultat IN ('6815', '6865', '6875'))) AND (type <> 'depreciation_stock' OR (compte_bilan ~ '^39[0-9]{0,18}$' AND compte_resultat = '6817')) AND (type <> 'depreciation_creance' OR (compte_bilan ~ '^491[0-9]{0,17}$' AND compte_resultat = '6817')) AND (type <> 'reclassement_creance' OR (compte_bilan IN ('416', '462') AND compte_resultat IS NULL)) AND (type <> 'stock' OR (compte_bilan = '37' AND compte_resultat = '6037')) AND (type <> 'impot' OR (compte_bilan = '444' AND compte_resultat ~ '^695[0-9]{0,17}$'))`
  - `travaux_inventaire_societe_tiers_de_son_type` : `(fournisseur_id IS NULL OR type = 'fnp') AND (fournisseur_nom IS NULL OR (type = 'fnp' AND fournisseur_id IS NULL)) AND ((type = 'fae' OR type = 'reclassement_creance' OR type = 'depreciation_creance') = (client_id IS NOT NULL)) AND (facture_id IS NULL OR type = 'pca' OR type = 'reclassement_creance' OR type = 'depreciation_creance') AND (facture_id IS NOT NULL OR (type <> 'reclassement_creance' AND type <> 'depreciation_creance')) AND (charge_id IS NULL OR type = 'cca') AND (etablissement_id IS NOT NULL OR (type <> 'stock' AND type <> 'depreciation_stock' AND client_id IS NULL AND facture_id IS NULL)) AND (etablissement_id IS NULL OR type = 'stock' OR type = 'depreciation_stock' OR client_id IS NOT NULL OR facture_id IS NOT NULL)`
  - `travaux_inventaire_societe_montants` : `montant >= 0 AND montant_tva >= 0 AND (montant_tva = 0 OR type = 'fnp' OR type = 'fae') AND (montant > 0 OR type = 'provision' OR type = 'depreciation_stock' OR type = 'depreciation_creance' OR type = 'stock')`
  - `travaux_inventaire_societe_prorata_entier` : `(periode_debut IS NULL) = (periode_fin IS NULL) AND (periode_fin IS NULL) = (prorata IS NULL) AND (prorata IS NULL) = (base_prorata IS NULL) AND (prorata IS NULL OR (prorata IN ('jours', 'mois') AND (type = 'cca' OR type = 'pca') AND periode_debut <= periode_fin AND base_prorata >= montant))`
  - `travaux_inventaire_societe_variation_des_provisions` : `(type = 'provision' OR type = 'depreciation_stock' OR type = 'depreciation_creance') = (variation IS NOT NULL) AND (suite_de_id IS NULL OR variation IS NOT NULL) AND (montant_ouverture IS NULL OR (variation IS NOT NULL AND suite_de_id IS NULL AND montant_ouverture > 0))`
  - `travaux_inventaire_societe_statut_et_ecriture` : `statut IN ('propose', 'valide', 'ecarte', 'annule') AND (statut = 'propose' OR statut = 'ecarte') = (valide_le IS NULL) AND (valide_le IS NULL) = (valide_par IS NULL) AND (valide_par IS NULL) = (valide_par_nom IS NULL) AND (statut = 'annule') = (annule_le IS NOT NULL) AND (annule_le IS NULL) = (annule_par IS NULL) AND (annule_par IS NULL) = (annule_par_nom IS NULL) AND (ecriture_id IS NULL OR statut = 'valide' OR statut = 'annule') AND (statut <> 'valide' OR ecriture_id IS NOT NULL OR variation = 0 OR type = 'stock')`
- Déclencheurs : 
  - `travaux_inventaire_societe_valide_ni_change_ni_efface`
  - `travaux_inventaire_societe_de_la_tenue_piliqi`
  - `travaux_inventaire_societe_pieces_de_son_travail`
  - `travaux_inventaire_societe_suite_de_l_exercice_precedent`
  - `travaux_inventaire_societe_ecriture_de_son_travail`
  - `travaux_inventaire_societe_compte_qui_tient_la_comptabilite`
- Ce que font ses déclencheurs : 
  - `travaux_inventaire_societe_valide_ni_change_ni_efface` : refuse tout changement d'un travail validé, sauf son annulation (statut `annule` et ses trois colonnes), et tout changement d'un travail écarté ou annulé ; refuse l'effacement d'un travail validé, écarté ou annulé ; un travail proposé que le compte a saisi s'efface, un travail que PILIQI propose s'écarte.
  - `travaux_inventaire_societe_de_la_tenue_piliqi` : refuse un travail dans un exercice dont la tenue n'est pas piliqi (un exercice repris l'est), ou qui est clos ; refuse, pour un stock, une `piece_date` autre que le dernier jour de l'exercice ; refuse une période d'une charge ou d'un produit constaté d'avance qui ne commence pas au plus tard le dernier jour de l'exercice et ne finit pas après lui.
  - `travaux_inventaire_societe_pieces_de_son_travail` : refuse une charge non validée ; une facture qui n'est pas émise, n'est pas au client du travail, ou date d'après la clôture ; le reclassement ou la dépréciation d'une créance au-delà du reste dû TTC de sa facture à la date de clôture ; un produit constaté d'avance au-delà du hors-taxe de sa facture.
  - `travaux_inventaire_societe_suite_de_l_exercice_precedent` : refuse une suite qui n'est pas un travail validé de l'exercice qui précède celui du travail, de même type, même compte de bilan, même établissement et même facture ; refuse une `variation` différente de `montant` moins celui de la suite, ou, sans suite, de `montant` moins `montant_ouverture` (zéro s'il est vide) ; refuse un `montant_ouverture` dans un exercice dont les à-nouveaux ne viennent pas d'un FEC remis ou d'une balance (`a_nouveaux_societe.valider`), ou dont la somme, pour un compte de bilan, dépasse le solde de ce compte dans ses à-nouveaux.
  - `travaux_inventaire_societe_ecriture_de_son_travail` : refuse une écriture qui n'est pas validée, d'origine inventaire, au journal `IN` de l'exercice du travail et datée de son dernier jour ; dont `a_extourner` n'est pas vrai pour fnp, fae, cca, pca, charge_a_payer, produit_a_recevoir et reclassement_creance, et faux pour les autres types (RG-M10-02) ; dont le total des débits n'est pas `montant` plus `montant_tva` (fnp, fae), `montant` (cca, pca, charge_a_payer, produit_a_recevoir, reclassement_creance, impot) ou la valeur absolue de `variation` (provision, dépréciation) ; pour un stock, toutes les lignes de stock validées de l'exercice portent la même écriture.
  - `travaux_inventaire_societe_compte_qui_tient_la_comptabilite` : refuse `saisi_par`, `valide_par` et `annule_par` qui ne sont pas le propriétaire de la société ou son expert-comptable déclaré non retiré ; jamais un compte d'un cabinet, un administrateur, un comptable, un vendeur ni un observateur (proposition de QE15, plan, partie 5, en attente de la réponse de l'éditeur).
- L'écriture de chaque type (lignes, sens, auxiliaires) se calcule par `base/calculs/inventaire.js` (L62), la même fonction pour `travaux_inventaire` du dossier d'un cabinet (module 17) ; elle s'écrit dans `ecritures_societe` et `lignes_ecriture_societe`, validée dans la transaction de `inventaire_societe.valider`, avec le numéro suivant du journal `IN`.
- Les écritures « à extourner » s'extournent d'elles-mêmes à la dernière étape de la clôture, après les à-nouveaux, au journal `IN` de l'exercice suivant tenu dans PILIQI, datées de son premier jour (`ecritures_societe.extourne_de_id`, une seule fois) ; une provision, une dépréciation, un stock et l'impôt ne s'extournent pas : ils se reprennent ou varient d'un exercice à l'autre par leur suite (RG-M10-02).
- La variation des stocks : une écriture par exercice, à la validation de l'étape « stock » (toutes les lignes de stock proposées validées ensemble, sous verrou de l'exercice) : `6037` débit et `37` crédit du solde débiteur de `37` avant elle, puis `37` débit et `6037` crédit de la somme des `montant` des lignes de stock ; une paire nulle ne s'écrit pas, et deux paires nulles ne donnent aucune écriture.
- Le journal d'audit de la société inscrit chaque validation, annulation et mise à l'écart, catégorie « opérations ».

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'travaux_inventaire_societe' where not exists (select 1 from pg_constraint c where c.conrelid = 'travaux_inventaire_societe'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from travaux_inventaire_societe t join exercices_comptables r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from travaux_inventaire_societe t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire_societe t join fournisseurs r on r.id = t.fournisseur_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire_societe t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from travaux_inventaire_societe t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from travaux_inventaire_societe t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire_societe t join travaux_inventaire_societe r on r.id = t.suite_de_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire_societe t join ecritures_societe r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from travaux_inventaire_societe t join users u on u.id = t.saisi_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from travaux_inventaire_societe t join users u on u.id = t.valide_par where u.societe_id <> t.societe_id;
-- Compte cité
select t.id from travaux_inventaire_societe t join users u on u.id = t.annule_par where u.societe_id <> t.societe_id;
-- Chaînes
-- travaux_inventaire_societe : un travail validé a son écriture d'inventaire, sauf une provision ou une dépréciation sans variation et un stock sans valeur
select t.id from travaux_inventaire_societe t where t.statut = 'valide' and t.ecriture_id is null and coalesce(t.variation, 1) <> 0 and not (t.type = 'stock' and t.montant = 0);
```
