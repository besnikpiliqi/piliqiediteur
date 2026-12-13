# `revenus_foyer`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M22-02 à EF-M22-10 ; étude de la partie 18 : ne se crée pas : le dossier du foyer ne tient que des pièces, des notes et des échéances, sans calcul d'impôt ni inventaire du patrimoine (D7, Q18.5, option recommandée)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RevenuFoyer · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M22-02 à EF-M22-10
- Rôle : Un revenu ou un élément de patrimoine du foyer.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `foyer_id` | bigint | non | — |  |
| `annee` | smallint | non | — |  |
| `nature` | varchar(20) | non | — | salaires, dividendes, foncier, lmnp, bic, bnc, plus_values, ifi |
| `montant` | bigint | non | — | centimes |
| `origine` | varchar(255) | oui | — |  |
| `dossier_source_id` | bigint | oui | — | dossier du cabinet d'où le montant est repris |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, foyer_id) → foyers_fiscaux (societe_id, id)
  - (societe_id, dossier_source_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'revenus_foyer' where not exists (select 1 from pg_constraint c where c.conrelid = 'revenus_foyer'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from revenus_foyer t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from revenus_foyer t join foyers_fiscaux r on r.id = t.foyer_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from revenus_foyer t join dossiers_cabinet r on r.id = t.dossier_source_id where r.societe_id <> t.societe_id;
```
