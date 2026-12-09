# `annuites_amortissement`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M09-02 ; EF-M09-04 ; EF-M09-09

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : AnnuiteAmortissement · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M09-02 ; EF-M09-04 ; EF-M09-09
- Rôle : L'annuité d'un plan d'amortissement pour un exercice.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `immobilisation_id` | bigint | non | — |  |
| `exercice_id` | bigint | non | — |  |
| `plan` | varchar(10) | non | — | comptable ou fiscal |
| `dotation` | bigint | non | — | centimes |
| `cumul` | bigint | non | — | centimes |
| `valeur_nette` | bigint | non | — | centimes |
| `ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (immobilisation_id, exercice_id, plan)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, immobilisation_id) → immobilisations (societe_id, id)
  - (societe_id, exercice_id) → exercices_dossier (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'annuites_amortissement' where not exists (select 1 from pg_constraint c where c.conrelid = 'annuites_amortissement'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from annuites_amortissement t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from annuites_amortissement t join immobilisations r on r.id = t.immobilisation_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from annuites_amortissement t join exercices_dossier r on r.id = t.exercice_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from annuites_amortissement t join ecritures r on r.id = t.ecriture_id where r.societe_id <> t.societe_id;
```
