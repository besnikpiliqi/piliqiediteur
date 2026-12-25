# avoirs

- Niveau : Établissement
- Partie : etablissement/avoirs
- Reprend : `database/migrations/2026_10_05_100001_create_avoirs_table.php`
- Rôle : avoir émis, qui corrige des lignes de factures ou de tickets et donne un crédit au client ; celui du client comptoir est un bon d'avoir.
- Règles : documents-de-vente.md:27-37, documents-de-vente.md:122-128, prix-et-tva.md:105-122, tva-sur-la-marge.md:29, paiements-et-avoirs.md:58-72, hebergement-chantiers-location.md:46, territoires-et-ventes-hors-de-france.md:99-113, facture-electronique.md:110, tables-de-la-base-suite.md:15, caisse-et-clotures.md:46, vitesse-et-tables-de-totaux.md:35, tables-de-la-base-suite.md:14
- Droits : ajouter, modifier (credit_restant, codes_faux, bloque_jusqu_au, cloture_caisse_id, pdf_chemin, pdf_empreinte)
- Formulaire : client_id, sorte, motif, rembourser_avant, autre_moyen_accepte
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(retour, retractation, non_conformite, annulation_ticket, acompte, regularisation, interne) | non | — | retour ou geste ordinaire, rétractation d'un particulier, résolution pour défaut de conformité, annulation d'un ticket transformé, acompte rendu, régularisation d'une vente sans preuve ou par la procédure de l'éditeur, ou avoir interne d'« Annuler et refaire », jamais transmis |
| client_id | → clients | non | — | client, celui des factures corrigées |
| vendeur_id | → users | non | — | compte à qui l'avoir compte |
| vendeur_nom | texte(1,255) | non | — | son nom à l'émission |
| facture_annulee_id | → factures | oui | — | ticket transformé ou facture refaite que cet avoir annule en entier |
| recu_acompte_id | → recus_paiement | oui | — | reçu d'acompte d'un particulier que cet avoir rend |
| bordereau_detaxe_id | → bordereaux_detaxe | oui | — | bordereau visé du ticket corrigé : l'avoir rend le prix sans TVA |
| motif | texte(1,500) | non | — | motif imprimé |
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
| numero | texte(1,40) | non | — | numéro de la série « AV » |
| emis_le | instant | non | — | instant de l'émission ; un avoir naît émis, avec ses lignes, dans une seule transaction |
| date_emission | jour | non | — | date du document, au calendrier de l'établissement |
| total_ht | centimes(0,99999999999) | non | — | somme des HT des lignes de biens et de services au régime général, en positif |
| total_tva | centimes(0,99999999999) | non | — | somme des TVA de ces mêmes lignes |
| total_ttc_marge | centimes(0,99999999999) | non | — | somme des TTC des lignes sur la marge |
| total_ttc | calculé centimes : `total_ht + total_tva + total_ttc_marge` | non | — | TTC des ventes rendues |
| total_debours | centimes(0,99999999999) | non | 0 | débours rendus, hors vente |
| total_taxe_sejour | centimes(0,99999999999) | non | 0 | taxe de séjour rendue, hors vente |
| total_rendu | calculé centimes : `total_ht + total_tva + total_ttc_marge + total_debours + total_taxe_sejour` | non | — | crédit que donne l'avoir |
| credit_restant | centimes(0,99999999999) | non | — | crédit ni imputé ni remboursé, changé dans la transaction de chaque imputation, remboursement noté et contre-passation ; il naît, pour une facture refaite, sans la part de ses acomptes déduits, que la nouvelle facture déduit de nouveau |
| rembourser_avant | jour | oui | — | dernier jour du remboursement, quatorze jours après la rétractation reçue ou le bien rendu |
| autre_moyen_accepte | booléen | non | false | case « Accord exprès du client pour un autre moyen » |
| code_controle | texte(1,500) | oui | — | code de contrôle de huit caractères d'un bon d'avoir, chiffré par l'application ; vide : l'avoir n'est pas un bon |
| codes_faux | petit(0,5) | non | 0 | codes faux de suite présentés pour ce bon |
| bloque_jusqu_au | jour | oui | — | jour où un bon bloqué par cinq codes faux s'utilise de nouveau |
| periode_taxe_sejour_id | → periodes_taxe_sejour | oui | — | période de la date de l'avoir, où sa taxe de séjour se déduit |
| cloture_caisse_id | → clotures_caisse | oui | — | clôture du jour qui compte l'avoir |
| pdf_chemin | texte(1,255) | oui | — | PDF archivé à l'émission, clé tirée au hasard dans l'espace de l'établissement |
| pdf_empreinte | texte(64) | oui | — | empreinte SHA-256 de ce PDF |

- Unique : (etablissement_id, numero)
- Unique : (etablissement_id, facture_annulee_id)
- Clé : (etablissement_id, client_id, recu_acompte_id) → recus_paiement (etablissement_id, client_id, id)
- Contrôle : `avoirs_numero_de_sa_serie` : `numero ~ '^AV-[A-Z0-9]{2,10}-[0-9]{4}-[0-9]{6}$'`
- Contrôle : `avoirs_identite_complete` : `num_nonnulls(client_nom, emetteur_nom, emetteur_adresse, emetteur_code_postal, emetteur_ville, emetteur_siret, emetteur_exploitation, emetteur_denomination, emetteur_identite) = 9` — l'identité imprimée se copie à l'émission
- Contrôle : `avoirs_annulation_designee` : `(sorte IN ('annulation_ticket', 'interne')) = (facture_annulee_id IS NOT NULL)` — une annulation désigne le document annulé
- Contrôle : `avoirs_recu_d_un_acompte` : `recu_acompte_id IS NULL OR sorte IN ('acompte', 'retractation')` — un acompte se rend par un avoir d'acompte, ou après la rétractation de son devis
- Contrôle : `avoirs_remboursement_dans_les_14_jours` : `(sorte IN ('retractation', 'non_conformite')) = (rembourser_avant IS NOT NULL)` — le délai légal ne court que pour une rétractation ou une résolution
- Contrôle : `avoirs_autre_moyen_d_un_delai` : `NOT autre_moyen_accepte OR sorte IN ('retractation', 'non_conformite')`
- Contrôle : `avoirs_credit_borne` : `credit_restant <= total_ht + total_tva + total_ttc_marge + total_debours + total_taxe_sejour` — jamais plus que l'avoir
- Contrôle : `avoirs_detaxe_sans_tva` : `bordereau_detaxe_id IS NULL OR total_tva = 0`
- Contrôle : `avoirs_bon_d_avoir` : `(code_controle IS NOT NULL OR (codes_faux = 0 AND bloque_jusqu_au IS NULL)) AND (code_controle IS NULL OR sorte NOT IN ('annulation_ticket', 'interne', 'regularisation'))` — une annulation n'est pas un bon d'avoir
- Contrôle : `avoirs_blocage_apres_cinq_codes` : `bloque_jusqu_au IS NULL OR codes_faux = 5`
- Contrôle : `avoirs_pays_forme` : `(client_pays IS NULL OR client_pays ~ '^[A-Z]{2}$')` — code de deux lettres
- Contrôle : `avoirs_client_identifiants_forme` : `(client_siren IS NULL OR client_siren ~ '^[0-9]{9}$') AND (client_siret IS NULL OR client_siret ~ '^[0-9]{14}$')` — neuf et quatorze chiffres
- Contrôle : `avoirs_emetteur_identifiants_forme` : `(emetteur_siret IS NULL OR emetteur_siret ~ '^[0-9]{14}$') AND (emetteur_code_postal IS NULL OR emetteur_code_postal ~ '^[0-9]{5}$') AND (emetteur_numero_tva IS NULL OR emetteur_numero_tva ~ '^FR[0-9A-Z]{2}[0-9]{9}$')`
- Contrôle : `avoirs_pdf_entier` : `(pdf_chemin IS NULL) = (pdf_empreinte IS NULL) AND (pdf_empreinte IS NULL OR pdf_empreinte ~ '^[0-9a-f]{64}$')` — un PDF archivé a son empreinte
- Index : (etablissement_id, date_emission DESC, id DESC) — liste des avoirs, et journal du comptable
- Index : (etablissement_id, vendeur_id, date_emission DESC, id DESC) — avoirs d'un vendeur
- Index : (etablissement_id, client_id, date_emission DESC, id DESC) — avoirs d'une fiche client
- Index : (etablissement_id, numero) trigrammes — recherche par numéro, et bon d'avoir présenté à la caisse
- Index : (etablissement_id, client_nom) trigrammes — recherche par nom du client
- Index : (etablissement_id, client_id, date_emission, id) où `credit_restant > 0` — crédits d'un client à imputer, du plus ancien au plus récent, et bons d'avoir ouverts
- Index : (etablissement_id, rembourser_avant, id) où `rembourser_avant IS NOT NULL AND credit_restant > 0` — « À faire » des remboursements dus dans les quatorze jours
- Index : (etablissement_id, date_emission) où `cloture_caisse_id IS NULL` — avoirs que la clôture du jour compte
- Figé : quand `numero IS NOT NULL` : sorte, client_id, vendeur_id, vendeur_nom, facture_annulee_id, recu_acompte_id, bordereau_detaxe_id, motif, client_statut, client_nom, client_adresse, client_complement_adresse, client_code_postal, client_ville, client_pays, client_siren, client_siret, client_numero_tva, client_identifiant_etranger, client_numero_tgca, emetteur_nom, emetteur_adresse, emetteur_complement_adresse, emetteur_code_postal, emetteur_ville, emetteur_siret, emetteur_email, emetteur_telephone, emetteur_exploitation, emetteur_denomination, emetteur_identite, emetteur_numero_tva, emetteur_numero_tgca, emetteur_assurance, numero, emis_le, date_emission, total_ht, total_tva, total_ttc_marge, total_debours, total_taxe_sejour, rembourser_avant, autre_moyen_accepte, code_controle, periode_taxe_sejour_id — un avoir naît émis et ne change plus jamais
- Figé : quand `cloture_caisse_id IS NOT NULL` : cloture_caisse_id — un avoir compte dans une seule clôture
- Figé : quand `pdf_empreinte IS NOT NULL` : pdf_chemin, pdf_empreinte — le PDF archivé ne se remplace pas
- Déclencheur : `avoirs_20_totaux_des_lignes` : en fin de transaction, refuse un avoir sans aucune ligne ou dont un total n'est pas la somme de ses lignes
- Déclencheur : `avoirs_20_annulation_entiere` : en fin de transaction, refuse une annulation qui ne rend pas toutes les lignes du document annulé, hors les acomptes déduits, ou un avoir interne sans la facture qui le refait
- Déclencheur : `avoirs_20_bon_du_client_comptoir` : refuse un code de contrôle à un autre client que le client comptoir, et un avoir au client comptoir qui garde un crédit sans code, hors une annulation et une régularisation
- Déclencheur : `avoirs_20_bordereau_vise` : refuse un bordereau de détaxe annulé ou sans visa, ou qui ne porte pas le ticket corrigé
- Déclencheur : `avoirs_20_date_ouverte` : refuse un avoir à une date déjà clôturée, relue sur la tête du registre verrouillée
