# `propositions_ecriture`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M03-04 ; EF-M03-06 ; EF-M03-08 ; étude de la partie 16 : clé au dossier (M16.44), uuid (M16.45)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PropositionEcriture · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M03-04 ; EF-M03-06 ; EF-M03-08 ; étude de la partie 16 (M16.44, M16.45)
- Rôle : L'écriture proposée pour une pièce.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne la proposition dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `piece_dossier_id` | bigint | non | — |  |
| `journal_id` | bigint | non | — |  |
| `tiers_id` | bigint | oui | — |  |
| `lignes` | jsonb | non | — | écriture proposée |
| `confiance` | smallint | non | — | centièmes de point |
| `raison` | varchar(255) | non | — | pourquoi cette proposition |
| `statut` | varchar(20) | non | proposee | proposee, validee, rejetee |
| `ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, dossier_id, piece_dossier_id) → pieces_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, journal_id) → journaux_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, tiers_id) → tiers_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, ecriture_id) → ecritures (societe_id, dossier_id, id)
- Contraintes : 
  - `propositions_ecriture_confiance` : `confiance BETWEEN 0 AND 10000`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'propositions_ecriture' where not exists (select 1 from pg_constraint c where c.conrelid = 'propositions_ecriture'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from propositions_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join journaux_dossier r on r.id = t.journal_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join tiers_dossier r on r.id = t.tiers_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from propositions_ecriture t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
```
