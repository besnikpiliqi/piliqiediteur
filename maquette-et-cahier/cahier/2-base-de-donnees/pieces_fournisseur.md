# `pieces_fournisseur`

- Partie : [7 · Achats et stock](partie-07-achats-et-stock.md)
- Niveau : Établissement
- Nom dans le code existant : `pieces_fournisseur`
- Migration existante : `database/migrations/2026_10_07_100009_create_pieces_fournisseur_table.php`
- État : à changer
- Ce qui change : nouvelle garde d'auteur
- Voir aussi : [Revue des tables qui ouvraient les établissements au cabinet et à l'expert-comptable](partie-03-cabinet-et-dossiers.md)

## Description

- Ancien nom : `pieces_fournisseur`
- Niveau : Établissement · portée `ETABLISSEMENT`
- Modèle et scope : PieceDuFournisseur · BelongsToEtablissement
- État : à changer : nouvelle garde d'auteur
- Étude : à revoir après l'étude des points de loi S10 à S26

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `uuid` | uuid | non | — | unique |
| `etablissement_id` | bigint | non | — |  |
| `societe_id` | bigint | non | — | société de son établissement, que tient la clé (societe_id, etablissement_id) : elle lie chaque compte cité à cette société |
| `facture_achat_id` | bigint | oui | — |  |
| `avoir_fournisseur_id` | bigint | oui | — |  |
| `nom` | varchar(255) | non | — |  |
| `type_mime` | varchar(30) | non | — |  |
| `taille` | integer | non | — |  |
| `empreinte` | varchar(64) | non | — |  |
| `chemin` | varchar(255) | non | — |  |
| `analysee_le` | timestamptz | non | — |  |
| `bloquee_le` | timestamptz | oui | — |  |
| `menace` | varchar(255) | oui | — |  |
| `ajoutee_par` | bigint | oui | — |  |
| `ajoutee_par_nom` | varchar(255) | oui | — |  |
| `created_at` | timestamptz | oui | — |  |
| `updated_at` | timestamptz | oui | — |  |

- Unicités : 
  - (uuid)
  - (facture_achat_id, empreinte)
  - (avoir_fournisseur_id, empreinte)
- Clés étrangères : 
  - (societe_id, etablissement_id) → etablissements (societe_id, id)
  - (societe_id, ajoutee_par) → users (societe_id, id)
  - (etablissement_id, facture_achat_id) → factures_achat (etablissement_id, id)
  - (etablissement_id, avoir_fournisseur_id) → avoirs_fournisseur (etablissement_id, id)
- Contraintes : 
  - `pieces_fournisseur_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : 
  - `pieces_fournisseur_effacees_d_un_brouillon_seulement`
  - `pieces_fournisseur_jamais_modifiees`
  - `pieces_fournisseur_un_seul_document`
  - `pieces_fournisseur_auteur_de_l_etablissement`
- Décision du 7 décembre 2026 : pieces_fournisseur_auteur_de_l_etablissement refuse un auteur qui n'est pas un compte de la société de l'établissement, ou qui est un collaborateur d'un cabinet ou un expert-comptable déclaré ; elle remplace etablissements_ouverts_a_l_expert_comptable, qui laissait un comptable écrire dans un établissement ouvert.
- S26 : garder l'original tel qu'il est reçu, à côté de la copie nettoyée, est à revoir après l'étude des points de loi.
