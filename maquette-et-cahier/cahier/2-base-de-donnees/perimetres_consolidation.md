# `perimetres_consolidation`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M24-06 ; étude de la partie 18 : ne se crée pas dans le premier PILIQI : les référentiels des secteurs particuliers n'y entrent pas (Q18.6, option recommandée)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : PerimetreConsolidation · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M24-06
- Rôle : Une filiale dans le périmètre de consolidation.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `dossier_filiale_id` | bigint | non | — |  |
| `pourcentage_interet` | integer | non | — | millionièmes |
| `pourcentage_controle` | integer | non | — | millionièmes |
| `methode` | varchar(15) | non | — | globale, proportionnelle, equivalence |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, dossier_filiale_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'perimetres_consolidation' where not exists (select 1 from pg_constraint c where c.conrelid = 'perimetres_consolidation'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from perimetres_consolidation t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from perimetres_consolidation t join dossiers_cabinet r on r.id = t.dossier_filiale_id where r.societe_id <> t.societe_id;
```
