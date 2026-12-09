# `operations_bancaires`

- Partie : [11 · Banque et comptabilité de la société](partie-11-banque-de-la-societe.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Section 4.2 du cahier ; EF-M05-01, EF-M05-02

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : OperationBancaire · BelongsToSociete
- État : nouvelle
- Source : Section 4.2 du cahier ; EF-M05-01, EF-M05-02
- Rôle : Une opération d'un relevé de la société, en ajout seul.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `compte_bancaire_id` | bigint | non | — |  |
| `date_operation` | date | non | — |  |
| `date_valeur` | date | oui | — |  |
| `libelle` | varchar(255) | non | — |  |
| `montant` | bigint | non | — | centimes, négatif pour un débit |
| `reference_externe` | varchar(100) | non | — | identifiant de l'opération chez la banque |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (societe_id, compte_bancaire_id, reference_externe)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, compte_bancaire_id) → comptes_bancaires_societe (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `operations_bancaires_ajout_seul_delete`
  - `operations_bancaires_ajout_seul_truncate`
  - `operations_bancaires_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'operations_bancaires' where not exists (select 1 from pg_constraint c where c.conrelid = 'operations_bancaires'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from operations_bancaires t join comptes_bancaires_societe r on r.id = t.compte_bancaire_id where r.societe_id <> t.societe_id;
```
