# `envois_documents`

- Partie : [6 · Caisse et ventes](partie-06-caisse-et-ventes.md)
- Niveau : Établissement
- Nom dans le code existant : `envois_documents`
- Migration existante : `database/migrations/2026_10_13_100002_create_envois_documents_table.php`
- État : à changer
- Ce qui change : l'unicité d'une relance se limite à l'établissement (protocole, point 2)

## Description

- Ancien nom : `envois_documents`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : EnvoiDocument · BelongsToEtablissement
- État : à changer : l'unicité d'une relance se limite à l'établissement (protocole, point 2)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `document_type` | varchar(255) | non | — | référence polymorphe |
| `document_id` | bigint | non | — | référence polymorphe |
| `destinataire` | varchar(254) | non | — |  |
| `objet` | varchar(255) | non | — |  |
| `message` | text | oui | — |  |
| `nature` | varchar(20) | non | — |  |
| `niveau_relance` | smallint | oui | — |  |
| `statut` | varchar(20) | non | en_attente |  |
| `erreur` | varchar(500) | oui | — |  |
| `tentatives` | smallint | non | 0 |  |
| `derniere_erreur` | varchar(255) | oui | — |  |
| `prochaine_tentative_le` | timestamptz | oui | — |  |
| `envoye_par` | bigint | oui | — |  |
| `envoye_par_nom` | varchar(255) | oui | — |  |
| `envoye_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (etablissement_id, id)
  - envois_documents_relance_unique : (etablissement_id, document_type, document_id, niveau_relance)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, envoye_par) → users (societe_id, id)
- Contraintes : 
  - `envois_documents_niveau_relance_au_moins_0` : `niveau_relance >= 0`
  - `envois_documents_tentatives_au_moins_0` : `tentatives >= 0`
- Déclencheurs : aucun
