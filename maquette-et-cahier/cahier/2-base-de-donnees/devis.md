# `devis`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `devis`
- Migration existante : `database/migrations/2026_10_03_100001_create_devis_table.php`
- État : à changer
- Ce qui change : montants en centimes, dont le prix du devis de dépannage

## Description

- Ancien nom : `devis`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Devis · BelongsToEtablissement
- État : à changer : montants en centimes, dont le prix du devis de dépannage

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `client_id` | bigint | non | — |  |
| `type_client` | varchar(20) | non | — |  |
| `franchise_en_base` | boolean | non | false |  |
| `nature_operation` | varchar(40) | non | vente_france |  |
| `livraison_adresse` | varchar(255) | oui | — |  |
| `livraison_complement` | varchar(255) | oui | — |  |
| `livraison_code_postal` | varchar(10) | oui | — |  |
| `livraison_ville` | varchar(100) | oui | — |  |
| `livraison_pays` | varchar(2) | oui | — |  |
| `transport_par` | varchar(20) | oui | — |  |
| `date_operation_debut` | date | oui | — |  |
| `date_operation_fin` | date | oui | — |  |
| `lieu_d_intervention` | varchar(500) | oui | — |  |
| `signe_chez_le_client` | boolean | non | false |  |
| `depannage_a_domicile` | boolean | oui | — |  |
| `prix_du_devis_de_depannage` | bigint | oui | — | centimes ; était decimal(10,2) |
| `numero` | varchar(40) | oui | — |  |
| `statut` | varchar(20) | non | brouillon |  |
| `date_emission` | timestamptz | oui | — |  |
| `accepte_le` | timestamptz | oui | — |  |
| `emetteur_fige` | json | oui | — |  |
| `date_validite` | date | oui | — |  |
| `devise` | varchar(3) | non | EUR |  |
| `conditions_paiement` | text | oui | — |  |
| `notes` | text | oui | — |  |
| `total_ht` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_tva` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `total_ttc` | bigint | non | 0 | centimes ; était decimal(12,2) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |
| `deleted_at` | timestamptz | oui | — | archivage |

- Unicités : 
  - (etablissement_id, numero)
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
- Contraintes : 
  - `devis_depannage_d_un_particulier` : `(lieu_d_intervention IS NULL AND NOT signe_chez_le_client) OR type_client = 'particulier'`
  - `devis_prix_du_devis_de_depannage` : `prix_du_devis_de_depannage IS NULL OR (depannage_a_domicile IS NOT DISTINCT FROM TRUE AND prix_du_devis_de_depannage > 0)`
  - `devis_sans_depannage_sans_lieu` : `depannage_a_domicile IS DISTINCT FROM FALSE OR (lieu_d_intervention IS NULL AND NOT signe_chez_le_client)`
  - `devis_periode_de_l_operation` : `date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut < date_operation_fin)`
- Déclencheurs : 
  - `garde_regime_tva_devis`

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'devis' where not exists (select 1 from pg_constraint c where c.conrelid = 'devis'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from devis t join clients r on r.id = t.client_id where r.etablissement_id <> t.etablissement_id;
```
