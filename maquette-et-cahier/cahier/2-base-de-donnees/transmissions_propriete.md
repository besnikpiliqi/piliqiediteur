# `transmissions_propriete`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Société
- Nom dans le code existant : `transmissions_propriete`
- Migration existante : `database/migrations/2026_10_02_100020_create_transmissions_propriete_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `transmissions_propriete`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : TransmissionPropriete · BelongsToSociete
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `demandee_par` | bigint | non | — |  |
| `destinataire_id` | bigint | non | — |  |
| `adresse` | varchar(255) | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `expire_le` | timestamptz | non | — |  |
| `annulee_le` | timestamptz | oui | — |  |
| `acceptee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (jeton_hache)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, demandee_par) → users (societe_id, id)
  - (societe_id, destinataire_id) → users (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
