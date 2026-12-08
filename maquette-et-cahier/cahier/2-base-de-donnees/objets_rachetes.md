# `objets_rachetes`

- Partie : [8 · Livre de police](partie-08-livre-de-police.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S24, S152

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ObjetRachete · BelongsToEtablissement
- État : nouvelle
- Source : Cahier, section 4.7 et partie 4 du 6 décembre 2026 ; S24, S152
- Étude : à revoir après l'étude des points de loi S10 à S26
- Rôle : Un objet d'un rachat : un rachat en lot en compte jusqu'à vingt.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `rachat_id` | bigint | non | — | rachat de l'objet |
| `numero` | varchar(30) | non | — | numéro de l'objet, visible sur l'objet |
| `description` | varchar(255) | non | — | description qui permet de le reconnaître |
| `imei` | varchar(15) | oui | — | quinze chiffres, clé de contrôle juste |
| `numero_serie` | varchar(60) | oui | — |  |
| `hors_service` | boolean | non | false | l'IMEI ou le numéro de série peut manquer |
| `etat` | varchar(30) | oui | — | état de l'objet |
| `part_prix` | bigint | non | — | centimes : sa part du prix du rachat (S24) |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
  - (etablissement_id, numero)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, rachat_id) → rachats (etablissement_id, id)
- Contraintes : 
  - `objets_rachetes_imei_lisible` : `imei IS NULL OR imei ~ '^[0-9]{15}$'`
  - `objets_rachetes_part_positive` : `part_prix > 0`
- Déclencheurs : 
  - `objets_rachetes_ajout_seul_delete`
  - `objets_rachetes_ajout_seul_truncate`
  - `objets_rachetes_ajout_seul_update`
  - `objets_rachetes_parts_egales_au_prix`
  - `objets_rachetes_imei_unique_en_stock`
  - `objets_rachetes_vingt_au_plus`
- objets_rachetes_parts_egales_au_prix : la somme des parts égale le prix du rachat au centime près (S24).
- objets_rachetes_imei_unique_en_stock : un IMEI est unique parmi les objets encore en stock de l'établissement ; le message ne cite jamais une ligne d'un autre établissement (S152).
- Le produit né de l'objet le vise par produits.objet_rachete_id, unique ; la ligne de la facture du livre, par lignes_achat.objet_rachete_id, unique.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'objets_rachetes' where not exists (select 1 from pg_constraint c where c.conrelid = 'objets_rachetes'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from objets_rachetes t join rachats r on r.id = t.rachat_id where r.etablissement_id <> t.etablissement_id;
```
