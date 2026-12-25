# fichiers_en_controle_societe

- Niveau : Société et établissement
- Partie : societe/charges
- Reprend : nouvelle
- Rôle : fichier envoyé pour une charge, un échange avec le comptable, une fiche, la banque ou la comptabilité de la société, tenu hors de toute pièce, lisible par personne, jusqu'à la fin de ses contrôles, puis jusqu'à ce qu'il rejoigne sa pièce.
- Règles : emails-audit-fichiers.md:83,85,89,90,93,94,98-103, charges-et-tva.md:14,22,29,30,51, place-des-documents.md:13-17, conservation-et-effacements.md:41, demandes-repetees.md:29, livre-de-police-et-occasion.md:16, vitesse-et-tables-de-totaux.md:67, emails-audit-fichiers.md:91, comptabilite-cloture-banque-et-tresorerie.md:24,35
- Droits : ajouter, modifier (charge_id, nom_fichier, format, empreinte, chemin, etat, raison_refus, termine_le, ecriture_id), supprimer
- Formulaire : destination, nature, usage, une_seule_piece, facture_papier
- Conservation : trente jours après la fin de ses contrôles, puis supprimée, avec le fichier accepté qui n'a rejoint aucune pièce
- Auteurs : depose_par — seul à suivre son envoi

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| destination | liste(piece_de_charge, document_fournisseur, piece_echange, carte_grise, recepisse_prefecture, releve_bancaire, import_ecritures, piece_ecriture, autre) | non | — | où il se range une fois accepté : pièce d'une charge, document d'une fiche de fournisseur, pièce d'un échange avec le comptable, carte grise d'un véhicule, récépissé de la déclaration préalable à la préfecture, relevé bancaire, bilan d'ouverture importé, fichier joint à une écriture, ou toute autre pièce reçue de la société |
| charge_id | → charges | oui | — | charge déjà enregistrée qui l'attend ; se vide quand elle se supprime ; le fichier porte son établissement, vide pour « Toute la société » ; sans charge, celui que vise le justificatif d'un échange, ou celui où il est envoyé, vide dans l'espace de la société |
| portee | calculé grand : `coalesce(etablissement_id, 0)` | non | — | établissement de la ligne, ou 0 quand il est vide ; toujours celle de la charge qui l'attend |
| fournisseur_id | → fournisseurs | oui | — | fiche déjà enregistrée qui l'attend |
| vehicule_id | → vehicules_personnels | oui | — | véhicule déjà enregistré qui l'attend |
| declaration_prealable_id | → declarations_prealables | oui | — | déclaration préalable déjà enregistrée qui l'attend |
| message_id | → messages | oui | — | message auquel il se joint |
| demande_id | → demandes_documents | oui | — | demande de documents à laquelle il répond |
| question_id | → questions_dossier | oui | — | question du dossier à laquelle il se joint ou répond |
| question_piece_id | → questions_pieces | oui | — | question sur une pièce à laquelle il répond |
| compte_bancaire_id | → comptes_bancaires_societe | oui | — | compte bancaire du relevé |
| usage | liste(banque, recettes_et_depenses) | oui | — | usage du relevé |
| exercice_id | → exercices | oui | — | exercice que le bilan importé ouvre |
| ecriture_id | → ecritures | oui | — | brouillard déjà enregistré qui l'attend ; se vide quand il se supprime |
| nature | liste(rib, attestation, conditions_generales, catalogue, autre) | oui | — | ce qu'est un document d'une fiche |
| compte_dans_la_place | booléen | non | — | compte dans la place des documents, d'après le geste et la charge enregistrée à la réception |
| envoi | uuid | non | — | fichiers d'un même envoi |
| ordre | petit(1,10) | non | — | rang dans l'envoi, dix fichiers au plus |
| une_seule_piece | booléen | non | false | « Une seule pièce » : les photos de l'envoi se rangent aussi dans un PDF |
| facture_papier | booléen | non | false | « C'est une facture papier » |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, réécrit sans caractère invisible |
| taille | grand(1,10485760) | non | — | taille mesurée par le serveur, en octets |
| format | liste(pdf, jpeg, png, heic, camt053, ofx, cfonb120, csv, fec, balance) | oui | — | type lu dans le contenu |
| empreinte | texte(64) | oui | — | empreinte SHA-256, calculée par le contrôle |
| chemin | texte(1,255) | oui | — | fichier dans le compartiment sans verrou ; vide une fois refusé, ou rangé dans sa pièce |
| etat | liste(en_controle, accepte, refuse) | non | en_controle | état |
| raison_refus | liste(type, taille, nombre, pdf_dangereux, antivirus, controle_indisponible, heic_non_converti, fichier_en_double) | oui | — | raison du refus |
| termine_le | instant | oui | — | instant de l'acceptation ou du refus |

- Unique : (societe_id, envoi, ordre)
- Clé : (societe_id, charge_id, portee) → charges (societe_id, id, portee) — garde seule l'égalité des établissements : `portee` n'étant jamais vide, elle vaut pour un établissement comme pour « Toute la société » ; sans charge, rien n'est à égaler
- Contrôle : `fichiers_en_controle_societe_document_vise` : `(charge_id IS NULL OR destination = 'piece_de_charge') AND (fournisseur_id IS NULL OR destination = 'document_fournisseur') AND (vehicule_id IS NULL OR destination = 'carte_grise') AND (declaration_prealable_id IS NULL OR destination = 'recepisse_prefecture') AND num_nonnulls(message_id, demande_id, question_id, question_piece_id) <= CASE WHEN destination = 'piece_echange' THEN 1 ELSE 0 END AND (destination = 'document_fournisseur') = (nature IS NOT NULL) AND num_nonnulls(compte_bancaire_id, usage) = CASE WHEN destination = 'releve_bancaire' THEN 2 ELSE 0 END AND (destination = 'import_ecritures') = (exercice_id IS NOT NULL) AND (ecriture_id IS NULL OR destination = 'piece_ecriture')`
- Contrôle : `fichiers_en_controle_societe_place` : `NOT compte_dans_la_place OR destination IN ('piece_de_charge', 'document_fournisseur', 'piece_echange')` — une carte grise, un récépissé, un relevé, un bilan importé, le fichier d'une écriture et toute autre pièce ne comptent jamais
- Contrôle : `fichiers_en_controle_societe_facture_papier` : `NOT facture_papier OR (une_seule_piece AND destination IN ('piece_de_charge', 'piece_echange'))`
- Contrôle : `fichiers_en_controle_societe_empreinte_forme` : `empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `fichiers_en_controle_societe_fin_des_controles` : `(etat = 'en_controle') = (termine_le IS NULL) AND (etat = 'refuse') = (raison_refus IS NOT NULL) AND CASE etat WHEN 'en_controle' THEN chemin IS NOT NULL WHEN 'refuse' THEN chemin IS NULL ELSE num_nonnulls(format, empreinte) = 2 END`
- Contrôle : `fichiers_en_controle_societe_format_de_sa_destination` : `format IS NULL OR ((format IN ('camt053', 'ofx', 'cfonb120', 'csv')) = (destination = 'releve_bancaire') AND (format IN ('fec', 'balance')) = (destination = 'import_ecritures'))` — un relevé et un bilan importé ont leurs seuls formats, tout autre fichier est un PDF ou une image
- Index : (created_at, id) où `etat = 'en_controle'` — tâche qui refuse un fichier sans réponse de l'antivirus au bout de deux minutes
- Index : (societe_id, termine_le) où `termine_le IS NOT NULL` — tâche qui supprime les envois terminés depuis trente jours
- Index : (societe_id, taille) où `chemin IS NOT NULL AND compte_dans_la_place` — contrôle de chaque nuit de la place des documents
- Figé : toujours : destination, fournisseur_id, vehicule_id, declaration_prealable_id, message_id, demande_id, question_id, question_piece_id, compte_bancaire_id, usage, exercice_id, nature, compte_dans_la_place, envoi, ordre, une_seule_piece, facture_papier, taille, lien_id, cabinet_id, depose_par_id, depose_par_cabinet_id
- Déclencheur : `fichiers_en_controle_societe_20_document_ouvert` : refuse un fichier pour une charge ou une écriture validée, un véhicule retiré ou qui porte un trajet validé, ou une déclaration préalable remplacée ou qui a déjà son récépissé
- Déclencheur : `fichiers_en_controle_societe_20_auteur_permis` : refuse un document d'une fiche de fournisseur, une carte grise ou un récépissé envoyés par un comptable, et tout fichier d'un compte qui n'agit pas sur ce qu'il vise
- Déclencheur : `fichiers_en_controle_societe_20_fini_une_seule_fois` : refuse de changer le nom, le type, l'empreinte, l'état, la raison ou l'instant de fin d'un contrôle fini
- Déclencheur : `fichiers_en_controle_societe_20_se_vide_une_fois` : refuse de changer le chemin d'un fichier, ou la charge ou le brouillard qui l'attend, autrement qu'en les vidant ; l'établissement ne se change qu'avec celui de la charge, par `changer_l_etablissement_d_une_charge`
- Déclencheur : `fichiers_en_controle_societe_20_suppression_au_terme` : refuse de supprimer un envoi en contrôle, ou terminé depuis moins de trente jours
