# plaquettes

- Niveau : Cabinet
- Partie : cabinet/conseil-et-is
- Reprend : nouvelle
- Rôle : la plaquette d'un exercice, composée par l'équipe du dossier depuis les comptes arrêtés et l'attestation, « Projet » tant que celle-ci n'est pas signée, puis remise au client, qui en reçoit la copie dans `documents_remis`.
- Règles : production-comptable-du-cabinet.md:35-38, equipe-du-cabinet.md:72,77, isolation-cabinets.md:30,69, isolation-et-lectures.md:49, tables-de-la-base.md:47,53, tables-de-la-base-suite.md:16, demandes-repetees.md:26
- Droits : ajouter, modifier (attestation_id, detail, soldes, commentaires, pdf_chemin, pdf_empreinte, remise_le, remise_par_id, remise_par_nom)
- Formulaire : exercice_clos_le, detail, soldes, commentaires
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lien_id | → liens_cabinet | non | — | lien par lequel elle se remet |
| client_societe_id | → societes | non | — | société cliente de ce lien |
| exercice_clos_le | jour | non | — | date de clôture de l'exercice, qui le désigne chez le client |
| comptes_uuid | uuid | non | — | comptes annuels arrêtés qu'elle lit, ligne de la société cliente |
| comptes_empreinte | texte(64,64) | non | — | empreinte du PDF de ces comptes |
| attestation_id | → attestations | oui | — | attestation de présentation signée ; vide : « Projet » |
| detail | booléen | non | true | section cochée : détail du bilan et du compte de résultat, avec l'exercice précédent |
| soldes | booléen | non | true | section cochée : soldes intermédiaires de gestion |
| commentaires | texte(1,4000) | oui | — | page de commentaires du cabinet ; vide : section non cochée |
| composee_par_id | → users | non | — | collaborateur comptable, chef de mission ou signataire qui l'a composée |
| composee_par_nom | texte(1,255) | non | — | son nom à cet instant |
| pdf_chemin | texte(1,255) | oui | — | PDF définitif, clé tirée au hasard dans l'espace du cabinet |
| pdf_empreinte | texte(64,64) | oui | — | empreinte SHA-256 de ce PDF |
| remise_le | instant | oui | — | « Remettre au client » ; elle ne change plus |
| remise_par_id | → users | oui | — | chef de mission ou signataire qui la remet |
| remise_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| remplace_id | → plaquettes | oui | — | plaquette remise que celle-ci remplace, qui reste lisible |

- Unique : `plaquettes_une_par_exercice` : (societe_id, dossier_id, lien_id, exercice_clos_le) où `remplace_id IS NULL`
- Unique : `plaquettes_remplacee_une_fois` : (societe_id, remplace_id) où `remplace_id IS NOT NULL`
- Clé : (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id)
- Clé : (societe_id, dossier_id, exercice_clos_le, attestation_id) → attestations (societe_id, dossier_id, exercice_clos_le, id)
- Clé : (societe_id, dossier_id, exercice_clos_le, remplace_id) → plaquettes (societe_id, dossier_id, exercice_clos_le, id)
- Contrôle : `plaquettes_pdf` : `(pdf_chemin IS NULL) = (pdf_empreinte IS NULL) AND (pdf_empreinte IS NULL OR (attestation_id IS NOT NULL AND pdf_empreinte ~ '^[0-9a-f]{64}$')) AND comptes_empreinte ~ '^[0-9a-f]{64}$'` — un projet n'a pas de PDF définitif
- Contrôle : `plaquettes_remise_avec_son_attestation` : `num_nonnulls(remise_le, remise_par_id, remise_par_nom) IN (0, 3) AND (remise_le IS NULL OR pdf_empreinte IS NOT NULL)`
- Contrôle : `plaquettes_pas_elle_meme` : `remplace_id IS NULL OR remplace_id <> id`
- Index : (societe_id, dossier_id, exercice_clos_le DESC, id DESC) — livrables d'un exercice
- Figé : toujours : dossier_id, lien_id, client_societe_id, exercice_clos_le, comptes_uuid, comptes_empreinte, composee_par_id, composee_par_nom, remplace_id
- Figé : quand `remise_le IS NOT NULL` : toute la ligne — une correction est un nouveau livrable
- Déclencheur : `plaquettes_20_comptes_et_attestation` : refuse des comptes qui ne sont pas arrêtés ou une empreinte qui n'est pas celle de leur PDF, une attestation particulière ou non signée, et une attestation qui cite d'autres comptes
- Déclencheur : `plaquettes_20_remise_et_remplacement` : refuse une remise d'un autre que le chef de mission ou le signataire, et de remplacer une plaquette qui n'est pas remise
- Déclencheur : `plaquettes_20_equipe_et_dossier_lie` : refuse toute écriture dans un dossier au lien terminé ou sur un lien qui n'est pas le sien, et d'un autre que le collaborateur comptable, le chef de mission ou le signataire
