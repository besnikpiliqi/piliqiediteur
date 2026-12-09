# `clients`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Établissement
- Nom dans le code existant : `clients`
- Migration existante : `database/migrations/2026_10_02_200001_create_clients_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `clients`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Client · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `type_client` | varchar(20) | non | particulier |  |
| `siren` | varchar(9) | oui | — |  |
| `siret` | varchar(14) | oui | — |  |
| `numero_tva` | varchar(20) | oui | — |  |
| `etabli_en_france` | boolean | non | true |  |
| `identifiant_etranger` | varchar(50) | oui | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `complement_adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `pays` | varchar(2) | non | FR |  |
| `telephone` | varchar(30) | oui | — |  |
| `email` | varchar(150) | oui | — |  |
| `delai_paiement_jours` | smallint | oui | — |  |
| `mode_paiement_prefere` | varchar(20) | oui | — |  |
| `notes` | text | oui | — |  |
| `est_comptoir` | boolean | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |
| `deleted_at` | timestamptz | oui | — | archivage |

- Unicités : 
  - (etablissement_id, est_comptoir)
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : 
  - `clients_delai_paiement_jours_au_moins_0` : `delai_paiement_jours >= 0`
- Déclencheurs : aucun

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'clients' where not exists (select 1 from pg_constraint c where c.conrelid = 'clients'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```
