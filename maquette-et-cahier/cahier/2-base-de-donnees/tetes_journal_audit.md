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
