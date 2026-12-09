# `immobilisations`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M09-01 à EF-M09-12

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Immobilisation · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M09-01 à EF-M09-12
- Rôle : Une fiche d'immobilisation.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_id` | bigint | non | — |  |
| `libelle` | varchar(150) | non | — |  |
| `fournisseur` | varchar(150) | oui | — |  |
| `piece_dossier_id` | bigint | oui | — |  |
| `acquise_le` | date | non | — |  |
| `mise_en_service_le` | date | non | — |  |
| `valeur_ht` | bigint | non | — | centimes |
| `quantite` | integer | non | 1 |  |
| `localisation` | varchar(150) | oui | — |  |
| `mode` | varchar(10) | non | — | lineaire ou degressif |
| `duree_mois` | smallint | non | — |  |
| `composant_de_id` | bigint | oui | — |  |
| `vehicule_tourisme` | boolean | non | false |  |
| `sortie_le` | date | oui | — |  |
| `nature_sortie` | varchar(20) | oui | — | cession ou rebut |
| `prix_cession` | bigint | oui | — | centimes |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, compte_id) → comptes_dossier (societe_id, id)
  - (societe_id, piece_dossier_id) → pieces_dossier (societe_id, id)
  - (societe_id, composant_de_id) → immobilisations (societe_id, id)
- Contraintes : 
  - `immobilisations_mode_connu` : `mode IN ('lineaire', 'degressif')`
  - `immobilisations_quantite` : `quantite >= 1`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'immobilisations' where not exists (select 1 from pg_constraint c where c.conrelid = 'immobilisations'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from immobilisations t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations t join comptes_dossier r on r.id = t.compte_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations t join pieces_dossier r on r.id = t.piece_dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from immobilisations t join immobilisations r on r.id = t.composant_de_id where r.societe_id <> t.societe_id;
```
