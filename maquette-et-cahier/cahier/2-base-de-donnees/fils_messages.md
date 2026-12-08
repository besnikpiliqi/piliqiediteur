# `fils_messages`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M18-10 ; S163

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : FilMessages · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M18-10 ; S163
- Rôle : Un fil de messages du dossier, un par sujet.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `sujet` | varchar(200) | non | — |  |
| `ouvert_par` | bigint | non | — | compte du cabinet ou du client lié |
| `ouvert_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `clos_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - ouvert_par → users (id) ; clé simple : un compte du cabinet ou du client lié ouvre le fil ; gardée par `fils_messages_ouvert_par_le_cabinet_ou_le_client_lie`
- Contraintes : aucune
- Déclencheurs : 
  - `fils_messages_ouvert_par_le_cabinet_ou_le_client_lie`
- fils_messages_ouvert_par_le_cabinet_ou_le_client_lie : refuse un compte (ouvert_par) qui n'est ni du cabinet (societe_id) ni de la société cliente du dossier, que désigne son lien (liens_cabinet).
