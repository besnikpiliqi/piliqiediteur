# attestations

- Niveau : Cabinet
- Partie : cabinet/conseil-et-is
- Reprend : nouvelle
- Rôle : l'attestation de présentation des comptes d'un exercice, ou une attestation particulière, que le signataire signe seul et que le cabinet remet au client, qui en reçoit la copie dans `documents_remis`.
- Règles : production-comptable-du-cabinet.md:29,35-38, equipe-du-cabinet.md:28,70,72,77, missions-du-cabinet.md:48, methodes-du-cabinet.md:53,58, isolation-cabinets.md:30,69, isolation-et-lectures.md:49, tables-de-la-base.md:47,53, tables-de-la-base-suite.md:16, place-des-documents.md:13,15, demandes-repetees.md:26
- Droits : ajouter, modifier (objet, texte, comptes_uuid, comptes_empreinte, lettre_mission_id, signee_le, signataire_id, signataire_nom, signataire_qualite, signataire_numero_ordre, signataire_conseil_regional, cabinet_denomination, cabinet_numero_ordre, cabinet_conseil_regional, pdf_depose, pdf_chemin, pdf_empreinte, pdf_taille, remise_le, remise_par_id, remise_par_nom)
- Formulaire : nature, exercice_clos_le, objet, texte
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lien_id | → liens_cabinet | non | — | lien par lequel elle se remet |
| client_societe_id | → societes | non | — | société cliente de ce lien |
| nature | liste(presentation, particuliere) | non | — | attestation de présentation des comptes annuels, ou attestation particulière |
| exercice_clos_le | jour | non | — | date de clôture de l'exercice, qui le désigne chez le client |
| objet | texte(1,255) | oui | — | objet d'une attestation particulière |
| texte | texte(1,20000) | oui | — | texte de l'attestation ; vide quand le cabinet en dépose le PDF |
| comptes_uuid | uuid | oui | — | comptes annuels arrêtés qu'accompagne une attestation de présentation, ligne de la société cliente |
| comptes_empreinte | texte(64,64) | oui | — | empreinte du PDF de ces comptes, que l'attestation cite |
| lettre_mission_id | → lettres_mission | oui | — | lettre signée des deux côtés à la signature |
| signee_le | instant | oui | — | signature ; celle d'une présentation fige la révision de l'exercice |
| signataire_id | → users | oui | — | signataire du dossier |
| signataire_nom | texte(1,255) | oui | — | son nom à cet instant |
| signataire_qualite | liste(expert_comptable_inscrit, salarie_autorise) | oui | — | sa qualité vérifiée |
| signataire_numero_ordre | texte(1,30) | oui | — | son n° d'inscription au tableau de l'Ordre |
| signataire_conseil_regional | texte(1,100) | oui | — | son conseil régional |
| cabinet_denomination | texte(1,255) | oui | — | dénomination du cabinet à cet instant |
| cabinet_numero_ordre | texte(1,30) | oui | — | son n° d'inscription |
| cabinet_conseil_regional | texte(1,100) | oui | — | circonscription du tableau de l'Ordre que dit sa mention |
| pdf_depose | booléen | non | false | PDF que le cabinet dépose lui-même, dont la copie compte dans la place du client ; sinon PILIQI le fait |
| pdf_chemin | texte(1,255) | oui | — | clé du PDF, tirée au hasard dans l'espace du cabinet |
| pdf_empreinte | texte(64,64) | oui | — | empreinte SHA-256 de ce PDF |
| pdf_taille | entier(1,10485760) | oui | — | taille du PDF déposé, en octets, mesurée à sa réception ; vide pour un PDF fait par PILIQI |
| remise_le | instant | oui | — | « Remettre au client » ; elle ne change plus |
| remise_par_id | → users | oui | — | chef de mission ou signataire qui la remet |
| remise_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| remplace_id | → attestations | oui | — | attestation signée que celle-ci remplace, qui reste lisible |
| preparee_par_id | → users | non | — | qui l'a préparée |
| preparee_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Unique : `attestations_une_de_presentation` : (societe_id, dossier_id, lien_id, exercice_clos_le) où `nature = 'presentation' AND remplace_id IS NULL`
- Unique : `attestations_remplacee_une_fois` : (societe_id, remplace_id) où `remplace_id IS NOT NULL`
- Clé : (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id)
- Clé : (societe_id, dossier_id, lettre_mission_id) → lettres_mission (societe_id, dossier_id, id)
- Clé : (societe_id, dossier_id, exercice_clos_le, nature, remplace_id) → attestations (societe_id, dossier_id, exercice_clos_le, nature, id)
- Contrôle : `attestations_de_sa_nature` : `CASE nature WHEN 'presentation' THEN objet IS NULL AND NOT pdf_depose ELSE objet IS NOT NULL AND num_nonnulls(comptes_uuid, comptes_empreinte) = 0 END`
- Contrôle : `attestations_signature_entiere` : `num_nonnulls(signee_le, signataire_id, signataire_nom, signataire_qualite, cabinet_denomination, cabinet_numero_ordre, cabinet_conseil_regional, lettre_mission_id) IN (0, 8) AND (signee_le IS NULL OR texte IS NOT NULL OR (pdf_depose AND pdf_empreinte IS NOT NULL)) AND (signee_le IS NULL OR nature <> 'presentation' OR num_nonnulls(comptes_uuid, comptes_empreinte) = 2)` — signée, elle a son signataire, sa lettre, son contenu et les comptes qu'elle accompagne
- Contrôle : `attestations_inscription_du_signataire` : `(signataire_numero_ordre IS NULL) = (signataire_conseil_regional IS NULL) AND (signataire_numero_ordre IS NULL OR signataire_id IS NOT NULL) AND (signataire_qualite IS DISTINCT FROM 'expert_comptable_inscrit' OR signataire_numero_ordre IS NOT NULL)` — un expert-comptable inscrit a son numéro et son conseil
- Contrôle : `attestations_pdf` : `(pdf_chemin IS NULL) = (pdf_empreinte IS NULL) AND (pdf_empreinte IS NULL OR pdf_empreinte ~ '^[0-9a-f]{64}$') AND (comptes_empreinte IS NULL OR comptes_empreinte ~ '^[0-9a-f]{64}$') AND (NOT pdf_depose OR pdf_empreinte IS NOT NULL) AND pdf_depose = (pdf_taille IS NOT NULL) AND (pdf_depose OR pdf_empreinte IS NULL OR signee_le IS NOT NULL)` — PILIQI ne fait le PDF définitif qu'une fois l'attestation signée
- Contrôle : `attestations_remise_apres_signature` : `num_nonnulls(remise_le, remise_par_id, remise_par_nom) IN (0, 3) AND (remise_le IS NULL OR (signee_le IS NOT NULL AND pdf_empreinte IS NOT NULL))`
- Contrôle : `attestations_pas_elle_meme` : `remplace_id IS NULL OR remplace_id <> id`
- Index : (societe_id, dossier_id, exercice_clos_le DESC, id DESC) — livrables d'un exercice, et révision figée par l'attestation signée
- Figé : toujours : dossier_id, lien_id, client_societe_id, nature, exercice_clos_le, remplace_id, preparee_par_id, preparee_par_nom
- Figé : quand `signee_le IS NOT NULL` : objet, texte, comptes_uuid, comptes_empreinte, lettre_mission_id, signee_le, signataire_id, signataire_nom, signataire_qualite, signataire_numero_ordre, signataire_conseil_regional, cabinet_denomination, cabinet_numero_ordre, cabinet_conseil_regional, pdf_depose, pdf_taille — un document signé ne change plus
- Figé : quand `signee_le IS NOT NULL AND pdf_empreinte IS NOT NULL` : pdf_chemin, pdf_empreinte
- Figé : quand `remise_le IS NOT NULL` : toute la ligne — une correction est un nouveau livrable
- Déclencheur : `attestations_20_signature_dans_l_ordre` : refuse une signature d'un autre que le signataire du dossier à la qualité vérifiée et en cours, sans lettre de mission signée des deux côtés en vigueur, et, pour une présentation, avant les comptes arrêtés et la révision de l'exercice visée au niveau 3, ou avec une empreinte qui n'est pas celle du PDF de ces comptes
- Déclencheur : `attestations_20_remise_et_remplacement` : refuse une remise d'un autre que le chef de mission ou le signataire, et de remplacer une attestation qui n'est pas signée
- Déclencheur : `attestations_20_equipe_et_dossier_lie` : refuse toute écriture dans un dossier au lien terminé ou sur un lien qui n'est pas le sien, hors l'archivage du PDF d'une attestation déjà signée, et d'un compte sans rôle qui tient la comptabilité
