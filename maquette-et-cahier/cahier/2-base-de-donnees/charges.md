# `charges`

- Partie : [10 · Charges et TVA](partie-10-charges-et-tva.md)
- Niveau : Société
- Nom dans le code existant : `charges`
- Migration existante : `database/migrations/2026_10_15_100002_create_charges_table.php`
- État : à changer
- Ce qui change : une correction d'une charge validée garde la charge et sa pièce, et crée une extourne et une charge nouvelle liées à elle, avec le motif (S94)
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `charges`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : Charge · BelongsToSociete
- État : à changer : une correction d'une charge validée garde la charge et sa pièce, et crée une extourne et une charge nouvelle liées à elle, avec le motif (S94)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — |  |
| `type` | varchar(40) | oui | — |  |
| `type_de_la_societe_id` | bigint | oui | — |  |
| `fournisseur` | varchar(120) | oui | — |  |
| `fournisseur_cle` | varchar(120) | oui | — |  |
| `fournisseur_identifiant` | varchar(30) | oui | — |  |
| `numero_piece` | varchar(60) | oui | — |  |
| `numero_piece_cle` | varchar(60) | oui | — |  |
| `date_piece` | date | non | — |  |
| `date_paiement` | date | oui | — |  |
| `mois_tva` | char(7) | non | — |  |
| `mois_tva_fixe` | boolean | non | false |  |
| `fournisseur_hors_france` | boolean | non | false |  |
| `vehicule_utilitaire` | boolean | oui | — |  |
| `note` | text | oui | — |  |
| `etat` | varchar(30) | non | — |  |
| `origine` | varchar(20) | non | — |  |
| `total_ht` | bigint | non | 0 |  |
| `total_tva` | bigint | non | 0 |  |
| `total_ttc` | bigint | non | 0 |  |
| `total_tva_deductible` | bigint | non | 0 |  |
| `tva_a_verifier` | boolean | non | false |  |
| `deposee_par` | bigint | non | — |  |
| `deposee_par_nom` | varchar(255) | non | — |  |
| `validee_par` | varchar(20) | oui | — |  |
| `validee_par_compte` | bigint | oui | — |  |
| `validee_par_nom` | varchar(255) | oui | — |  |
| `validee_le` | timestamptz | oui | — |  |
| `motif_renvoi` | text | oui | — |  |
| `renvoyee_par` | bigint | oui | — |  |
| `renvoyee_par_nom` | varchar(255) | oui | — |  |
| `renvoyee_le` | timestamptz | oui | — |  |
| `corrections` | integer | non | 0 |  |
| `corrigee_le` | timestamptz | oui | — |  |
| `charge_corrigee_id` | bigint | oui | — | charge validée que celle-ci corrige |
| `nature_correction` | varchar(20) | oui | — | extourne, remplacement ou avoir_fournisseur (avoir d'un fournisseur sur la charge corrigée, déposé et validé comme une charge) |
| `motif_correction` | text | oui | — | motif de la correction |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - charges_fournisseur_et_numero_uniques : (societe_id, fournisseur_cle, numero_piece_cle) où fournisseur_cle IS NOT NULL AND numero_piece_cle IS NOT NULL
  - charges_identifiant_et_numero_uniques : (societe_id, fournisseur_identifiant, numero_piece_cle) où fournisseur_identifiant IS NOT NULL AND numero_piece_cle IS NOT NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, deposee_par) → users (societe_id, id)
  - validee_par_compte → users (id) ; clé simple : le cabinet lié valide et renvoie les charges du client ; gardée par `charges_comptes_de_la_societe_ou_de_son_cabinet`
  - renvoyee_par → users (id) ; clé simple : le cabinet lié valide et renvoie les charges du client ; gardée par `charges_comptes_de_la_societe_ou_de_son_cabinet`
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, type_de_la_societe_id) → types_de_charge_de_la_societe (societe_id, id)
  - (societe_id, charge_corrigee_id) → charges (societe_id, id)
- Contraintes : 
  - `charges_type_connu` : `type IS NULL OR type IN ('loyer', 'electricite', 'gaz', 'eau', 'telephone_internet', 'assurances', 'honoraires', 'entretien_reparations', 'fournitures', 'carburant', 'vehicule_tourisme', 'hebergement', 'repas_receptions', 'cadeaux', 'transport_personnes', 'frais_bancaires', 'publicite', 'transport_marchandises', 'sous_traitance', 'location_materiel', 'formation', 'abonnements_logiciels', 'autres')`
  - `charges_un_seul_type` : `(type IS NULL) <> (type_de_la_societe_id IS NULL)`
  - `charges_etat_connu` : `etat IN ('piece_sans_chiffres', 'a_valider', 'validee', 'renvoyee')`
  - `charges_origine_connue` : `origine IN ('client', 'comptable', 'plateforme')`
  - `charges_validation_connue` : `validee_par IS NULL OR validee_par IN ('cabinet', 'expert_comptable', 'proprietaire')`
  - `charges_validee_avec_sa_validation` : `(etat = 'validee') = (validee_par IS NOT NULL) AND (validee_par IS NULL) = (validee_le IS NULL) AND (validee_par IS NULL) = (validee_par_compte IS NULL)`
  - `charges_renvoyee_avec_son_mot` : `(etat = 'renvoyee') = (motif_renvoi IS NOT NULL) AND (motif_renvoi IS NULL) = (renvoyee_le IS NULL)`
  - `charges_vehicule_du_carburant` : `(type IS NOT DISTINCT FROM 'carburant') = (vehicule_utilitaire IS NOT NULL)`
  - `charges_mois_tva_lisible` : `mois_tva ~ '^[0-9]{4}-(0[1-9]|1[0-2])$'`
  - `charges_montants_positifs` : `total_ht >= 0 AND total_tva >= 0 AND total_ttc >= 0 AND total_tva_deductible >= 0 AND total_tva_deductible <= total_tva`
  - `charges_fournisseur_et_sa_cle` : `(fournisseur IS NULL) = (fournisseur_cle IS NULL) AND (numero_piece IS NULL) = (numero_piece_cle IS NULL)`
  - `charges_correction_entiere` : `(charge_corrigee_id IS NULL) = (nature_correction IS NULL) AND (charge_corrigee_id IS NULL) = (motif_correction IS NULL)`
  - `charges_nature_de_correction_connue` : `nature_correction IS NULL OR nature_correction IN ('extourne', 'remplacement', 'avoir_fournisseur')`
- Déclencheurs : 
  - `charges_coherente`
  - `charges_d_une_societe_a_etablissements`
  - `charges_validee_figee`
  - `charges_validee_jamais_effacee`
  - `charges_correction_d_une_charge_validee`
  - `charges_comptes_de_la_societe_ou_de_son_cabinet`
  - `charges_societe_active`
- charges_societe_active : refuse l'ajout d'une charge et tout changement d'une charge (dépôt, saisie, validation, renvoi, correction, avoir d'un fournisseur) d'une société suspendue, résiliée, révoquée ou close (`societes.statut` autre que active, ou `close_le` posé), quel que soit le compte, cabinet lié et expert-comptable déclaré compris : une telle société ne fait plus que consulter ses charges (`charges-et-tva.md`, règles G du 09/12/2026) ; une charge d'un établissement fermé ou cédé d'une société active reste permise.
- charges_comptes_de_la_societe_ou_de_son_cabinet : refuse un compte (validee_par_compte, renvoyee_par) qui n'est ni un compte de la société de la ligne ni un compte d'un cabinet que liens_cabinet lie à cette société.
- validee_par : cabinet, expert_comptable ou proprietaire ; le propriétaire ne valide que quand aucun comptable ne valide les charges de sa société.
- deposee_par peut être un vendeur, pour ses seules notes de frais (« Charges : déposer mes notes de frais », S82).
- Si le mois de TVA de la charge est déjà déclaré (S98), l'extourne et la charge nouvelle prennent le mois en cours, sinon le mois de la charge (S94).
- Avoir d'un fournisseur sur une charge validée (`charges-et-tva.md`) : une charge de nature avoir_fournisseur, rattachée à la charge par `charge_corrigee_id`, qu'elle ne modifie jamais ; ses totaux, positifs, sont ceux de la note d'avoir et viennent en moins ; sa TVA déductible se réduit dans la proportion de celle de la charge (nature, prorata) ; elle compte au mois de la date de sa note, ou au mois en cours quand celui-ci est déjà déclaré ; `charges_correction_d_une_charge_validee` refuse un avoir sur une charge qui n'est pas validée, ou qui rend plus que ce qui reste de la charge, ses avoirs précédents déduits, au HT et à la TVA de chaque taux ; son écriture : `401` (ou le compte du fournisseur de la charge) débit TTC, comptes de la charge crédit (HT et TVA non déductible), `44566` ou `44562` crédit de la TVA déductible réduite (plan, module 11, seconde partie).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'charges' where not exists (select 1 from pg_constraint c where c.conrelid = 'charges'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from charges t join users u on u.id = t.deposee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité
select t.id from charges t join users u on u.id = t.validee_par_compte where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Compte cité
select t.id from charges t join users u on u.id = t.renvoyee_par where u.societe_id <> t.societe_id and not exists (select 1 from liens_cabinet l where l.societe_id = t.societe_id and l.cabinet_id = u.societe_id);
-- Établissement dans la société de la ligne
select t.id from charges t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from charges t join types_de_charge_de_la_societe r on r.id = t.type_de_la_societe_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from charges t join charges r on r.id = t.charge_corrigee_id where r.societe_id <> t.societe_id;
```
