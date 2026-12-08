# `ecarts_sirene`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : `ecarts_sirene`
- Migration existante : `database/migrations/2026_10_02_100015_create_ecarts_sirene_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `ecarts_sirene`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : EcartSirene · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `etablissement_id` | bigint | oui | — |  |
| `motif` | text | non | — |  |
| `negatif` | boolean | non | — |  |
| `signale_le` | timestamptz | non | — |  |
| `verifie_le` | timestamptz | oui | — |  |
| `verifie_par` | bigint | oui | — |  |
| `verifie_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - ecarts_sirene_motif_unique : (societe_id, md5(motif))
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, verifie_par) → users (societe_id, id)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'ecarts_sirene' where not exists (select 1 from pg_constraint c where c.conrelid = 'ecarts_sirene'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from ecarts_sirene t join users u on u.id = t.verifie_par where u.societe_id <> t.societe_id;
-- Établissement dans la société de la ligne
select t.id from ecarts_sirene t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
