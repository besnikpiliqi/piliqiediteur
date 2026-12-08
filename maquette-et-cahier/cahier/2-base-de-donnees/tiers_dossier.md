# `tiers_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M02-03

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TiersDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-03
- Rôle : Un tiers du dossier, sous son compte collectif.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_collectif` | varchar(10) | non | — | 401, 404, 411 |
| `compte_auxiliaire` | varchar(17) | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `siren` | char(9) | oui | — |  |
| `numero_tva` | varchar(20) | oui | — |  |
| `iban_chiffre` | text | oui | — |  |
| `conditions_reglement` | varchar(100) | oui | — |  |
| `compte_defaut` | varchar(10) | oui | — |  |
| `code_tva_defaut` | varchar(10) | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, compte_auxiliaire)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'tiers_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'tiers_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from tiers_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```
