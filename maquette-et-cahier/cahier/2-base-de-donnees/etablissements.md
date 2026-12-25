# etablissements

- Niveau : Société
- Partie : societe/etablissements
- Reprend : `database/migrations/0001_01_01_000000_create_magasins_table.php` (`magasins`)
- Rôle : un établissement d'une société (un SIRET), avec son adresse, ses activités et ses paramètres locaux ; la ligne naît par `creer_une_societe` ou `creer_un_etablissement`, qui la rendent : son identifiant ne peut figurer d'avance parmi les établissements où écrire du contexte.
- Règles : tables-de-la-base.md:35, societe-et-etablissements.md:25, societe-et-etablissements.md:26, societe-et-etablissements.md:28, societe-et-etablissements.md:40, societe-et-etablissements.md:44, societe-et-etablissements.md:46, societe-et-etablissements.md:93, societe-et-etablissements.md:96, societe-et-etablissements.md:97, societe-et-etablissements.md:105, societe-et-etablissements.md:107, inscription-et-verification.md:53, inscription-et-verification.md:54, inscription-et-verification.md:55, inscription-et-verification.md:57, inscription-et-verification.md:60, activites-et-limites.md:18, activites-et-limites.md:19, activites-et-limites.md:20, activites-et-limites.md:43, documents-de-vente.md:46, documents-de-vente.md:57, devis.md:34,57, prix-et-tva.md:54, caisse-et-clotures.md:24,26,28,104, hebergement-chantiers-location.md:36,44,47, cabinets.md:100, territoires-et-ventes-hors-de-france.md:40, emails-audit-fichiers.md:18, emails-audit-fichiers.md:19, isolation-et-lectures.md:85, abonnements.md:91, abonnements-formules.md:36, vitesse-et-tables-de-totaux.md:96
- Droits : modifier (nom, code, siret, siret_verifie_le, adresse, complement_adresse, code_postal, ville, code_commune, diffusion_partielle, territoire, code_activite, nomenclature_activite, revente_articles, objets_occasion, restauration, hebergement, chantiers, location, cantine, numero_enregistrement_hebergeur, email, telephone, exploitation, references_acheteur, est_siege, est_etablissement_principal, statut, motif_fermeture, suspendu_le, taxe_sejour_mode, taxe_sejour_perception, taxe_sejour_jour_reversement, taxe_sejour_beneficiaire, moyens_refuses, ticket_format, comptage_propose, validite_devis_jours, relances_automatiques, delais_relance, relancer_aussi_les_particuliers, delai_paiement_jours, mention_penalites_retard, mention_indemnite_recouvrement, mention_escompte, depannage_a_domicile, prix_du_devis_de_depannage, fin_de_mois, conditions_paiement_devis, textes_relance, retenue_taux_defaut, retenue_mode_defaut, plateformes_habilitees)
- Formulaire : nom, code, siret, adresse, complement_adresse, code_postal, revente_articles, objets_occasion, restauration, hebergement, chantiers, location, cantine, numero_enregistrement_hebergeur, email, telephone, exploitation, references_acheteur, est_etablissement_principal, taxe_sejour_mode, taxe_sejour_perception, taxe_sejour_jour_reversement, taxe_sejour_beneficiaire, moyens_refuses, ticket_format, comptage_propose, validite_devis_jours, relances_automatiques, delais_relance, relancer_aussi_les_particuliers, delai_paiement_jours, mention_penalites_retard, mention_indemnite_recouvrement, mention_escompte, depannage_a_domicile, prix_du_devis_de_depannage, fin_de_mois, conditions_paiement_devis, textes_relance, retenue_taux_defaut, retenue_mode_defaut, plateformes_habilitees
- Conservation : jamais supprimé ; à l'effacement de la société, la ligne garde son SIRET, son code et ses dates, tout le reste se vide ou reprend sa valeur de départ

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nom | texte(1,150) | non | — | nom de l'établissement, imprimé en tête de ses documents |
| code | texte(2,10) | non | — | code court inséré dans les numéros de ses documents, définitif dès le premier |
| siret | texte(14,14) | non | — | SIRET actuel, du SIREN de la société |
| siret_verifie_le | instant | oui | — | dernière lecture concluante de ce SIRET, actif, au répertoire Sirene |
| adresse | texte(1,255) | oui | — | numéro et voie, du répertoire Sirene, ou tapés en diffusion partielle |
| complement_adresse | texte(1,255) | oui | — | complément d'adresse |
| code_postal | texte(5,5) | oui | — | code postal |
| ville | texte(1,100) | oui | — | ville, du répertoire Sirene |
| code_commune | texte(5,5) | oui | — | code officiel géographique de la commune, du répertoire Sirene ; il donne le territoire |
| diffusion_partielle | booléen | non | false | le répertoire Sirene ne diffuse que la commune et le code d'activité : la voie, le complément et le code postal se tapent |
| territoire | liste(metropole, corse, guadeloupe, martinique, reunion, guyane, mayotte, saint_martin, saint_barthelemy, saint_pierre_et_miquelon) | oui | — | territoire fixé par le premier contrôle concluant ; il donne les taxes, l'heure et le calendrier |
| code_activite | texte(1,6) | oui | — | code d'activité de l'établissement, tel que le répertoire Sirene le donne |
| nomenclature_activite | liste(naf_rev2, naf_2025) | oui | — | nomenclature de ce code |
| revente_articles | booléen | non | false | activité « Revente d'articles » |
| objets_occasion | booléen | non | false | activité « Objets d'occasion » |
| restauration | booléen | non | false | activité « Restauration » |
| hebergement | booléen | non | false | activité « Hébergement » |
| chantiers | booléen | non | false | activité « Chantiers » |
| location | booléen | non | false | activité « Location » |
| cantine | booléen | non | false | cantine d'entreprise ou administrative, dont les repas ont leur propre taux |
| numero_enregistrement_hebergeur | texte(13,13) | oui | — | numéro d'enregistrement d'un meublé de tourisme ou d'une chambre d'hôtes |
| email | texte(3,150) | oui | — | adresse e-mail imprimée et adresse de réponse |
| telephone | texte(1,30) | oui | — | téléphone imprimé |
| exploitation | liste(propre, location_gerance, gerance_mandat) | non | propre | exploitation du fonds, imprimée après l'adresse quand elle n'est pas en propre |
| references_acheteur | liste de texte | oui | — | références d'acheteur données aux fournisseurs, qui attribuent une facture reçue à l'établissement |
| est_siege | booléen | non | false | établissement siège, lu au répertoire Sirene ; l'établissement compris du forfait en dépend |
| est_etablissement_principal | booléen | non | false | indication que la société choisit, distincte du siège ; ne se montre qu'au propriétaire et à l'administrateur de tous les établissements |
| statut | liste(actif, suspendu, ferme) | non | actif | état de l'établissement |
| motif_fermeture | liste(temporaire, cessation, cession) | oui | — | raison de la fermeture |
| suspendu_le | instant | oui | — | début de la suspension par l'éditeur ; une fermeture et une réouverture ne la lèvent pas |
| taxe_sejour_mode | liste(reel, forfait, sans) | oui | — | taxe de séjour d'un établissement « Hébergement » : au réel, au forfait, ou commune qui n'en a pas ; vide tant qu'elle n'est pas réglée |
| taxe_sejour_perception | liste(mensuelle, trimestrielle, annuelle) | oui | — | période de perception que fixe la délibération |
| taxe_sejour_jour_reversement | petit(1,31) | oui | — | jour du reversement dans le mois qui suit la période, selon la délibération |
| taxe_sejour_beneficiaire | texte(1,150) | oui | — | commune ou intercommunalité proposée au reversement |
| plateformes_habilitees | liste de texte | non | '{}' | plateformes que l'établissement a habilitées à collecter la taxe de séjour, proposées sur le séjour |
| moyens_refuses | liste de texte | non | '{}' | moyens de paiement que la caisse de l'établissement ne propose pas ; jamais les espèces |
| ticket_format | liste(ticket, a4) | non | ticket | ticket de 80 mm ou page A4, à l'impression d'un ticket de vente |
| comptage_propose | booléen | non | true | le comptage, facultatif, se propose à la fermeture d'une caisse personnelle |
| validite_devis_jours | petit(1,365) | non | 30 | « Validité par défaut des devis », en jours, que chaque devis change |
| conditions_paiement_devis | texte(1,1000) | oui | — | « Conditions de paiement par défaut », que chaque devis change |
| relances_automatiques | booléen | non | false | relances automatiques des factures échues |
| delais_relance | liste de petit | non | — | jours après l'échéance où part chaque relance, dans l'ordre |
| textes_relance | liste de texte | oui | — | texte de chaque relance, dans l'ordre des délais ; vide, ceux que PILIQI propose |
| relancer_aussi_les_particuliers | booléen | non | false | les relances automatiques partent aussi aux particuliers |
| delai_paiement_jours | petit(0,60) | non | 30 | échéance proposée, en jours après l'émission |
| fin_de_mois | booléen | non | false | échéance au dernier jour du mois où tombe l'émission plus le délai |
| mention_penalites_retard | texte(1,500) | non | — | mention des pénalités de retard |
| mention_indemnite_recouvrement | texte(1,500) | non | — | mention de l'indemnité forfaitaire de recouvrement |
| mention_escompte | texte(1,500) | non | — | mention de l'escompte |
| depannage_a_domicile | booléen | non | false | dépannage, réparation ou entretien à domicile : le devis porte ses mentions propres |
| prix_du_devis_de_depannage | centimes(1,99999999) | oui | — | prix TTC du devis de dépannage ; vide, le devis est gratuit |
| retenue_taux_defaut | taux(1,500) | oui | — | taux de retenue de garantie proposé à chaque nouveau chantier, 5 % au plus |
| retenue_mode_defaut | liste(retenue, caution, consignation) | oui | — | retenue déduite, caution bancaire ou consignation proposée à chaque nouveau chantier |

- Unique : (societe_id, code)
- Unique : `etablissements_un_principal_par_societe` : (societe_id) où `est_etablissement_principal`
- Unique : `etablissements_un_siege_par_societe` : (societe_id) où `est_siege`
- Unique : `etablissements_siret_par_societe` : (societe_id, siret) où `statut <> 'ferme' OR motif_fermeture = 'temporaire'`
- Contrôle : `etablissements_nom_ecrit` : `nom ~ '\S'` — jamais des espaces seuls
- Contrôle : `etablissements_code_forme` : `code ~ '^[A-Z0-9]{2,10}$'` — capitales et chiffres
- Contrôle : `etablissements_siret_forme` : `siret ~ '^[0-9]{14}$'` — quatorze chiffres
- Contrôle : `etablissements_code_postal_forme` : `code_postal IS NULL OR code_postal ~ '^[0-9]{5}$'` — cinq chiffres
- Contrôle : `etablissements_code_commune_forme` : `code_commune IS NULL OR code_commune ~ '^([0-9]{5}|2[AB][0-9]{3})$'` — code de la commune, Corse comprise
- Contrôle : `etablissements_code_activite_et_nomenclature` : `(code_activite IS NULL) = (nomenclature_activite IS NULL)` — un code va avec sa nomenclature
- Contrôle : `etablissements_occasion_avec_articles` : `NOT objets_occasion OR revente_articles` — « Objets d'occasion » exige « Revente d'articles »
- Contrôle : `etablissements_cantine_en_restauration` : `NOT cantine OR restauration` — une cantine est un établissement « Restauration »
- Contrôle : `etablissements_numero_enregistrement_forme` : `numero_enregistrement_hebergeur IS NULL OR numero_enregistrement_hebergeur ~ '^[0-9]{13}$'` — treize chiffres
- Contrôle : `etablissements_adresse_en_diffusion_partielle` : `NOT diffusion_partielle OR (adresse IS NOT NULL AND adresse ~ '\S' AND code_postal IS NOT NULL)` — l'adresse tapée est obligatoire
- Contrôle : `etablissements_references_acheteur_lisibles` : `references_acheteur IS NULL OR (cardinality(references_acheteur) BETWEEN 1 AND 50 AND array_position(references_acheteur, NULL) IS NULL)` — au plus cinquante références
- Contrôle : `etablissements_delais_relance_nombre` : `cardinality(delais_relance) BETWEEN 1 AND 5 AND array_position(delais_relance, NULL) IS NULL` — une à cinq relances
- Contrôle : `etablissements_textes_relance_un_par_delai` : `textes_relance IS NULL OR (cardinality(textes_relance) = cardinality(delais_relance) AND array_position(textes_relance, NULL) IS NULL)` — un texte par relance
- Contrôle : `etablissements_fin_de_mois_45_jours` : `NOT fin_de_mois OR delai_paiement_jours <= 45` — « Fin de mois » limite le délai à quarante-cinq jours
- Contrôle : `etablissements_retenue_par_defaut` : `num_nonnulls(retenue_taux_defaut, retenue_mode_defaut) IN (0, 2)` — le taux et le mode vont ensemble
- Contrôle : `etablissements_plateformes_habilitees_lisibles` : `cardinality(plateformes_habilitees) <= 20 AND array_position(plateformes_habilitees, NULL) IS NULL AND (hebergement OR cardinality(plateformes_habilitees) = 0)` — au plus vingt plateformes, d'un établissement « Hébergement »
- Contrôle : `etablissements_taxe_sejour_reglee` : `CASE WHEN taxe_sejour_mode IS NULL THEN num_nonnulls(taxe_sejour_perception, taxe_sejour_jour_reversement, taxe_sejour_beneficiaire) = 0 ELSE hebergement AND CASE WHEN taxe_sejour_mode = 'reel' THEN num_nonnulls(taxe_sejour_perception, taxe_sejour_jour_reversement) = 2 ELSE num_nonnulls(taxe_sejour_perception, taxe_sejour_jour_reversement, taxe_sejour_beneficiaire) = 0 END END` — seule la taxe au réel a ses périodes et son reversement
- Contrôle : `etablissements_moyens_refuses_connus` : `moyens_refuses <@ ARRAY['carte_bancaire', 'cheque', 'virement', 'titres_restaurant', 'cheques_vacances'] AND cardinality(moyens_refuses) <= 5` — les espèces restent toujours acceptées
- Contrôle : `etablissements_mentions_ecrites` : `mention_penalites_retard ~ '\S' AND mention_indemnite_recouvrement ~ '\S' AND mention_escompte ~ '\S'` — les mentions obligatoires ne se vident pas
- Contrôle : `etablissements_fermeture_motivee` : `(statut = 'ferme') = (motif_fermeture IS NOT NULL)` — une fermeture a son motif
- Contrôle : `etablissements_suspension_datee` : `(statut <> 'suspendu' OR suspendu_le IS NOT NULL) AND (statut <> 'actif' OR suspendu_le IS NULL)` — un établissement fermé peut rester suspendu
- Index : (statut) — nombre d'établissements par état, statistiques de l'éditeur
- Déclencheur : `etablissements_20_siret_du_siren` : refuse un SIRET qui ne commence pas par le SIREN de la société
- Déclencheur : `etablissements_20_activites_hors_cabinet` : refuse toute activité et tout moyen de paiement refusé dans une société de type cabinet
- Déclencheur : `etablissements_20_activites_gardees` : refuse de décocher une activité dont l'établissement a déjà une donnée, brouillons compris (produits suivis, achats, avoirs fournisseur ou inventaire d'ouverture ; livre de police ; lignes « Sur place » ou « À emporter » ; séjours ou taxe de séjour ; chantiers ; contrats ou dépôts de garantie), ou dont une autorisation cochée dépend (famille « articles », inscription au livre de police)
- Déclencheur : `etablissements_20_code_definitif` : refuse le changement du code dès qu'un document de l'établissement est numéroté, et un code déjà porté par un établissement d'une autre inscription qui a pris le même SIREN, ou qui a eu un SIRET de ce SIREN, lu par `unicite_prise`
- Déclencheur : `etablissements_20_territoire_fixe` : refuse de vider un territoire posé, et de le changer dès qu'un document de l'établissement est numéroté
- Déclencheur : `etablissements_20_adresse_du_repertoire` : refuse le changement de l'adresse, du complément, du code postal, de la commune ou de la ville sans changement de SIRET, sauf leur première lecture au répertoire Sirene, l'effacement de la société et, en diffusion partielle, le changement de l'adresse, du complément et du code postal
- Déclencheur : `etablissements_20_delais_relance_croissants` : refuse un délai de relance hors de 1 à 365 jours ou qui n'est pas plus grand que le précédent
- Déclencheur : `etablissements_20_ferme_en_lecture_seule` : refuse toute modification d'un établissement fermé, hors sa réouverture, son passage à la cession, la pose ou la levée de sa suspension et l'effacement de sa société
- Déclencheur : `etablissements_20_cede_definitif` : refuse de rouvrir un établissement cédé et de changer son motif de fermeture
