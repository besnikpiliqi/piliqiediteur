# `exercices_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M01-06 ; EF-M12-07 ; étude de la partie 16 : clé au dossier (M16.44), uuid (M16.45), plus de clôture provisoire (C16.7)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ExerciceDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-06 ; EF-M12-07 ; étude de la partie 16 (M16.44, M16.45)
- Rôle : Un exercice du dossier ; un exercice clos ne se rouvre jamais.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne l'exercice dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `debut` | date | non | — | premier jour |
| `fin` | date | non | — | dernier jour |
| `etat` | varchar(20) | non | ouvert | ouvert ou clos ; aucune clôture provisoire (C16.7 de l'étude de la partie 16) |
| `clos_le` | timestamptz | oui | — |  |
| `clos_par` | bigint | oui | — | expert-comptable signataire |
| `clos_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (uuid)
  - (dossier_id, debut)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, clos_par) → users (societe_id, id)
- Contraintes : 
  - `exercices_dossier_dans_l_ordre` : `debut < fin`
  - `exercices_dossier_etat_connu` : `etat IN ('ouvert', 'clos')`
  - `exercices_dossier_clos_date` : `(etat = 'clos') = (clos_le IS NOT NULL)`
- Déclencheurs : 
  - `exercices_dossier_jamais_rouverts`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'exercices_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'exercices_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from exercices_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from exercices_dossier t join users r on r.id = t.clos_par where r.societe_id <> t.societe_id;
```
