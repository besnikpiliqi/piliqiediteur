### devis

- Niveau : Établissement
- Partie : etablissement/devis
- Reprend : `database/migrations/2026_10_03_100001_create_devis_table.php`
- Rôle : devis de l'établissement, version par version, du brouillon à sa transformation, avec l'identité, les cases et les totaux que l'émission fige.
- Règles : DVS18-72, DOC17-21, DOC52-77, PTV75-92, PTV141, HCL80-97, TER48-60, TDB20, TBS14
- Droits : ajouter, modifier (statut, client_id, vendeur_id, vendeur_nom, client_statut, client_nom, client_adresse, client_complement_adresse, client_code_postal, client_ville, client_pays, client_siren, client_siret, client_numero_tva, client_identifiant_etranger, client_numero_tgca, client_petit_professionnel, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, transport_par, livraison_corse, facturation_adresse, facturation_complement, facturation_code_postal, facturation_ville, facturation_pays, reference_client, nature_operation, franchise_en_base, date_validite, date_prevue_debut, date_prevue, delai_execution_jours, retractation_exclue, hors_etablissement, intervention_urgente, depannage, depannage_prix, lieu_intervention, mention_taux_intermediaire, mention_taux_intermediaire_reference, mention_taux_reduit, mention_taux_reduit_reference, attestation_assurance_id, emetteur_nom, emetteur_adresse, emetteur_complement_adresse, emetteur_code_postal, emetteur_ville, emetteur_siret, emetteur_email, emetteur_telephone, emetteur_exploitation, emetteur_denomination, emetteur_identite, emetteur_numero_tva, emetteur_numero_tgca, emetteur_assurance, emetteur_mediateur, conditions_paiement, notes, numero, emis_le, date_emission, remise_totale_pourcentage, remise_totale_montant, remise_fidelite, total_ht, total_tva, total_ttc_marge, pdf_chemin, pdf_empreinte), supprimer
- Formulaire : client_id, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, transport_par, livraison_corse, facturation_adresse, facturation_complement, facturation_code_postal, facturation_ville, facturation_pays, reference_client, nature_operation, date_validite, date_prevue_debut, date_prevue, delai_execution_jours, retractation_exclue, hors_etablissement, intervention_urgente, lieu_intervention, conditions_paiement, notes, remise_totale_pourcentage, remise_totale_montant
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| statut | liste(brouillon, emis, accepte, refuse, expire, converti, remplace, retracte) | non | brouillon | état ; un devis émis dont la validité est passée se traite comme expiré dès son échéance ; converti se pose à l'émission de sa facture, jamais sur son brouillon |
| client_id | → clients | non | — | client |
| vendeur_id | → users | non | — | compte qui a fait le devis |
| vendeur_nom | texte(1,255) | non | — | son nom à l'émission |
| remplace_devis_id | → devis | oui | — | version que celle-ci remplace, imprimée |
| chantier_id | → chantiers | oui | — | chantier dont ce devis est un avenant |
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
| client_petit_professionnel | booléen | non | false | case « Cinq salariés au plus, achat hors de son activité principale » de la fiche, copiée avec le statut du client |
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
| reference_client | texte(1,100) | oui | — | référence donnée par le client |
| nature_operation | liste(vente_france, export, livraison_territoire_francais, livraison_intracommunautaire, vente_a_distance, prestation_professionnel_ue, prestation_professionnel_tiers, prestation_particulier_hors_ue, prestation_territoire_tva, sous_traitance_travaux, expedition_hors_saint_martin) | non | vente_france | nature de l'opération, qui décide de la TVA et des mentions |
| franchise_en_base | booléen | non | false | société en franchise en base à la date du document |
| date_validite | jour | non | — | dernier jour où le devis s'accepte, au calendrier de l'établissement |
| date_prevue_debut | jour | oui | — | premier jour d'une prestation de plusieurs jours |
| date_prevue | jour | oui | — | date prévue de la livraison ou de la prestation, ou dernier jour d'une prestation de plusieurs jours |
| delai_execution_jours | petit(1,3650) | oui | — | délai après l'acceptation, à la place de la date prévue |
| retractation_exclue | liste(sur_mesure, reparation_urgente, date_fixee) | oui | — | case « Pas de droit de rétractation », avec son motif : biens faits selon les spécifications du client, réparation urgente à domicile, prestation à une date fixée |
| hors_etablissement | booléen | non | false | case « Signé hors de l'établissement (chez le client) » |
| intervention_urgente | booléen | non | false | case « Intervention urgente demandée par le client », qui permet un paiement avant la fin du septième jour |
| depannage | booléen | non | false | devis de dépannage, réparation ou entretien à domicile, selon le réglage de l'établissement |
| depannage_prix | centimes(1,99999999) | oui | — | prix TTC de ce devis ; vide : « Devis gratuit » |
| lieu_intervention | texte(1,500) | oui | — | lieu de l'intervention ou adresse des travaux, une ligne par ligne saisie |
| mention_taux_intermediaire | texte(1,10000) | oui | — | certification du client pour les travaux au taux intermédiaire, ou mention qui en tient lieu, mot pour mot |
| mention_taux_intermediaire_reference | texte(1,200) | oui | — | référence imprimée sous cette mention |
| mention_taux_reduit | texte(1,10000) | oui | — | même mention pour les travaux au taux réduit |
| mention_taux_reduit_reference | texte(1,200) | oui | — | référence imprimée sous cette mention |
| attestation_assurance_id | → attestations_assurance | oui | — | attestation d'assurance décennale jointe, celle en vigueur à l'émission |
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
| emetteur_mediateur | texte(1,460) | oui | — | médiateur de la consommation et son site, imprimés sur un devis à un particulier |
| conditions_paiement | texte(1,1000) | oui | — | conditions de paiement |
| notes | texte(1,2000) | oui | — | texte libre imprimé |
| numero | texte(1,40) | oui | — | numéro de la série « DEV », pris à la première émission |
| emis_le | instant | oui | — | instant de cette émission |
| date_emission | jour | oui | — | date du devis, au calendrier de l'établissement |
| remise_totale_pourcentage | taux(1,10000) | oui | — | remise sur le total saisie en pourcentage, répartie sur les lignes de vente |
| remise_totale_montant | centimes(1,99999999999) | oui | — | remise sur le total saisie en euros, répartie de même |
| remise_fidelite | booléen | non | false | la remise sur le total est la remise de fidélité |
| total_ht | centimes(0,99999999999) | non | 0 | somme des HT des lignes au régime général ; une ligne sur la marge n'y compte pas |
| total_tva | centimes(0,99999999999) | non | 0 | somme des TVA de ces mêmes lignes |
| total_ttc_marge | centimes(0,99999999999) | non | 0 | somme des TTC des lignes sur la marge, imprimée sans HT ni TVA |
| total_ttc | calculé centimes : `total_ht + total_tva + total_ttc_marge` | non | — | TTC du devis |
| pdf_chemin | texte(1,255) | oui | — | PDF archivé à l'émission, clé tirée au hasard dans l'espace de l'établissement |
| pdf_empreinte | texte(64) | oui | — | empreinte SHA-256 de ce PDF |

- Unique : (etablissement_id, numero)
- Unique : `devis_une_version_nouvelle_a_la_fois` : (etablissement_id, remplace_devis_id) où `statut NOT IN ('refuse', 'expire', 'retracte')`
- Clé : (etablissement_id, client_id, remplace_devis_id) → devis (etablissement_id, client_id, id)
- Clé : (etablissement_id, client_id, chantier_id) → chantiers (etablissement_id, client_id, id)
- Contrôle : `devis_brouillon_sans_numero` : `statut <> 'brouillon' OR num_nonnulls(numero, emis_le, date_emission, pdf_empreinte) = 0` — seul un devis jamais numéroté reste un brouillon, qui se supprime
- Contrôle : `devis_emis_complet` : `statut = 'brouillon' OR num_nonnulls(numero, emis_le, date_emission, client_nom, emetteur_nom, emetteur_adresse, emetteur_code_postal, emetteur_ville, emetteur_siret, emetteur_exploitation, emetteur_denomination, emetteur_identite) = 12` — un devis émis porte son numéro, sa date et l'identité imprimée
- Contrôle : `devis_numero_de_sa_serie` : `numero IS NULL OR numero ~ '^DEV-[A-Z0-9]{2,10}-[0-9]{4}-[0-9]{6}$'`
- Contrôle : `devis_dates_apres_l_emission` : `date_emission IS NULL OR (date_validite >= date_emission AND (date_prevue IS NULL OR date_prevue >= date_emission))`
- Contrôle : `devis_periode_prevue` : `date_prevue_debut IS NULL OR (date_prevue IS NOT NULL AND date_prevue_debut < date_prevue)` — une prestation de plusieurs jours a son premier et son dernier jour
- Contrôle : `devis_execution_dite_une_fois` : `num_nonnulls(date_prevue, delai_execution_jours) <= 1 AND (statut = 'brouillon' OR client_statut <> 'particulier' OR num_nonnulls(date_prevue, delai_execution_jours) = 1)` — un devis à un particulier dit sa date ou son délai
- Contrôle : `devis_droit_du_particulier` : `client_statut = 'particulier' OR (NOT depannage AND (client_petit_professionnel OR (retractation_exclue IS NULL AND NOT hors_etablissement AND NOT intervention_urgente)))` — un professionnel n'a ces cases qu'avec cinq salariés au plus
- Contrôle : `devis_petit_professionnel` : `NOT client_petit_professionnel OR client_statut IN ('assujetti', 'non_assujetti')`
- Contrôle : `devis_intervention_urgente` : `NOT intervention_urgente OR hors_etablissement` — la case lève un refus propre au devis signé hors de l'établissement
- Contrôle : `devis_depannage_entier` : `(depannage OR depannage_prix IS NULL) AND (NOT depannage OR statut = 'brouillon' OR lieu_intervention IS NOT NULL)` — un devis de dépannage dit son lieu
- Contrôle : `devis_remise_totale_unique` : `num_nonnulls(remise_totale_pourcentage, remise_totale_montant) <= 1 AND (NOT remise_fidelite OR remise_totale_pourcentage IS NOT NULL)` — en pourcentage ou en euros ; la fidélité est un pourcentage
- Contrôle : `devis_livraison_entiere` : `num_nonnulls(livraison_adresse, livraison_ville, livraison_pays) IN (0, 3) AND (livraison_adresse IS NOT NULL OR num_nonnulls(livraison_complement, livraison_code_postal, transport_par) = 0)` — une adresse de livraison est entière
- Contrôle : `devis_facturation_entiere` : `num_nonnulls(facturation_adresse, facturation_ville, facturation_pays) IN (0, 3) AND (facturation_adresse IS NOT NULL OR num_nonnulls(facturation_complement, facturation_code_postal) = 0)` — une adresse de facturation est entière
- Contrôle : `devis_mentions_travaux_entieres` : `(mention_taux_intermediaire IS NULL) = (mention_taux_intermediaire_reference IS NULL) AND (mention_taux_reduit IS NULL) = (mention_taux_reduit_reference IS NULL)` — une mention a sa référence
- Contrôle : `devis_pays_forme` : `(client_pays IS NULL OR client_pays ~ '^[A-Z]{2}$') AND (livraison_pays IS NULL OR livraison_pays ~ '^[A-Z]{2}$') AND (facturation_pays IS NULL OR facturation_pays ~ '^[A-Z]{2}$')` — code de deux lettres
- Contrôle : `devis_client_identifiants_forme` : `(client_siren IS NULL OR client_siren ~ '^[0-9]{9}$') AND (client_siret IS NULL OR client_siret ~ '^[0-9]{14}$')` — neuf et quatorze chiffres
- Contrôle : `devis_emetteur_identifiants_forme` : `(emetteur_siret IS NULL OR emetteur_siret ~ '^[0-9]{14}$') AND (emetteur_code_postal IS NULL OR emetteur_code_postal ~ '^[0-9]{5}$') AND (emetteur_numero_tva IS NULL OR emetteur_numero_tva ~ '^FR[0-9A-Z]{2}[0-9]{9}$')`
- Contrôle : `devis_pdf_entier` : `(pdf_chemin IS NULL) = (pdf_empreinte IS NULL) AND (pdf_empreinte IS NULL OR pdf_empreinte ~ '^[0-9a-f]{64}$')` — un PDF archivé a son empreinte
- Index : (etablissement_id, date_emission DESC, id DESC) — liste des devis, brouillons en tête
- Index : (etablissement_id, statut, date_emission DESC, id DESC) — liste, filtre « Statut »
- Index : (etablissement_id, vendeur_id, date_emission DESC, id DESC) — devis d'un vendeur
- Index : (etablissement_id, client_id, date_emission DESC, id DESC) — devis d'une fiche client
- Index : (etablissement_id, numero) trigrammes — recherche par numéro
- Index : (etablissement_id, client_nom) trigrammes — recherche par nom du client
- Index : (etablissement_id, statut, date_validite) où `statut IN ('brouillon', 'emis', 'accepte')` — « À faire » des devis, rappels, et tâche qui fait expirer un devis
- Figé : quand `statut <> 'brouillon'` : client_id, vendeur_id, vendeur_nom, remplace_devis_id, chantier_id, client_statut, client_nom, client_adresse, client_complement_adresse, client_code_postal, client_ville, client_pays, client_siren, client_siret, client_numero_tva, client_identifiant_etranger, client_numero_tgca, client_petit_professionnel, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, transport_par, livraison_corse, facturation_adresse, facturation_complement, facturation_code_postal, facturation_ville, facturation_pays, reference_client, nature_operation, franchise_en_base, date_validite, date_prevue_debut, date_prevue, delai_execution_jours, retractation_exclue, hors_etablissement, intervention_urgente, depannage, depannage_prix, lieu_intervention, mention_taux_intermediaire, mention_taux_intermediaire_reference, mention_taux_reduit, mention_taux_reduit_reference, attestation_assurance_id, emetteur_nom, emetteur_adresse, emetteur_complement_adresse, emetteur_code_postal, emetteur_ville, emetteur_siret, emetteur_email, emetteur_telephone, emetteur_exploitation, emetteur_denomination, emetteur_identite, emetteur_numero_tva, emetteur_numero_tgca, emetteur_assurance, emetteur_mediateur, conditions_paiement, notes, numero, emis_le, date_emission, remise_totale_pourcentage, remise_totale_montant, remise_fidelite, total_ht, total_tva, total_ttc_marge — un devis émis ne se modifie plus ; un changement est une nouvelle version
- Figé : quand `statut IN ('refuse', 'expire', 'remplace', 'retracte')` : statut — un devis refusé, expiré, remplacé ou rétracté reste tel
- Figé : quand `pdf_empreinte IS NOT NULL` : pdf_chemin, pdf_empreinte — le PDF archivé ne se remplace pas
- Déclencheur : `devis_20_suite_des_etats` : refuse tout passage hors de brouillon à émis, émis à accepté, refusé, expiré ou remplacé, accepté à converti, remplacé ou rétracté, converti à rétracté, et une réponse sans sa ligne de `liens_des_devis`
- Déclencheur : `devis_20_totaux_des_lignes` : en fin de transaction, refuse un devis émis sans aucune ligne ou dont un total n'est pas la somme de ses lignes
- Déclencheur : `devis_20_emission_permise` : refuse une émission dans une société non validée ou en lecture seule, dans un établissement qui n'est pas actif, ou avant le choix du régime de TVA
- Déclencheur : `devis_20_avenant_d_un_chantier_ouvert` : refuse un avenant à un chantier soldé
- Déclencheur : `devis_20_jamais_dans_un_cabinet` : refuse un devis dans un établissement d'un cabinet d'expertise comptable
