# `travaux_inventaire`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M10-01 à EF-M10-10

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TravailInventaire · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M10-01 à EF-M10-10
- Rôle : Un travail d'inventaire de fin d'exercice.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `exercice_id` | bigint | non | — |  |
| `type` | varchar(20) | non | — | fnp, fae, cca, pca, stock, creance_douteuse, provision, conges_payes, impot |
| `objet` | varchar(255) | non | — |  |
| `montant` | bigint | non | — | centimes |
| `piece_dossier_id` | bigint | oui | — |  |
| `statut` | varchar(15) | non | propose | propose, valide, a_decider |
| `ecriture_id` | bigint | oui | — |  |
| `extourne_ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
  - (societe_id, extourne_ecriture_id) → ecritures (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'travaux_inventaire' where not exists (select 1 from pg_constraint c where c.conrelid = 'travaux_inventaire'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from travaux_inventaire t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from travaux_inventaire t join ecritures r on r.id = t.extourne_ecriture_id where r.societe_id <> t.societe_id;
```
