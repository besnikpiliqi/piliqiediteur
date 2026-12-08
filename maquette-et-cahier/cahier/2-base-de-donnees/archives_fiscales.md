# `archives_fiscales`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Règle de la caisse (archive signée) ; S147 ; feuille de route, étape 3

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ArchiveFiscale · BelongsToEtablissement
- État : nouvelle
- Source : Règle de la caisse (archive signée) ; S147 ; feuille de route, étape 3
- Rôle : L'archive signée d'une clôture d'exercice ou finale, téléchargeable.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `cloture_periode_id` | bigint | non | — | clôture qu'elle archive |
| `chemin` | varchar(255) | non | — | emplacement privé du fichier |
| `taille` | bigint | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `signature` | varchar(200) | non | — | signature de l'empreinte |
| `algorithme` | varchar(10) | non | — |  |
| `cle_id` | char(64) | non | — | clé de signature |
| `version_module` | varchar(10) | non | — |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
  - (cloture_periode_id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, cloture_periode_id) → clotures_periodes (etablissement_id, id)
- Contraintes : 
  - `archives_fiscales_taille_positive` : `taille >= 0`
- Déclencheurs : 
  - `archives_fiscales_ajout_seul_delete`
  - `archives_fiscales_ajout_seul_truncate`
  - `archives_fiscales_ajout_seul_update`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'archives_fiscales' where not exists (select 1 from pg_constraint c where c.conrelid = 'archives_fiscales'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from archives_fiscales t join clotures_periodes r on r.id = t.cloture_periode_id where r.etablissement_id <> t.etablissement_id;
```
