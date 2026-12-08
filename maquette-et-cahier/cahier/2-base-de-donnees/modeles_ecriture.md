# `modeles_ecriture`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M04-07 ; EF-M01-07

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ModeleEcriture · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M04-07 ; EF-M01-07
- Rôle : Un modèle d'écriture ou un abonnement, généré en brouillard.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | oui | — | vide : modèle du cabinet |
| `nom` | varchar(150) | non | — |  |
| `periodicite` | varchar(20) | non | — | aucune, mensuelle, trimestrielle, annuelle |
| `lignes` | jsonb | non | — |  |
| `prochaine_date` | date | oui | — |  |
| `actif` | boolean | non | true |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'modeles_ecriture' where not exists (select 1 from pg_constraint c where c.conrelid = 'modeles_ecriture'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from modeles_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from modeles_ecriture t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
```
