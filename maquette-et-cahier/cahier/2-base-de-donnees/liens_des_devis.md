# liens_des_devis

- Niveau : Établissement
- Partie : etablissement/lien-du-devis
- Reprend : `database/migrations/2026_10_14_100007_create_liens_des_devis_table.php`
- Rôle : lien de réponse d'un envoi de devis ou de contrat de location, réponse du client en ligne ou notée par l'établissement, et rétractation, chacune écrite une seule fois.
- Règles : devis.md:30, devis.md:38-49, devis.md:53-56, hebergement-chantiers-location.md:114, tables-de-la-base.md:46-62, emails-audit-fichiers.md:95-99, tableau-de-bord.md:20
- Droits : ajouter, modifier (retire_le, retire_par_id, retire_par_nom, retrait_cause, retrait_motif, reponse, repondue_le, date_reponse, forme, signataire, motif_refus, commencer_avant_delai, notee_par_id, notee_par_nom, reference_acceptation, empreinte_document, adresse_ip, navigateur, signe_nom, signe_type, signe_taille, signe_empreinte, signe_chemin, signe_analysee_le, retractation_recue_le, retractation_notee_le, retractation_nom, retractation_email, retractation_notee_par_id, retractation_notee_par_nom, retractation_piece_nom, retractation_piece_type, retractation_piece_taille, retractation_piece_empreinte, retractation_piece_chemin, retractation_piece_analysee_le)
- Formulaire : forme, date_reponse, signataire, motif_refus, commencer_avant_delai, retrait_motif, retractation_recue_le, retractation_nom, retractation_email
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| devis_id | → devis | oui | — | devis envoyé ou répondu |
| contrat_location_id | → contrats_location | oui | — | contrat de location proposé par le même lien de réponse |
| envoi_document_id | → envois_documents | oui | — | envoi qui porte le lien ; vide pour une réponse notée sans lien |
| empreinte_du_secret | texte(64) | oui | — | empreinte SHA-256 du secret du lien, comparée en temps constant ; vide pour une réponse notée sans lien |
| retire_le | instant | oui | — | instant où le lien cesse de valoir avant toute réponse |
| retire_par_id | → users | oui | — | compte qui l'a retiré ou remplacé |
| retire_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| retrait_cause | liste(retire, nouvel_envoi, nouvelle_version) | oui | — | ce que dit la page de l'ancien lien |
| retrait_motif | texte(1,500) | oui | — | motif facultatif du retrait |
| reponse | liste(acceptation, refus) | oui | — | réponse du client, écrite une seule fois |
| repondue_le | instant | oui | — | instant où la réponse s'enregistre |
| date_reponse | jour | oui | — | date de l'acceptation ou du refus, au calendrier de l'établissement |
| forme | liste(en_ligne, dans_l_etablissement, hors_de_l_etablissement, courrier, email, oral) | oui | — | forme de l'acceptation |
| signataire | texte(1,150) | oui | — | nom tapé par le client, ou nom du signataire noté |
| motif_refus | texte(1,500) | oui | — | motif facultatif d'un refus |
| commencer_avant_delai | booléen | oui | — | demande d'un particulier que la prestation commence avant la fin du délai de rétractation |
| notee_par_id | → users | oui | — | membre qui note la réponse ; vide pour une réponse par le lien |
| notee_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| reference_acceptation | texte(1,40) | oui | — | numéro de la série « ACC » d'une acceptation en ligne |
| empreinte_document | texte(64) | oui | — | empreinte SHA-256 du PDF accepté |
| adresse_ip | texte(2,45) | oui | — | adresse d'où vient la réponse en ligne, jamais imprimée |
| navigateur | texte(1,500) | oui | — | navigateur de cette réponse, jamais imprimé |
| signe_nom | texte(1,255) | oui | — | nom d'origine du fichier du document signé, nettoyé |
| signe_type | liste(pdf, jpeg, png) | oui | — | type lu dans son contenu |
| signe_taille | entier(1,10485760) | oui | — | taille en octets |
| signe_empreinte | texte(64) | oui | — | empreinte SHA-256 |
| signe_chemin | texte(1,255) | oui | — | clé tirée au hasard dans l'espace de l'établissement |
| signe_analysee_le | instant | oui | — | contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |
| retractation_recue_le | jour | oui | — | date de réception de la rétractation d'un particulier |
| retractation_notee_le | instant | oui | — | instant où elle s'enregistre, que porte l'accusé de réception |
| retractation_nom | texte(1,150) | oui | — | nom et prénom tapés par le client |
| retractation_email | texte(3,150) | oui | — | adresse de l'accusé de réception |
| retractation_notee_par_id | → users | oui | — | membre qui note une rétractation reçue par courrier ou par e-mail ; vide par le lien |
| retractation_notee_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| retractation_piece_nom | texte(1,255) | oui | — | nom d'origine du fichier de la rétractation, nettoyé |
| retractation_piece_type | liste(pdf, jpeg, png) | oui | — | type lu dans son contenu |
| retractation_piece_taille | entier(1,10485760) | oui | — | taille en octets |
| retractation_piece_empreinte | texte(64) | oui | — | empreinte SHA-256 |
| retractation_piece_chemin | texte(1,255) | oui | — | clé tirée au hasard dans l'espace de l'établissement |
| retractation_piece_analysee_le | instant | oui | — | contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |

- Unique : (etablissement_id, envoi_document_id)
- Unique : (etablissement_id, reference_acceptation)
- Unique : `liens_des_devis_un_lien_ouvert_par_devis` : (etablissement_id, devis_id) où `empreinte_du_secret IS NOT NULL AND retire_le IS NULL AND reponse IS NULL`
- Unique : `liens_des_devis_un_lien_ouvert_par_contrat` : (etablissement_id, contrat_location_id) où `empreinte_du_secret IS NOT NULL AND retire_le IS NULL AND reponse IS NULL`
- Unique : `liens_des_devis_une_reponse_par_devis` : (etablissement_id, devis_id) où `reponse IS NOT NULL`
- Unique : `liens_des_devis_une_acceptation_par_contrat` : (etablissement_id, contrat_location_id) où `reponse = 'acceptation'`
- Contrôle : `liens_des_devis_un_document` : `num_nonnulls(devis_id, contrat_location_id) = 1` — un devis ou un contrat, jamais les deux
- Contrôle : `liens_des_devis_lien_ou_reponse` : `(envoi_document_id IS NULL) = (empreinte_du_secret IS NULL) AND (empreinte_du_secret IS NULL OR empreinte_du_secret ~ '^[0-9a-f]{64}$') AND (empreinte_du_secret IS NOT NULL OR (reponse IS NOT NULL AND retire_le IS NULL))` — une ligne sans lien est une réponse notée
- Contrôle : `liens_des_devis_retrait_entier` : `(retire_le IS NULL) = (retrait_cause IS NULL) AND (retire_le IS NULL) = (retire_par_id IS NULL) AND (retrait_motif IS NULL OR retire_le IS NOT NULL) AND (retire_le IS NULL OR reponse IS NULL)` — un lien retiré ne reçoit plus de réponse
- Contrôle : `liens_des_devis_reponse_entiere` : `CASE WHEN reponse IS NULL THEN num_nonnulls(repondue_le, date_reponse, forme, signataire, motif_refus, commencer_avant_delai, notee_par_id, reference_acceptation, empreinte_document, adresse_ip, navigateur, signe_nom) = 0 WHEN reponse = 'refus' THEN num_nonnulls(repondue_le, date_reponse) = 2 AND num_nonnulls(forme, commencer_avant_delai, reference_acceptation, empreinte_document, signe_nom) = 0 ELSE num_nonnulls(repondue_le, date_reponse, forme, signataire, empreinte_document) = 5 AND motif_refus IS NULL END`
- Contrôle : `liens_des_devis_en_ligne_ou_notee` : `reponse IS NULL OR ((notee_par_id IS NULL) = (adresse_ip IS NOT NULL) AND (forme IS NULL OR (forme = 'en_ligne') = (notee_par_id IS NULL)) AND (notee_par_id IS NOT NULL OR empreinte_du_secret IS NOT NULL) AND (navigateur IS NULL OR notee_par_id IS NULL))` — une réponse en ligne garde ses traces, une réponse notée son membre
- Contrôle : `liens_des_devis_reference_en_ligne` : `COALESCE(reponse = 'acceptation' AND notee_par_id IS NULL, false) = (reference_acceptation IS NOT NULL) AND (reference_acceptation IS NULL OR reference_acceptation ~ '^ACC-[A-Z0-9]{2,10}-[0-9]{4}-[0-9]{6}$')`
- Contrôle : `liens_des_devis_signe_entier` : `num_nonnulls(signe_nom, signe_type, signe_taille, signe_empreinte, signe_chemin, signe_analysee_le) IN (0, 6) AND (signe_nom IS NULL OR notee_par_id IS NOT NULL) AND (signe_empreinte IS NULL OR signe_empreinte ~ '^[0-9a-f]{64}$') AND (empreinte_document IS NULL OR empreinte_document ~ '^[0-9a-f]{64}$')` — un document signé se joint à une réponse notée
- Contrôle : `liens_des_devis_retractation_entiere` : `CASE WHEN retractation_recue_le IS NULL THEN num_nonnulls(retractation_notee_le, retractation_nom, retractation_email, retractation_notee_par_id, retractation_piece_nom) = 0 ELSE devis_id IS NOT NULL AND reponse IS NOT NULL AND reponse = 'acceptation' AND retractation_notee_le IS NOT NULL AND (retractation_notee_par_id IS NOT NULL OR num_nonnulls(retractation_nom, retractation_email) = 2) END` — seul un devis accepté se rétracte
- Contrôle : `liens_des_devis_retractation_piece` : `num_nonnulls(retractation_piece_nom, retractation_piece_type, retractation_piece_taille, retractation_piece_empreinte, retractation_piece_chemin, retractation_piece_analysee_le) IN (0, 6) AND (retractation_piece_empreinte IS NULL OR retractation_piece_empreinte ~ '^[0-9a-f]{64}$')`
- Contrôle : `liens_des_devis_retractation_apres_acceptation` : `retractation_recue_le IS NULL OR retractation_recue_le >= date_reponse` — une rétractation suit l'acceptation
- Contrôle : `liens_des_devis_auteurs_nommes` : `(retire_par_id IS NULL) = (retire_par_nom IS NULL) AND (notee_par_id IS NULL) = (notee_par_nom IS NULL) AND (retractation_notee_par_id IS NULL) = (retractation_notee_par_nom IS NULL)` — chaque geste garde le nom de son auteur
- Index : (uuid) — page publique du lien, qui compare ensuite l'empreinte du secret
- Index : (etablissement_id, retractation_recue_le) où `retractation_recue_le IS NOT NULL` — « À faire » : émettre l'avoir de la rétractation
- Figé : toujours : devis_id, contrat_location_id, envoi_document_id, empreinte_du_secret — un lien reste celui de son envoi
- Figé : quand `retire_le IS NOT NULL` : retire_le, retire_par_id, retire_par_nom, retrait_cause, retrait_motif — un lien retiré ne se rouvre pas
- Figé : quand `reponse IS NOT NULL` : reponse, repondue_le, date_reponse, forme, signataire, motif_refus, commencer_avant_delai, notee_par_id, notee_par_nom, reference_acceptation, empreinte_document, adresse_ip, navigateur, signe_nom, signe_type, signe_taille, signe_empreinte, signe_chemin, signe_analysee_le — une réponse s'enregistre une seule fois
- Figé : quand `retractation_recue_le IS NOT NULL` : retractation_recue_le, retractation_notee_le, retractation_nom, retractation_email, retractation_notee_par_id, retractation_notee_par_nom, retractation_piece_nom, retractation_piece_type, retractation_piece_taille, retractation_piece_empreinte, retractation_piece_chemin, retractation_piece_analysee_le — une seule rétractation par devis
- Déclencheur : `liens_des_devis_20_document_ouvert` : refuse un lien ou une réponse sur un devis qui n'est pas émis ou dont la validité est passée, et sur un contrat qui n'est pas proposé
- Déclencheur : `liens_des_devis_20_droit_de_retractation` : refuse une rétractation d'un devis sans ce droit, et par le lien après la fin de son délai
