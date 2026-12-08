# `imports_ecritures`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M04-10 ; EF-M13-03 ; section 32

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ImportEcritures · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M04-10 ; EF-M13-03 ; section 32
- Rôle : Un import d'écritures et son rapport.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `format` | varchar(20) | non | — | csv, fec, autre |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `rapport` | jsonb | oui | — |  |
| `statut` | varchar(20) | non | — | controle, integre, refuse |
| `importe_par` | bigint | non | — | compte auteur |
| `importe_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, importe_par) → users (societe_id, id)
- Contraintes : 
  - `imports_ecritures_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'imports_ecritures' where not exists (select 1 from pg_constraint c where c.conrelid = 'imports_ecritures'::regclass and c.contype = 'f' and c.confrelid = 'societes'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from imports_ecritures t join dossiers_cabinet r on r.id = t.dossier_id where r.societe_id <> t.societe_id;
-- Compte cité
select t.id from imports_ecritures t join users r on r.id = t.importe_par where r.societe_id <> t.societe_id;
```
