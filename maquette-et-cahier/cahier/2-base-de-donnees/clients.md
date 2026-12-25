# clients

- Niveau : Établissement
- Partie : etablissement/clients
- Reprend : `database/migrations/2026_10_02_200001_create_clients_table.php`
- Rôle : fiche d'un client de l'établissement, particulier ou professionnel, ou son client comptoir ; dans un cabinet, fiche née du dossier d'un client lié.
- Règles : catalogue.md:18-34,61-65,75-80, tables-de-la-base-suite.md:14,15,19, territoires-et-ventes-hors-de-france.md:24, vitesse-et-tables-de-totaux.md:60,79,80, conservation-et-effacements.md:38,43, tableau-de-bord.md:57, devis.md:66, demandes-repetees.md:30
- Droits : ajouter, modifier (type_client, nom, pays, territoire_hors_union, statut, siren, siret, numero_tva, identifiant_etranger, code_service, numero_tgca, cinq_salaries, nom_contact, adresse, complement_adresse, code_postal, ville, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, facturation_adresse, telephone, email, delai_paiement_jours, fin_de_mois, mode_paiement_prefere, factures_papier_le, notes, archive_le, doublon_de_id, anonymise_le, anonymisation_refusee_le, limitee_le, limitee_motif, modifie_le, modifie_par_id, a_encaisser, solde_crediteur, dernier_achat_le, derniere_activite_le)
- Formulaire : nom, type_client, pays, territoire_hors_union, statut, siren, siret, numero_tva, identifiant_etranger, code_service, numero_tgca, cinq_salaries, nom_contact, adresse, complement_adresse, code_postal, ville, livraison_adresse, livraison_complement, livraison_code_postal, livraison_ville, livraison_pays, facturation_adresse, telephone, email, delai_paiement_jours, fin_de_mois, mode_paiement_prefere, notes
- Conservation : jamais supprimée ; le nom de contact d'un professionnel s'efface trois ans après la dernière activité ; la fiche d'un particulier ou d'un entrepreneur individuel s'anonymise

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| type_societe | liste(entreprise, cabinet) | non | — | type de la société de l'établissement |
| dossier_id | → dossiers_cabinet | oui | — | dossier du client lié ; exigé dans un cabinet, vide partout ailleurs, jamais montré |
| comptoir | booléen | non | false | client comptoir de l'établissement, ni listé, ni choisi, ni modifié |
| type_client | liste(particulier, professionnel) | non | particulier | particulier ou professionnel |
| nom | texte(1,200) | non | — | nom ou dénomination ; « Client anonymisé » après l'anonymisation |
| nom_cle | clé(nom) | non | — | nom sans casse ni accents |
| pays | texte(2) | non | FR | code du pays ou du territoire ; la métropole et l'outre-mer (FR, GP, MQ, GF, RE, YT, MF, BL, PM) sont établis en France |
| territoire_hors_union | liste(canaries, ceuta, melilla, aland, athos, heligoland, busingen, livigno, campione) | oui | — | territoire hors de l'Union pour la TVA, dans un pays de l'Union : une vente vers lui est une exportation |
| statut | liste(assujetti, non_assujetti, entite_publique) | oui | — | statut d'un professionnel établi en France, qui décide du circuit de ses factures |
| siren | texte(9) | oui | — | SIREN d'un professionnel établi en France |
| siret | texte(14) | oui | — | SIRET, exigé pour une entité publique |
| numero_tva | texte(4,14) | oui | — | n° de TVA intracommunautaire, sans séparateurs |
| identifiant_etranger | texte(1,50) | oui | — | autre identifiant d'un professionnel établi hors de France |
| code_service | texte(1,100) | oui | — | code du service d'une entité publique chargé du paiement |
| numero_tgca | texte(1,30) | oui | — | n° d'identification TGCA d'un professionnel, dans un établissement de Saint-Martin |
| cinq_salaries | booléen | non | false | « Cinq salariés au plus, achat hors de son activité principale », sur la déclaration du client |
| nom_contact | texte(1,100) | oui | — | personne à qui s'adressent la facture et le devis |
| adresse | texte(1,255) | oui | — | adresse |
| complement_adresse | texte(1,255) | oui | — | complément de l'adresse |
| code_postal | texte(1,10) | oui | — | code postal |
| ville | texte(1,100) | oui | — | ville |
| livraison_adresse | texte(1,255) | oui | — | adresse de livraison ; vide : son adresse |
| livraison_complement | texte(1,255) | oui | — | complément de l'adresse de livraison |
| livraison_code_postal | texte(1,10) | oui | — | code postal de livraison |
| livraison_ville | texte(1,100) | oui | — | ville de livraison |
| livraison_pays | texte(2) | oui | — | pays ou territoire de livraison |
| facturation_adresse | texte(1,500) | oui | — | adresse de facturation entière, telle qu'elle s'imprime ; vide : son adresse |
| telephone | texte(1,30) | oui | — | téléphone |
| email | texte(3,254) | oui | — | adresse où partent ses factures et ses relances |
| email_cle | clé(email) | oui | — | adresse e-mail sans casse |
| delai_paiement_jours | petit(0,365) | oui | — | délai de paiement en jours ; vide : celui de l'établissement |
| fin_de_mois | booléen | non | false | délai compté fin de mois |
| mode_paiement_prefere | liste(especes, carte_bancaire, cheque, virement, prelevement, titres_restaurant, cheques_vacances) | oui | — | mode présélectionné à l'encaissement |
| factures_papier_le | instant | oui | — | « Préfère recevoir ses factures sur papier » cochée à cet instant ; vide : la case est décochée |
| notes | texte(1,1000) | oui | — | ce qui sert à la vente |
| import_fichier_id | → imports_fichiers | oui | — | import qui a créé la fiche, avec sa date, son fichier et sa source |
| archive_le | instant | oui | — | archivage : la fiche n'est plus proposée et se restaure |
| doublon_de_id | → clients | oui | — | fiche gardée, pour un doublon archivé |
| anonymise_le | instant | oui | — | anonymisation, définitive |
| anonymisation_refusee_le | instant | oui | — | dernier refus d'une anonymisation ; vide après l'anonymisation |
| limitee_le | instant | oui | — | début de l'« Utilisation limitée » en cours ; vide une fois levée |
| limitee_motif | liste(exactitude_contestee, traitement_illicite, droit_en_justice, opposition_en_examen) | oui | — | motif de l'« Utilisation limitée » |
| cree_par_id | → users | oui | — | compte qui a créé la fiche ; vide pour le client comptoir |
| modifie_le | instant | oui | — | dernière modification de la fiche par une personne |
| modifie_par_id | → users | oui | — | compte de cette modification |
| derniere_activite_le | instant | non | — | dernier document, paiement ou changement de la fiche, écrit dans sa transaction ; la création pour le client comptoir |
| a_encaisser | centimes(0,99999999999999) | non | 0 | restes dus de ses factures ouvertes et de ses reçus d'acompte, tenus dans la transaction de chaque facture, avoir et paiement |
| solde_crediteur | centimes(0,99999999999999) | non | 0 | crédits d'avoir qui lui restent, tenus de même |
| dernier_achat_le | instant | oui | — | émission de sa dernière facture ou de son dernier ticket ; vide pour le client comptoir |

- Clé : (societe_id, type_societe) → societes (id, type)
- Unique : `clients_un_comptoir` : (etablissement_id) où `comptoir`
- Unique : (etablissement_id, dossier_id)
- Contrôle : `clients_dossier_d_un_cabinet` : `(type_societe = 'cabinet') = (dossier_id IS NOT NULL)`
- Contrôle : `clients_comptoir_anonyme` : `NOT comptoir OR (type_societe = 'entreprise' AND type_client = 'particulier' AND archive_le IS NULL AND anonymise_le IS NULL AND limitee_le IS NULL AND num_nonnulls(telephone, email, adresse, nom_contact, notes, dernier_achat_le) = 0 AND a_encaisser = 0 AND solde_crediteur = 0)` — aucun dans un cabinet ; il ne s'archive jamais, et aucun ticket n'écrit sa ligne
- Contrôle : `clients_nom_ecrit` : `nom ~ '\S'`
- Contrôle : `clients_pays_forme` : `pays ~ '^[A-Z]{2}$' AND (livraison_pays IS NULL OR livraison_pays ~ '^[A-Z]{2}$')`
- Contrôle : `clients_territoire_de_son_pays` : `territoire_hors_union IS NULL OR pays = CASE WHEN territoire_hors_union IN ('canaries', 'ceuta', 'melilla') THEN 'ES' WHEN territoire_hors_union = 'aland' THEN 'FI' WHEN territoire_hors_union = 'athos' THEN 'GR' WHEN territoire_hors_union IN ('heligoland', 'busingen') THEN 'DE' ELSE 'IT' END`
- Contrôle : `clients_siren_forme` : `siren IS NULL OR siren ~ '^[0-9]{9}$'`
- Contrôle : `clients_siret_de_son_siren` : `siret IS NULL OR (siren IS NOT NULL AND siret ~ '^[0-9]{14}$' AND left(siret, 9) = siren)`
- Contrôle : `clients_numero_tva_forme` : `numero_tva IS NULL OR (numero_tva ~ '^[A-Z]{2}[0-9A-Z+*]{2,12}$' AND left(numero_tva, 2) <> 'GR')` — le préfixe de la Grèce est EL
- Contrôle : `clients_professionnel_identifie` : `type_client = 'particulier' OR CASE WHEN pays IN ('FR', 'GP', 'MQ', 'GF', 'RE', 'YT', 'MF', 'BL', 'PM') THEN siren IS NOT NULL AND identifiant_etranger IS NULL ELSE siren IS NULL AND num_nonnulls(numero_tva, identifiant_etranger) >= 1 END` — un SIREN en France, un n° de TVA ou un autre identifiant ailleurs
- Contrôle : `clients_statut_d_un_professionnel_de_france` : `(statut IS NOT NULL) = (type_client = 'professionnel' AND pays IN ('FR', 'GP', 'MQ', 'GF', 'RE', 'YT', 'MF', 'BL', 'PM'))`
- Contrôle : `clients_particulier_sans_identifiant` : `type_client = 'professionnel' OR (num_nonnulls(siren, siret, numero_tva, identifiant_etranger, code_service, numero_tgca) = 0 AND NOT cinq_salaries AND NOT fin_de_mois)`
- Contrôle : `clients_entite_publique` : `CASE WHEN statut IS NOT DISTINCT FROM 'entite_publique' THEN siret IS NOT NULL ELSE code_service IS NULL END`
- Contrôle : `clients_delai_permis` : `(delai_paiement_jours IS NOT NULL OR NOT fin_de_mois) AND (delai_paiement_jours IS NULL OR delai_paiement_jours <= CASE WHEN type_client = 'particulier' THEN 365 WHEN fin_de_mois THEN 45 ELSE 60 END)`
- Contrôle : `clients_email_forme` : `email IS NULL OR email ~ '^[^@\s]+@[^@\s]+$'`
- Contrôle : `clients_livraison_complete` : `num_nonnulls(livraison_adresse, livraison_ville, livraison_pays) IN (0, 3) AND (livraison_adresse IS NOT NULL OR num_nonnulls(livraison_complement, livraison_code_postal) = 0)`
- Contrôle : `clients_doublon_archive` : `doublon_de_id IS NULL OR (archive_le IS NOT NULL AND doublon_de_id <> id)`
- Contrôle : `clients_anonymise_vide` : `anonymise_le IS NULL OR (nom = 'Client anonymisé' AND anonymisation_refusee_le IS NULL AND num_nonnulls(nom_contact, adresse, complement_adresse, code_postal, ville, livraison_adresse, facturation_adresse, telephone, email, notes) = 0)` — seul reste le SIREN d'un entrepreneur individuel
- Contrôle : `clients_limitation_motivee` : `(limitee_le IS NULL) = (limitee_motif IS NULL)`
- Contrôle : `clients_modification_signee` : `(modifie_le IS NULL) = (modifie_par_id IS NULL)`
- Index : (etablissement_id, nom_cle, id) où `NOT comptoir` — liste avec les archivés ; recherche d'une personne par son nom
- Index : (etablissement_id, type_client, nom_cle, id) où `archive_le IS NULL AND NOT comptoir` — liste et sélecteurs des clients, filtres « Particuliers » et « Professionnels », et leurs compteurs
- Index : (etablissement_id, nom_cle, id) où `archive_le IS NOT NULL` — filtre « Seulement les archivés »
- Index : (etablissement_id, a_encaisser DESC, id DESC) où `archive_le IS NULL AND NOT comptoir` — tri « À encaisser », et la tuile des clients qui ont une facture ouverte
- Index : (etablissement_id, solde_crediteur DESC, id DESC) où `archive_le IS NULL AND NOT comptoir` — tri « Solde créditeur » et tuile « Crédit d'avoir »
- Index : (etablissement_id, dernier_achat_le DESC NULLS LAST, id DESC) où `archive_le IS NULL AND NOT comptoir` — tri « Dernier achat »
- Index : (etablissement_id, nom_cle) trigrammes — recherche d'un client dans la liste, à la caisse et sur un document
- Index : (etablissement_id, email_cle) où `email IS NOT NULL` — recherche d'une personne par son adresse e-mail
- Index : (etablissement_id, siren) où `siren IS NOT NULL` — doublon à la saisie et à l'import
- Index : (etablissement_id, derniere_activite_le, id) où `nom_contact IS NOT NULL AND type_client = 'professionnel'` — tâche de nuit, noms de contact à effacer après trois ans
- Index : (etablissement_id, derniere_activite_le, id) où `type_client = 'particulier' AND anonymise_le IS NULL AND NOT comptoir` — « À faire », fiches à anonymiser
- Index : (etablissement_id, anonymisation_refusee_le, id) où `anonymisation_refusee_le IS NOT NULL AND anonymise_le IS NULL` — « À faire », anonymisation devenue possible
- Figé : toujours : type_societe, dossier_id, comptoir, import_fichier_id, cree_par_id — l'origine d'une fiche ne change jamais
- Figé : quand `anonymise_le IS NOT NULL` : anonymise_le, type_client, nom, nom_contact, adresse, complement_adresse, code_postal, ville, livraison_adresse, facturation_adresse, telephone, email, notes, siren — une anonymisation est définitive
- Figé : quand `comptoir` : nom, type_client, pays, archive_le — le client comptoir ne se modifie pas
- Déclencheur : `clients_20_client_lie` : dans un cabinet, refuse la naissance d'une fiche dont le dossier n'a pas de lien actif, lu par `verrouiller_lien_actif`, et, à la naissance comme au changement de l'une d'elles, une dénomination, un SIREN ou une adresse qui ne sont pas ceux du dossier
- Déclencheur : `clients_20_pas_la_societe` : refuse le SIREN de la société elle-même, saisi seul, dans un SIRET ou dans un n° de TVA français
- Déclencheur : `clients_20_anonymisation_permise` : refuse d'anonymiser une fiche qui a une facture due, un devis envoyé sans réponse ou un document en brouillon
