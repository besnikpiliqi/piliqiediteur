# `associes`

- Partie : [15 · Autres missions du cabinet (M19 à M25)](partie-15-autres-missions-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M20-01 ; EF-M20-04

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : Associe · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M20-01 ; EF-M20-04
- Rôle : Un associé de la société cliente.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `nature` | varchar(20) | non | — | personne_physique ou personne_morale |
| `nom` | varchar(150) | non | — |  |
| `prenoms` | varchar(150) | oui | — |  |
| `siren` | char(9) | oui | — |  |
| `adresse` | varchar(255) | oui | — |  |
| `nombre_titres` | integer | non | — |  |
| `entree_le` | date | non | — |  |
| `sortie_le` | date | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
- Contraintes : aucune
- Déclencheurs : aucun
