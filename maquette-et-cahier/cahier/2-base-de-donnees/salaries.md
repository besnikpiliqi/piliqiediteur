# `salaries`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M19-01 ; RG-DR-09 ; S84

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Salarie · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M19-01 ; RG-DR-09 ; S84
- Étude : à revoir après l'étude de l'équipe du cabinet
- Rôle : La fiche d'un salarié du client.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nom` | varchar(150) | non | — |  |
| `prenoms` | varchar(150) | non | — |  |
| `nir_chiffre` | text | non | — | numéro de sécurité sociale chiffré |
| `date_naissance` | date | non | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `code_postal` | varchar(10) | oui | — |  |
| `ville` | varchar(100) | oui | — |  |
| `emploi` | varchar(150) | non | — |  |
| `classification` | varchar(60) | oui | — |  |
| `idcc` | varchar(10) | oui | — | convention collective |
| `entree_le` | date | non | — |  |
| `sortie_le` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - idcc → conventions_collectives (idcc)
- Contraintes : aucune
- Déclencheurs : aucun
