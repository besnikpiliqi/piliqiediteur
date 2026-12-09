# `preuves_operation`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `preuves_operation`
- Migration existante : `database/migrations/2026_10_03_100007_create_preuves_operation_table.php`
- État : à changer
- Ce qui change : « Établie par » obligatoire ; une preuve fausse s'annule par une ligne de `annulations_preuve_operation` (G4)

## Description

- Ancien nom : `preuves_operation`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PreuveOperation · BelongsToEtablissement
- État : à changer : « Établie par » obligatoire ; une preuve fausse s'annule par une ligne de `annulations_preuve_operation` (G4)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_id` | bigint | non | — |  |
| `type` | varchar(30) | non | — |  |
| `reference` | varchar(100) | non | — |  |
| `date_document` | date | oui | — |  |
| `emetteur` | varchar(150) | non | — | « Établie par » : qui a délivré la preuve, obligatoire (G4) ; deux preuves d'une livraison intracommunautaire ont deux émetteurs différents, ni la société ni le client, sinon la preuve reste incomplète et rappelée, sans bloquer la vente |
| `note_par` | bigint | oui | — |  |
| `note_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, note_par) → users (societe_id, id)
  - (etablissement_id, facture_id) → factures (etablissement_id, id)
- Contraintes : 
  - `preuves_operation_emetteur_ecrit` : `emetteur ~ '\S'`
- Déclencheurs : 
  - `preuves_operation_ajout_seul_delete`
  - `preuves_operation_ajout_seul_truncate`
  - `preuves_operation_ajout_seul_update`
- Une preuve notée par erreur ne s'efface ni ne change : son annulation, avec son motif, est une ligne de `annulations_preuve_operation`, et la preuve annulée ne compte plus (G4).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'preuves_operation' where not exists (select 1 from pg_constraint c where c.conrelid = 'preuves_operation'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from preuves_operation t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.note_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from preuves_operation t join affectations a on a.user_id = t.note_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from preuves_operation t join factures r on r.id = t.facture_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from preuves_operation t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
