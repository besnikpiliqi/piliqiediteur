# factures

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : `database/migrations/2026_10_03_100003_create_factures_table.php`
- Rôle : ticket ou facture de l'établissement, du brouillon à l'émission, avec l'identité, les mentions et les totaux que l'émission fige.
- Règles : documents-de-vente.md:17-37, documents-de-vente.md:39-63, documents-de-vente.md:69-101, documents-de-vente.md:104-114, documents-de-vente.md:119-128, comptes-et-equipe.md:91, facture-electronique.md:67, prix-et-tva.md:75-92, prix-et-tva.md:112-136, tva-sur-la-marge.md:21-38, hebergement-chantiers-location.md:46-100, hebergement-chantiers-location.md:113-115, territoires-et-ventes-hors-de-france.md:21-60, paiements-et-avoirs.md:48-80, tables-de-la-base-suite.md:15, tables-de-la-base-suite.md:23-25, caisse-et-clotures.md:100-104, catalogue.md:83, tableau-de-bord.md:20, tableau-de-bord.md:34, vitesse-et-tables-de-totaux.md:42, vitesse-et-tables-de-totaux.md:52, tables-de-la-base-suite.md:14, tva-exigible-et-regimes.md:17, prorata-et-credit-de-tva.md:15
- Droits : ajouter, modifier (statut, client_id, vendeur_id, vendeur_nom, client_statut, client_nom, client_adresse, client_complement_adresse, client_code_postal, client_ville, client_pays, client_siren, client_siret, client_numero_tva, client_identifiant_etranger, client_numero_tgca, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, transport_par, livraison_corse, facturation_adresse, facturation_complement, facturation_code_postal, facturation_ville, facturation_pays, reference_client, numero_engagement, code_service, nature_operation, franchise_en_base, option_debits, consultation_vies_id, date_operation_debut, date_operation_fin, lieu_intervention, mention_taux_intermediaire, mention_taux_intermediaire_reference, mention_taux_reduit, mention_taux_reduit_reference, attestation_assurance_id, garantie, retenue_taux, retenue_montant, caution_banque, caution_reference, consignataire, periode_taxe_sejour_id, emetteur_nom, emetteur_adresse, emetteur_complement_adresse, emetteur_code_postal, emetteur_ville, emetteur_siret, emetteur_email, emetteur_telephone, emetteur_exploitation, emetteur_denomination, emetteur_identite, emetteur_numero_tva, emetteur_numero_tgca, emetteur_assurance, mention_penalites_retard, mention_indemnite_recouvrement, mention_escompte, conditions_paiement, notes, numero, emise_le, date_emission, date_echeance, acompte_verse_le, remise_totale_pourcentage, remise_totale_montant, remise_fidelite, total_ht, total_tva, total_ttc_marge, total_debours, total_taxe_sejour, acomptes_deduits, reste_du, contre_passation_le, acompte_non_impute, provision_repartie_le, provision_gardee, remise_du_ticket, ticket_imprime_le, cloture_caisse_id, pdf_chemin, pdf_empreinte), supprimer
- Formulaire : client_id, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, transport_par, livraison_corse, facturation_adresse, facturation_complement, facturation_code_postal, facturation_ville, facturation_pays, reference_client, numero_engagement, code_service, nature_operation, date_operation_debut, date_operation_fin, lieu_intervention, conditions_paiement, notes, date_echeance, remise_totale_pourcentage, remise_totale_montant
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(ticket, facture, acompte, situation, solde, reservation) | non | facture | ticket de caisse, facture, facture d'acompte, facture de situation ou de solde d'un chantier, facture d'une réservation non honorée |
| statut | liste(brouillon, emise) | non | brouillon | un ticket naît brouillon, reçoit ses lignes et s'émet dans la même transaction ; réglée, en retard ou soldée par un avoir se lisent du reste dû et de l'échéance |
| client_id | → clients | non | — | client ; la fiche du client comptoir pour une vente sans client identifié |
| vendeur_id | → users | non | — | compte à qui la vente compte |
| vendeur_nom | texte(1,255) | non | — | son nom à l'émission |
| devis_id | → devis | oui | — | devis accepté dont la facture reprend les lignes, ou devis que paie l'acompte |
| facture_rectifiee_id | → factures | oui | — | facture annulée que celle-ci refait ; elle garde la sorte, la situation ou l'échéance de loyer de l'originale |
| ticket_transforme_id | → factures | oui | — | ticket que cette facture remplace, payée par le crédit de l'avoir qui l'annule |
| chantier_id | → chantiers | oui | — | chantier auquel la facture se rattache |
| numero_situation | petit(1,999) | oui | — | numéro de la situation dans son chantier |
| contrat_location_id | → contrats_location | oui | — | contrat dont la facture porte un loyer, ou la part taxable d'un versement |
| echeance_loyer | jour | oui | — | échéance du loyer facturé |
| lettre_mission_id | → lettres_mission | oui | — | lettre de mission signée que désigne une provision sur honoraires, dans un établissement d'un cabinet |
| preparation_modele_repete_id | → preparations_modele_repete | oui | — | préparation d'un modèle répété dont le brouillon est né |
| client_statut | liste(particulier, assujetti, non_assujetti, entite_publique) | non | — | statut du client, copié de sa fiche : particulier, entreprise assujettie, professionnel non assujetti ou entité publique |
| client_nom | texte(1,200) | oui | — | nom ou dénomination du client, copié à l'émission |
| client_adresse | texte(1,255) | oui | — | numéro et voie du client |
| client_complement_adresse | texte(1,255) | oui | — | complément d'adresse |
| client_code_postal | texte(1,10) | oui | — | code postal ; il peut manquer hors de France |
| client_ville | texte(1,100) | oui | — | ville |
| client_pays | texte(2) | oui | — | code du pays ou du territoire |
| client_siren | texte(9) | oui | — | SIREN d'un professionnel établi en France |
| client_siret | texte(14) | oui | — | SIRET, exigé pour une entité publique |
| client_numero_tva | texte(1,20) | oui | — | numéro de TVA intracommunautaire |
| client_identifiant_etranger | texte(1,50) | oui | — | identifiant d'un professionnel établi hors de France |
| client_numero_tgca | texte(1,30) | oui | — | numéro d'identification TGCA d'un client de Saint-Martin |
| livraison_adresse | texte(1,255) | oui | — | adresse de livraison, quand elle diffère de celle du client |
| livraison_complement | texte(1,255) | oui | — | complément de l'adresse de livraison |
| livraison_code_postal | texte(1,10) | oui | — | code postal de livraison |
| livraison_ville | texte(1,100) | oui | — | ville de livraison |
| livraison_pays | texte(2) | oui | — | pays ou territoire de livraison |
| transport_par | liste(etablissement, client) | oui | — | qui transporte ou fait transporter le bien livré hors de France |
| livraison_corse | booléen | non | false | bien livré en Corse, aux taux de la Corse |
| facturation_adresse | texte(1,255) | oui | — | adresse de facturation, quand elle diffère de celle du client |
| facturation_complement | texte(1,255) | oui | — | complément de cette adresse |
| facturation_code_postal | texte(1,10) | oui | — | code postal de facturation |
| facturation_ville | texte(1,100) | oui | — | ville de facturation |
| facturation_pays | texte(2) | oui | — | pays ou territoire de facturation |
| reference_client | texte(1,100) | oui | — | référence donnée par le client, dont son bon de commande |
| numero_engagement | texte(1,50) | oui | — | numéro d'engagement d'une entité publique |
| code_service | texte(1,100) | oui | — | code service d'une entité publique |
| nature_operation | liste(vente_france, export, livraison_territoire_francais, livraison_intracommunautaire, vente_a_distance, prestation_professionnel_ue, prestation_professionnel_tiers, prestation_particulier_hors_ue, prestation_territoire_tva, sous_traitance_travaux, expedition_hors_saint_martin) | non | vente_france | nature de l'opération, qui décide de la TVA et des mentions |
| franchise_en_base | booléen | non | false | société en franchise en base à la date du document |
| option_debits | booléen | non | false | option pour la TVA d'après les débits en vigueur à l'émission, imprimée |
| consultation_vies_id | → consultations_vies | oui | — | consultation VIES qui a permis l'exonération |
| date_operation_debut | jour | oui | — | date de la livraison ou de la prestation, ou premier jour de sa période |
| date_operation_fin | jour | oui | — | dernier jour de la période ; vide pour un seul jour |
| lieu_intervention | texte(1,500) | oui | — | lieu de l'intervention ou adresse des travaux |
| mention_taux_intermediaire | texte(1,10000) | oui | — | certification du client pour les travaux au taux intermédiaire, ou mention qui en tient lieu, mot pour mot |
| mention_taux_intermediaire_reference | texte(1,200) | oui | — | référence imprimée sous cette mention |
| mention_taux_reduit | texte(1,10000) | oui | — | même mention pour les travaux au taux réduit |
| mention_taux_reduit_reference | texte(1,200) | oui | — | référence imprimée sous cette mention |
| attestation_assurance_id | → attestations_assurance | oui | — | attestation d'assurance décennale jointe, celle en vigueur à la date que disent les règles des chantiers |
| garantie | liste(retenue, caution, consignation) | oui | — | garantie de la situation, copiée du chantier à l'émission ; vide sans garantie |
| retenue_taux | taux(1,500) | oui | — | taux de la garantie, 5 % au plus |
| retenue_montant | centimes(0,99999999999) | oui | — | somme retenue ou consignée, déduite du net à payer et dernière part du dû ; vide avec une caution |
| caution_banque | texte(1,150) | oui | — | banque de la caution |
| caution_reference | texte(1,100) | oui | — | référence de la caution |
| consignataire | texte(1,150) | oui | — | qui détient la retenue consignée |
| periode_taxe_sejour_id | → periodes_taxe_sejour | oui | — | période où compte la taxe de séjour du document, posée à l'émission |
| emetteur_nom | texte(1,150) | oui | — | nom de l'établissement, copié à l'émission comme toute l'identité imprimée |
| emetteur_adresse | texte(1,255) | oui | — | numéro et voie de l'établissement |
| emetteur_complement_adresse | texte(1,255) | oui | — | complément d'adresse |
| emetteur_code_postal | texte(5) | oui | — | code postal |
| emetteur_ville | texte(1,100) | oui | — | ville |
| emetteur_siret | texte(14) | oui | — | SIRET de l'établissement |
| emetteur_email | texte(3,150) | oui | — | adresse e-mail imprimée |
| emetteur_telephone | texte(1,30) | oui | — | téléphone imprimé |
| emetteur_exploitation | liste(propre, location_gerance, gerance_mandat) | oui | — | exploitation du fonds, imprimée après l'adresse quand elle n'est pas en propre |
| emetteur_denomination | texte(1,200) | oui | — | dénomination de la société, ou nom de l'entrepreneur individuel |
| emetteur_identite | texte(1,1000) | oui | — | suite imprimée de la dénomination : forme, capital, liquidation, immatriculation et siège |
| emetteur_numero_tva | texte(13) | oui | — | numéro de TVA de la société |
| emetteur_numero_tgca | texte(1,30) | oui | — | numéro d'identification TGCA de la société |
| emetteur_assurance | texte(1,1000) | oui | — | assurance professionnelle : assureur, adresse, contrat et couverture |
| mention_penalites_retard | texte(1,500) | oui | — | mention des pénalités de retard, copiée des réglages de l'établissement |
| mention_indemnite_recouvrement | texte(1,500) | oui | — | mention de l'indemnité forfaitaire de recouvrement |
| mention_escompte | texte(1,500) | oui | — | mention de l'escompte |
| conditions_paiement | texte(1,1000) | oui | — | conditions de paiement |
| notes | texte(1,2000) | oui | — | texte libre imprimé |
| numero | texte(1,40) | oui | — | numéro de la série « FAC » ou « TK », pris à l'émission |
| emise_le | instant | oui | — | instant de l'émission |
| date_emission | jour | oui | — | date du document, au calendrier de l'établissement |
| date_echeance | jour | oui | — | échéance unique ; saisie sur le brouillon, ou proposée à l'émission |
| acompte_verse_le | jour | oui | — | date de versement de l'acompte, quand ce n'est pas le jour de l'émission |
| remise_totale_pourcentage | taux(1,10000) | oui | — | remise sur le total saisie en pourcentage, répartie sur les lignes de vente |
| remise_totale_montant | centimes(1,99999999999) | oui | — | remise sur le total saisie en euros, répartie de même |
| remise_fidelite | booléen | non | false | la remise sur le total est la remise de fidélité |
| total_ht | centimes(0,99999999999) | non | 0 | somme des HT des lignes de biens et de services au régime général ; ni ligne sur la marge, ni débours, ni taxe de séjour, ni acompte déduit |
| total_tva | centimes(0,99999999999) | non | 0 | somme des TVA de ces mêmes lignes |
| total_ttc_marge | centimes(0,99999999999) | non | 0 | somme des TTC des lignes sur la marge, imprimée sans HT ni TVA |
| total_ttc | calculé centimes : `total_ht + total_tva + total_ttc_marge` | non | — | TTC des ventes du document, avant les acomptes déduits |
| total_debours | centimes(0,99999999999) | non | 0 | somme des lignes de débours, hors vente |
| total_taxe_sejour | centimes(0,99999999999) | non | 0 | somme des lignes de taxe de séjour, hors vente |
| acomptes_deduits | centimes(0,99999999999) | non | 0 | somme des lignes « acompte », gardées en positif et déduites du net à payer |
| net_a_payer | calculé centimes : `total_ht + total_tva + total_ttc_marge + total_debours + total_taxe_sejour - acomptes_deduits - COALESCE(retenue_montant, 0)` | non | — | net à payer imprimé, retenue de garantie déduite |
| reste_du | centimes(0,99999999999) | non | 0 | reste dû, retenue de garantie comprise, changé dans la transaction de chaque paiement, contre-passation et imputation d'un avoir ; nul sur un brouillon |
| contre_passation_le | instant | oui | — | dernière contre-passation d'un paiement de cette facture ; vidée quand elle est réglée |
| acompte_non_impute | centimes(0,99999999999) | non | 0 | part encaissée d'une facture d'acompte pas encore imputée sur une facture ni rendue par un avoir ; une contre-passation la baisse, au plus de ce qui en reste hors la part gardée |
| provision_repartie_le | jour | oui | — | date où la répartition de la provision non imputée se note à la fin du lien du cabinet ; elle ne s'impute plus |
| provision_gardee | centimes(0,99999999999) | non | 0 | part gardée par le cabinet de cette provision |
| remise_du_ticket | liste(imprime, email, aucun) | oui | — | choix du client pour la remise de son ticket |
| ticket_imprime_le | instant | oui | — | première impression du ticket ; toute suivante porte « Duplicata » |
| cloture_caisse_id | → clotures_caisse | oui | — | clôture du jour qui compte le document |
| pdf_chemin | texte(1,255) | oui | — | PDF archivé à l'émission, clé tirée au hasard dans l'espace de l'établissement |
| pdf_empreinte | texte(64) | oui | — | empreinte SHA-256 de ce PDF |

- Unique : (etablissement_id, numero)
- Unique : (etablissement_id, facture_rectifiee_id)
- Unique : (etablissement_id, ticket_transforme_id)
- Unique : (etablissement_id, preparation_modele_repete_id)
- Unique : `factures_devis_une_seule_fois` : (etablissement_id, devis_id) où `sorte IN ('ticket', 'facture') AND facture_rectifiee_id IS NULL AND ticket_transforme_id IS NULL`
- Unique : `factures_loyer_une_seule_fois` : (etablissement_id, contrat_location_id, echeance_loyer) où `facture_rectifiee_id IS NULL`
- Unique : `factures_situation_une_seule_fois` : (etablissement_id, chantier_id, numero_situation) où `facture_rectifiee_id IS NULL`
- Clé : (etablissement_id, client_id, devis_id) → devis (etablissement_id, client_id, id)
- Clé : (etablissement_id, client_id, chantier_id) → chantiers (etablissement_id, client_id, id)
- Clé : (etablissement_id, client_id, contrat_location_id) → contrats_location (etablissement_id, client_id, id)
- Contrôle : `factures_brouillon_sans_numero` : `statut <> 'brouillon' OR (num_nonnulls(numero, emise_le, date_emission, contre_passation_le, provision_repartie_le, ticket_imprime_le, cloture_caisse_id, pdf_empreinte) = 0 AND reste_du = 0 AND acompte_non_impute = 0)` — un brouillon n'a ni numéro, ni reste dû, ni clôture
- Contrôle : `factures_emise_complete` : `statut <> 'emise' OR num_nonnulls(numero, emise_le, date_emission, date_echeance, client_nom, emetteur_nom, emetteur_adresse, emetteur_code_postal, emetteur_ville, emetteur_siret, emetteur_exploitation, emetteur_denomination, emetteur_identite) = 13` — une facture émise porte son numéro, ses dates et l'identité imprimée
- Contrôle : `factures_client_adresse_exigee` : `statut <> 'emise' OR sorte = 'ticket' OR (num_nonnulls(client_adresse, client_ville, client_pays) = 3 AND (client_code_postal IS NOT NULL OR client_pays <> 'FR'))` — une facture exige l'adresse du client
- Contrôle : `factures_numero_de_sa_serie` : `numero IS NULL OR (numero ~ '^(FAC|TK)-[A-Z0-9]{2,10}-[0-9]{4}-[0-9]{6}$' AND starts_with(numero, 'TK-') = (sorte = 'ticket'))` — série « TK » pour un ticket, « FAC » pour toute facture
- Contrôle : `factures_dates_dans_l_ordre` : `(date_emission IS NULL OR date_echeance IS NULL OR date_echeance >= date_emission) AND (date_operation_fin IS NULL OR (date_operation_debut IS NOT NULL AND date_operation_fin >= date_operation_debut))`
- Contrôle : `factures_acompte_verse_avant` : `acompte_verse_le IS NULL OR (sorte = 'acompte' AND (date_emission IS NULL OR acompte_verse_le < date_emission))` — la date de versement ne s'imprime que si elle diffère
- Contrôle : `factures_acompte_a_son_origine` : `(sorte <> 'acompte' OR num_nonnulls(devis_id, lettre_mission_id, contrat_location_id) = 1) AND (lettre_mission_id IS NULL OR sorte = 'acompte')` — un acompte désigne son devis, son contrat de location, ou la lettre de mission du cabinet
- Contrôle : `factures_situation_d_un_chantier` : `(sorte IN ('situation', 'solde')) = (numero_situation IS NOT NULL) AND (numero_situation IS NULL OR chantier_id IS NOT NULL)`
- Contrôle : `factures_loyer_entier` : `(echeance_loyer IS NOT NULL) = (contrat_location_id IS NOT NULL AND sorte <> 'acompte')` — une facture de loyer a son échéance
- Contrôle : `factures_refaite_ou_transformee` : `num_nonnulls(facture_rectifiee_id, ticket_transforme_id) <= 1 AND (facture_rectifiee_id IS NULL OR sorte <> 'ticket') AND (ticket_transforme_id IS NULL OR sorte = 'facture')`
- Contrôle : `factures_garantie_d_une_situation` : `garantie IS NULL OR sorte IN ('situation', 'solde')`
- Contrôle : `factures_garantie_entiere` : `(garantie IS NULL) = (retenue_taux IS NULL) AND COALESCE(garantie IN ('retenue', 'consignation'), false) = (retenue_montant IS NOT NULL) AND num_nonnulls(caution_banque, caution_reference) = CASE WHEN garantie = 'caution' THEN 2 ELSE 0 END AND COALESCE(garantie = 'consignation', false) = (consignataire IS NOT NULL)`
- Contrôle : `factures_retenue_au_plus_5_pour_cent` : `retenue_montant IS NULL OR (retenue_montant - 1) * 20 < total_ht + total_tva + total_ttc_marge` — 5 % du TTC, au centime arrondi
- Contrôle : `factures_entite_publique` : `num_nonnulls(numero_engagement, code_service) = 0 OR client_statut = 'entite_publique'`
- Contrôle : `factures_entite_publique_siret` : `statut <> 'emise' OR sorte = 'ticket' OR client_statut <> 'entite_publique' OR client_siret IS NOT NULL`
- Contrôle : `factures_net_jamais_negatif` : `acomptes_deduits + COALESCE(retenue_montant, 0) <= total_ht + total_tva + total_ttc_marge + total_debours + total_taxe_sejour`
- Contrôle : `factures_reste_du_borne` : `reste_du <= total_ht + total_tva + total_ttc_marge + total_debours + total_taxe_sejour - acomptes_deduits` — jamais plus que ce que la facture demande
- Contrôle : `factures_acompte_non_impute_borne` : `acompte_non_impute = 0 OR (sorte = 'acompte' AND acompte_non_impute <= total_ht + total_tva + total_ttc_marge)`
- Contrôle : `factures_provision_repartie` : `(provision_repartie_le IS NULL OR lettre_mission_id IS NOT NULL) AND (provision_gardee = 0 OR provision_repartie_le IS NOT NULL) AND provision_gardee <= acompte_non_impute` — la part gardée ne dépasse pas le reste non imputé
- Contrôle : `factures_remise_du_ticket` : `num_nonnulls(remise_du_ticket, ticket_imprime_le) = 0 OR sorte = 'ticket'`
- Contrôle : `factures_remise_totale_unique` : `num_nonnulls(remise_totale_pourcentage, remise_totale_montant) <= 1 AND (NOT remise_fidelite OR remise_totale_pourcentage IS NOT NULL)` — en pourcentage ou en euros ; la fidélité est un pourcentage
- Contrôle : `factures_livraison_entiere` : `num_nonnulls(livraison_adresse, livraison_ville, livraison_pays) IN (0, 3) AND (livraison_adresse IS NOT NULL OR num_nonnulls(livraison_complement, livraison_code_postal, transport_par) = 0)` — une adresse de livraison est entière
- Contrôle : `factures_facturation_entiere` : `num_nonnulls(facturation_adresse, facturation_ville, facturation_pays) IN (0, 3) AND (facturation_adresse IS NOT NULL OR num_nonnulls(facturation_complement, facturation_code_postal) = 0)` — une adresse de facturation est entière
- Contrôle : `factures_mentions_travaux_entieres` : `(mention_taux_intermediaire IS NULL) = (mention_taux_intermediaire_reference IS NULL) AND (mention_taux_reduit IS NULL) = (mention_taux_reduit_reference IS NULL)` — une mention a sa référence
- Contrôle : `factures_pays_forme` : `(client_pays IS NULL OR client_pays ~ '^[A-Z]{2}$') AND (livraison_pays IS NULL OR livraison_pays ~ '^[A-Z]{2}$') AND (facturation_pays IS NULL OR facturation_pays ~ '^[A-Z]{2}$')` — code de deux lettres
- Contrôle : `factures_client_identifiants_forme` : `(client_siren IS NULL OR client_siren ~ '^[0-9]{9}$') AND (client_siret IS NULL OR client_siret ~ '^[0-9]{14}$')` — neuf et quatorze chiffres
- Contrôle : `factures_emetteur_identifiants_forme` : `(emetteur_siret IS NULL OR emetteur_siret ~ '^[0-9]{14}$') AND (emetteur_code_postal IS NULL OR emetteur_code_postal ~ '^[0-9]{5}$') AND (emetteur_numero_tva IS NULL OR emetteur_numero_tva ~ '^FR[0-9A-Z]{2}[0-9]{9}$')`
- Contrôle : `factures_pdf_entier` : `(pdf_chemin IS NULL) = (pdf_empreinte IS NULL) AND (pdf_empreinte IS NULL OR pdf_empreinte ~ '^[0-9a-f]{64}$')` — un PDF archivé a son empreinte
- Index : (etablissement_id, date_emission DESC, id DESC) — liste des factures et des tickets, brouillons en tête, et journal du comptable
- Index : (etablissement_id, sorte, date_emission DESC, id DESC) — liste, filtre « Type »
- Index : (etablissement_id, vendeur_id, date_emission DESC, id DESC) — « Mes ventes », et filtre « Vendeur »
- Index : (etablissement_id, client_id, date_emission DESC, id DESC) — ventes d'une fiche client, et factures d'honoraires d'un dossier
- Index : (etablissement_id, numero) trigrammes — recherche par numéro
- Index : (etablissement_id, client_nom) trigrammes — recherche par nom du client
- Index : (etablissement_id, client_id) où `reste_du > 0` — factures encore dues d'un client, imputation d'un crédit et départ d'un cabinet
- Index : (etablissement_id, date_echeance, id) où `reste_du > 0` — factures à encaisser et en retard, et relances
- Index : (etablissement_id, contre_passation_le) où `contre_passation_le IS NOT NULL` — « À faire » des factures dont un paiement a été contre-passé
- Index : (etablissement_id, client_id) où `acompte_non_impute > provision_gardee` — acomptes à déduire d'une facture, et provisions à la fin du lien d'un cabinet
- Index : (etablissement_id, vendeur_id, created_at) où `statut = 'brouillon'` — « À faire » et liste « À émettre » des brouillons
- Index : (etablissement_id, date_emission) où `statut = 'emise' AND cloture_caisse_id IS NULL` — documents que la clôture du jour compte
- Index : (etablissement_id, date_operation_debut, id) où `statut = 'emise' AND date_operation_debut <> date_emission` — biens livrés un autre jour que la date du document : TVA d'une période et prorata
- Index : (etablissement_id, client_id, date_emission DESC) où `remise_fidelite AND statut = 'emise'` — dernière vente d'un client qui a porté une remise de fidélité
- Figé : quand `statut = 'emise'` : sorte, statut, client_id, vendeur_id, vendeur_nom, devis_id, facture_rectifiee_id, ticket_transforme_id, chantier_id, numero_situation, contrat_location_id, echeance_loyer, lettre_mission_id, preparation_modele_repete_id, client_statut, client_nom, client_adresse, client_complement_adresse, client_code_postal, client_ville, client_pays, client_siren, client_siret, client_numero_tva, client_identifiant_etranger, client_numero_tgca, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, transport_par, livraison_corse, facturation_adresse, facturation_complement, facturation_code_postal, facturation_ville, facturation_pays, reference_client, numero_engagement, code_service, nature_operation, franchise_en_base, option_debits, consultation_vies_id, date_operation_debut, date_operation_fin, lieu_intervention, mention_taux_intermediaire, mention_taux_intermediaire_reference, mention_taux_reduit, mention_taux_reduit_reference, attestation_assurance_id, garantie, retenue_taux, retenue_montant, caution_banque, caution_reference, consignataire, periode_taxe_sejour_id, emetteur_nom, emetteur_adresse, emetteur_complement_adresse, emetteur_code_postal, emetteur_ville, emetteur_siret, emetteur_email, emetteur_telephone, emetteur_exploitation, emetteur_denomination, emetteur_identite, emetteur_numero_tva, emetteur_numero_tgca, emetteur_assurance, mention_penalites_retard, mention_indemnite_recouvrement, mention_escompte, conditions_paiement, notes, numero, emise_le, date_emission, date_echeance, acompte_verse_le, remise_totale_pourcentage, remise_totale_montant, remise_fidelite, total_ht, total_tva, total_ttc_marge, total_debours, total_taxe_sejour, acomptes_deduits — une facture émise ne change plus jamais et se corrige par un avoir
- Figé : quand `pdf_empreinte IS NOT NULL` : pdf_chemin, pdf_empreinte — le PDF archivé ne se remplace pas
- Figé : quand `cloture_caisse_id IS NOT NULL` : cloture_caisse_id — un document compte dans une seule clôture
- Figé : quand `provision_repartie_le IS NOT NULL` : provision_repartie_le, provision_gardee — une seule répartition par provision
- Figé : quand `ticket_imprime_le IS NOT NULL` : ticket_imprime_le — la première impression se marque une fois
- Déclencheur : `factures_20_totaux_des_lignes` : en fin de transaction, refuse une facture émise sans aucune ligne ou dont un total n'est pas la somme de ses lignes
- Déclencheur : `factures_20_vente_permise` : refuse une émission dans une société non validée ou en lecture seule, dans un établissement qui n'est pas actif, avant le choix du régime de TVA, ou à une date déjà clôturée, relue sur la tête du registre verrouillée
- Déclencheur : `factures_20_client_lie` : dans un établissement d'un cabinet, refuse à la naissance et à l'émission une facture dont le dossier du client n'a pas de lien actif, verrouillé en partage
- Déclencheur : `factures_20_devis_accepte` : refuse un acompte sur un devis qui n'est ni émis ni accepté, ou sur une lettre de mission remplacée ou pas signée des deux côtés, et toute autre facture d'un devis qui n'est pas la version acceptée en vigueur ; une facture refaite garde le devis converti ou la lettre de mission de l'originale
- Déclencheur : `factures_20_origine_emise` : refuse une facture qui refait une facture ou remplace un ticket sans l'avoir qui l'annule ou la régularise, dans la même transaction
- Déclencheur : `factures_20_provision_repartie` : refuse d'écrire la date et la part gardée d'une répartition hors de la transaction de sa ligne de `repartitions_provisions`, ou autres que `notee_le` et `part_gardee` de cette ligne
