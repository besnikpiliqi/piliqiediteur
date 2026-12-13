# `honoraires_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M17-05 ; EF-M17-06

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : HonorairesDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M17-05 ; EF-M17-06
- Rôle : Les honoraires convenus d'une mission.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `mission_id` | bigint | oui | — |  |
| `mode` | varchar(15) | non | — | forfait, abonnement, temps |
| `montant` | bigint | non | — | centimes |
| `periodicite` | varchar(15) | oui | — |  |
| `debut` | date | non | — |  |
| `fin` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, mission_id) → missions_dossier (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
- Les factures d'honoraires ne sont pas ici : elles s'émettent dans l'établissement de facturation du dossier (`dossiers_cabinet.etablissement_facturation_id`), avec le moteur de toute vente de PILIQI et sa plateforme agréée (`cabinets.md`, « Établissement et honoraires », décision du 08/12/2026 ; `equipe-du-cabinet.md`, établissement de facturation).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'honoraires_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'honoraires_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from honoraires_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from honoraires_dossier t join missions_dossier r on r.id = t.mission_id where r.societe_id <> t.societe_id;
```
