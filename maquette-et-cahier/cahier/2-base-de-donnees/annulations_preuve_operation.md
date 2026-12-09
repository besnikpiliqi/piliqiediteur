# `annulations_preuve_operation`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : G4 (`territoires-et-ventes-hors-de-france.md`, « Preuves d'export et de livraison » : une preuve notée par erreur s'annule par une annulation tracée, en ajout seul)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : AnnulationPreuveOperation · BelongsToEtablissement
- État : nouvelle
- Source : G4 (`territoires-et-ventes-hors-de-france.md`, « Preuves d'export et de livraison » : une preuve notée par erreur s'annule par une annulation tracée, en ajout seul)
- Rôle : L'annulation d'une preuve d'export ou de livraison notée par erreur : son auteur, son instant et son motif ; la preuve reste, et ne compte plus.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la preuve |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `preuve_operation_id` | bigint | non | — | la preuve annulée, de cet établissement |
| `motif` | text | non | — | motif de l'annulation, obligatoire |
| `annulee_par` | bigint | oui | — | compte qui a l'autorisation de noter les preuves et l'annule |
| `annulee_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | non | — | instant de l'annulation |

- Unicités : 
  - (etablissement_id, preuve_operation_id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, annulee_par) → users (societe_id, id)
  - (etablissement_id, preuve_operation_id) → preuves_operation (etablissement_id, id)
- Contraintes : 
  - `annulations_preuve_operation_motif_ecrit` : `motif ~ '\S'`
- Déclencheurs : 
  - `annulations_preuve_operation_ajout_seul_delete`
  - `annulations_preuve_operation_ajout_seul_truncate`
  - `annulations_preuve_operation_ajout_seul_update`
- Une seule annulation par preuve : deux annulations de la même preuve en même temps n'en gardent qu'une, l'autre est refusée par l'unicité (geste `preuve.annuler`, module 7).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'annulations_preuve_operation' where not exists (select 1 from pg_constraint c where c.conrelid = 'annulations_preuve_operation'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from annulations_preuve_operation t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.annulee_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from annulations_preuve_operation t join affectations a on a.user_id = t.annulee_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from annulations_preuve_operation t join preuves_operation r on r.id = t.preuve_operation_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from annulations_preuve_operation t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
