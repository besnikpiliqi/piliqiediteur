# `pieces_verification`

- Partie : [2 · Vérification de la société et journal d'audit](partie-02-verification-et-audit.md)
- Niveau : Société
- Nom dans le code existant : `pieces_verification`
- Migration existante : `database/migrations/2026_10_02_100014_create_pieces_verification_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `pieces_verification`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PieceVerification · BelongsToSociete
- État : existe
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `type` | varchar(30) | non | — |  |
| `nom` | varchar(255) | non | — |  |
| `type_mime` | varchar(30) | non | — |  |
| `taille` | integer | non | — |  |
| `chemin` | varchar(255) | oui | — |  |
| `empreinte` | char(64) | non | — |  |
| `analysee_le` | timestamptz | non | — |  |
| `bloquee_le` | timestamptz | oui | — |  |
| `menace` | varchar(255) | oui | — |  |
| `deposee_par` | bigint | non | — |  |
| `deposee_par_nom` | varchar(255) | non | — |  |
| `deposee_le` | timestamptz | non | — |  |
| `effacee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : aucune autre que la clé primaire
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, deposee_par) → users (societe_id, id)
- Contraintes : 
  - `pieces_verification_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `pieces_verification_sans_suppression_delete`
  - `pieces_verification_sans_suppression_truncate`
- S26 : garder l'original tel qu'il est reçu, à côté de la copie nettoyée, est à revoir après l'étude des points de loi.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'pieces_verification' where not exists (select 1 from pg_constraint c where c.conrelid = 'pieces_verification'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Compte cité
select t.id from pieces_verification t join users u on u.id = t.deposee_par where u.societe_id <> t.societe_id;
```
