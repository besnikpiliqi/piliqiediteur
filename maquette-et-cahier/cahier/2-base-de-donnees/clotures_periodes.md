# `clotures_periodes`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Règle de la caisse (clôtures mensuelle et de l'exercice) ; S147 ; feuille de route, étape 3

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : CloturePeriode · BelongsToEtablissement
- État : nouvelle
- Source : Règle de la caisse (clôtures mensuelle et de l'exercice) ; S147 ; feuille de route, étape 3
- Rôle : La clôture mensuelle ou d'exercice d'un établissement, qui additionne ses tickets Z enregistrés.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — | établissement de la ligne |
| `nature` | varchar(10) | non | — | mensuelle ou exercice |
| `numero` | varchar(40) | non | — | numéro de la suite de l'établissement |
| `periode_debut` | date | non | — | premier jour de la période, dans le calendrier de l'établissement |
| `periode_fin` | date | non | — | dernier jour |
| `premiere_cloture_id` | bigint | non | — | premier ticket Z de la période |
| `derniere_cloture_id` | bigint | non | — | dernier ticket Z de la période |
| `nombre_ventes` | integer | non | 0 |  |
| `nombre_avoirs` | integer | non | 0 |  |
| `total_ht` | bigint | non | 0 | centimes, somme des montants enregistrés |
| `total_tva` | bigint | non | 0 | centimes |
| `total_ttc` | bigint | non | 0 | centimes |
| `recapitulatif` | jsonb | non | — | totaux par taux et par mode de paiement, en centimes |
| `derniere_sequence_vente` | bigint | oui | — | dernier maillon de la chaîne des ventes couvert |
| `cloturee_a` | timestamptz | non | — | instant de la clôture |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (etablissement_id, id)
  - (etablissement_id, numero)
  - (etablissement_id, nature, periode_debut)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, premiere_cloture_id) → clotures_caisse (etablissement_id, id)
  - (etablissement_id, derniere_cloture_id) → clotures_caisse (etablissement_id, id)
- Contraintes : 
  - `clotures_periodes_nature_connue` : `nature IN ('mensuelle', 'exercice')`
  - `clotures_periodes_dans_l_ordre` : `periode_debut <= periode_fin`
  - `clotures_periodes_nombres_positifs` : `nombre_ventes >= 0 AND nombre_avoirs >= 0`
- Déclencheurs : 
  - `clotures_periodes_ajout_seul_delete`
  - `clotures_periodes_ajout_seul_truncate`
  - `clotures_periodes_ajout_seul_update`
  - `clotures_periodes_signee`
- clotures_periodes_signee : la clôture est signée dans enregistrements_fiscaux, comme clotures_caisse_signee.
- À la fermeture définitive d'un établissement et à la résiliation de la société, les clôtures finales s'écrivent sans attendre la fin de la période.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'clotures_periodes' where not exists (select 1 from pg_constraint c where c.conrelid = 'clotures_periodes'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from clotures_periodes t join clotures_caisse r on r.id = t.premiere_cloture_id where r.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from clotures_periodes t join clotures_caisse r on r.id = t.derniere_cloture_id where r.etablissement_id <> t.etablissement_id;
```
