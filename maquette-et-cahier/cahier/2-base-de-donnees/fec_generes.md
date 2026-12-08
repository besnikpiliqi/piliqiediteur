# `fec_generes`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M13-01 à EF-M13-07

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : FecGenere · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M13-01 à EF-M13-07
- Rôle : Un FEC généré, gardé avec sa date, son auteur et son empreinte.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `motif` | varchar(20) | non | — | remise, examen, verification, archive |
| `nom_fichier` | varchar(60) | non | — | SIRENFECAAAAMMJJ |
| `chemin` | varchar(255) | non | — |  |
| `taille` | bigint | non | — |  |
| `empreinte` | char(64) | non | — |  |
| `controle` | jsonb | non | — | résultat du contrôle avant remise |
| `montant_et_sens` | boolean | non | false |  |
| `genere_par` | bigint | non | — | compte auteur |
| `genere_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, genere_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `fec_generes_ajout_seul_delete`
  - `fec_generes_ajout_seul_truncate`
  - `fec_generes_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'fec_generes' where not exists (select 1 from pg_constraint c where c.conrelid = 'fec_generes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from fec_generes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from fec_generes t join users r on r.id = t.genere_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from fec_generes t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```
