# `rapprochements_bancaires`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M05-09 ; EF-M05-10

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : RapprochementBancaire · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M05-09 ; EF-M05-10
- Rôle : L'état de rapprochement d'un compte à une date.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_bancaire_dossier_id` | bigint | non | — |  |
| `arrete_au` | date | non | — |  |
| `solde_releve` | bigint | non | — | centimes |
| `solde_comptable` | bigint | non | — | centimes |
| `ecart` | bigint | non | — | centimes |
| `justification` | text | oui | — |  |
| `etabli_par` | bigint | non | — | compte auteur |
| `etabli_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, etabli_par) → users (societe_id, id)
  - (societe_id, compte_bancaire_dossier_id) → comptes_bancaires_dossier (societe_id, id)
- Contraintes : 
  - `rapprochements_bancaires_ecart` : `ecart = solde_releve - solde_comptable`
- Déclencheurs : aucun
