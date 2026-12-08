# `releves_bancaires`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M05-02

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : ReleveBancaire · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M05-02
- Rôle : Un relevé importé pour un compte relevé hors de la connexion de la société.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_bancaire_dossier_id` | bigint | non | — |  |
| `format` | varchar(10) | non | — | cfonb120, camt053, ofx, csv |
| `periode_du` | date | non | — |  |
| `periode_au` | date | non | — |  |
| `solde_debut` | bigint | non | — | centimes |
| `solde_fin` | bigint | non | — | centimes |
| `nom` | varchar(255) | non | — | nom du fichier reçu |
| `type_mime` | varchar(30) | non | — | type contrôlé |
| `taille` | integer | non | — | octets |
| `empreinte` | char(64) | non | — | SHA-256 du fichier |
| `chemin` | varchar(255) | oui | — | emplacement privé ; vide une fois effacé |
| `analysee_le` | timestamptz | oui | — | analyse antivirus |
| `bloquee_le` | timestamptz | oui | — | fichier bloqué par l'analyse |
| `menace` | varchar(255) | oui | — | menace trouvée |
| `importe_par` | bigint | non | — | compte auteur |
| `importe_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, importe_par) → users (societe_id, id)
  - (societe_id, compte_bancaire_dossier_id) → comptes_bancaires_dossier (societe_id, id)
- Contraintes : 
  - `releves_bancaires_dans_l_ordre` : `periode_du <= periode_au`
  - `releves_bancaires_taille_au_moins_0` : `taille >= 0`
- Déclencheurs : aucun
