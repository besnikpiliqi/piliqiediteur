# transmissions_edi

- Niveau : Cabinet
- Partie : cabinet/echeancier
- Reprend : nouvelle
- Rôle : chaque télétransmission d'une déclaration de TVA d'un client par le partenaire EDI, au titre du mandat du signataire, et son compte rendu, accusé ou rejet ; la déclaration est une ligne de la société.
- Règles : declaration-de-tva.md:27-31,40-45, isolation-cabinets.md:73-75, isolation-et-lectures.md:44,46,49, tables-de-la-base.md:47,53, equipe-du-cabinet.md:31-33,36,37, emails-audit-fichiers.md:86,95, demandes-repetees.md:26, equipe-du-cabinet.md:67
- Droits : ajouter, modifier (reference, statut, rejet_de, rejet_motif, compte_rendu_le, piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le)
- Formulaire : aucune — la télétransmission part d'un geste, sans saisie
- Conservation : dix ans, sans purge, avec son compte rendu, même après la fin du lien

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lien_id | → liens_cabinet | non | — | lien par lequel la déclaration se lit |
| client_societe_id | → societes | non | — | société cliente de ce lien |
| declaration_uuid | uuid | non | — | déclaration de TVA, ligne de la société cliente |
| lettre_mission_id | → lettres_mission | non | — | lettre signée des deux côtés, qui porte le mandat |
| partenaire | texte(1,255) | non | — | partenaire EDI |
| reference | texte(1,100) | oui | — | référence de l'envoi chez le partenaire |
| mandat_par_id | → users | non | — | signataire du dossier, au titre de qui elle part |
| mandat_par_nom | texte(1,255) | non | — | son nom à cet instant |
| mandat_qualite | texte(1,255) | non | — | sa qualité vérifiée |
| transmise_par_id | → users | non | — | qui a télétransmis |
| transmise_par_nom | texte(1,255) | non | — | son nom à cet instant |
| statut | liste(envoyee, acceptee, rejetee) | non | envoyee | état ; l'instant de l'envoi est celui de la ligne |
| rejet_de | liste(partenaire, dgfip) | oui | — | qui la rejette |
| rejet_motif | texte(1,2000) | oui | — | motif du rejet |
| compte_rendu_le | instant | oui | — | réception de l'accusé ou du rejet |
| piece_nom | texte(1,255) | oui | — | compte rendu du partenaire : nom du fichier |
| piece_type | liste(pdf, texte, xml) | oui | — | type lu dans son contenu |
| piece_taille | entier(1,10485760) | oui | — | taille en octets |
| piece_empreinte | texte(64,64) | oui | — | empreinte SHA-256 |
| piece_chemin | texte(1,255) | oui | — | clé tirée au hasard dans l'espace du cabinet |
| piece_analysee_le | instant | oui | — | contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |

- Unique : `transmissions_edi_une_par_declaration` : (societe_id, lien_id, declaration_uuid) où `statut <> 'rejetee'`
- Clé : (societe_id, dossier_id, lettre_mission_id) → lettres_mission (societe_id, dossier_id, id)
- Clé : (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id)
- Contrôle : `transmissions_edi_compte_rendu_garde` : `num_nonnulls(compte_rendu_le, piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le) = CASE WHEN statut = 'envoyee' THEN 0 ELSE 7 END` — un accusé et un rejet ont leur fichier
- Contrôle : `transmissions_edi_rejet_motive` : `num_nonnulls(rejet_de, rejet_motif) = CASE WHEN statut = 'rejetee' THEN 2 ELSE 0 END`
- Contrôle : `transmissions_edi_empreinte_lisible` : `piece_empreinte IS NULL OR piece_empreinte ~ '^[0-9a-f]{64}$'`
- Index : (societe_id, dossier_id, id DESC) — transmissions d'un dossier, « TVA »
- Index : (created_at, id) où `statut = 'envoyee'` — tâche qui relit chez le partenaire les envois sans compte rendu
- Figé : toujours : dossier_id, lien_id, client_societe_id, declaration_uuid, lettre_mission_id, partenaire, mandat_par_id, mandat_par_nom, mandat_qualite, transmise_par_id, transmise_par_nom
- Figé : quand `statut <> 'envoyee'` : toute la ligne — un compte rendu reçu ne change plus
- Déclencheur : `transmissions_edi_20_mandat_du_signataire` : à l'ajout, refuse un lien qui n'est pas le lien actif du dossier, une lettre qui n'est pas signée des deux côtés, qui est remplacée ou qui ne porte pas le mandat de télétransmettre (`partenaire_edi` vide), un mandat d'un autre que le signataire valable du dossier, et un envoi d'un autre que le chef de mission ou le signataire ; un compte rendu s'écrit encore après la fin du lien
