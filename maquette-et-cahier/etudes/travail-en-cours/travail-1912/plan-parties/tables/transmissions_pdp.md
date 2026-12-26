### transmissions_pdp

- Niveau : Société et établissement
- Partie : societe/facture-electronique
- Reprend : `database/migrations/2026_10_03_100005_create_transmissions_pdp_table.php`
- Rôle : un dépôt à la plateforme agréée (document, opération internationale, journée ou période d'e-reporting), dont l'uuid est la référence, ou une facture reçue d'elle.
- Règles : FEL14,29-51,70-73,86,100-118,120-123, ISS47, TDB44, VIT64, DRE18,29, ACS48,101, CSE16, TAB58,94, CHT46
- Droits : ajouter, modifier (statut, statut_maj_le, motif_code, motif_texte, transmission_externe_id, format, chemin, taille, empreinte, periode_id, close_le, motif_classement, facture_achat_id, avoir_fournisseur_id, charge_id, compte_verifie_le, compte_verifie_par_id)
- Formulaire : code_routage_client, motif_code, motif_texte, motif_classement
- Conservation : dix ans, sans effacement, même après la déconnexion

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(document, international, journee, periode, recue) | non | — | facture ou avoir émis ; opération internationale entre professionnels ; journée d'e-reporting d'un établissement ; période d'e-reporting du SIREN ; facture reçue |
| facture_id | → factures | oui | — | facture émise ; son type (380, 384 ou 386) se lit de sa sorte et de la facture qu'elle rectifie |
| avoir_id | → avoirs | oui | — | avoir émis ; son type (381 ou 503) se lit de sa sorte |
| facture_achat_id | → factures_achat | oui | — | achat où la facture reçue s'importe, ou acquisition intracommunautaire déclarée ; se vide quand ce brouillon se supprime |
| avoir_fournisseur_id | → avoirs_fournisseur | oui | — | avoir fournisseur né de l'avoir reçu, ou déclaré ; se vide de même |
| charge_id | → charges | oui | — | charge née de la facture reçue, ou service étranger déclaré ; se vide quand cette charge, qui n'est pas validée, se supprime |
| flux | liste(transactions, paiements) | oui | — | e-reporting des ventes ou des encaissements |
| du | jour | oui | — | journée, ou premier jour de la période |
| au | jour | oui | — | la même journée, ou dernier jour de la période |
| echeance_le | jour | oui | — | échéance de la période, d'après le régime en vigueur à son premier jour |
| periode_id | → transmissions_pdp | oui | — | période du SIREN qui a pris la journée |
| reprend_id | → transmissions_pdp | oui | — | dépôt que celui-ci reprend : refus de la conversion, erreur de routage, ou période qu'il rectifie |
| code_routage_client | texte(1,100) | oui | — | code de routage du client, saisi en redéposant une facture, hors du document signé ; vide : l'adresse que donne l'annuaire |
| statut | liste(a_rattraper, en_preparation, refusee_conversion, envoyee, deposee, transmise, rejetee, refusee, en_litige, approuvee, encaissee_partiellement, encaissee, incident, recue) | non | — | état ; « a_rattraper » attend « Tout transmettre » ou « Tout rattraper », « envoyee » attend la réponse, « transmise » est une journée dont la période est acceptée |
| statut_maj_le | instant | non | — | instant de cet état |
| motif_code | texte(1,60) | oui | — | code du refus, du rejet ou du litige |
| motif_texte | texte(1,1000) | oui | — | son texte |
| transmission_externe_id | texte(1,255) | oui | — | identifiant chez SUPER PDP |
| format | liste(factur_x, ubl, cii, e_reporting) | oui | — | format du fichier |
| chemin | texte(1,255) | oui | — | clé du fichier envoyé ou reçu, dans le stockage |
| taille | grand(1,9223372036854775807) | oui | — | octets |
| empreinte | texte(64,64) | oui | — | SHA-256 du fichier |
| close_le | instant | oui | — | instant où le dépôt sort du suivi, repris par un autre, son document annulé par un avoir interne, ou classé sans écriture |
| type_recu | texte(3,3) | oui | — | code du type du document reçu |
| numero | texte(1,100) | oui | — | numéro donné par le vendeur |
| date_facture | jour | oui | — | date de la facture reçue |
| vendeur_nom | texte(1,255) | oui | — | vendeur, tel qu'écrit |
| vendeur_siren | texte(9,9) | oui | — | son SIREN |
| vendeur_siret | texte(14,14) | oui | — | son SIRET |
| total_ht | centimes(-99999999999,99999999999) | oui | — | HT de la facture reçue |
| total_tva | centimes(-99999999999,99999999999) | oui | — | sa TVA |
| total_ttc | centimes(-99999999999,99999999999) | oui | — | son TTC |
| destinataire_adresse | texte(1,125) | oui | — | adresse électronique qui l'a reçue |
| destinataire_siret | texte(14,14) | oui | — | SIRET destinataire écrit sur la facture |
| incertitude | liste(siren_seul, routage_inconnu, adresse_retiree, contradiction) | oui | — | pourquoi elle est entrée dans « À attribuer » |
| rib_fournisseur_id | → rib_fournisseurs | oui | — | compte en cours du fournisseur, comparé à la réception |
| compte_recu_fin | texte(4,4) | oui | — | quatre derniers caractères du compte de paiement reçu |
| compte_recu_different | booléen | non | false | le compte reçu diffère du compte en cours |
| compte_verifie_le | instant | oui | — | instant de « Vérifié » |
| compte_verifie_par_id | → users | oui | — | qui l'a vérifié |
| motif_classement | texte(1,1000) | oui | — | motif écrit de « Classer sans écriture » d'une facture reçue par qui tient la comptabilité, avec `close_le` |

- Clé : (societe_id, charge_id) → charges (societe_id, id)
- Clé : (societe_id, etablissement_id, charge_id) → charges (societe_id, etablissement_id, id)
- Unique : (societe_id, transmission_externe_id)
- Unique : (societe_id, reprend_id)
- Unique : `transmissions_pdp_une_par_facture` : (etablissement_id, facture_id) où `facture_id IS NOT NULL AND close_le IS NULL`
- Unique : `transmissions_pdp_une_par_avoir` : (etablissement_id, avoir_id) où `avoir_id IS NOT NULL AND close_le IS NULL`
- Unique : `transmissions_pdp_une_par_achat_declare` : (etablissement_id, facture_achat_id) où `nature = 'international' AND close_le IS NULL`
- Unique : `transmissions_pdp_une_par_achat_recu` : (etablissement_id, facture_achat_id) où `nature = 'recue'`
- Unique : `transmissions_pdp_une_par_avoir_fournisseur` : (etablissement_id, avoir_fournisseur_id) où `avoir_fournisseur_id IS NOT NULL AND close_le IS NULL`
- Unique : `transmissions_pdp_une_par_charge` : (societe_id, charge_id) où `charge_id IS NOT NULL AND close_le IS NULL`
- Unique : `transmissions_pdp_une_par_journee` : (etablissement_id, flux, du) où `nature = 'journee' AND close_le IS NULL`
- Sans chevauchement : (societe_id, flux) de du à au où `nature = 'periode' AND close_le IS NULL` — un jour est d'une seule période du SIREN
- Contrôle : `transmissions_pdp_cible_de_sa_nature` : `CASE nature WHEN 'document' THEN num_nonnulls(facture_id, avoir_id) = 1 AND num_nonnulls(facture_achat_id, avoir_fournisseur_id, charge_id) = 0 WHEN 'international' THEN num_nonnulls(facture_id, avoir_id, facture_achat_id, avoir_fournisseur_id, charge_id) = 1 WHEN 'recue' THEN num_nonnulls(facture_id, avoir_id) = 0 AND num_nonnulls(facture_achat_id, avoir_fournisseur_id, charge_id) <= 1 ELSE num_nonnulls(facture_id, avoir_id, facture_achat_id, avoir_fournisseur_id, charge_id) = 0 END`
- Contrôle : `transmissions_pdp_etablissement_de_sa_nature` : `CASE WHEN nature = 'periode' THEN etablissement_id IS NULL WHEN nature IN ('document', 'journee') OR num_nonnulls(facture_id, avoir_id, facture_achat_id, avoir_fournisseur_id) > 0 THEN etablissement_id IS NOT NULL WHEN nature = 'international' THEN true ELSE etablissement_id IS NOT NULL OR incertitude IS NOT NULL END` — sans établissement : une période du SIREN, une facture à attribuer, une charge de toute la société
- Contrôle : `transmissions_pdp_jours_de_l_e_reporting` : `num_nonnulls(flux, du, au) = CASE WHEN nature IN ('journee', 'periode') THEN 3 ELSE 0 END AND (nature = 'periode') = (echeance_le IS NOT NULL) AND (nature <> 'journee' OR du = au) AND (nature <> 'periode' OR (du <= au AND au < echeance_le)) AND (periode_id IS NULL OR nature = 'journee')`
- Contrôle : `transmissions_pdp_facture_recue_entiere` : `num_nonnulls(type_recu, numero, date_facture, vendeur_nom, vendeur_siren, total_ht, total_tva, total_ttc, destinataire_adresse) = CASE WHEN nature = 'recue' THEN 9 ELSE 0 END AND (nature = 'recue' OR num_nonnulls(vendeur_siret, destinataire_siret, incertitude, rib_fournisseur_id, compte_recu_fin) = 0) AND (nature <> 'recue' OR (reprend_id IS NULL AND close_le IS NULL AND transmission_externe_id IS NOT NULL AND chemin IS NOT NULL))`
- Contrôle : `transmissions_pdp_statut_de_sa_nature` : `CASE nature WHEN 'recue' THEN statut IN ('recue', 'en_litige', 'refusee') WHEN 'journee' THEN statut IN ('a_rattraper', 'en_preparation', 'envoyee', 'deposee', 'transmise', 'incident') WHEN 'periode' THEN statut IN ('a_rattraper', 'en_preparation', 'envoyee', 'deposee', 'rejetee', 'incident') ELSE statut NOT IN ('transmise', 'recue') END`
- Contrôle : `transmissions_pdp_classement_motive` : `motif_classement IS NULL OR (nature = 'recue' AND close_le IS NOT NULL AND motif_classement ~ '\S')`
- Contrôle : `transmissions_pdp_routage_d_une_facture_emise` : `code_routage_client IS NULL OR (nature = 'document' AND facture_id IS NOT NULL AND code_routage_client ~ '^[A-Za-z0-9_/+-]+$')`
- Contrôle : `transmissions_pdp_transmise_par_sa_periode` : `statut <> 'transmise' OR periode_id IS NOT NULL`
- Contrôle : `transmissions_pdp_refus_motive` : `(statut NOT IN ('refusee', 'rejetee', 'refusee_conversion') OR motif_code IS NOT NULL) AND (motif_texte IS NULL OR motif_texte ~ '\S')`
- Contrôle : `transmissions_pdp_fichier_entier` : `num_nonnulls(format, chemin, taille, empreinte) IN (0, 4) AND (empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$')`
- Contrôle : `transmissions_pdp_identifiants_forme` : `(type_recu IS NULL OR type_recu ~ '^[0-9]{3}$') AND (vendeur_siren IS NULL OR vendeur_siren ~ '^[0-9]{9}$') AND (vendeur_siret IS NULL OR (vendeur_siret ~ '^[0-9]{14}$' AND left(vendeur_siret, 9) = vendeur_siren)) AND (destinataire_siret IS NULL OR destinataire_siret ~ '^[0-9]{14}$')`
- Contrôle : `transmissions_pdp_compte_compare` : `(rib_fournisseur_id IS NULL OR compte_recu_fin IS NOT NULL) AND (NOT compte_recu_different OR rib_fournisseur_id IS NOT NULL) AND (compte_verifie_le IS NULL) = (compte_verifie_par_id IS NULL) AND (compte_verifie_le IS NULL OR compte_recu_different)`
- Index : (etablissement_id, statut_maj_le) où `statut IN ('refusee_conversion', 'rejetee', 'refusee', 'incident') AND nature IN ('document', 'international') AND close_le IS NULL` — « À faire » de l'établissement ; leur nombre par établissement dans l'espace de la société
- Index : (societe_id, created_at DESC, id DESC) où `nature = 'recue' AND etablissement_id IS NULL AND charge_id IS NULL` — onglet « À attribuer »
- Index : (etablissement_id, date_facture DESC, id DESC) où `nature = 'recue'` — onglet « Reçues » de « Factures d'achat »
- Index : (etablissement_id) où `nature = 'recue' AND statut = 'recue' AND facture_achat_id IS NULL AND avoir_fournisseur_id IS NULL AND charge_id IS NULL` — nombre de factures reçues à traiter
- Index : (societe_id, nature, id) où `statut = 'a_rattraper'` — onglet « À rattraper »
- Index : (societe_id, flux, du DESC, id DESC) où `nature = 'periode'` — onglet « E-reporting »
- Index : (societe_id, echeance_le) où `nature = 'periode' AND statut <> 'deposee' AND close_le IS NULL` — « À faire » de l'espace de la société, échéance d'une période
- Index : (societe_id, flux, du) où `nature = 'journee' AND close_le IS NULL` — journées d'une période, tâche qui la forme ou la suit
- Index : (societe_id, statut_maj_le) où `statut IN ('en_preparation', 'envoyee', 'incident') AND close_le IS NULL` — tâche qui reprend un dépôt interrompu ou relit sa réponse
- Index : (societe_id, etablissement_id, created_at, id) où `compte_recu_different AND compte_verifie_le IS NULL` — carte « Comptes bancaires à vérifier »
- Figé : toujours : nature, facture_id, avoir_id, flux, du, au, echeance_le, reprend_id, code_routage_client, type_recu, numero, date_facture, vendeur_nom, vendeur_siren, vendeur_siret, total_ht, total_tva, total_ttc, destinataire_adresse, destinataire_siret, incertitude, rib_fournisseur_id, compte_recu_fin, compte_recu_different
- Figé : quand `chemin IS NOT NULL` : format, chemin, taille, empreinte — un fichier déposé ou reçu ne change plus
- Figé : quand `transmission_externe_id IS NOT NULL` : transmission_externe_id
- Figé : quand `close_le IS NOT NULL` : close_le, statut, motif_code, motif_texte — un dépôt repris garde son dernier état
- Figé : quand `compte_verifie_le IS NOT NULL` : compte_verifie_le, compte_verifie_par_id
- Déclencheur : `transmissions_pdp_20_etats_suivis` : refuse un passage d'état hors du cycle de vie, et le refus ou la contestation d'une facture reçue dont l'achat ou la charge est validé
- Déclencheur : `transmissions_pdp_20_document_transmissible` : refuse un brouillon, un ticket, un avoir interne et un document que son client ou son territoire laisse hors de la plateforme
- Déclencheur : `transmissions_pdp_20_reprise_permise` : refuse de reprendre un dépôt autre qu'un refus de la conversion, une erreur de routage ou une période déposée ou rejetée, et exige que le dépôt repris soit clos et vise le même document, la même journée ou la même période, dans le même établissement
- Déclencheur : `transmissions_pdp_20_periode_de_la_journee` : refuse à une journée une période qui n'est pas de nature « periode », du même flux, ou qui ne contient pas son jour
- Déclencheur : `transmissions_pdp_20_import_permis` : refuse d'importer une facture refusée ou en litige, de changer un import dont l'achat, l'avoir ou la charge est validé, et, sans établissement, une charge qui n'est pas de toute la société
- Déclencheur : `transmissions_pdp_20_attribution_permise` : refuse un changement d'établissement hors de la fonction d'attribution, et pour une facture refusée ou importée
