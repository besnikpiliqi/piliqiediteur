# lettres_mission

- Niveau : Cabinet
- Partie : cabinet/mission
- Reprend : nouvelle
- Rôle : une lettre de mission d'un dossier, une ligne par version, que le signataire signe d'abord, puis le propriétaire du client ; la société la lit et la signe par les seules fonctions de la base faites pour cela, filtrées par `client_societe_id` et son lien actif.
- Règles : equipe-du-cabinet.md:28,30,45,66-70,72,77, methodes-du-cabinet.md:19,57-61, isolation-cabinets.md:51,60,69, tables-de-la-base.md:47,53, tables-de-la-base-suite.md:16, declaration-de-tva.md:31, missions-du-cabinet.md:17, tableau-de-bord.md:50, demandes-repetees.md:26,27
- Droits : ajouter, modifier (modele_id, droits_obligations, deontologie, mandat, duree, honoraires, conditions_generales, confrere, partenaire_edi, mandat_paiement, mediateur, prend_effet_le, duree_mois, tacite_reconduction, budget_minutes, signee_cabinet_le, signataire_id, signataire_nom, signataire_qualite, signataire_numero_ordre, signataire_conseil_regional, cabinet_denomination, cabinet_siren, cabinet_adresse, cabinet_numero_ordre, cabinet_conseil_regional, client_denomination, client_siren, client_adresse, envoyee_le, remplacee_le, pdf_chemin, pdf_empreinte)
- Formulaire : modele_id, droits_obligations, deontologie, mandat, duree, honoraires, conditions_generales, confrere, mandat_paiement, mediateur, prend_effet_le, duree_mois, tacite_reconduction, budget_minutes
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lien_id | → liens_cabinet | non | — | lien sous lequel elle se signe ; un nouveau lien demande une nouvelle lettre |
| client_societe_id | → societes | non | — | société cliente de ce lien |
| version | entier(1,1000000) | non | — | rang de la lettre dans le dossier |
| modele_id | → modeles_lettre_mission | non | — | version du modèle dont viennent ses textes |
| droits_obligations | texte(1,20000) | oui | — | droits et obligations de chacun, pièces à fournir et délais ; une rubrique vide se signale et empêche la signature |
| deontologie | texte(1,20000) | oui | — | renvoi au code de déontologie et aux normes de l'Ordre |
| mandat | texte(1,20000) | oui | — | étendue du mandat, déclarations déposées hors de PILIQI comprises |
| duree | texte(1,20000) | oui | — | durée et renouvellement |
| honoraires | texte(1,20000) | oui | — | conditions des honoraires, dont les montants sont dans `honoraires_dossier` |
| conditions_generales | texte(1,20000) | oui | — | conditions générales |
| confrere | liste(informe, aucun_autre) | oui | — | case de l'article 163 : l'autre expert-comptable est informé, ou il n'y en avait pas |
| partenaire_edi | texte(1,255) | oui | — | partenaire EDI que nomme le mandat de télétransmettre les CA3 avec leur télérèglement ; vide : la lettre ne porte pas ce mandat |
| mandat_paiement | booléen | non | false | mandat spécial de payer des cotisations ou un impôt au nom du client |
| mediateur | texte(1,500) | oui | — | médiateur de la consommation du cabinet, pour un client particulier |
| prend_effet_le | jour | oui | — | premier jour de la mission, d'où partent les périodes des honoraires |
| duree_mois | petit(1,120) | oui | — | durée, en mois |
| tacite_reconduction | booléen | non | false | elle se renouvelle sans nouvelle lettre |
| budget_minutes | entier(1,10000000) | oui | — | budget de temps d'un exercice, toutes missions réunies |
| preparee_par_id | → users | non | — | chef de mission ou signataire qui l'a préparée |
| preparee_par_nom | texte(1,255) | non | — | son nom à cet instant |
| signee_cabinet_le | instant | oui | — | signature du cabinet ; ses textes ne changent plus |
| signataire_id | → users | oui | — | signataire du dossier |
| signataire_nom | texte(1,255) | oui | — | son nom à cet instant |
| signataire_qualite | liste(expert_comptable_inscrit, salarie_autorise) | oui | — | sa qualité vérifiée |
| signataire_numero_ordre | texte(1,30) | oui | — | son n° d'inscription au tableau de l'Ordre |
| signataire_conseil_regional | texte(1,100) | oui | — | son conseil régional |
| cabinet_denomination | texte(1,255) | oui | — | dénomination du cabinet à sa signature |
| cabinet_siren | texte(9,9) | oui | — | son SIREN |
| cabinet_adresse | texte(1,500) | oui | — | adresse de son siège |
| cabinet_numero_ordre | texte(1,30) | oui | — | son n° d'inscription |
| cabinet_conseil_regional | texte(1,100) | oui | — | circonscription du tableau de l'Ordre que dit sa mention |
| client_denomination | texte(1,255) | oui | — | dénomination du client à la signature du cabinet |
| client_siren | texte(9,9) | oui | — | son SIREN |
| client_adresse | texte(1,500) | oui | — | adresse de son siège |
| envoyee_le | instant | oui | — | envoyée au client, qui peut alors la lire et la signer |
| signee_client_le | instant | oui | — | signature du client |
| signee_par_client_id | grand | oui | — | propriétaire de la société cliente |
| signee_par_client_nom | texte(1,255) | oui | — | nom qu'il a tapé |
| signee_par_client_qualite | texte(1,100) | oui | — | qualité qu'il a tapée : président, gérant… |
| pdf_chemin | texte(1,255) | oui | — | PDF signé des deux côtés, clé tirée au hasard dans l'espace du cabinet |
| pdf_empreinte | texte(64,64) | oui | — | empreinte SHA-256 de ce PDF |
| remplacee_le | instant | oui | — | « Remplacée » par la version suivante ; elle reste lisible |

- Unique : (societe_id, dossier_id, version)
- Unique : `lettres_mission_une_en_preparation` : (societe_id, dossier_id, lien_id) où `signee_cabinet_le IS NULL`
- Unique : `lettres_mission_une_attend_le_client` : (societe_id, dossier_id, lien_id) où `signee_cabinet_le IS NOT NULL AND signee_client_le IS NULL AND remplacee_le IS NULL`
- Unique : `lettres_mission_une_en_vigueur` : (societe_id, dossier_id, lien_id) où `signee_client_le IS NOT NULL AND remplacee_le IS NULL`
- Clé : (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id)
- Clé : (client_societe_id, signee_par_client_id) → users (societe_id, id)
- Contrôle : `lettres_mission_signature_du_cabinet` : `num_nonnulls(signee_cabinet_le, signataire_id, signataire_nom, signataire_qualite, cabinet_denomination, cabinet_siren, cabinet_adresse, cabinet_numero_ordre, cabinet_conseil_regional, client_denomination, client_siren, client_adresse) IN (0, 12) AND (signee_cabinet_le IS NULL OR num_nonnulls(droits_obligations, deontologie, mandat, duree, honoraires, conditions_generales, confrere, prend_effet_le) = 8)` — signée, elle porte le signataire, le cabinet, le client, ses six textes communs, la case de l'article 163 et sa date d'effet
- Contrôle : `lettres_mission_inscription_du_signataire` : `(signataire_numero_ordre IS NULL) = (signataire_conseil_regional IS NULL) AND (signataire_numero_ordre IS NULL OR signataire_id IS NOT NULL) AND (signataire_qualite IS DISTINCT FROM 'expert_comptable_inscrit' OR signataire_numero_ordre IS NOT NULL)` — un expert-comptable inscrit a son numéro et son conseil
- Contrôle : `lettres_mission_signature_du_client` : `num_nonnulls(signee_client_le, signee_par_client_id, signee_par_client_nom, signee_par_client_qualite) IN (0, 4) AND (envoyee_le IS NULL OR signee_cabinet_le IS NOT NULL) AND (signee_client_le IS NULL OR envoyee_le IS NOT NULL)` — le client signe après le cabinet
- Contrôle : `lettres_mission_pdf_des_deux_signatures` : `(pdf_chemin IS NULL) = (pdf_empreinte IS NULL) AND (pdf_empreinte IS NULL OR (signee_client_le IS NOT NULL AND pdf_empreinte ~ '^[0-9a-f]{64}$'))`
- Contrôle : `lettres_mission_remplacee_apres_signature` : `remplacee_le IS NULL OR signee_cabinet_le IS NOT NULL`
- Contrôle : `lettres_mission_siren_en_chiffres` : `(cabinet_siren IS NULL OR cabinet_siren ~ '^[0-9]{9}$') AND (client_siren IS NULL OR client_siren ~ '^[0-9]{9}$')`
- Index : (client_societe_id, lien_id) où `envoyee_le IS NOT NULL AND signee_client_le IS NULL AND remplacee_le IS NULL` — « À faire » du propriétaire du client et « Mon expert-comptable », lettre à signer
- Figé : toujours : dossier_id, lien_id, client_societe_id, version, preparee_par_id, preparee_par_nom
- Figé : quand `signee_cabinet_le IS NOT NULL` : modele_id, droits_obligations, deontologie, mandat, duree, honoraires, conditions_generales, confrere, partenaire_edi, mandat_paiement, mediateur, prend_effet_le, duree_mois, tacite_reconduction, budget_minutes, signee_cabinet_le, signataire_id, signataire_nom, signataire_qualite, signataire_numero_ordre, signataire_conseil_regional, cabinet_denomination, cabinet_siren, cabinet_adresse, cabinet_numero_ordre, cabinet_conseil_regional, client_denomination, client_siren, client_adresse — un changement est une nouvelle version
- Figé : quand `envoyee_le IS NOT NULL` : envoyee_le
- Figé : quand `signee_client_le IS NOT NULL` : signee_client_le, signee_par_client_id, signee_par_client_nom, signee_par_client_qualite
- Figé : quand `pdf_empreinte IS NOT NULL` : pdf_chemin, pdf_empreinte
- Figé : quand `remplacee_le IS NOT NULL` : envoyee_le, signee_client_le, signee_par_client_id, signee_par_client_nom, signee_par_client_qualite, remplacee_le — une version remplacée ne se signe plus et ne revient pas
- Déclencheur : `lettres_mission_20_signature_du_cabinet` : refuse une signature d'un autre que le signataire du dossier à la qualité vérifiée et en cours, sans une mission au moins, avec une rubrique vide que demande le type d'une de ses missions, ou sans l'identification du client et son niveau de risque enregistrés pour ce lien
- Déclencheur : `lettres_mission_20_signature_du_client` : refuse une lettre née signée ou envoyée, et une signature du client écrite autrement que par la fonction de la base faite pour cela, par un autre que le propriétaire de la société cliente, hors du lien actif ou sur une version remplacée
- Déclencheur : `lettres_mission_20_remplacement` : refuse une version qui ne suit pas la dernière, et « Remplacée » hors de la transaction où la suivante est signée du cabinet, pour une version que le client n'a pas signée, ou des deux côtés, pour celle en vigueur
- Déclencheur : `lettres_mission_20_equipe_et_dossier_lie` : refuse toute écriture dans un dossier au lien terminé ou sur un lien qui n'est pas le sien, hors l'archivage du PDF d'une lettre déjà signée des deux côtés, et toute préparation d'un autre que le chef de mission ou le signataire
