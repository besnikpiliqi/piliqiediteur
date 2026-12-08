# `preferences_tableau_de_bord`

- Partie : [12 · Tableau de bord, téléchargements, notifications](partie-12-tableau-de-bord-et-notifications.md)
- Niveau : Société
- Nom dans le code existant : `preferences_tableau_de_bord`
- Migration existante : `database/migrations/2026_10_14_100009_create_preferences_tableau_de_bord_table.php`
- État : à changer
- Ce qui change : les écrans cabinet et expert_comptable disparaissent de la liste (Q3 B)
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `preferences_tableau_de_bord`
- Niveau : Société · portée `SOCIETE`
- Modèle et scope : PreferencesDuTableauDeBord · BelongsToSociete
- État : à changer : les écrans cabinet et expert_comptable disparaissent de la liste (Q3 B)

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — |  |
| `user_id` | bigint | non | — |  |
| `ecran` | varchar(20) | non | — |  |
| `reglages` | jsonb | non | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (societe_id, user_id, ecran)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, user_id) → users (societe_id, id)
- Contraintes : 
  - `preferences_tableau_de_bord_reglages_objet` : `jsonb_typeof(reglages) = 'object'`
  - `preferences_tableau_de_bord_ecran_connu` : `ecran IN ('societe', 'etablissement')`
- Déclencheurs : aucun
