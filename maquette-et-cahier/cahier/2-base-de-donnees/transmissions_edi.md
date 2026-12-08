# `transmissions_edi`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M08-07 ; EF-M14-06 ; EF-M25-03

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : TransmissionEdi · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M08-07 ; EF-M14-06 ; EF-M25-03
- Rôle : Une télétransmission et son accusé.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `declaration_id` | bigint | non | — |  |
| `partenaire` | varchar(60) | non | — |  |
| `reference` | varchar(100) | oui | — |  |
| `statut` | varchar(20) | non | — | envoyee, deposee, acceptee, rejetee |
| `accuse` | jsonb | oui | — |  |
| `accuse_le` | timestamptz | oui | — |  |
| `transmise_par` | bigint | non | — | compte auteur |
| `transmise_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, transmise_par) → users (societe_id, id)
  - (societe_id, declaration_id) → declarations_fiscales (societe_id, id)
- Contraintes : aucune
- Déclencheurs : 
  - `transmissions_edi_ajout_seul_delete`
  - `transmissions_edi_ajout_seul_truncate`
