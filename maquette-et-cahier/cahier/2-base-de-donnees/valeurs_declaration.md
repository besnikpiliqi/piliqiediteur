# `valeurs_declaration`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M08-01 ; EF-M14-02 ; EF-M25-02 ; S16

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ValeurDeclaration · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M08-01 ; EF-M14-02 ; EF-M25-02 ; S16
- Rôle : La valeur d'une case d'une déclaration.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `declaration_id` | bigint | non | — |  |
| `case_code` | varchar(20) | non | — |  |
| `valeur` | bigint | oui | — | centimes, ou nombre |
| `texte` | varchar(255) | oui | — |  |
| `origine` | varchar(255) | oui | — | d'où vient le montant |
| `saisie_manuelle` | boolean | non | false |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (declaration_id, case_code)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, declaration_id) → declarations_fiscales (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `valeurs_declaration_d_une_declaration_en_preparation`
- Seules les lignes de la CA3 déposée s'arrondissent à l'euro, une fois, au dépôt (S16).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'valeurs_declaration' where not exists (select 1 from pg_constraint c where c.conrelid = 'valeurs_declaration'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from valeurs_declaration t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Référence entre lignes
select t.id from valeurs_declaration t join declarations_fiscales r on r.id = t.declaration_id where r.societe_id <> t.societe_id;
```
