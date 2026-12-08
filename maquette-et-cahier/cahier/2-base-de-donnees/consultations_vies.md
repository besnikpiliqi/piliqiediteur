# `consultations_vies`

- Partie : [5 · Clients, produits, services, fournisseurs](partie-05-clients-produits-fournisseurs.md)
- Niveau : Établissement
- Nom dans le code existant : `consultations_vies`
- Migration existante : `database/migrations/2026_10_02_200006_create_consultations_vies_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `consultations_vies`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : ConsultationVies · BelongsToEtablissement
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `client_id` | bigint | non | — |  |
| `numero_tva` | varchar(20) | non | — |  |
| `valide` | boolean | non | — |  |
| `nom` | varchar(255) | oui | — |  |
| `adresse` | text | oui | — |  |
| `identifiant_consultation` | varchar(64) | oui | — |  |
| `consultee_le` | timestamptz | non | — |  |
| `consultee_par` | bigint | oui | — |  |
| `consultee_par_nom` | varchar(255) | oui | — |  |
| `reponse` | text | non | — |  |

- Unicités : 
  - (etablissement_id, id)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, consultee_par) → users (societe_id, id)
  - (etablissement_id, client_id) → clients (etablissement_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `consultations_vies_ajout_seul_delete`
  - `consultations_vies_ajout_seul_truncate`
  - `consultations_vies_ajout_seul_update`
