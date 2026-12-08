# `transmissions_pdp`

- Partie : [9 · Facture électronique](partie-09-facture-electronique.md)
- Niveau : Établissement
- Nom dans le code existant : `transmissions_pdp`
- Migration existante : `database/migrations/2026_10_03_100005_create_transmissions_pdp_table.php`
- État : à changer
- Ce qui change : l'unicité de l'identifiant donné par la plateforme se limite à l'établissement (protocole, point 2) ; unique (etablissement_id, id) pour ses événements

## Description

- Ancien nom : `transmissions_pdp`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : TransmissionPdp · BelongsToEtablissement
- État : à changer : l'unicité de l'identifiant donné par la plateforme se limite à l'établissement (protocole, point 2) ; unique (etablissement_id, id) pour ses événements

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `transmissible_type` | varchar(255) | oui | — | référence polymorphe |
| `transmissible_id` | bigint | oui | — | référence polymorphe |
| `direction` | varchar(10) | non | — |  |
| `prestataire_pdp` | varchar(60) | non | — |  |
| `reference_depot` | uuid | non | — | unique |
| `transmission_externe_id` | varchar(255) | oui | — |  |
| `format` | varchar(10) | oui | — |  |
| `statut` | varchar(20) | non | soumise |  |
| `chemin_fichier_archive` | varchar(255) | oui | — |  |
| `code_erreur` | varchar(60) | oui | — |  |
| `message_erreur` | text | oui | — |  |
| `soumise_le` | timestamptz | oui | — |  |
| `statut_maj_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (reference_depot)
  - transmissions_pdp_externe_unique : (etablissement_id, prestataire_pdp, transmission_externe_id)
  - (etablissement_id, id)
- Clés étrangères : 
  - etablissement_id → etablissements (id)
- Contraintes : aucune
- Déclencheurs : aucun
- Le retour de la plateforme se rattache d'abord par reference_depot (uuid tiré au hasard, sans signification), puis l'identifiant externe se cherche dans l'établissement trouvé.
- transmissible_type et transmissible_id désignent une facture, un avoir ou une clôture journalière du même établissement ; « Références polymorphes » le vérifie.

## Contrôle de la nuit

Requêtes de `app:verifier-isolation` pour cette table ; chacune doit rendre zéro ligne.

```sql
-- Clé de sa portée
select 'transmissions_pdp' where not exists (select 1 from pg_constraint c where c.conrelid = 'transmissions_pdp'::regclass and c.contype = 'f' and c.confrelid = 'etablissements'::regclass and c.convalidated);
```
