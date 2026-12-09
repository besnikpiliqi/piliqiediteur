# `taux_factures_achat`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `taux_factures_achat`
- Migration existante : `database/migrations/2026_10_07_100007_create_taux_factures_achat_table.php`
- État : à changer
- Ce qui change : montants en centimes, taux en centièmes de point ; TVA autoliquidée de chaque taux (`achats-et-stock.md`, achats hors de France)

## Description

- Ancien nom : `taux_factures_achat`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TauxFactureAchat · BelongsToEtablissement (par EstUnTauxDuFournisseur)
- État : à changer : montants en centimes, taux en centièmes de point ; TVA autoliquidée de chaque taux (`achats-et-stock.md`, achats hors de France)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_achat_id` | bigint | non | — |  |
| `taux_tva` | smallint | non | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `base_ht` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva_calcule` | bigint | non | — | centimes ; était decimal(12,2) |
| `montant_tva_saisi` | bigint | oui | — | centimes ; était decimal(12,2) |
| `tva_autoliquidee` | bigint | non | 0 | centimes : TVA française autoliquidée de ce taux, due et déductible sur la même déclaration : pour une acquisition intracommunautaire, `base_ht` × taux, arrondi une fois, que PILIQI calcule ; pour une importation, la part de ce taux de la TVA de la déclaration en douane, recopiée ; 0 pour tout autre achat |
| `ecart_confirme_par` | bigint | oui | — |  |
| `ecart_confirme_par_nom` | varchar(255) | oui | — |  |
| `ecart_confirme_le` | timestamptz | oui | — |  |
| `ecart_confirme_empreinte` | char(64) | oui | — |  |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (facture_achat_id, taux_tva)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, ecart_confirme_par) → users (societe_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id) ; en cascade
- Contraintes : 
  - `taux_factures_achat_autoliquidee` : `tva_autoliquidee >= 0 AND (tva_autoliquidee = 0 OR montant_tva = 0)`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'taux_factures_achat' where not exists (select 1 from pg_constraint c where c.conrelid = 'taux_factures_achat'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Compte cité
select t.id from taux_factures_achat t join etablissements e on e.id = t.etablissement_id join users u on u.id = t.ecart_confirme_par where u.societe_id <> e.societe_id or u.role_societe = 'expert_comptable';
-- Compte cité : un membre l'est de cet établissement
select t.id from taux_factures_achat t join affectations a on a.user_id = t.ecart_confirme_par and a.role is not null where a.etablissement_id <> t.etablissement_id;
-- Référence entre lignes
select t.id from taux_factures_achat t join factures_achat r on r.id = t.facture_achat_id where r.etablissement_id <> t.etablissement_id;
-- Établissement dans la société de la ligne
select t.id from taux_factures_achat t join etablissements r on r.id = t.etablissement_id where r.societe_id <> t.societe_id;
```
