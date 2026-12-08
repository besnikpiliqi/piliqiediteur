# `declarations_prealables`

- Partie : [8 · Livre de police](partie-08-livre-de-police.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; code pénal, art. R. 321-1

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : DeclarationPrealable · BelongsToSociete
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; code pénal, art. R. 321-1
- Rôle : Le récépissé de la déclaration de l'activité à la préfecture ; l'ancienne reste quand une nouvelle la remplace.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société de la ligne |
| `numero_recepisse` | varchar(50) | non | — | numéro du récépissé |
| `date_recepisse` | date | non | — |  |
| `prefecture` | varchar(150) | non | — | préfecture ou sous-préfecture |
| `remplacee_par` | bigint | oui | — | déclaration qui la remplace |
| `saisie_par` | bigint | non | — | propriétaire ou administrateur de toute la société |
| `saisie_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - declarations_prealables_une_en_cours : (societe_id) où remplacee_par IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, remplacee_par) → declarations_prealables (societe_id, id)
  - (societe_id, saisie_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `declarations_prealables_sans_suppression_delete`
  - `declarations_prealables_sans_suppression_truncate`
  - `declarations_prealables_seule_la_remplacante`
- declarations_prealables_seule_la_remplacante : seule remplacee_par se pose, une fois ; aucune autre colonne ne change.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'declarations_prealables' where not exists (select 1 from pg_constraint c where c.conrelid = 'declarations_prealables'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from declarations_prealables t join declarations_prealables r on r.id = t.remplacee_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from declarations_prealables t join users r on r.id = t.saisie_par where r.societe_id <> t.societe_id;
```
