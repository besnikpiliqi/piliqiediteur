# `services`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Établissement
- Nom dans le code existant : `services`
- Migration existante : `database/migrations/2026_10_02_200005_create_services_table.php`
- État : à changer
- Ce qui change : prix en centimes, taux en centièmes de point

## Description

- Ancien nom : `services`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Service · BelongsToEtablissement
- État : à changer : prix en centimes, taux en centièmes de point

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `nom` | varchar(150) | non | — |  |
| `nom_normalise` | varchar(255) | non | — |  |
| `prix_ttc` | bigint | oui | — | centimes ; était decimal(12,2) |
| `taux_tva` | smallint | oui | — | centièmes de point (2000 = 20 %) ; était decimal(5,2) |
| `frais_accessoires` | boolean | non | false |  |
| `lieu_specifique` | boolean | non | false |  |
| `actif` | boolean | non | true |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, nom_normalise)
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : aucune
- Déclencheurs : aucun
- Un service ne s'archive pas : actif le retire de la caisse et des ventes (S89).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'services' where not exists (select 1 from pg_constraint c where c.conrelid = 'services'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```
