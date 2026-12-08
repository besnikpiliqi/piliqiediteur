# `clotures_exercice_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M12-01 à EF-M12-08

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ClotureExerciceDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M12-01 à EF-M12-08
- Étude : à revoir après l'étude de l'équipe du cabinet
- Rôle : L'assistant de clôture d'un exercice et son résultat.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `etape` | varchar(30) | non | — | étape où l'assistant s'est arrêté |
| `controles` | jsonb | non | — | contrôles bloquants et leur résultat |
| `resultat` | bigint | oui | — | centimes |
| `affectation` | jsonb | oui | — |  |
| `close_le` | timestamptz | oui | — |  |
| `close_par` | bigint | oui | — | compte auteur |
| `close_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `archive_empreinte` | char(64) | oui | — | empreinte de l'archive de l'exercice clos |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (exercice_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, close_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `clotures_exercice_dossier_close_figee`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'clotures_exercice_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_exercice_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from clotures_exercice_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from clotures_exercice_dossier t join users r on r.id = t.close_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from clotures_exercice_dossier t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```
