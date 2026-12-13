# `formalites`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M20-07 ; EF-M16-05 ; étude de la partie 18 : uuid ; la formalité se fait sur le guichet unique, hors de PILIQI, et se note avec son récépissé (D3, C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Formalite · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M20-07 ; EF-M16-05
- Rôle : Une formalité au guichet unique.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `operation_id` | bigint | non | — |  |
| `guichet` | varchar(30) | non | guichet_unique |  |
| `reference` | varchar(100) | oui | — |  |
| `statut` | varchar(15) | non | preparee | preparee, transmise, validee, rejetee, kbis_a_jour |
| `transmise_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, operation_id) → operations_juridiques (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'formalites' where not exists (select 1 from pg_constraint c where c.conrelid = 'formalites'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from formalites t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from formalites t join operations_juridiques r on r.id = t.operation_id where r.societe_id <> t.societe_id;
```
