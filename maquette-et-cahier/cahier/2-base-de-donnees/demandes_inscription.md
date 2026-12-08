# `demandes_inscription`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Site (globale)
- Nom dans le code existant : `demandes_inscription`
- Migration existante : `database/migrations/2026_10_02_100000_create_demandes_inscription_table.php`
- État : existe
- Ce qui change : —

## Description

- Ancien nom : `demandes_inscription`
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : DemandeInscription, sans scope (avant toute société)
- État : existe

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `email` | varchar(255) | non | — |  |
| `jeton_hache` | char(64) | non | — | unique |
| `donnees` | text | non | — |  |
| `expire_le` | timestamptz | non | — |  |
| `consommee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | non | — |  |

- Unicités : 
  - (jeton_hache)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
