# `lignes_paie_mois`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Société
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 18 : les montants de chaque salarié repris du journal de paie d'un dépôt, ligne de la société (D1, Q18.1, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : LignePaieMois · BelongsToSociete
- État : nouvelle
- Source : étude de la partie 18 (D1, Q18.1, C18.6) ; `missions-du-cabinet.md`, « Paie »
- Rôle : Les montants d'un salarié dans un dépôt du journal de paie, repris du journal : données personnelles des salariés, lues comme la paie ; une ligne ne change plus, un nouveau dépôt du mois apportant les siennes.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société qui tient le dépôt |
| `depot_id` | bigint | non | — | dépôt de `totaux_paie_mois` |
| `etablissement_id` | bigint | oui | — | établissement employeur du dépôt ; vide pour un dossier non lié |
| `siret` | varchar(14) | non | — | SIRET du dépôt |
| `mois` | char(7) | non | — | mois du dépôt, AAAA-MM |
| `salarie_nom` | varchar(255) | non | — | nom et prénoms du salarié, repris du journal de paie |
| `poste` | varchar(150) | oui | — |  |
| `brut` | bigint | non | — | centimes |
| `cotisations_salariales` | bigint | non | — | centimes |
| `prelevement_source` | bigint | non | — | centimes |
| `net` | bigint | non | — | centimes |
| `created_at` | timestamptz | non | — | instant du dépôt |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, depot_id, siret, mois) → totaux_paie_mois (societe_id, id, siret, mois)
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
- Contraintes : 
  - `lignes_paie_mois_montants_positifs` : `brut >= 0 AND cotisations_salariales >= 0 AND prelevement_source >= 0 AND net >= 0`
- Déclencheurs : 
  - `lignes_paie_mois_ajout_seul_update`
  - `lignes_paie_mois_ajout_seul_delete`
  - `lignes_paie_mois_ajout_seul_truncate`
- Index : (societe_id, etablissement_id, mois) et (societe_id, depot_id), pour le tableau par salarié du dépôt en vigueur du mois affiché (`developpement.md`, « Paie et vie sociale de la société »).
- Chaque ouverture des montants d'un salarié s'inscrit au journal d'audit de la société (`missions-du-cabinet.md`, « Paie »).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'lignes_paie_mois' where not exists (select 1 from pg_constraint c where c.conrelid = 'lignes_paie_mois'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from lignes_paie_mois t join totaux_paie_mois r on r.id = t.depot_id where r.societe_id <> t.societe_id or r.etablissement_id is distinct from t.etablissement_id;
-- Référence entre lignes
select t.id from lignes_paie_mois t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
