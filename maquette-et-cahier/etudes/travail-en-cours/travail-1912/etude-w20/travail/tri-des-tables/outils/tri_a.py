import csv, sys
D = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/tri-des-tables/'
V = 'vitesse-et-tables-de-totaux.md'
G, F, C, R, A = 'garder', 'fondre', 'colonne', 'retirer', 'ajouter'
CL = 'CLAUDE.md (protocole, point 2 : clés composées)'
rows = [
# --- partent ---
('annulations_bordereau_detaxe', F, 'visas_detaxe',
 "Même sorte de ligne que le visa : une note datée, une seule par bordereau, en ajout seul.",
 'territoires-et-ventes-hors-de-france.md:101,109,111 ; demandes-repetees.md:16',
 "visas_detaxe prend une colonne sorte (visa, annulation) et numero_nouveau_bordereau ; unicité (etablissement_id, bordereau_detaxe_id, sorte) ; le déclencheur « pas de visa sur un bordereau annulé » reste, sous le verrou du bordereau ; l'« À faire » cherche dans une seule table ; une table de moins pour la sécurité des lignes et app:verifier-isolation"),
('annulations_preuve_operation', F, 'preuves_operation',
 "Une annulation est une ligne de plus dans les preuves, qui vise la preuve annulée, comme la contre-passation d'un paiement.",
 'territoires-et-ventes-hors-de-france.md:83,97',
 "preuves_operation prend sorte (preuve, annulation), annule_preuve_id visé par (etablissement_id, annule_preuve_id), unique, et motif ; CHECK par sorte (type, référence, date et « Établie par » pour une preuve ; motif pour une annulation) ; ajout seul gardé ; etats_preuve_facture change dans la même transaction"),
('autorisations_affectations', C, 'affectations',
 "Elle ne tient que la liste des cases cochées d'une affectation : une colonne de l'affectation suffit.",
 'comptes-et-equipe.md:49-55,62,63',
 "affectations.autorisations (liste de clés) contrôlée par un déclencheur contre le référentiel des autorisations (portée établissement) ; plus de table dérivée ni de politique de sécurité par jointure ; index GIN si une lecture cherche une case ; chaque changement reste au journal d'audit"),
('avoir_allocations', F, 'paiement_allocations',
 "Même sorte de ligne : une somme imputée sur une facture, venue d'un paiement ou du crédit d'un avoir ; les deux en ajout seul.",
 'paiements-et-avoirs.md:52-64 ; ' + V + ':34,35',
 "paiement_allocations renommée imputations : paiement_id et avoir_id nullables, clés composées (etablissement_id, paiement_id) et (etablissement_id, avoir_id), CHECK num_nonnulls(paiement_id, avoir_id) >= 1 ; l'unicité partielle d'émission et le déclencheur « annulation sur sa facture » ne visent que les lignes d'avoir ; l'usage d'un crédit qui paie une facture s'écrit en une seule ligne (paiement_id, avoir_id, facture_id), jamais en plus une ligne du seul paiement : l'unicité (etablissement_id, paiement_id, facture_id) porte aussi avoir_id ; toute somme d'encaissement exclut les lignes d'avoir ; totaux_a_encaisser et totaux_avoirs_ouverts écrits comme avant"),
('clotures_caisse_personnelles_factures', F, 'clotures_caisse_personnelles_paiements',
 "Même sorte de ligne : une pièce comptée dans une fermeture de caisse ; une seule table suffit pour toutes les pièces.",
 'caisse-et-clotures.md:28,83-85',
 "clotures_caisse_personnelles_paiements renommée clotures_caisse_personnelles_pieces : facture_id, paiement_id, rachat_id nullables, clés composées, CHECK num_nonnulls(...) = 1, une unicité partielle par colonne (une pièce dans une seule fermeture) ; ajout seul"),
('clotures_caisse_personnelles_rachats', F, 'clotures_caisse_personnelles_paiements',
 "Même sorte de ligne : un rachat payé en espèces compté dans une fermeture ; il rejoint la table des pièces de la fermeture.",
 'caisse-et-clotures.md:28,83-85',
 "voir clotures_caisse_personnelles_factures ; la ligne du rachat garde son unicité partielle (etablissement_id, rachat_id) ; rachats ne change pas (livre-de-police-et-occasion.md:43)"),
('frais_approche_achat', F, 'factures_achat',
 "La facture du transporteur est un achat de l'établissement : elle va dans les factures d'achat et vise l'achat des marchandises.",
 'achats-et-stock.md:55,100,101',
 "factures_achat prend frais_de_facture_achat_id, visé par (etablissement_id, frais_de_facture_achat_id), écrit à la création de la facture de frais ; sa pièce va dans pieces_fournisseur, sa TVA dans taux_factures_achat et totaux_achats_jour comme tout achat ; son HT corrige le coût des lignes par mouvements de stock, comme une déclaration en douane"),
('pieces_bordereau_detaxe', F, 'pieces_fiche_stock',
 "Même sorte de ligne : un fichier reçu de l'établissement, gardé dix ans ; une seule table des fichiers de l'établissement suffit.",
 'territoires-et-ventes-hors-de-france.md:96 ; emails-audit-fichiers.md:87,95 ; place-des-documents.md:14,15',
 "pieces_fiche_stock renommée pieces_etablissement : fiche_stock_id, preuve_operation_id, bordereau_detaxe_id, chantier_id et engagement_client_id nullables, clés composées, CHECK num_nonnulls(...) = 1, nature étendue ; comptée par la place des documents comme avant ; ajout seul"),
('pieces_preuve_operation', F, 'pieces_fiche_stock',
 "Même sorte de ligne : la pièce d'une preuve d'export est un fichier reçu de l'établissement, gardé dix ans.",
 'territoires-et-ventes-hors-de-france.md:96 ; emails-audit-fichiers.md:95 ; place-des-documents.md:14,15',
 "voir pieces_bordereau_detaxe"),
('referentiel_autorisations_etablissement', F, 'referentiel_autorisations_societe',
 "Même liste de site que le référentiel des autorisations de la société : une colonne « portée » les sépare.",
 'comptes-et-equipe.md:56,62,63 ; tables-de-la-base.md:30',
 "table du groupe B (niveau Site) : colonne portee (etablissement, societe), clé (portee, cle) ; remplie par migration, lecture seule pour le rôle de PILIQI ; la grille d'un établissement lit la portée « etablissement »"),
('regularisations_detaxe', C, 'visas_detaxe',
 "La régularisation s'écrit une fois, dans la transaction du visa : deux montants sur la ligne du visa suffisent.",
 'territoires-et-ventes-hors-de-france.md:106,108',
 "la ligne du visa porte base_ht et tva régularisées, en centimes, additionnées une fois depuis les montants enregistrés de ses tickets (tickets_bordereau_detaxe), sans recalcul ; CHECK : remplies pour un visa, vides pour une annulation ; la TVA de la période lit les visas sur (etablissement_id, date_visa)"),
('taux_avoirs_fournisseur', F, 'taux_factures_achat',
 "Mêmes colonnes que les taux d'une facture d'achat : une seule table, comme pour les pièces du fournisseur.",
 'prix-et-tva-des-achats.md:24,25 ; comptes-et-equipe.md:63',
 "taux_factures_achat renommée taux_achats : facture_achat_id et avoir_fournisseur_id nullables, clés composées, CHECK num_nonnulls(...) = 1, unicités partielles (etablissement_id, facture_achat_id, taux_tva) et (etablissement_id, avoir_fournisseur_id, taux_tva)"),
# --- gardées ---
('affectations', G, '', "Le rôle de chaque compte dans chaque établissement : une liste qui vit.", 'comptes-et-equipe.md:49-55', "reçoit la colonne autorisations"),
('archives_fiscales', G, '', "La loi de la caisse sécurisée impose l'archive signée de chaque clôture, qui ne change jamais.", 'caisse-et-clotures.md:86-89', '—'),
('avoirs', G, '', "Un document de vente émis, numéroté, qui ne change plus.", 'CLAUDE.md (facture corrigée par un avoir) ; paiements-et-avoirs.md:58-71', '—'),
('avoirs_fournisseur', G, '', "Un document d'achat à part, avec sa pièce et son circuit.", 'achats-et-stock.md:48-53', '—'),
('bordereaux_detaxe', G, '', "Chaque bordereau de détaxe noté, avec son numéro et son total figé.", 'territoires-et-ventes-hors-de-france.md:100-105', "reçoit les fichiers par pieces_etablissement et les notes par visas_detaxe"),
('categories_produits', G, '', "Une liste propre à l'établissement, archivée, jamais supprimée.", 'catalogue.md:81', '—'),
('clients', G, '', "Les fiches clients de l'établissement.", 'catalogue.md:18-32', '—'),
('clotures_caisse', G, '', "Le ticket Z : la loi de la caisse l'impose, avec la procédure de l'éditeur qui lui est propre.", 'caisse-et-clotures.md:49-62,78', '—'),
('clotures_caisse_personnelles', G, '', "Chaque fermeture d'une caisse personnelle, avec son comptage et son écart.", 'caisse-et-clotures.md:28,83-85', '—'),
('clotures_caisse_personnelles_paiements', G, '', "Le lien entre une fermeture et les pièces qu'elle compte, pour ne jamais compter deux fois.", 'caisse-et-clotures.md:28,83-85', "renommée clotures_caisse_personnelles_pieces ; reçoit les factures et les rachats (et, par paiements, les remboursements et les dépôts)"),
('clotures_periodes', G, '', "Les clôtures du mois et de l'exercice : la loi les impose ; le ticket Z a une exception de l'éditeur qu'elles n'ont pas.", 'caisse-et-clotures.md:49-62,78 ; ' + V + ':17', "voir propositions de règle (fusion avec clotures_caisse)"),
('consultations_vies', G, '', "La preuve gardée de chaque consultation VIES.", 'territoires-et-ventes-hors-de-france.md:48,49', '—'),
('devis', G, '', "Un document de vente avec ses états.", 'devis.md:16-29', "vise le chantier par (etablissement_id, chantier_id) pour un avenant"),
('enregistrements_fiscaux', G, '', "Le registre signé et chaîné de la caisse, imposé par la loi.", 'caisse-et-clotures.md:86-89,113-118', '—'),
('envois_documents', G, '', "Chaque envoi et chaque relance, avec ses essais et son état.", 'emails-audit-fichiers.md:18,19 ; paiements-et-avoirs.md:73-76', '—'),
('etats_preuve_facture', G, '', "La règle veut l'état de preuve dans une ligne à part, jamais sur la facture.", 'territoires-et-ventes-hors-de-france.md:97', '—'),
('factures', G, '', "Un document de vente émis, numéroté, qui ne change plus.", 'CLAUDE.md ; documents-de-vente.md:27', "vise chantier et contrat de location par clés composées ; une facture de loyer unique par (etablissement_id, contrat_location_id, echeance)"),
('factures_achat', G, '', "Chaque achat, avec sa pièce et sa validation.", 'achats-et-stock.md:23-36,100,101', "reçoit les factures de frais d'approche (frais_de_facture_achat_id) et ligne_commande_id sur ses lignes"),
('fiches_stock', G, '', "Le document numéroté qui seul justifie un ajustement du stock.", 'achats-et-stock.md:54-60', '—'),
('fichiers_en_controle', G, '', "Un fichier en contrôle a son propre effacement (refusé effacé, ligne effacée à 30 jours) : il ne se mêle pas aux pièces gardées dix ans.", 'achats-et-stock.md:31 ; emails-audit-fichiers.md:95,101', '—'),
('imports_fichiers', G, '', "Chaque import, avec son état et son fichier effacé à trente jours.", 'achats-et-stock.md:37-41 ; catalogue.md:18-32', '—'),
('inventaires_ouverture', G, '', "Le document d'où naissent les produits suivis en stock.", 'CLAUDE.md (produit suivi en stock) ; achats-et-stock.md:37-41', '—'),
('liens_des_devis', G, '', "Chaque lien d'un devis, retiré ou rendu caduc, avec son secret.", 'devis.md:55', '—'),
('liens_paiement', G, '', "Chaque lien de paiement, avec ses états.", V + ':86 ; integrations-et-paiement-en-ligne.md:61,63', '—'),
('lignes_achat', G, '', "Les lignes d'un achat ; une ligne d'avoir fournisseur vise la sienne.", 'achats-et-stock.md:23-36,55', '—'),
('lignes_avoir', G, '', "Les lignes d'un avoir, calculées une fois ; chacune vise la ligne de facture qu'elle corrige.", 'CLAUDE.md (calcul ligne par ligne) ; paiements-et-avoirs.md:58-71', '—'),
('lignes_avoir_fournisseur', G, '', "Les lignes d'un avoir fournisseur ; chacune vise la ligne d'achat qu'elle corrige.", 'achats-et-stock.md:48-53', '—'),
('lignes_devis', G, '', "Les lignes d'un devis, calculées une fois.", 'CLAUDE.md (calcul ligne par ligne) ; devis.md:16-29', '—'),
('lignes_facture', G, '', "Les lignes d'une facture, calculées une fois.", 'CLAUDE.md (calcul ligne par ligne)', "porte l'avancement d'une ligne de situation"),
('lignes_fiche_stock', G, '', "Les lignes comptées d'une fiche de stock.", 'achats-et-stock.md:54-60', '—'),
('lignes_import_fichier', G, '', "Jusqu'à 20 000 lignes par import, chacune avec son état ; effacées avec le fichier.", 'achats-et-stock.md:37-41', '—'),
('lignes_inventaire_ouverture', G, '', "Les lignes de l'inventaire d'ouverture.", 'achats-et-stock.md:37-41', '—'),
('lignes_modele_repete', G, '', "Les lignes d'un modèle répété ; un produit se vise par clé composée, jamais dans un texte.", 'documents-de-vente.md:117 ; ' + CL, '—'),
('lignes_recu_paiement', G, '', "Les montants figés d'un reçu émis ; rien d'enregistré ne se recalcule.", 'paiements-et-avoirs.md:52-57', '—'),
('livres_police', G, '', "Le livre de police : la loi l'impose.", 'livre-de-police-et-occasion.md:25-36', '—'),
('mentions_rachat', G, '', "Une ligne inscrite ne change jamais : elle se corrige par une mention datée, en ajout seul.", 'livre-de-police-et-occasion.md:43,87', "nature élargie aux gestes du dépôt : prolongation (nouvelle date de fin, nouveau prix) et restitution"),
('modeles_repetes', G, '', "Chaque modèle de facture répétée, avec ses états.", 'documents-de-vente.md:117,119', '—'),
('mouvements_stock', G, '', "Le grand livre du stock, en ajout seul.", 'achats-et-stock.md:61', '—'),
('objets_rachetes', G, '', "Chaque objet inscrit au livre de police : la loi l'impose.", 'livre-de-police-et-occasion.md:25-36', '—'),
('paiement_allocations', G, '', "La somme imputée sur chaque facture : elle fait le restant dû.", 'paiements-et-avoirs.md:52-57', "renommée imputations ; reçoit les imputations d'avoir"),
('paiements', G, '', "Chaque paiement noté, signé et chaîné.", 'paiements-et-avoirs.md:24,52-66 ; caisse-et-clotures.md:28 ; livre-de-police-et-occasion.md:86', "reçoit, par une colonne sorte, le remboursement noté d'un avoir, le remboursement de la détaxe, le dépôt de garantie reçu, rendu ou gardé et le règlement du déposant (tables absentes, voir tri-A.md) : avoir_id, bordereau_detaxe_id, contrat_location_id, rachat_id nullables, clés composées, CHECK par sorte, numéro du reçu d'indemnité dans sa série ; totaux_encaissements_jour écrit chaque sorte à part ; aucune somme d'encaissement ne lit les autres sortes"),
('paiements_en_ligne', G, '', "Chaque passage à la page de paiement, avec ses états.", V + ':86 ; commission-paiement-en-ligne.md:29,33', '—'),
('paiements_en_ligne_a_verser', G, '', "Nommée par la règle de vitesse.", V + ':85', "voir propositions de règle (se lire sur un index partiel des paiements reçus non versés)"),
('paniers_caisse', G, '', "La vente en cours à la caisse, avec son jeton et ses prix arrêtés.", 'caisse-et-clotures.md:18,27,29-34', '—'),
('pieces_fiche_stock', G, '', "Les fichiers reçus de l'établissement, gardés dix ans.", 'emails-audit-fichiers.md:87,95', "renommée pieces_etablissement ; reçoit les pièces des preuves, des bordereaux, du chantier (procès-verbal, lettre d'opposition) et des engagements des clients"),
('pieces_fournisseur', G, '', "Les fichiers d'un achat, gardés dix ans, retirés sans être effacés.", 'achats-et-stock.md:31 ; emails-audit-fichiers.md:95', '—'),
('pieces_rachat', G, '', "La pièce d'identité s'efface au bout de dix ans, pas les autres pièces : effacement propre.", 'livre-de-police-et-occasion.md:25-36 ; conservation-et-effacements.md', "reçoit le contrat de dépôt signé"),
('postes_reconnus', G, '', "Chaque poste reconnu de l'établissement, avec son secret.", 'connexion-et-securite.md:75-78', '—'),
('preparations_modele_repete', G, '', "La règle veut chaque préparation gardée, en ajout seul, unique par date prévue.", 'documents-de-vente.md:119', '—'),
('presentations_livre', G, '', "La règle veut un journal des consultations du livre, présentations comprises ; il manque au plan.", 'livre-de-police-et-occasion.md:21 ; conservation-et-effacements.md:49', "renommée consultations_livre : une ligne par consultation (page, ligne, fiche, recherche, téléchargement, présentation), avec compte, instant, objet et poste ; effacée un an après ; lue par qui lit le livre entier"),
('preuves_operation', G, '', "Chaque preuve d'export ou de livraison notée.", 'territoires-et-ventes-hors-de-france.md:83,95-97', "reçoit les annulations (sorte annulation)"),
('produits', G, '', "Le catalogue de l'établissement.", 'catalogue.md:37-41 ; ' + V + ':57', '—'),
('rachats', G, '', "Chaque inscription au livre de police : la loi l'impose.", 'livre-de-police-et-occasion.md:25-36,43,82', "ne change jamais ; une inscription de nature « Dépôt » a son contrat dans contrats_depot"),
('recus_paiement', G, '', "Chaque reçu émis, numéroté.", 'paiements-et-avoirs.md:52-57', '—'),
('remboursements_signales', G, '', "Nommée par la règle de vitesse ; elle change à la note, alors que paiements est en ajout seul.", V + ':87', '—'),
('reponses_des_devis', G, '', "La règle veut la réponse écrite une seule fois, en ajout seul.", 'devis.md:55', "voir propositions de règle"),
('reprises_totaux', G, '', "Garde 30 jours le message « totaux refaits cette nuit » et l'état « Contrôle échoué » de chaque page.", V + ':19', '—'),
('reprises_totaux_societe', G, '', "Le même message pour les totaux de la société ; une table de la société ne fond jamais avec une table d'établissement.", V + ':18,19', '—'),
('sequences_documents', G, '', "Les suites de numéros sans trou, verrouillées à chaque émission.", 'documents-de-vente.md:27', "reçoit les séries BC (commandes) et CTR (contrats)"),
('services', G, '', "Les services de l'établissement, différents des produits suivis en stock.", 'catalogue.md:45,46,55-59', '—'),
('taux_factures_achat', G, '', "La TVA par taux écrite sur la pièce du fournisseur, qui peut différer du calcul des lignes.", 'prix-et-tva-des-achats.md:24,25 ; comptes-et-equipe.md:63', "renommée taux_achats ; reçoit les taux des avoirs fournisseur"),
('telechargements_documents', G, '', "Chaque fichier demandé, préparé, puis expiré.", 'emails-audit-fichiers.md:55-68', '—'),
('tetes_registre_fiscal', G, '', "La tête de la chaîne de la caisse, verrouillée à chaque enregistrement : la loi l'impose.", 'caisse-et-clotures.md:86-89', '—'),
('tickets_bordereau_detaxe', G, '', "Un bordereau couvre plusieurs tickets, et un ticket peut passer d'un bordereau annulé à un nouveau.", 'territoires-et-ventes-hors-de-france.md:103,109', '—'),
('totaux_a_encaisser', G, '', "Table de totaux lue par l'écran (vitesse).", V + ':34 ; comptabilite-cloture-banque-et-tresorerie.md:50', '—'),
('totaux_a_payer', G, '', "Table de totaux lue par la trésorerie (vitesse).", 'comptabilite-cloture-banque-et-tresorerie.md:50 ; prix-et-tva-des-achats.md:22', '—'),
('totaux_achats_jour', G, '', "Table de totaux lue par l'écran (vitesse).", V + ':28', '—'),
('totaux_ajustements_stock_jour', G, '', "Table de totaux lue par l'écran (vitesse).", V + ':32', '—'),
('totaux_avoirs_ouverts', G, '', "Table de totaux lue par l'écran et par « Quitter PILIQI ».", V + ':35 ; tables-de-la-base-suite.md:25', '—'),
('totaux_clients_jour', G, '', "Table de totaux lue par l'écran et la remise de fidélité.", V + ':27 ; catalogue.md:83', '—'),
('totaux_encaissements_jour', G, '', "Table de totaux lue par l'écran (vitesse).", V + ':26,83', "compte à part chaque sorte de paiements (remboursements, détaxe, dépôts)"),
('totaux_pieces_jour', G, '', "Table de totaux lue par l'espace du cabinet.", V + ':37', '—'),
('totaux_produits_jour', G, '', "Table de totaux lue par l'écran et les commandes.", V + ':27 ; achats-et-stock.md:113', '—'),
('totaux_stock_jour', G, '', "Table de totaux lue par l'écran (vitesse).", V + ':30', '—'),
('totaux_ventes_jour', G, '', "Table de totaux lue par le tableau de bord (vitesse).", V + ':22 ; tableau-de-bord.md:79', '—'),
('totaux_ventes_taux_jour', G, '', "Table de totaux lue par l'écran et la TVA (vitesse).", V + ':24', '—'),
('traces_evenements', G, '', "L'adresse IP s'efface à son terme, alors que le registre fiscal ne change jamais.", 'caisse-et-clotures.md:113-118 ; conservation-et-effacements.md', '—'),
('unites_produits', G, '', "Une liste propre à l'établissement, avec son code UN/CEFACT, archivée, jamais supprimée.", 'catalogue.md:81', '—'),
('versements_prestataire', G, '', "Chaque versement du prestataire, à rapprocher de la banque.", V + ':87', "niveau à vérifier (question)"),
('visas_detaxe', G, '', "La règle veut le visa noté une fois, en ajout seul, inscrit au journal d'audit.", 'territoires-et-ventes-hors-de-france.md:101,105,106,111 ; demandes-repetees.md:15', "prend sorte (visa, annulation), numero_nouveau_bordereau, base_ht et tva régularisées"),
# --- à ajouter ---
('hebergements', A, '', "Un établissement « Hébergement » a au moins un hébergement, avec sa nature et sa catégorie ; aucune table ne le tient.", 'hebergement-chantiers-location.md:38-40', "table d'établissement, clés composées, sécurité des lignes, app:verifier-isolation"),
('sejours', A, '', "Un séjour s'ouvre à l'arrivée et se facture au départ ; aucune table ne le tient.", 'hebergement-chantiers-location.md:54-59', "vise hebergements et clients par clés composées ; index partiel des séjours ouverts pour l'« À faire »"),
('lignes_sejour', A, '', "« Mettre sur la chambre » ajoute des lignes qui ne s'effacent jamais et s'annulent par une ligne tracée.", 'hebergement-chantiers-location.md:55,57', "ajout seul ; produit visé par clé composée ; l'annulation vise la ligne annulée"),
('periodes_taxe_sejour', A, '', "Chaque période de perception a son état, qui ne change plus une fois établi, et son reversement.", 'hebergement-chantiers-location.md:44-47', "porte le reversement (montant, date, référence, bénéficiaire) et l'intérêt de retard saisi à part, seules colonnes qui passent une fois de vides à remplies après l'état établi, qui ne change plus : reversements_taxe_sejour proposée ne se crée pas"),
('chantiers', A, '', "Un chantier réunit un client, une adresse et un devis accepté ; aucune table ne le tient.", 'hebergement-chantiers-location.md:66,69,97-99', "porte la réception (date, réserves) et l'opposition sur la retenue (notifiée le, motif, levée le) : oppositions_retenue proposée ne se crée pas ; fichiers dans pieces_etablissement ; devis et factures le visent par (etablissement_id, chantier_id)"),
('contrats_location', A, '', "Le contrat de location a son numéro CTR, son objet, ses loyers et son dépôt ; aucune table ne le tient.", 'hebergement-chantiers-location.md:111-115', "numéro par sequences_documents ; les factures de loyer le visent, uniques par échéance ; les dépôts vont dans paiements ; une colonne depot_detenu, en centimes, changée dans la transaction de chaque dépôt reçu, rendu ou gardé, lit par index les dépôts encore détenus"),
('attestations_assurance_etablissements', A, '', "Chaque établissement « Chantiers » désigne les attestations de la société qui le couvrent.", 'hebergement-chantiers-location.md:92,95', "vise l'attestation par (societe_id, attestation_id) : attestations_assurance, de niveau Société, manque aussi (groupe B)"),
('commandes_fournisseur', A, '', "La règle demande la commande au fournisseur, donnée de l'établissement, avec son numéro BC et ses états.", 'achats-et-stock.md:113', "fournisseur visé par (societe_id, fournisseur_id) ; PDF gardé dix ans ; app:verifier-isolation"),
('lignes_commande', A, '', "Chaque ligne d'achat vise la ligne de commande qu'elle reprend.", 'achats-et-stock.md:113', "lignes_achat prend ligne_commande_id, visé par (etablissement_id, ligne_commande_id)"),
('prix_de_vente', A, '', "Chaque prix de vente d'un produit se garde, daté, en ajout seul, pour le prix le plus bas des 30 jours.", 'catalogue.md:54', "produit visé par clé composée ; index (etablissement_id, produit_id, date)"),
('reglages_dates', A, '', "Le fond de caisse et la remise de fidélité sont des réglages datés en ajout seul : une seule table pour tous.", 'caisse-et-clotures.md:26 ; catalogue.md:83', "une ligne par réglage et par date d'effet (clé fermée, valeur en centimes ou en centièmes de point, auteur) ; lecture de la valeur en vigueur sur (etablissement_id, cle, effet_le)"),
('contrats_depot', A, '', "Le dépôt-vente a une date de fin qui se prolonge et un état (en dépôt, vendu à régler, réglé, rendu) que l'« À faire » lit : la ligne du livre ne change jamais, il faut donc une ligne à part.", 'livre-de-police-et-occasion.md:43,82-87', "une ligne par dépôt, visée par (etablissement_id, rachat_id), unique ; termes du contrat, date de fin et état courants ; index partiels (etablissement_id, fin_le) des dépôts en cours et des dépôts vendus à régler ; chaque geste écrit aussi sa mention ou son paiement"),
('tarifs_taxe_sejour', A, '', "L'établissement saisit le tarif ou le taux voté pour chaque catégorie et chaque période, par commune, sans chevauchement.", 'hebergement-chantiers-location.md:24-27', "une ligne par commune, catégorie et période, contrainte d'exclusion contre le chevauchement ; taxes additionnelles en colonnes ; le catalogue de la DGFiP reste au référentiel du site"),
('engagements_clients', A, '', "L'engagement TGCA d'un client et l'attestation annuelle d'opérateur se gardent datés, en ajout seul.", 'catalogue.md:30 ; hebergement-chantiers-location.md:90', "client visé par clé composée ; sorte (tgca, attestation_operateur) ; fichier dans pieces_etablissement"),
]
inv = [x for x in csv.DictReader(open(D + 'inventaire.tsv'), delimiter='\t') if x['groupe'] == 'A']
names = [x['table'] for x in inv]
seen = {}
for r in rows:
    seen[r[0]] = seen.get(r[0], 0) + 1
errs = []
for n in names:
    if seen.get(n) != 1: errs.append('compte ' + n + ' ' + str(seen.get(n)))
dup = [k for k, v in seen.items() if v > 1]
if dup: errs.append('doublons ' + str(dup))
sorts = {}
for r in rows: sorts[r[1]] = sorts.get(r[1], 0) + 1
kept = {r[0] for r in rows if r[1] in (G, A)}
w31gone = {'fils_declaration','messages_declaration','demandes_declaration','questions_dossier_declaration','comptes_bancaires_dossier','operations_bancaires_dossier','soldes_comptes_dossier_jour','propositions_ecriture','parametres_fiscaux_dossier','ca3_societe','estimations_is_societe'}
allinv = {x['table'] for x in csv.DictReader(open(D + 'inventaire.tsv'), delimiter='\t')}
for r in rows:
    if r[1] in (F, C):
        if r[2] in w31gone: errs.append('cible retirée ' + r[0])
        if r[2] not in kept and r[2] not in allinv: errs.append('cible inconnue ' + r[0])
        if r[2] in names and r[2] not in kept: errs.append('cible non gardée ' + r[0])
    if not r[3] or not r[4]: errs.append('vide ' + r[0])
    for c in r:
        if '\t' in c or '\n' in c: errs.append('tab ' + r[0])
    if r[1] == A and r[0] in allinv: errs.append('ajout déjà là ' + r[0])
    if r[1] != A and r[0] not in names: errs.append('hors A ' + r[0])
print(sorts, 'A=', len(names), 'lignes=', len(rows))
print('ERREURS', errs)
with open(D + 'tri-A.tsv', 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_MINIMAL)
    w.writerow(['table', 'sort', 'cible', 'raison', 'regles', 'effet'])
    order = {G: 1, F: 0, C: 0, R: 0, A: 2}
    for r in sorted(rows, key=lambda r: (order[r[1]], r[0])):
        w.writerow(r)
