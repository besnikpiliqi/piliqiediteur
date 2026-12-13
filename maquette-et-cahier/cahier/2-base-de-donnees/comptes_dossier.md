# `comptes_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M02-01 ; EF-M02-02 ; étude de la partie 16 : clé au dossier (M16.44), uuid (M16.45)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : CompteDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M02-01 ; EF-M02-02 ; étude de la partie 16 (M16.44, M16.45)
- Rôle : Le plan comptable du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne le compte dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `numero` | varchar(10) | non | — |  |
| `libelle` | varchar(150) | non | — |  |
| `collectif` | boolean | non | false |  |
| `lettrable` | boolean | non | false |  |
| `code_tva` | varchar(10) | oui | — |  |
| `ferme_le` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (uuid)
  - (dossier_id, numero)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `comptes_dossier_comptes_supprimes_refuses`
- comptes_dossier_comptes_supprimes_refuses : pour un exercice ouvert depuis le 1er janvier 2025, les comptes supprimés par le règlement ANC 2022-06 sont refusés (EF-M02-02).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'comptes_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```
