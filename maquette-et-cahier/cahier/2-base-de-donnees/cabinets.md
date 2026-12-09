# `cabinets`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : `cabinets`
- Migration existante : `database/migrations/2026_10_02_100021_create_cabinets_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `cabinets`
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Cabinet · BelongsToSociete
- État : existe
- Étude : à revoir après l'étude de l'équipe du cabinet

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | unique |
| `code_activite` | varchar(6) | oui | — |  |
| `nomenclature_activite` | varchar(10) | oui | — |  |
| `activite_controlee_le` | timestamptz | oui | — |  |
| `numero_ordre` | varchar(30) | oui | — |  |
| `conseil_regional_ordre` | varchar(100) | oui | — |  |
| `ordre_demande_le` | timestamptz | oui | — |  |
| `ordre_verifie_le` | timestamptz | oui | — |  |
| `ordre_voie` | varchar(20) | oui | — |  |
| `ordre_refuse_le` | timestamptz | oui | — |  |
| `ordre_motif_refus` | varchar(255) | oui | — |  |
| `ordre_retire_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (societe_id)
- Clés étrangères : 
  - societe_id → societes (id)
- Contraintes : aucune
- Déclencheurs : 
  - `cabinets_de_type_cabinet`
  - `cabinets_sans_suppression_delete`
  - `cabinets_sans_suppression_truncate`
- numero_ordre et conseil_regional_ordre sont ceux du cabinet ; plusieurs signataires inscrits à l'Ordre, chacun avec son numéro, sont à revoir après l'étude de l'équipe du cabinet (Q2).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'cabinets' where not exists (select 1 from pg_constraint c where c.conrelid = 'cabinets'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
```
