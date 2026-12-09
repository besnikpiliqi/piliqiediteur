# Partie 1 · Socle : sociétés, établissements, comptes

La société est la racine, de type entreprise ou cabinet ; ses établissements (un SIRET chacun) portent ses ventes, sa caisse et son stock, chacun avec son territoire et les activités qu'il coche ; chaque compte appartient pour toujours à une seule société. Le régime de TVA devient daté (S101) et la double authentification s'ajoute (S79).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`societes`](societes.md) | Racine | à changer | capital_social en centimes ; regime_tva et option_debits_tva passent dans regimes_tva_societe, datés (S101) ; type_activite prend deux valeurs, entreprise et cabinet ; code d'activité et sa nomenclature, lus au répertoire Sirene |
| [`regimes_tva_societe`](regimes_tva_societe.md) | Société | nouvelle | Le régime de TVA de la société, le rythme de sa CA3 et l'option pour les débits, chaque changement daté, en ajout seul. |
| [`etablissements`](etablissements.md) | Société | à changer | prix_du_devis_de_depannage en centimes ; six activités cochées et « Je vends moi-même ici » ; code d'activité et sa nomenclature ; liste des territoires ; numéro d'enregistrement d'un hébergement ; la garde etablissements_jamais_dans_un_cabinet disparaît (un cabinet a ses établissements) |
| [`users`](users.md) | Société | à changer | le rôle membre_cabinet remplace collaborateur ; cree_par, acces_redonne_par et statut_change_par deviennent des clés composées vers un compte de la même société ; numero_des_sessions ferme toutes les sessions du compte à sa suspension, à son retrait et à chaque accès redonné |
| [`doubles_authentifications`](doubles_authentifications.md) | Société | nouvelle | Le secret de l'application d'authentification d'un compte (codes à six chiffres). |
| [`codes_de_secours`](codes_de_secours.md) | Société | nouvelle | Les codes de secours de la double authentification, hachés, chacun utilisable une fois. |
| [`identifiants`](identifiants.md) | Société | existe | Identifiant · BelongsToSociete |
| [`sirets_etablissements`](sirets_etablissements.md) | Société | existe | SiretEtablissement, sans scope (lu par la vérification des SIRET) |
| [`periodes_activite`](periodes_activite.md) | Établissement | à changer | PeriodeActivite, sans scope (lue par les clôtures, établissement explicite) |
| [`affectations`](affectations.md) | Société | à changer | nomme_par devient une clé composée vers un compte de la même société ; rôles responsable, vendeur et observateur ; affectation sans rôle d'un membre du cabinet dans un établissement de son cabinet |
| [`autorisations_affectations`](autorisations_affectations.md) | Dérivée | à changer | ses lignes ne s'effacent plus en cascade avec leur affectation (écart 4, RG-BD-07) |
| [`autorisations_societe`](autorisations_societe.md) | Société | existe | aucun : lue par User, société explicite |
| [`referentiel_autorisations_etablissement`](referentiel_autorisations_etablissement.md) | Site (globale) | à changer | trois clés s'ajoutent : « Livre de police : inscrire un rachat » (S83), « Charges : déposer mes notes de frais » (S82) et « Articles fabriqués : créer et modifier » ; charges.valider en sort ; libellé, famille et modèles du vendeur et de l'observateur en base |
| [`referentiel_autorisations_societe`](referentiel_autorisations_societe.md) | Site (globale) | à changer | une clé s'ajoute : « Paie » (S84), que le propriétaire coche pour un administrateur ; le libellé en base |
| [`demandes_inscription`](demandes_inscription.md) | Site (globale) | existe | DemandeInscription, sans scope (avant toute société) |
| [`transmissions_propriete`](transmissions_propriete.md) | Société | existe | TransmissionPropriete · BelongsToSociete |
| [`sequences_documents`](sequences_documents.md) | Établissement | existe | SequenceDocument, sans scope (verrou de numérotation, établissement explicite) |
| [`jetons_api`](jetons_api.md) | Société | nouvelle | Un jeton de l'API v1 : il agit au nom du compte qui le crée, dans une seule portée (la société, ou un établissement), avec les autorisations cochées que ce compte a lui-même ; seule son empreinte se garde. |
| [`autorisations_jetons_api`](autorisations_jetons_api.md) | Société | nouvelle | Les autorisations cochées d'un jeton de l'API, prises dans le référentiel de sa portée, fixées à sa création. |
| [`periodes_abonnement`](periodes_abonnement.md) | Société | nouvelle | L'abonnement d'une société validée à un plan : une ligne par période d'un même plan, la ligne en cours sans fin ; la suspension, la résiliation et la réactivation valent pour toute la société ; un client lié peut faire payer son abonnement par son cabinet, s'il l'accepte. |
| [`suspensions_societe`](suspensions_societe.md) | Société | nouvelle | Une suspension de la société, de l'instant où elle commence à l'instant où elle est levée : la ligne garde les dates que `societes.statut` et `periodes_abonnement`, qui changent en place, ne gardent pas, pour les CA3 que la société note après la levée. |
| [`series_factures_editeur`](series_factures_editeur.md) | Site (globale) | nouvelle | La série des factures de l'éditeur pour une société : un préfixe propre, qui ne dit rien de l'ordre ni du nombre des inscriptions, et son prochain numéro. |
| [`factures_editeur`](factures_editeur.md) | Société | nouvelle | Une facture ou un avoir de l'éditeur à une société : numéroté dans la série de la société, calculé une fois, figé, lu seulement par le propriétaire et l'administrateur de tous les établissements. |
| [`lignes_facture_editeur`](lignes_facture_editeur.md) | Société | nouvelle | Une ligne d'une facture ou d'un avoir de l'éditeur : un établissement ou un client du cabinet facturé, pour ses jours actifs de la période, calculée une fois depuis son TTC. |
| [`paiements_factures_editeur`](paiements_factures_editeur.md) | Société | nouvelle | Un paiement reçu par l'éditeur sur une de ses factures (prélèvement, carte, virement), ou sa contre-passation quand la banque le rejette. |
