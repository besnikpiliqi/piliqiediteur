# Tri des tables : le détail

Fait à partir de tri-A.tsv, tri-B.tsv et tri-C.tsv, corrigés à la main après la vérification (les fichiers tri-A.md, tri-B.md et tri-C.md sont d'avant ces corrections).

- Tables du plan avant le tri : 291
- Tables qui partent : 41 (dont 11 de W31 et 5 par les règles simplifiées, option a)
- Tables ajoutées : 36
- Tables après le tri : 286

## Parties avec W31 (11)

- `ca3_societe` → `declarations_fiscales` (Société, commun, accès et site) : Décision W31 : une seule CA3 par période, sans copie.
- `estimations_is_societe` → `estimations_is` (Société, commun, accès et site) : Décision W31 : une seule estimation de l'impôt, sans copie.
- `comptes_bancaires_dossier` → `comptes_bancaires_societe` (Cabinet et éditeur) : Une seule banque : le compte bancaire de la société suffit, le comptable le lit par son lien.
- `demandes_declaration` → `demandes_documents` (Cabinet et éditeur) : Même échange pour le cabinet lié et l'expert-comptable déclaré : une seule table pour les deux.
- `fils_declaration` → `fils_messages` (Cabinet et éditeur) : Même échange pour le cabinet lié et l'expert-comptable déclaré : une seule table pour les deux.
- `messages_declaration` → `messages` (Cabinet et éditeur) : Même échange pour le cabinet lié et l'expert-comptable déclaré : une seule table pour les deux.
- `operations_bancaires_dossier` → `operations_bancaires` (Cabinet et éditeur) : Une seule banque : les opérations bancaires de la société suffisent.
- `parametres_fiscaux_dossier` (Cabinet et éditeur) : Les réglages fiscaux du client sont ceux de sa société.
- `propositions_ecriture` (Cabinet et éditeur) : Les écritures générées sont le livre-journal : une vente ne compte pas deux fois.
- `questions_dossier_declaration` → `questions_dossier` (Cabinet et éditeur) : Même échange pour le cabinet lié et l'expert-comptable déclaré : une seule table pour les deux.
- `soldes_comptes_dossier_jour` → `soldes_comptes_jour` (Cabinet et éditeur) : Un seul solde par compte et par jour : celui de la société.

## Fondues dans une autre table (15)

- `annulations_bordereau_detaxe` → `visas_detaxe` (Établissement) : Même sorte de ligne que le visa : une note datée, une seule par bordereau, en ajout seul.
- `annulations_preuve_operation` → `preuves_operation` (Établissement) : Une annulation est une ligne de plus dans les preuves, qui vise la preuve annulée, comme la contre-passation d'un paiement.
- `avoir_allocations` → `paiement_allocations` (Établissement) : Même sorte de ligne : une somme imputée sur une facture, venue d'un paiement ou du crédit d'un avoir ; les deux en ajout seul.
- `clotures_caisse_personnelles_factures` → `clotures_caisse_personnelles_paiements` (Établissement) : Même sorte de ligne : une pièce comptée dans une fermeture de caisse ; une seule table suffit pour toutes les pièces.
- `clotures_caisse_personnelles_rachats` → `clotures_caisse_personnelles_paiements` (Établissement) : Même sorte de ligne : un rachat payé en espèces compté dans une fermeture ; il rejoint la table des pièces de la fermeture.
- `frais_approche_achat` → `factures_achat` (Établissement) : La facture du transporteur est un achat de l'établissement : elle va dans les factures d'achat et vise l'achat des marchandises.
- `pieces_bordereau_detaxe` → `pieces_fiche_stock` (Établissement) : Même sorte de ligne : un fichier reçu de l'établissement, gardé dix ans ; une seule table des fichiers de l'établissement suffit.
- `pieces_preuve_operation` → `pieces_fiche_stock` (Établissement) : Même sorte de ligne : la pièce d'une preuve d'export est un fichier reçu de l'établissement, gardé dix ans.
- `taux_avoirs_fournisseur` → `taux_factures_achat` (Établissement) : Mêmes colonnes que les taux d'une facture d'achat : une seule table, comme pour les pièces du fournisseur.
- `kilometres_hors_piliqi` → `trajets` (Société, commun, accès et site) : Les kilomètres déjà indemnisés hors de PILIQI sont des kilomètres du même compte et du même véhicule pour l'année : une ligne de trajets de sorte « reprise ».
- `partages_dossier` → `autorisations_cabinet` (Société, commun, accès et site) : Même ligne que les huit cases : une clé cochée par le client pour son comptable, sur le même lien.
- `referentiel_autorisations_cabinet` → `referentiel_autorisations_etablissement` (Société, commun, accès et site) : Même sorte de ligne (une clé et son libellé, liste fermée du site) que les autres référentiels d'autorisations.
- `referentiel_autorisations_societe` → `referentiel_autorisations_etablissement` (Société, commun, accès et site) : Même sorte de ligne : les autorisations de la société tiennent dans le même référentiel, espace « société ».
- `referentiel_partages_dossier` → `referentiel_autorisations_etablissement` (Société, commun, accès et site) : Même sorte de ligne : la liste fermée des cinq partages tient dans le même référentiel, espace « partage ».
- `pieces_jointes_cabinet` → `pieces_deposees` (Cabinet et éditeur) : Même sorte de ligne : un fichier joint à un échange, rangé et compté chez la société (W31) ; seul l'auteur change, le comptable au lieu de la société. (va plus loin que W31, qu'aucune règle ne contredit : décision de Claude, option recommandée)

## Devenues des colonnes (10)

- `regularisations_detaxe` → `visas_detaxe` (Établissement) : La régularisation s'écrit une fois, dans la transaction du visa : deux montants sur la ligne du visa suffisent.
- `comptes_expert_comptable` → `users` (Société, commun, accès et site) : Une ligne par compte de l'expert-comptable déclaré, rien ne la vise : le lien et le jeton du premier mot de passe vont sur le compte.
- `doubles_authentifications` → `users` (Société, commun, accès et site) : Un seul secret par compte : trois colonnes du compte suffisent.
- `identifiants` → `users` (Société, commun, accès et site) : Une ligne par compte, jamais deux : l'identifiant de connexion est une colonne du compte, qui ne se supprime jamais.
- `password_reset_tokens` → `users` (Société, commun, accès et site) : Un seul lien « Mot de passe oublié » en cours par compte : son empreinte et son expiration vont sur le compte, comme le lien d'une nouvelle adresse.
- `pieces_declaration_prealable` → `declarations_prealables` (Société, commun, accès et site) : Un récépissé a un seul fichier ; un nouveau récépissé est déjà une nouvelle ligne qui remplace l'ancienne.
- `preferences_tableau_de_bord` → `users` (Société, commun, accès et site) : Deux réglages au plus par compte (tableau de bord de la société, de l'établissement) : deux colonnes jsonb du compte.
- `clotures_exercice_dossier` → `exercices_dossier` (Cabinet et éditeur) : Une seule clôture par exercice : ses étapes, ses contrôles et l'empreinte de son archive vont dans la ligne de l'exercice, qui a déjà « clos le » et « clos par ». (va plus loin que W31, qu'aucune règle ne contredit : décision de Claude, option recommandée)
- `correspondances_liasse` → `cases_formulaires` (Cabinet et éditeur) : Même clé que la case (millésime, formulaire, case) : une correspondance par case, elle tient en deux colonnes de la case.
- `invitations_cabinet_etablissements` → `invitations_cabinet` (Cabinet et éditeur) : Une liste figée, écrite une seule fois avec l'invitation et jamais changée : elle se garde dans l'invitation. (va plus loin que W31, qu'aucune règle ne contredit : décision de Claude, option recommandée)

## Ajoutées (36)

- `attestations_assurance_etablissements` (Établissement) : Chaque établissement « Chantiers » désigne les attestations de la société qui le couvrent.
- `chantiers` (Établissement) : Un chantier réunit un client, une adresse et un devis accepté ; aucune table ne le tient.
- `commandes_fournisseur` (Établissement) : La règle demande la commande au fournisseur, donnée de l'établissement, avec son numéro BC et ses états.
- `contrats_depot` (Établissement) : Le dépôt-vente a une date de fin qui se prolonge et un état (en dépôt, vendu à régler, réglé, rendu) que l'« À faire » lit : la ligne du livre ne change jamais, il faut donc une ligne à part.
- `contrats_location` (Établissement) : Le contrat de location a son numéro CTR, son objet, ses loyers et son dépôt ; aucune table ne le tient.
- `engagements_clients` (Établissement) : L'engagement TGCA d'un client et l'attestation annuelle d'opérateur se gardent datés, en ajout seul.
- `hebergements` (Établissement) : Un établissement « Hébergement » a au moins un hébergement, avec sa nature et sa catégorie ; aucune table ne le tient.
- `lignes_commande` (Établissement) : Chaque ligne d'achat vise la ligne de commande qu'elle reprend.
- `lignes_sejour` (Établissement) : « Mettre sur la chambre » ajoute des lignes qui ne s'effacent jamais et s'annulent par une ligne tracée.
- `periodes_taxe_sejour` (Établissement) : Chaque période de perception a son état, qui ne change plus une fois établi, et son reversement.
- `prix_de_vente` (Établissement) : Chaque prix de vente d'un produit se garde, daté, en ajout seul, pour le prix le plus bas des 30 jours.
- `reglages_dates` (Établissement) : Le fond de caisse et la remise de fidélité sont des réglages datés en ajout seul : une seule table pour tous.
- `sejours` (Établissement) : Un séjour s'ouvre à l'arrivée et se facture au départ ; aucune table ne le tient.
- `tarifs_taxe_sejour` (Établissement) : L'établissement saisit le tarif ou le taux voté pour chaque catégorie et chaque période, par commune, sans chevauchement.
- `commissions_paiement_en_ligne` (Établissement) : Une ligne par commission retenue par Stripe sur un paiement réussi par un lien : la règle la nomme et la facture du mois la lit.
- `consultations_livre` (Établissement) : Le journal de chaque consultation du livre (page, fiche, recherche, téléchargement), que la règle demande et qui s'efface un an après.
- `actions_traitees_societe` (Société, commun, accès et site) : Les gestes de la société (et du cabinet) ont un jeton unique (societe_id, jeton) ; actions_traitees exige un établissement et ne peut pas les garder.
- `appareils_de_confiance` (Société, commun, accès et site) : Plusieurs appareils par compte, chacun nommé, valable 30 jours et retirable depuis le profil : aucune table ne les tient.
- `bilans_ouverture` (Société, commun, accès et site) : W31 : le bilan d'ouverture proposé, corrigé puis validé avant toute écriture saisie de l'exercice.
- `calendrier_fiscal` (Société, commun, accès et site) : Référentiel du site que la règle demande : chaque déclaration par millésime, sa règle, sa date et sa source, dates limites OSS et échéances de l'e-reporting comprises.
- `codes_du_site` (Société, commun, accès et site) : Référentiel du site que la règle demande : codes d'activité (NAF et correspondances) et codes de la facture électronique, même forme (liste, code, libellé, source, dates).
- `commissions_mois` (Société, commun, accès et site) : La règle la nomme : total des commissions d'un mois par société, lu par la facture du mois et l'onglet « Commissions ».
- `comptes_annuels` (Société, commun, accès et site) : W31 : les comptes annuels sont ceux de la société ; il faut une table pour les garder par exercice.
- `designations_comptes` (Société, commun, accès et site) : La règle dit « table » : la désignation datée, en ajout seul, de la subdivision qui reçoit les écritures générées d'un compte de PILIQI.
- `documentation_comptable` (Société, commun, accès et site) : W31 : la description de la comptabilité, une version par changement des règles de génération, gardée dix ans.
- `inscriptions_oss` (Société, commun, accès et site) : L'inscription au guichet unique notée, sa date d'effet et sa fin, jamais effacée ; une nouvelle inscription peut suivre : aucune table ne la tient.
- `modeles_de_mentions` (Société, commun, accès et site) : Référentiel du site que la règle demande : textes des mentions de certification et de celles qui en tiennent lieu, avec leur référence BOFiP et leurs dates.
- `pieces_internes` (Société, commun, accès et site) : W31 : la pièce interne numérotée sans trou par exercice (« PI-2027-0001 ») qu'une écriture peut viser.
- `prorata_deduction` (Société, commun, accès et site) : Le prorata définitif de chaque année, confirmé ou corrigé avec un motif par qui valide les charges : aucune table ne le tient.
- `remboursements_commissions` (Société, commun, accès et site) : La règle la nomme : la commission retenue sur un paiement ensuite remboursé ou contesté, et son avoir.
- `taxe_de_sejour_du_site` (Société, commun, accès et site) : Référentiel du site que la règle demande : barème de chaque année, taxes additionnelles et catalogue des tarifs de la DGFiP, réunis en une table.
- `attestations_assurance` (Société, commun, accès et site) : La société dépose ses attestations d'assurance ; chaque établissement y renvoie.
- `qualites_membres_cabinet` (Cabinet et éditeur) : La règle garde la qualité de chaque membre (expert-comptable inscrit, salarié autorisé…), sa vérification et ses changements, en ajout seul : aucune table ne la tient.
- `modeles_lettre_mission` (Cabinet et éditeur) : Les modèles de lettres de mission, en versions datées, sont une méthode que la règle met dans une table du cabinet : aucune ne les tient.
- `reglages_cabinet` (Cabinet et éditeur) : La règle fait régler, datés et en ajout seul, le délai de revue de chaque niveau de risque, le pourcentage de la revue analytique et ceux du seuil, et le modèle de la plaquette : aucune table ne les tient.
- `etablissements_facturation_dossier` (Cabinet et éditeur) : La règle garde, en ajout seul, l'historique des établissements de facturation d'un dossier, avec sa fiche client : aucune table ne le tient.

La liasse préparée, qui était à ajouter, se range dans `comptes_annuels` : elle ne compte pas comme une table de plus.

## Parties par les cinq règles simplifiées (option a, décision de l'éditeur) (5)

- `reponses_des_devis` → `liens_des_devis` : la réponse s'écrit une seule fois sur la ligne du lien.
- `visas_detaxe` → `bordereaux_detaxe` : visa, annulation et régularisation sur la ligne du bordereau (les annulations et régularisations qui y étaient fondues vont aussi sur le bordereau).
- `paiements_en_ligne_a_verser` : lus sur un index partiel de `paiements_en_ligne`.
- `tarifs_fonctions` → `tarifs_abonnement` : une seule table des prix datés.
- `job_batches` : PILIQI ne lance aucun lot de tâches.
