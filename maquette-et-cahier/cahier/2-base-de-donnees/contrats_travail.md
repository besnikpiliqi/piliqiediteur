# `contrats_travail`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M19-01 ; EF-M19-08 ; EF-M19-09 ; étude de la partie 18 : ne se crée pas : PILIQI ne calcule aucun bulletin ; les pièces et les montants de chaque salarié sont dans `pieces_paie` et `lignes_paie_mois` de la société (Q18.1, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ContratTravail · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M19-01 ; EF-M19-08 ; EF-M19-09
- Rôle : Un contrat de travail.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `salarie_id` | bigint | non | — |  |
| `type` | varchar(20) | non | — | cdi, cdd, apprentissage, professionnalisation |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `minutes_hebdomadaires` | integer | non | — |  |
| `salaire_base` | bigint | non | — | centimes par mois |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, salarie_id) → salaries (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'contrats_travail' where not exists (select 1 from pg_constraint c where c.conrelid = 'contrats_travail'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from contrats_travail t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from contrats_travail t join salaries r on r.id = t.salarie_id where r.societe_id <> t.societe_id;
```
