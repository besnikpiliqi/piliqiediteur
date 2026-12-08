# `tetes_journal_audit`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : `tetes_journal_audit`
- Migration existante : `database/migrations/2026_10_02_100009_create_tetes_journal_audit_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `tetes_journal_audit`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TeteJournalAudit, sans scope (verrou de chaîne, société explicite)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — |  |
| `categorie` | varchar(30) | non | — |  |
| `sequence` | bigint | non | 0 |  |
| `empreinte` | char(64) | oui | — |  |
| `reprise_sequence` | bigint | oui | — |  |
| `reprise_empreinte` | char(64) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - tetes_journal_audit_etablissement : (etablissement_id, categorie) où etablissement_id IS NOT NULL
  - tetes_journal_audit_societe : (societe_id, categorie) où etablissement_id IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `tetes_journal_audit_sans_suppression_delete`
  - `tetes_journal_audit_sans_suppression_truncate`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'tetes_journal_audit' where not exists (select 1 from pg_constraint c where c.conrelid = 'tetes_journal_audit'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Établissement dans la société de la ligne
select t.id from tetes_journal_audit t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
-- Chaînes
-- tetes_journal_audit : la tête de chaque chaîne est sa dernière entrée, dans sa société et son établissement
select t.id from tetes_journal_audit t where not (t.reprise_sequence is not distinct from t.sequence and t.reprise_empreinte is not distinct from t.empreinte) and not exists (select 1 from journal_audit j where j.societe_id = t.societe_id and j.etablissement_id is not distinct from t.etablissement_id and j.categorie = t.categorie and j.sequence = t.sequence and j.empreinte = t.empreinte);
```
