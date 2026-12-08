# `lignes_ecriture`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M04-01 à EF-M04-12

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : LigneEcriture · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M04-01 à EF-M04-12
- Rôle : Une ligne d'écriture, au débit ou au crédit.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `ecriture_id` | bigint | non | — |  |
| `compte_id` | bigint | non | — |  |
| `tiers_id` | bigint | oui | — |  |
| `libelle` | varchar(255) | oui | — |  |
| `debit` | bigint | non | 0 | centimes |
| `credit` | bigint | non | 0 | centimes |
| `montant_devise` | bigint | oui | — | centimes de la devise |
| `code_devise` | char(3) | oui | — | ISO 4217 |
| `cours` | bigint | oui | — | millionièmes |
| `code_tva` | varchar(10) | oui | — |  |
| `analytique` | jsonb | oui | — | ventilation par axe et section |
| `echeance` | date | oui | — |  |
| `ordre` | smallint | non | 0 |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
  - (societe_id, compte_id) → comptes_dossier (societe_id, id)
  - (societe_id, tiers_id) → tiers_dossier (societe_id, id)
- Contraintes : 
  - `lignes_ecriture_un_sens` : `debit >= 0 AND credit >= 0 AND (debit = 0 OR credit = 0)`
- Déclencheurs : 
  - `lignes_ecriture_d_une_ecriture_en_brouillard`
