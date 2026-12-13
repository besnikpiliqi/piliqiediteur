# `lettrages`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M06-01 à EF-M06-06 ; EF-M06-10 ; RG-M06-02 ; étude de la partie 16 : clé au dossier (M16.44), uuid (M16.45), ajout seul, délettrage en ligne nouvelle, lettrage de PILIQI (D3)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Lettrage · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M06-01 à EF-M06-06 ; EF-M06-10 ; RG-M06-02 ; étude de la partie 16 (M16.44, M16.45)
- Rôle : Un lettrage d'un compte, ou le délettrage qui l'annule, en ajout seul.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique ; désigne le lettrage dans les écrans |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_id` | bigint | non | — |  |
| `tiers_id` | bigint | oui | — | compte auxiliaire de toutes les lignes lettrées |
| `code` | varchar(4) | non | — | A, B, puis AA ; minuscules pour un lettrage partiel |
| `partiel` | boolean | non | false |  |
| `nature` | varchar(10) | non | lettrage | lettrage ou delettrage |
| `annule_lettrage_id` | bigint | oui | — | délettrage : le lettrage qu'il annule |
| `lettre_le` | timestamptz | non | — | instant du lettrage ou du délettrage, `DateLet` du FEC |
| `lettre_par` | bigint | oui | — | compte auteur ; vide pour un lettrage de PILIQI |
| `lettre_par_nom` | varchar(255) | non | — | nom du compte, figé, ou « PILIQI » |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
  - (societe_id, dossier_id, id)
  - (uuid)
  - lettrages_un_delettrage : (annule_lettrage_id) où annule_lettrage_id IS NOT NULL
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, lettre_par) → users (societe_id, id)
  - (societe_id, dossier_id, annule_lettrage_id) → lettrages (societe_id, dossier_id, id)
  - (societe_id, dossier_id, compte_id) → comptes_dossier (societe_id, dossier_id, id)
  - (societe_id, dossier_id, tiers_id) → tiers_dossier (societe_id, dossier_id, id)
- Contraintes : 
  - `lettrages_nature_connue` : `nature IN ('lettrage', 'delettrage')`
  - `lettrages_delettrage_vise` : `(nature = 'delettrage') = (annule_lettrage_id IS NOT NULL)`
- Déclencheurs : 
  - `lettrages_ajout_seul_update`
  - `lettrages_ajout_seul_delete`
  - `lettrages_ajout_seul_truncate`
  - `lettrages_code_libre` : un code ne resert qu'après le délettrage du lettrage qui le portait

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lettrages' where not exists (select 1 from pg_constraint c where c.conrelid = 'lettrages'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lettrages t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from lettrages t join users r on r.id = t.lettre_par where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from lettrages t join lettrages r on r.id = t.annule_lettrage_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from lettrages t join comptes_dossier r on r.id = t.compte_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
-- Référence entre lignes
select t.id from lettrages t join tiers_dossier r on r.id = t.tiers_id where r.societe_id <> t.societe_id or r.dossier_id <> t.dossier_id;
```
