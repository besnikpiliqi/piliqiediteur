# `temps_passes`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M17-04 ; section 4.2

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TempsPasse · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M17-04 ; section 4.2
- Rôle : Le temps passé sur un dossier, lu aussi par le client lié.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `mission_id` | bigint | oui | — |  |
| `user_id` | bigint | non | — | membre du cabinet |
| `jour` | date | non | — |  |
| `minutes` | integer | non | — |  |
| `nature` | varchar(30) | oui | — |  |
| `commentaire` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, mission_id) → missions_dossier (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : 
  - `temps_passes_minutes` : `minutes > 0`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'temps_passes' where not exists (select 1 from pg_constraint c where c.conrelid = 'temps_passes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from temps_passes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from temps_passes t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from temps_passes t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```
