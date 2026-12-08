# `questions_dossier`

- Partie : [14 · Échanges entre le cabinet et le client lié (M18)](partie-14-echanges-cabinet-client.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M03-09 ; EF-M05-07 ; EF-M11-06 ; EF-M18-04 ; RG-M18-02

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : QuestionDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M03-09 ; EF-M05-07 ; EF-M11-06 ; EF-M18-04 ; RG-M18-02
- Rôle : Une question du cabinet sur son dossier et la réponse du client.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `cible_type` | varchar(30) | non | — | piece, operation_bancaire, ecriture, revision |
| `cible_id` | bigint | non | — |  |
| `texte` | text | non | — |  |
| `posee_par` | bigint | non | — | compte auteur |
| `posee_par_nom` | varchar(255) | non | — | nom du compte, figé |
| `reponse` | text | oui | — |  |
| `repondue_par` | bigint | oui | — | compte du client lié |
| `repondue_par_nom` | varchar(255) | oui | — | nom du compte, figé |
| `repondue_le` | timestamptz | oui | — |  |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — |  |
| `piece_deposee_id` | bigint | oui | — | pièce jointe à la réponse |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, posee_par) → users (societe_id, id)
  - repondue_par → users (id) ; clé simple : le compte du client lié répond à la question du cabinet ; gardée par `questions_dossier_reponse_du_client_lie`
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, piece_deposee_id) → pieces_deposees (societe_id, id)
- Contraintes : 
  - `questions_dossier_reponse_entiere` : `(reponse IS NULL) = (repondue_le IS NULL) AND (reponse IS NULL) = (repondue_par IS NULL)`
  - `questions_dossier_pont_entier` : `piece_deposee_id IS NULL OR (client_societe_id IS NOT NULL AND lien_id IS NOT NULL)`
- Déclencheurs : 
  - `questions_dossier_reponse_du_client_lie`
- questions_dossier_reponse_du_client_lie : refuse une réponse (repondue_par) d'un compte qui n'est pas de la société cliente du dossier, que désigne son lien (liens_cabinet).
