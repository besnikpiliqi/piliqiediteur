# `travaux_conseil`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M21-01 à EF-M21-10 ; EF-M15-09 ; étude de la partie 18 : uuid ; « publie » se lit « remis » : une note de conseil se remet en PDF dans `documents_remis` (nature note_conseil) (Q18.6, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TravailConseil · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M21-01 à EF-M21-10 ; EF-M15-09
- Rôle : Un travail de conseil, publié dans l'espace société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(30) | non | — | previsionnel, budget, simulation_statut, simulation_remuneration, indicateurs, financement, evaluation, transmission, prevention, rapport |
| `titre` | varchar(150) | non | — |  |
| `horizon_mois` | smallint | oui | — |  |
| `donnees` | jsonb | non | — | hypothèses et résultats, montants en centimes |
| `statut` | varchar(15) | non | brouillon | brouillon, publie |
| `publie_le` | timestamptz | oui | — |  |
| `redige_par` | bigint | non | — | compte auteur |
| `redige_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, redige_par) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'travaux_conseil' where not exists (select 1 from pg_constraint c where c.conrelid = 'travaux_conseil'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from travaux_conseil t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from travaux_conseil t join users r on r.id = t.redige_par where r.societe_id <> t.societe_id;
```
