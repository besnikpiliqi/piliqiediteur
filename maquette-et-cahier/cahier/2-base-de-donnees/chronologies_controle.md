# `chronologies_controle`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M23-02 ; EF-M23-07 ; étude de la partie 18 : uuid (C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ChronologieControle · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M23-02 ; EF-M23-07
- Rôle : Un événement d'un contrôle fiscal ou URSSAF.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `mission_id` | bigint | non | — |  |
| `nature` | varchar(10) | non | — | fiscal ou urssaf |
| `evenement` | varchar(150) | non | — |  |
| `survenu_le` | date | non | — |  |
| `echeance_le` | date | oui | — |  |
| `piece_dossier_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, mission_id) → missions_dossier (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'chronologies_controle' where not exists (select 1 from pg_constraint c where c.conrelid = 'chronologies_controle'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from chronologies_controle t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from chronologies_controle t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from chronologies_controle t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
```
