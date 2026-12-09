# `attestations`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M15-04 ; EF-M23-01 à EF-M23-06

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Attestation · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M15-04 ; EF-M23-01 à EF-M23-06
- Étude : à revoir après l'étude de l'équipe du cabinet
- Rôle : Une attestation ou un rapport de mission.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `mission_id` | bigint | oui | — |  |
| `nature` | varchar(30) | non | — | presentation, examen_limite, particuliere, ecf, procedures_convenues, audit_contractuel |
| `objet` | varchar(255) | non | — |  |
| `donnees` | jsonb | non | — | montants repris des écritures validées |
| `date_extraction` | timestamptz | non | — |  |
| `signee_le` | timestamptz | oui | — |  |
| `signee_par` | bigint | oui | — | expert-comptable signataire |
| `signee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `empreinte_pdf` | char(64) | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, signee_par) → users (societe_id, id)
  - (societe_id, mission_id) → missions_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `attestations_signee_figee`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'attestations' where not exists (select 1 from pg_constraint c where c.conrelid = 'attestations'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from attestations t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from attestations t join users r on r.id = t.signee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from attestations t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
```
