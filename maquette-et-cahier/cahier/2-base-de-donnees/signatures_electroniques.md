# `signatures_electroniques`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M18-09 ; EF-M20-09 ; S116

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : SignatureElectronique · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M18-09 ; EF-M20-09 ; S116
- Rôle : Une signature électronique demandée sur un document du dossier.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `document_type` | varchar(30) | non | — | lettre_mission, proces_verbal, lettre_affirmation, acte, attestation |
| `document_id` | bigint | non | — |  |
| `signataire_id` | bigint | non | — | compte du cabinet ou du client lié |
| `signataire_id_nom` | varchar(255) | non | — | nom du compte, figé |
| `prestataire` | varchar(60) | non | — |  |
| `reference_externe` | varchar(100) | oui | — |  |
| `statut` | varchar(15) | non | demandee | demandee, signee, refusee, expiree |
| `signee_le` | timestamptz | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - signataire_id → users (id) ; clé simple : le signataire est un compte du cabinet ou du client lié ; gardée par `signatures_electroniques_signataire_du_cabinet_ou_du_client_lie`
- Contraintes : aucune
- Déclencheurs : 
  - `signatures_electroniques_signataire_du_cabinet_ou_du_client_lie`
- signatures_electroniques_signataire_du_cabinet_ou_du_client_lie : refuse un signataire (signataire_id) qui n'est ni un compte du cabinet (societe_id) ni un compte de la société cliente du dossier, que désigne son lien (liens_cabinet).
- Le signataire du client a la double authentification (S79).
