# `missions_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M01-09 ; EF-M23-03

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : MissionDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-09 ; EF-M23-03
- Rôle : Une mission du dossier, reliée à sa lettre de mission.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `type` | varchar(30) | non | — | tenue, presentation, examen_limite, social, juridique, conseil, attestation, audit_contractuel, ecf, assistance_controle, foyer_fiscal |
| `lettre_mission_id` | bigint | oui | — |  |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `statut` | varchar(20) | non | en_cours | en_cours, terminee |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, lettre_mission_id) → lettres_mission (societe_id, id)
- Contraintes : 
  - `missions_dossier_statut_connu` : `statut IN ('en_cours', 'terminee')`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'missions_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'missions_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from missions_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from missions_dossier t join lettres_mission r on r.id = t.lettre_mission_id where r.societe_id <> t.societe_id;
```
