# `services`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Établissement
- Nom dans le code existant : `services`
- Migration existante : `database/migrations/2026_10_02_200005_create_services_table.php`
- État : à changer
- Ce qui change : prix en centimes, taux en centièmes de point ; étude de la partie 19 : catégorie de l'établissement (M19.33, M19.50)

## Description

- Ancien nom : `services`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : Service · BelongsToEtablissement
- État : à changer : prix en centimes, taux en centièmes de point ; étude de la partie 19 : catégorie de l'établissement (M19.33, M19.50)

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
| `categorie_id` | bigint | oui | — | catégorie de l'établissement (`categories_produits`) |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, nom_normalise)
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
  - (etablissement_id, categorie_id) → categories_produits (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `services_categorie_choisissable`
- Ce que font ses déclencheurs : 
  - `services_categorie_choisissable` : refuse une catégorie archivée quand categorie_id change ; un service qui la porte déjà la garde.
- Un service ne s'archive pas : actif le retire de la caisse et des ventes (S89).

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'services' where not exists (select 1 from pg_constraint c where c.conrelid = 'services'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
-- Référence entre lignes
select t.id from services t join categories_produits r on r.id = t.categorie_id where r.etablissement_id <> t.etablissement_id;
```
