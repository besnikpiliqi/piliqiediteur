# attestations_editeur

- Niveau : Établissement
- Partie : editeur/attestations
- Reprend : nouvelle
- Rôle : l'attestation individuelle de l'éditeur délivrée d'elle-même à un établissement pour une version majeure, et son volet 2 signé par la société ; la liste de l'éditeur, toutes sociétés réunies, se lit par sa fonction de la base.
- Règles : caisse-et-clotures.md:114-118, administration-de-l-editeur.md:67,94, vitesse-et-tables-de-totaux.md:96, conservation-et-effacements.md:16,52
- Droits : ajouter, modifier (volet_2_mode, volet_2_signe_le, volet_2_signe_par_id, volet_2_signe_par_nom, volet_2_chemin, volet_2_empreinte)
- Formulaire : aucune
- Conservation : sans effacement ; l'attestation délivrée est une pièce de PILIQI, gardée même après le départ de la société

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| version_majeure | entier(1,9999) | non | — | version majeure attestée |
| date_acquisition | jour | non | — | jour de la validation de la société, ou de la création de l'établissement dans une société validée |
| etablie_par_nom | texte(1,255) | non | — | représentant légal de l'éditeur, signataire du modèle |
| chemin | texte(1,255) | non | — | clé tirée au hasard du PDF délivré ; une copie redonnée est ce fichier |
| empreinte | texte(64,64) | non | — | empreinte SHA-256 de ce PDF |
| volet_2_mode | liste(application, main) | oui | — | volet 2 signé dans PILIQI, ou à la main puis déposé ; vide tant qu'il reste à signer |
| volet_2_signe_le | instant | oui | — | signature, ou dépôt du volet signé à la main |
| volet_2_signe_par_id | → users | oui | — | propriétaire qui l'a signé, ou compte qui l'a déposé |
| volet_2_signe_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| volet_2_chemin | texte(1,255) | oui | — | clé tirée au hasard du volet 2 signé |
| volet_2_empreinte | texte(64,64) | oui | — | empreinte SHA-256 de ce fichier |

- Unique : (etablissement_id, version_majeure)
- Clé : (version_majeure) → modeles_attestation_editeur (version_majeure)
- Contrôle : `attestations_editeur_volet_2_entier` : `num_nonnulls(volet_2_mode, volet_2_signe_le, volet_2_signe_par_id, volet_2_signe_par_nom, volet_2_chemin, volet_2_empreinte) IN (0, 6)` — un volet signé a tout, ou rien
- Index : (created_at DESC, id DESC) — page « Attestations » de l'éditeur : attestations délivrées, la dernière d'abord
- Figé : toujours : version_majeure, date_acquisition, etablie_par_nom, chemin, empreinte — une attestation délivrée ne change plus
- Figé : quand `volet_2_signe_le IS NOT NULL` : toute la ligne — un volet signé ne change plus
- Déclencheur : `attestations_editeur_20_societe_validee` : refuse une attestation dans une société qui n'est pas validée, ou dont la date d'acquisition n'est ni le jour de cette validation ni celui de la création de l'établissement
- Déclencheur : `attestations_editeur_20_signature_dans_l_application` : refuse un volet 2 signé dans l'application par un autre compte que le propriétaire qui a saisi le code du courrier de la société
