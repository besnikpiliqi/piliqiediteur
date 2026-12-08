# `operations_bancaires_dossier`

- Partie : [13 · Production comptable du cabinet (M01 à M17)](partie-13-production-comptable-du-cabinet.md)
- Niveau : Cabinet (société du cabinet)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : EF-M05-01 à EF-M05-08 ; section 4.2

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Cabinet (société du cabinet) · portée `SOCIETE`
- Modèle et scope : OperationBancaireDossier · BelongsToSociete (société du cabinet)
- État : nouvelle
- Source : EF-M05-01 à EF-M05-08 ; section 4.2
- Rôle : Le travail du cabinet sur une opération bancaire.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société du cabinet |
| `dossier_id` | bigint | non | — | dossier du cabinet |
| `compte_bancaire_dossier_id` | bigint | non | — |  |
| `releve_id` | bigint | oui | — | relevé importé |
| `client_societe_id` | bigint | oui | — | pont vers la société cliente |
| `lien_id` | bigint | oui | — |  |
| `operation_bancaire_id` | bigint | oui | — | opération de la connexion de la société |
| `date_operation` | date | non | — |  |
| `libelle` | varchar(255) | non | — |  |
| `montant` | bigint | non | — | centimes, négatif pour un débit |
| `statut` | varchar(20) | non | a_affecter | a_affecter, affectee, attente_471, rapprochee |
| `ecriture_id` | bigint | oui | — |  |
| `created_at` | timestamptz | oui | — | création |
| `updated_at` | timestamptz | oui | — | dernière modification |

- Unicités : 
  - (societe_id, id)
  - (dossier_id, operation_bancaire_id)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, dossier_id) → dossiers_cabinet (societe_id, id)
  - (societe_id, compte_bancaire_dossier_id) → comptes_bancaires_dossier (societe_id, id)
  - (societe_id, releve_id) → releves_bancaires (societe_id, id)
  - (client_societe_id, lien_id) → liens_cabinet (societe_id, id)
  - (societe_id, lien_id) → liens_cabinet (cabinet_id, id)
  - (client_societe_id, operation_bancaire_id) → operations_bancaires (societe_id, id)
  - (societe_id, ecriture_id) → ecritures (societe_id, id)
- Contraintes : 
  - `operations_bancaires_dossier_une_source` : `num_nonnulls(releve_id, operation_bancaire_id) = 1`
  - `operations_bancaires_dossier_pont_entier` : `operation_bancaire_id IS NULL OR (client_societe_id IS NOT NULL AND lien_id IS NOT NULL)`
- Déclencheurs : aucun
