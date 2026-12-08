# `comptes_expert_comptable`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : `comptes_expert_comptable`
- Migration existante : `database/migrations/2026_10_02_100027_create_comptes_expert_comptable_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `comptes_expert_comptable`
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : CompteExpertComptable · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `lien_id` | bigint | non | — |  |
| `user_id` | bigint | non | — | unique |
| `jeton_hache` | char(64) | oui | — | unique |
| `jeton_expire_le` | timestamptz | oui | — |  |
| `mot_de_passe_choisi_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (user_id)
  - (jeton_hache)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `comptes_expert_comptable_coherents`
  - `comptes_expert_comptable_sans_suppression_delete`
  - `comptes_expert_comptable_sans_suppression_truncate`
- L'expert-comptable déclaré lit les pièces sur une page « Ventes et achats » de l'espace de la société, en lecture seule : ni suivi des pièces, ni questions (S77), ni graphique (Q3 B).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'comptes_expert_comptable' where not exists (select 1 from pg_constraint c where c.conrelid = 'comptes_expert_comptable'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from comptes_expert_comptable t join liens_cabinet r on r.id = t.lien_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from comptes_expert_comptable t join users r on r.id = t.user_id where r.societe_id <> t.societe_id;
```
