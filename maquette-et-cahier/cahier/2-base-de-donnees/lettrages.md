# `lettrages`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M06-01 à EF-M06-06 ; EF-M06-10 ; RG-M06-02

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Lettrage · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M06-01 à EF-M06-06 ; EF-M06-10 ; RG-M06-02
- Rôle : Un code de lettrage d'un compte, délettrable et tracé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_id` | bigint | non | — |  |
| `code` | varchar(4) | non | — | A, B, puis AA ; minuscules pour un lettrage partiel |
| `partiel` | boolean | non | false |  |
| `lettre_le` | timestamptz | non | — |  |
| `lettre_par` | bigint | non | — | compte auteur |
| `lettre_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `delettre_le` | timestamptz | oui | — |  |
| `delettre_par` | bigint | oui | — | compte auteur |
| `delettre_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - lettrages_code_en_cours : (compte_id, code) où delettre_le IS NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, lettre_par) → users (societe_id, id)
  - (societe_id, delettre_par) → users (societe_id, id)
  - (societe_id, compte_id) → comptes_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lettrages' where not exists (select 1 from pg_constraint c where c.conrelid = 'lettrages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lettrages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettrages t join users r on r.id = t.lettre_par where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettrages t join users r on r.id = t.delettre_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lettrages t join comptes_dossier r on r.id = t.compte_id where r.societe_id <> t.societe_id;
```
