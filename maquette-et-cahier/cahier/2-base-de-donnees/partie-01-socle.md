# Partie 1 · Socle : sociétés, établissements, comptes

La société est la racine, de type entreprise ou cabinet ; ses établissements (un SIRET chacun) portent ses ventes, sa caisse et son stock, chacun avec son territoire et les activités qu'il coche ; chaque compte appartient pour toujours à une seule société. Le régime de TVA devient daté (S101) et la double authentification s'ajoute (S79).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`societes`](societes.md) | Racine | à changer | capital_social en centimes ; regime_tva et option_debits_tva passent dans regimes_tva_societe, datés (S101) ; type_activite prend deux valeurs, entreprise et cabinet ; code d'activité et sa nomenclature, lus au répertoire Sirene ; étude de la partie 1 (D1.1) : `en_liquidation` et `liquidateurs`, imprimés avec l'identité légale et figés à l'émission |
| [`regimes_tva_societe`](regimes_tva_societe.md) | Société | nouvelle | Le régime de TVA de la société, le rythme de sa CA3 et l'option pour les débits, chaque changement daté, en ajout seul. |
| [`etablissements`](etablissements.md) | Société | à changer | prix_du_devis_de_depannage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des territoires ; numéro d'enregistrement d'un hébergement ; la garde etablissements_jamais_dans_un_cabinet disparaît (un cabinet a ses établissements) ; étude de la partie 1 (D1.1) : `exploitation` (en propre, location-gérance, gérance-mandat), imprimée sur les documents de l'établissement et figée à l'émission |
| [`users`](users.md) | Société | à changer | le rôle membre_cabinet remplace collaborateur ; cree_par, acces_redonne_par et statut_change_par deviennent des clés composées vers un compte de la même société ; numero_des_sessions ferme toutes les sessions du compte à sa suspension, à son retrait et à chaque accès redonné ; étude de la partie 1 (Q1.1 a, M1.15) : `password` effacé au retrait, index (societe_id, statut, name) |
| [`doubles_authentifications`](doubles_authentifications.md) | Société | nouvelle | Le secret de l'application d'authentification d'un compte (codes à six chiffres). |
| [`codes_de_secours`](codes_de_secours.md) | Société | nouvelle | Les codes de secours de la double authentification, hachés, chacun utilisable une fois. |
| [`identifiants`](identifiants.md) | Société | existe | Identifiant · BelongsToSociete |
| [`sirets_etablissements`](sirets_etablissements.md) | Société | existe | SiretEtablissement, sans scope (lu par la vérification des SIRET) |
| [`periodes_activite`](periodes_activite.md) | Établissement | à changer | PeriodeActivite, sans scope (lue par les clôtures, établissement explicite) |
| [`affectations`](affectations.md) | Société | à changer | nomme_par devient une clé composée vers un compte de la même société ; rôles responsable, vendeur et observateur ; affectation sans rôle d'un membre du cabinet dans un établissement de son cabinet ; étude de la partie 1 (M1.16) : index (societe_id, etablissement_id) |
| [`autorisations_affectations`](autorisations_affectations.md) | Dérivée | à changer | ses lignes ne s'effacent plus en cascade avec leur affectation (écart 4, RG-BD-07) |
| [`autorisations_societe`](autorisations_societe.md) | Société | existe | aucun : lue par User, société explicite |
| [`referentiel_autorisations_etablissement`](referentiel_autorisations_etablissement.md) | Site (globale) | à changer | trois clés s'ajoutent : « Livre de police : inscrire un rachat » (S83), « Charges : déposer mes notes de frais » (S82) et « Articles fabriqués : créer et modifier » ; charges.valider en sort ; libellé, famille et modèles du vendeur et de l'observateur en base |
| [`referentiel_autorisations_societe`](referentiel_autorisations_societe.md) | Site (globale) | à changer | une clé s'ajoute : « Paie » (S84), que le propriétaire coche pour un administrateur ; le libellé en base |
| [`demandes_inscription`](demandes_inscription.md) | Site (globale) | existe | DemandeInscription, sans scope (avant toute société) |
| [`transmissions_propriete`](transmissions_propriete.md) | Société | à changer | TransmissionPropriete · BelongsToSociete |
| [`sequences_documents`](sequences_documents.md) | Établissement | existe | SequenceDocument, sans scope (verrou de numérotation, établissement explicite) |
| [`jetons_api`](jetons_api.md) | Société | nouvelle | Le jeton de l'API v1, d'une société ou d'un établissement, au nom du compte qui le crée ; ne se crée qu'avec l'accord de l'éditeur sur l'API. |
| [`autorisations_jetons_api`](autorisations_jetons_api.md) | Société | nouvelle | Les cases d'un jeton de l'API, fixées à sa création. |
| [`abonnements`](abonnements.md) | Société | nouvelle | L'abonnement de la société, une seule ligne en cours ; ne se crée qu'avec l'accord de l'éditeur (Q24.1, Q24.4, Q24.5). |
| [`suspensions_societe`](suspensions_societe.md) | Société | nouvelle | Chaque suspension de la société, pour impayé ou décidée par l'éditeur, datée et levée. |
| [`moyens_paiement_abonnement`](moyens_paiement_abonnement.md) | Société | nouvelle | Le mandat SEPA ou la carte de l'abonnement, par leurs seules références chez le prestataire d'encaissement. |
| [`series_factures_editeur`](series_factures_editeur.md) | Société | nouvelle | La série des factures et avoirs de PILIQI d'une société et son dernier numéro. |
| [`factures_editeur`](factures_editeur.md) | Société | nouvelle | Les factures et avoirs de PILIQI adressés à une société, gardés dix ans. |
| [`lignes_facture_editeur`](lignes_facture_editeur.md) | Société | nouvelle | Une ligne par établissement compté ou « Espace du cabinet », au taux de son territoire. |
| [`paiements_factures_editeur`](paiements_factures_editeur.md) | Société | nouvelle | Paiements, retours, imputations et remboursements d'une pièce de PILIQI. |
| [`relances_factures_editeur`](relances_factures_editeur.md) | Société | nouvelle | Relances et mises en demeure d'une facture de PILIQI en retard. |
