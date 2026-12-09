# `affectations_operations_bancaires`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : AffectationOperationBancaire · BelongsToSociete
- État : nouvelle
- Source : Plan, module 11, seconde partie (étape 5) ; décision de l'éditeur du 09/12/2026 (toute la comptabilité) ; cahier/4, CS1
- Rôle : Une part d'une opération bancaire de la société, affectée à un document ou à un compte : le rapprochement bancaire, d'où naît le journal de banque (L57).

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | désigne la ligne hors de la base (jamais son id) |
| `societe_id` | bigint | non | — | société de la ligne |
| `operation_id` | bigint | non | — | opération bancaire de la société |
| `montant` | bigint | non | — | centimes, du signe de l'opération (négatif pour un débit), ou du signe contraire pour une contre-passation |
| `etablissement_id` | bigint | oui | — | établissement de la facture d'achat ou de l'avoir, ou de la caisse dont la remise est créditée |
| `facture_achat_id` | bigint | oui | — | facture d'achat payée : lettrée au compte du fournisseur |
| `avoir_fournisseur_id` | bigint | oui | — | avoir du fournisseur remboursé |
| `charge_id` | bigint | oui | — | charge payée |
| `compte_num` | varchar(20) | oui | — | compte de contrepartie, pour une remise (`530`, `5112`, `5115`, `5116`, `5117`, `5118`), des frais, un virement interne ou une recette sans document |
| `compte_aux_num` | varchar(40) | oui | — | compte auxiliaire de la contrepartie, quand son compte en prend |
| `libelle` | varchar(255) | non | — |  |
| `contre_passe_id` | bigint | oui | — | part qu'elle contre-passe ; une erreur se corrige ainsi, jamais par un effacement |
| `affectee_par` | bigint | non | — | compte auteur |
| `affectee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'affectation, `ValidDate` de son écriture de banque |

- Unicités : 
  - (uuid)
  - (societe_id, id)
  - affectations_operations_bancaires_une_contre_passation : (societe_id, contre_passe_id) où contre_passe_id IS NOT NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, operation_id) → operations_bancaires (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id)
  - (societe_id, charge_id) → charges (societe_id, id)
  - (societe_id, contre_passe_id) → affectations_operations_bancaires (societe_id, id)
  - (societe_id, affectee_par) → users (societe_id, id)
- Contraintes : 
  - `affectations_operations_bancaires_une_contrepartie` : `num_nonnulls(facture_achat_id, avoir_fournisseur_id, charge_id, compte_num) = 1`
  - `affectations_operations_bancaires_piece_de_son_etablissement` : `(facture_achat_id IS NULL AND avoir_fournisseur_id IS NULL) OR etablissement_id IS NOT NULL`
  - `affectations_operations_bancaires_montant_non_nul` : `montant <> 0`
  - `affectations_operations_bancaires_compte_lisible` : `compte_num IS NULL OR compte_num ~ '^[1-8][0-9]{2,19}$'`
  - `affectations_operations_bancaires_auxiliaire_d_un_compte` : `compte_aux_num IS NULL OR compte_num IS NOT NULL`
- Déclencheurs : 
  - `affectations_operations_bancaires_ajout_seul_delete`
  - `affectations_operations_bancaires_ajout_seul_update`
  - `affectations_operations_bancaires_ajout_seul_truncate`
  - `affectations_operations_bancaires_dans_son_operation`
  - `affectations_operations_bancaires_contre_passation_exacte`
  - `affectations_operations_bancaires_contrepartie_valide`
  - `affectations_operations_bancaires_compte_qui_tient_la_comptabilite`
- Ce que font ses déclencheurs : 
  - `affectations_operations_bancaires_dans_son_operation` : refuse une part dont le signe n'est pas celui de son opération (hors contre-passation), et toute part qui porterait la somme des parts de l'opération au-delà de son montant ; l'opération est verrouillée pendant le contrôle.
  - `affectations_operations_bancaires_contre_passation_exacte` : refuse une contre-passation qui n'a pas la même opération, la même contrepartie et le montant opposé de la part qu'elle contre-passe, ou qui contre-passe une contre-passation.
  - `affectations_operations_bancaires_contrepartie_valide` : refuse une facture d'achat ou un avoir du fournisseur non validé, une charge non validée, un compte que refuserait `lignes_ecriture_societe_compte_connu`, et une affectation dans un exercice dont la tenue n'est pas piliqi ou qui est clos.
  - `affectations_operations_bancaires_compte_qui_tient_la_comptabilite` : refuse `affectee_par` qui n'est pas le propriétaire de la société ou son expert-comptable déclaré non retiré ; jamais un compte d'un cabinet, un administrateur, un comptable, un vendeur ni un observateur.
- Une opération dont la somme des parts n'égale pas son montant est « à affecter » : elle se montre à part, n'entre pas dans le FEC et bloque la clôture de l'exercice (EF-M12-02).
- La date de l'écriture de banque est la date de l'opération (`EcritureDate`), ou le premier jour de la première période non figée, avec « survenu le … » (CS1).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'affectations_operations_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'affectations_operations_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from affectations_operations_bancaires t join operations_bancaires r on r.id = t.operation_id where r.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from affectations_operations_bancaires t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from affectations_operations_bancaires t join charges r on r.id = t.charge_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from affectations_operations_bancaires t join affectations_operations_bancaires r on r.id = t.contre_passe_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from affectations_operations_bancaires t join users u on u.id = t.affectee_par where u.societe_id <> t.societe_id;
-- Document de son établissement
select t.id from affectations_operations_bancaires t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id is distinct from t.etablissement_id;
-- Document de son établissement
select t.id from affectations_operations_bancaires t join avoirs_fournisseur r on r.id = t.avoir_fournisseur_id where r.etablissement_id is distinct from t.etablissement_id;
```
