# `echeances_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M01-16 ; EF-M08-09 ; EF-M16-01 ; EF-M17-03 ; étude de la partie 18 : uuid ; natures distribution, declaration_2777, ifu, taxe_salaires et emebi (D4, Q18.6, option recommandée ; C18.6)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : EcheanceDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M01-16 ; EF-M08-09 ; EF-M16-01 ; EF-M17-03
- Rôle : Une échéance fiscale ou juridique du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — |  |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(30) | non | — | ca3, is, cfe, cvae, liasse, das2, dsn, assemblee, depot_comptes, distribution, declaration_2777, ifu, taxe_salaires, emebi ; les cinq dernières sont des déclarations complémentaires et des rappels de la vie sociale, notées faites avec leur pièce ou sans objet avec un motif, jamais préparées ni transmises par PILIQI |
| `libelle` | varchar(150) | non | — |  |
| `due_le` | date | non | — |  |
| `statut` | varchar(15) | non | a_faire | a_faire, faite, sans_objet |
| `faite_le` | date | oui | — |  |
| `declaration_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (uuid)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, declaration_id) → declarations_fiscales (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'echeances_dossier' where not exists (select 1 from pg_constraint c where c.conrelid = 'echeances_dossier'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from echeances_dossier t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from echeances_dossier t join declarations_fiscales r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
```
