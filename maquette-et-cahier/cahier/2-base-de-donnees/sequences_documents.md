# `sequences_documents`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Établissement
- Nom dans le code existant : `sequences_documents`
- Migration existante : `database/migrations/2026_10_02_100017_create_sequences_documents_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `sequences_documents`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : SequenceDocument, sans scope (verrou de numérotation, établissement explicite)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `type_document` | varchar(40) | non | — |  |
| `period_key` | varchar(20) | non | '' |  |
| `prefixe` | varchar(30) | non | '' |  |
| `prochain_numero` | bigint | non | 1 |  |
| `rembourrage` | smallint | non | 6 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - sequences_documents_unique : (etablissement_id, type_document, period_key)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : aucune
- Déclencheurs : aucun
- Une suite par établissement, par type de document et par période ; le livre de police y prend la suite de ses numéros d'ordre (type livre_de_police).
- Les fiches de stock y prennent leur série (type fiche_stock), par établissement et par année, continue et sans trou, le numéro donné à la validation (étude de la partie 19, M19.52).
- sequences_documents_unique porte le nom que lui donne le schéma réel : le nom de Laravel dépasserait les 63 octets d'un nom de PostgreSQL.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'sequences_documents' where not exists (select 1 from pg_constraint c where c.conrelid = 'sequences_documents'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```
