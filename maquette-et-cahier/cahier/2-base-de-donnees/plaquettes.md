# `plaquettes`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M15-01 à EF-M15-08 ; étude de la partie 17 : publier se lit remettre au client (C17.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Plaquette · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M15-01 à EF-M15-08 ; étude de la partie 17 (C17.6)
- Rôle : La plaquette des comptes ou d'une situation.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | oui | — |  |
| `nature` | varchar(20) | non | — | comptes_annuels, situation |
| `systeme` | varchar(10) | non | — | base, abrege |
| `statut` | varchar(15) | non | en_cours | en_cours, publiee ; publiee veut dire remise au client (« Remettre au client »), copiée dans `documents_remis` |
| `empreinte_pdf` | char(64) | oui | — |  |
| `publiee_le` | timestamptz | oui | — |  |
| `publiee_par` | bigint | oui | — | compte auteur |
| `publiee_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, publiee_par) → users (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'plaquettes' where not exists (select 1 from pg_constraint c where c.conrelid = 'plaquettes'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from plaquettes t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from plaquettes t join users r on r.id = t.publiee_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from plaquettes t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
```
