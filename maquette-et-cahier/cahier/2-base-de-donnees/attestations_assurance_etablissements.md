# attestations_assurance_etablissements

- Niveau : Établissement
- Partie : etablissement/attestations-d-assurance
- Reprend : nouvelle
- Rôle : attestation de la société désignée comme couvrant cet établissement.
- Règles : hebergement-chantiers-location.md:92,95, isolation-et-lectures.md:39, tableau-de-bord.md:40
- Droits : ajouter, modifier (retiree_le, retiree_par_id)
- Formulaire : attestation_id
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| attestation_id | → attestations_assurance | non | — | attestation qui couvre l'établissement |
| designee_par_id | → users | non | — | compte qui l'a désignée |
| retiree_le | instant | oui | — | fin de la désignation ; vide : elle couvre l'établissement |
| retiree_par_id | → users | oui | — | compte qui a retiré la désignation |

- Unique : (etablissement_id, attestation_id) où `retiree_le IS NULL`
- Contrôle : `attestations_assurance_etablissements_retrait` : `(retiree_le IS NULL) = (retiree_par_id IS NULL)`
- Figé : quand `retiree_le IS NOT NULL` : toute la ligne — une désignation retirée ne revient pas, une autre s'ajoute
- Figé : toujours : attestation_id, designee_par_id
