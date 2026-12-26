import csv, collections
D='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/tri-des-tables/'
inv=list(csv.reader(open(D+'inventaire.tsv'),delimiter='\t'))
H=inv[0]; rows=[dict(zip(H,r)) for r in inv[1:]]
B=[r['table'] for r in rows if r['groupe']=='B']
ACOMP={r['table'] for r in rows if r['groupe']!='B'}
A_AJOUTER={r['table'] for r in rows if r['groupe']=='B' and r['etat']=='à ajouter'}
CBT='comptabilite-cloture-banque-et-tresorerie.md'
VIT='vitesse-et-tables-de-totaux.md'
T={}
def t(nom,sort,cible,raison,regles,effet=''):
    assert nom not in T, nom
    T[nom]=(sort,cible,raison,regles,effet)

# ---------- reprises de W31 ----------
t('ca3_societe','fondre','declarations_fiscales',"Décision W31 : une seule CA3 par période, sans copie.","W31 (d) ; tables-de-la-base-suite.md:27","Ses lignes notées par la société deviennent des lignes de declarations_fiscales (origine « notée ») ; sa clé vers elle-même disparaît.")
t('estimations_is_societe','fondre','estimations_is',"Décision W31 : une seule estimation de l'impôt, sans copie.","W31 (d) ; tables-de-la-base-suite.md:27","document_remis_id et source_estimation_id disparaissent avec la copie.")
t('immobilisations','garder','',"Chaque immobilisation a sa vie (acquisition, amortissement, sortie) ; W31 la passe à la société.",f"W31 (d) ; {CBT}:8","Niveau Société (W31) : sans dossier_id ni piece_dossier_id ; clés (societe_id, …) vers comptes et la pièce de la société.")
t('annuites_amortissement','garder','',"Une ligne par année et par plan, écrite à la clôture et gardée ; W31 la passe à la société.",f"W31 (d) ; {CBT}:8","Niveau Société (W31) : sans dossier_id ; clés (societe_id, …) vers immobilisations, exercices et ecritures.")
t('lignes_a_lettrer','garder','',"Table de vitesse : les comptes à lettrer et la balance âgée se lisent sans relire les écritures.",f"{VIT}:18,72 ; W31 (d)","Société seule, sans dossier (W31).")

# ---------- fondre ----------
t('partages_dossier','fondre','autorisations_cabinet',"Même ligne que les huit cases : une clé cochée par le client pour son comptable, sur le même lien.","cabinet-hors-des-etablissements.md:16,38 ; cabinets.md:61,63","Une colonne « sorte » (case ou partage) ; la garde « banque en lecture seule seulement avec tous les établissements » passe sur la table qui reste ; la clé vers le référentiel devient (sorte, cle) ; created_at s'ajoute.")
t('referentiel_autorisations_cabinet','fondre','referentiel_autorisations_etablissement',"Même sorte de ligne (une clé et son libellé, liste fermée du site) que les autres référentiels d'autorisations.","cabinet-hors-des-etablissements.md:16 ; cabinets.md:61","Table du site renommée « referentiel_autorisations », clé (espace, cle) ; chaque table d'autorisations vise (espace, cle) avec son espace fixé par une contrainte, pour que la base refuse toute clé d'un autre espace.")
t('referentiel_partages_dossier','fondre','referentiel_autorisations_etablissement',"Même sorte de ligne : la liste fermée des cinq partages tient dans le même référentiel, espace « partage ».","cabinet-hors-des-etablissements.md:38","Même effet : clé (espace, cle) ; autorisations_cabinet vise ('partage', cle) pour un partage.")
t('referentiel_autorisations_societe','fondre','referentiel_autorisations_etablissement',"Même sorte de ligne : les autorisations de la société tiennent dans le même référentiel, espace « société ».","activites-et-limites.md:43 ; comptes-et-equipe.md:56,65","autorisations_societe vise ('societe', cle) ; le libellé reste en base, comme la règle le veut.")
t('kilometres_hors_piliqi','fondre','trajets',"Les kilomètres déjà indemnisés hors de PILIQI sont des kilomètres du même compte et du même véhicule pour l'année : une ligne de trajets de sorte « reprise ».","charges-et-tva.md:52,53","trajets gagne « sorte » (trajet ou reprise) ; une reprise n'a ni départ, ni arrivée, ni motif, ni charge, une seule par véhicule et par année (unicité partielle), figée ; le cumul du barème se lit dans une seule table.")
t('liasses_preparees','fondre','comptes_annuels',"Comme les comptes annuels, la liasse est un document de fin d'exercice préparé dans la société, avec son PDF, son auteur et son dépôt noté.",f"{CBT}:16,20 ; conservation-et-effacements.md:18","Une seule table à ajouter au lieu de deux : colonne « sorte » (comptes annuels ou liasse) ; unicité (societe_id, exercice, sorte) de la version en vigueur.")

# ---------- colonne ----------
t('identifiants','colonne','users',"Une ligne par compte, jamais deux : l'identifiant de connexion est une colonne du compte, qui ne se supprime jamais.","connexion-et-securite.md:15 ; tables-de-la-base.md:66,143","users reçoit identifiant (UNIQUE dans tout le logiciel, contrôle « 8 chiffres », tirage par INSERT … ON CONFLICT), etablissement_id du membre (clé (societe_id, etablissement_id)) et le jeton de création, unique (societe_id, jeton) ; la recherche avant le contexte passe par la même fonction que l'adresse d'un propriétaire ; la garde de la table (rien ne change ni ne se supprime, etablissement_id posé une seule fois) devient une garde de ces colonnes de users.")
t('doubles_authentifications','colonne','users',"Un seul secret par compte : trois colonnes du compte suffisent.","connexion-et-securite.md:33-38 ; emails-audit-fichiers.md:117,122","users reçoit le secret chiffré (dans $hidden), activée le et dernier pas ; effacés à la désactivation et au retrait du compte.")
t('comptes_expert_comptable','colonne','users',"Une ligne par compte de l'expert-comptable déclaré, rien ne la vise : le lien et le jeton du premier mot de passe vont sur le compte.","connexion-et-securite.md:61 ; cabinet-hors-des-etablissements.md:36","users reçoit lien_id (clé (societe_id, lien_id) vers liens_cabinet), l'empreinte du jeton, son expiration et la date du mot de passe choisi ; le lien porte l'uuid du compte et un secret sans unicité.")
t('preferences_tableau_de_bord','colonne','users',"Deux réglages au plus par compte (tableau de bord de la société, de l'établissement) : deux colonnes jsonb du compte.","ecrans.md:27 ; tableau-de-bord.md:75,83","users reçoit deux colonnes jsonb avec le contrôle « objet » ; le geste reste un geste de préférence, sans jeton.")
t('password_reset_tokens','colonne','users',"Un seul lien « Mot de passe oublié » en cours par compte : son empreinte et son expiration vont sur le compte, comme le lien d'une nouvelle adresse.","connexion-et-securite.md:61,83 ; tables-de-la-base.md:65","users reçoit l'empreinte du secret et son expiration ; le lien porte l'uuid du compte, comparé en temps constant, sans unicité ; une demande par minute se lit sur l'instant gardé.")
t('pieces_declaration_prealable','colonne','declarations_prealables',"Un récépissé a un seul fichier ; un nouveau récépissé est déjà une nouvelle ligne qui remplace l'ancienne.","livre-de-police-et-occasion.md:16,19","declarations_prealables reçoit nom, type, taille, empreinte, chemin et le contrôle antivirus ; un fichier à changer se fait par un nouveau récépissé, l'ancien restant dans l'historique.")
t('connexions_pdp','garder','',"Une connexion par société, avec ses états (active, révoquée) et la preuve de l'accord ; en colonnes de societes, le mandat, l'adresse IP et la réponse brute seraient dans une ligne que le cabinet lié lit par son lien.","facture-electronique.md:14,22,26 ; isolation-cabinets.md:33","")

# ---------- ajouter ----------
t('comptes_annuels','ajouter','',"W31 : les comptes annuels sont ceux de la société ; il faut une table pour les garder par exercice.",f"{CBT}:12-20 ; W31 (d)","Table de la société (BelongsToSociete), clés (societe_id, …) vers exercices ; reçoit aussi la liasse (sorte).")
t('bilans_ouverture','ajouter','',"W31 : le bilan d'ouverture proposé, corrigé puis validé avant toute écriture saisie de l'exercice.",f"{CBT}:24-28,60 ; comptabilite.md:73 ; W31 (d)","Table de la société, clé (societe_id, exercice_id) ; sa validation écrit l'écriture d'à-nouveaux.")
t('pieces_internes','ajouter','',"W31 : la pièce interne numérotée sans trou par exercice (« PI-2027-0001 ») qu'une écriture peut viser.",f"comptabilite.md:30 ; {CBT}:32 ; demandes-repetees.md:20 ; W31 (d)","Table de la société ; unicité (societe_id, exercice_id, numero) ; ecritures la vise par (societe_id, piece_interne_id).")
t('documentation_comptable','ajouter','',"W31 : la description de la comptabilité, une version par changement des règles de génération, gardée dix ans.","comptabilite.md:77 ; conservation-et-effacements.md:18 ; W31 (d)","Niveau à confirmer (voir questions) : le texte est écrit par PILIQI, le même pour toutes les sociétés.")
t('actions_traitees_societe','ajouter','',"Les gestes de la société (et du cabinet) ont un jeton unique (societe_id, jeton) ; actions_traitees exige un établissement et ne peut pas les garder.","tables-de-la-base.md:65 ; demandes-repetees.md:19-33","Table de la société, sœur d'actions_traitees : (societe_id, jeton) unique, compte par (societe_id, user_id), effacée au même délai ; les deux niveaux restent séparés.")
t('commissions_mois','ajouter','',"La règle la nomme : total des commissions d'un mois par société, lu par la facture du mois et l'onglet « Commissions ».",f"commission-paiement-en-ligne.md:29 ; {VIT}:18,89,96 ; tables-de-la-base.md:226","Table de la société, index (mois, societe_id), contrôle de chaque nuit ; absente de l'inventaire.")
t('remboursements_commissions','ajouter','',"La règle la nomme : la commission retenue sur un paiement ensuite remboursé ou contesté, et son avoir.","commission-paiement-en-ligne.md:29,30 ; tables-de-la-base.md:226","Table de la société ; absente de l'inventaire.")

t('designations_comptes','ajouter','',"La règle dit « table » : la désignation datée, en ajout seul, de la subdivision qui reçoit les écritures générées d'un compte de PILIQI.",f"{CBT}:59,61","Table de la société, unique par (societe_id, numéro, date) ; vise comptes par (societe_id, compte_id) ; contrôle de chaque nuit.")
t('appareils_de_confiance','ajouter','',"Plusieurs appareils par compte, chacun nommé, valable 30 jours et retirable depuis le profil : aucune table ne les tient.","connexion-et-securite.md:47 ; emails-audit-fichiers.md:117,122 ; administration-de-l-editeur.md:51","Table de la société, compte par (societe_id, user_id), empreinte du témoin sans unicité ; effacée à l'expiration, au retrait du compte et à la récupération.")
t('prorata_deduction','ajouter','',"Le prorata définitif de chaque année, confirmé ou corrigé avec un motif par qui valide les charges : aucune table ne le tient.","prorata-et-credit-de-tva.md:18,19 ; demandes-repetees.md:19","Table de la société, unique (societe_id, annee) ; ses régularisations vont dans regularisations_tva (ex tva_collectee_des_cadeaux).")
t('inscriptions_oss','ajouter','',"L'inscription au guichet unique notée, sa date d'effet et sa fin, jamais effacée ; une nouvelle inscription peut suivre : aucune table ne la tient.","guichet-unique-oss.md:19-22,29","Table de la société, en ajout seul hors la date de fin ; refus des chevauchements.")
t('codes_du_site','ajouter','',"Référentiel du site que la règle demande : codes d'activité (NAF et correspondances) et codes de la facture électronique, même forme (liste, code, libellé, source, dates).","outillage.md:52,53,58 ; facture-electronique.md:90","Table du site, sans société ; colonne « liste » (naf_rev2, naf_2025, vatex, cadre, type de document, catégorie, motif de refus, motif de rejet) ; aucune table d'une société n'y pointe.")
t('taxe_de_sejour_du_site','ajouter','',"Référentiel du site que la règle demande : barème de chaque année, taxes additionnelles et catalogue des tarifs de la DGFiP, réunis en une table.","outillage.md:53 ; hebergement-chantiers-location.md:26-28","Table du site, colonne « sorte » (barème, additionnelle, catalogue), valeurs copiées et figées dans l'hébergement.")
t('modeles_de_mentions','ajouter','',"Référentiel du site que la règle demande : textes des mentions de certification et de celles qui en tiennent lieu, avec leur référence BOFiP et leurs dates.","outillage.md:53 ; hebergement-chantiers-location.md:81,87","Table du site ; le texte se copie dans le document.")
t('calendrier_fiscal','ajouter','',"Référentiel du site que la règle demande : chaque déclaration par millésime, sa règle, sa date et sa source, dates limites OSS et échéances de l'e-reporting comprises.","outillage.md:59 ; guichet-unique-oss.md:59","Table du site ; aucune date de déclaration dans le code.")

# ---------- garder ----------
G=[
('abonnements',"Une ligne en cours par société, avec ses états (en cours, résilié, résolu, révoqué) et sa conservation de dix ans.",f"{VIT}:90 ; abonnements.md:23","formule_code perd sa clé vers formules_abonnement, retirée.") ,
('actions_traitees',"Jeton unique des gestes d'un établissement (demandes répétées).","demandes-repetees.md:14,35 ; tables-de-la-base.md:65",""),
('actions_traitees_editeur',"Jeton unique des gestes de l'éditeur, au niveau du site.","demandes-repetees.md:34",""),
('adresses_reception_pdp',"Adresses de l'annuaire de chaque établissement, avec leurs codes de routage et leur état.","facture-electronique.md:24",""),
('associes',"Liste des associés, qui change avec les entrées et les sorties.","missions-du-cabinet.md:33,49 ; demandes-repetees.md:27","dossier_id disparaît : plus de dossier non lié."),
('autorisations_cabinet',"Les cases cochées par le client pour son comptable, sur chaque lien.","cabinet-hors-des-etablissements.md:16 ; cabinets.md:61","Reçoit les partages (sorte) ; clé (sorte, cle) vers le référentiel unique."),
('autorisations_societe',"Les autorisations cochées compte par compte.","comptes-et-equipe.md:56,62,63 ; activites-et-limites.md:43","Vise ('societe', cle) du référentiel unique."),
('baremes_kilometriques',"Référentiel du site daté : le barème de chaque année, copié dans chaque trajet.","outillage.md:60 ; charges-et-tva.md:50",""),
('cache',"Table du cadre Laravel nommée par la règle.","tables-de-la-base.md:32,44 ; conservation-et-effacements.md:51",""),
('cache_locks',"Table du cadre Laravel nommée par la règle (verrous).","tables-de-la-base.md:44",""),
('charges',"Chaque charge a sa vie (déposée, validée, renvoyée, corrigée).","charges-et-tva.md:21,31,49",""),
('codes_confirmation',"Chaque courrier recommandé a son code, ses tentatives, son expiration.","inscription-et-verification.md:33 ; connexion-et-securite.md:27",""),
('codes_de_secours',"Dix codes par compte, chacun utilisé une seule fois.","connexion-et-securite.md:33,37 ; emails-audit-fichiers.md:117",""),
('comptes_bancaires_societe',"Les comptes bancaires de la société, ouverts et fermés.",f"{CBT}:39 ; isolation-cabinets.md:37","connexion_id disparaît (jamais rempli, connexions_bancaires retirée)."),
('comptes_paiement_en_ligne',"Chaque compte Stripe connecté, avec ses états et ses secrets.",f"{VIT}:84,87 ; commission-paiement-en-ligne.md:33","Niveau Société d'après la règle (etablissement_id vide pour le compte de la société), pas Établissement comme l'inventaire."),
('connexions_stripe_en_cours',"La règle la nomme : la connexion en cours, effacée un jour après.","integrations-et-paiement-en-ligne.md:24 ; vitesse-et-tables-de-totaux.md:84",""),
('credits_de_tva',"Le crédit de départ a son propre circuit (saisi, à vérifier, vérifié) et se compare à la CA3 notée.","prorata-et-credit-de-tva.md:36-46",""),
('decisions_associes',"Chaque décision signée des associés, gardée.","missions-du-cabinet.md:49 ; demandes-repetees.md:27","dossier_id disparaît : plus de dossier non lié."),
('declarations_prealables',"Livre de police : chaque récépissé et son historique (code pénal, R. 321-1).","livre-de-police-et-occasion.md:16,19","Reçoit le fichier du récépissé (colonnes)."),
('demandes_inscription',"Demande avant que la société existe, sans société.","inscription-et-verification.md:32 ; connexion-et-securite.md:61",""),
('demandes_personnes',"Chaque demande d'une personne, avec son échéance et sa réponse.","donnees-personnelles.md:16 ; demandes-repetees.md:30",""),
('distributions',"Chaque distribution de dividendes et sa mise en paiement.",f"missions-du-cabinet.md:49 ; {VIT}:76","dossier_id disparaît : plus de dossier non lié."),
('dsn_societe',"Chaque DSN d'un mois et d'un établissement employeur, son état et son dépôt.",f"{VIT}:76 ; cabinets.md:84","dossier_id disparaît : plus de dossier non lié."),
('ecarts_sirene',"Chaque écart reste dans « À faire » jusqu'à « C'est vérifié ».","inscription-et-verification.md:58",""),
('echanges_interfaces',"Journal à part des échanges avec chaque service extérieur, rejoué sans doublon.","emails-audit-fichiers.md:45",""),
('etablissements',"Table de base de la société.","tables-de-la-base.md:33",""),
('etablissements_cabinet',"Les établissements que le lien ouvre au comptable, quand ce n'est pas tous.","cabinet-hors-des-etablissements.md:17 ; cabinets.md:63",""),
('evenements_transmission_pdp',"Les états successifs de chaque facture transmise, qui s'ajoutent.","facture-electronique.md:110,112",""),
('exports_personnes',"Chaque export d'une personne, son fichier effacé au septième jour, la ligne restant.","donnees-personnelles.md:60 ; demandes-repetees.md:30","Lecteurs et délai différents de telechargements_documents : pas de fusion."),
('failed_jobs',"Table du cadre Laravel nommée par la règle.","tables-de-la-base.md:32 ; conservation-et-effacements.md:51",""),
('fichiers_en_controle_societe',"Chaque envoi de fichier, de son dépôt à la fin de ses contrôles ; sa sœur d'établissement ne peut pas la recevoir.","demandes-repetees.md:29 ; place-des-documents.md:13",""),
('fonctions_societe',"La règle la nomme : périodes datées de chaque fonction prise.","abonnements-formules.md:55 ; tables-de-la-base.md:226 ; isolation-cabinets.md:33",""),
('fournisseurs',"Fiches des fournisseurs de la société.",f"{VIT}:79 ; catalogue.md",""),
('imports_fournisseurs',"Chaque import d'un fichier de fournisseurs ; sa sœur est d'établissement.","emails-audit-fichiers.md:92 ; demandes-repetees.md:22",""),
('job_batches',"Table du cadre Laravel nommée par la règle.","tables-de-la-base.md:32 ; conservation-et-effacements.md:51",""),
('jobs',"Table du cadre Laravel (file des tâches).","tables-de-la-base.md:32,44",""),
('journal_audit',"Journal d'audit, en ajout seul, chaîné.","emails-audit-fichiers.md:38 ; tables-de-la-base.md:165",""),
('liens_cabinet',"Chaque lien entre un cabinet ou un expert-comptable déclaré et la société, avec ses états.","tables-de-la-base-suite.md:17 ; tables-de-la-base.md:33",""),
('lignes_de_charge',"Les lignes par taux de chaque charge, figées à la validation.","charges-et-tva.md:70",""),
('lignes_distribution',"Le montant et le paiement de chaque associé d'une distribution.",f"{VIT}:76 ; missions-du-cabinet.md:49",""),
('lignes_import_fournisseurs',"L'état de chaque ligne d'un import ; sa sœur est d'établissement.","emails-audit-fichiers.md:92",""),
('lignes_paie_mois',"Table de vitesse : le tableau par salarié du mois.",f"{VIT}:75",""),
('migrations',"Table du cadre Laravel.","tables-de-la-base.md:168",""),
('moyens_paiement_abonnement',"Chaque moyen de paiement de l'abonnement, avec ses états, gardé dix ans.","demandes-repetees.md:32 ; conservation-et-effacements.md:48",""),
('notifications',"Chaque notification de la cloche, lue ou non.","tables-de-la-base.md:58",""),
('operations_bancaires',"Les opérations des relevés, une par ligne.",f"{CBT}:39 ; comptabilite.md:30",""),
('pcg_comptes',"Référentiel du site daté : le plan comptable général.","comptabilite.md:65",""),
('periodes_activite',"Les périodes de chaque établissement, lues pour l'abonnement et la cession.",f"{VIT}:91",""),
('pieces_de_charge',"Les fichiers de chaque charge, dans leur ordre, gardés dix ans.","charges-et-tva.md:21 ; place-des-documents.md:13",""),
('pieces_jointes_fournisseurs',"Documents de la fiche d'un fournisseur, que le comptable ne lit jamais : pas de fusion avec les pièces de charge.","catalogue.md:96,102 ; cabinet-hors-des-etablissements.md:17",""),
('pieces_paie',"Les pièces de paie d'un dépôt, lues par les seuls comptes de la paie.",f"{VIT}:76,79",""),
('pieces_verification',"Pièces d'une vérification à la main, effacées après la décision.","inscription-et-verification.md:33",""),
('place_documents',"Table de vitesse nommée par la règle : la place utilisée, une ligne par société, mise à jour à chaque dépôt.",f"{VIT}:97 ; tables-de-la-base.md:226 ; place-des-documents.md:16",""),
('regimes_tva_societe',"Le régime de TVA est daté : chaque changement est une ligne.","societe-et-etablissements.md:61 ; tva-exigible-et-regimes.md",""),
('reglages_abonnement',"La règle la nomme : paiement de l'abonnement et factures en plus.","abonnements-formules.md:55 ; tables-de-la-base.md:226",""),
('reglages_missions_societe',"Réglages juridiques et de paie, écrits aussi par le comptable lié : en colonnes de societes, le cabinet écrirait la ligne de la société.","missions-du-cabinet.md:33 ; demandes-repetees.md:27","dossier_id disparaît : plus de dossier non lié."),
('remboursements_credit_tva',"Chaque demande de remboursement a ses états (demandée, accordée, refusée, annulée).","prorata-et-credit-de-tva.md:32,33",""),
('rib_fournisseurs',"Chaque RIB d'un fournisseur et son historique, confirmé par le propriétaire.","catalogue.md:103,104",""),
('sessions',"Table du cadre Laravel nommée par la règle (sessions et appareils).","tables-de-la-base.md:44 ; connexion-et-securite.md:82",""),
('sirets_etablissements',"Les SIRET réservés, unicité voulue dans tout le logiciel, et leur historique.","administration-de-l-editeur.md:87 ; isolation-et-lectures.md:91",""),
('societes',"Table de base.","tables-de-la-base.md:33",""),
('soldes_comptes_jour',"Table de vitesse : la balance et le grand livre se lisent sans relire les écritures.",f"{VIT}:69,70","Seule table de soldes (W31)."),
('sous_traitants_ulterieurs',"Liste publique datée des sous-traitants, reprise dans le registre de chaque société.","donnees-personnelles.md:37",""),
('taux_tva_territoires',"Référentiel du site daté : les taux de chaque territoire.","fiche seule (S13) ; guichet-unique-oss.md:34","Reçoit aussi les taux des pays de l'Union (OSS) : même forme (lieu, taux, nature, début, fin, source), plus la date de lecture dans la TEDB ; aucune table de plus."),
('tetes_journal_audit',"La règle demande une ligne de tête à part pour chaîner une table en ajout seul.","tables-de-la-base.md:165",""),
('totaux_depots_jour',"Table de vitesse nommée par la règle (dépôt-vente).",f"{VIT}:33,95",""),
('totaux_factures_jour',"Table de vitesse : le compte des factures (décision de l'éditeur).",f"{VIT}:18 ; abonnements-formules.md:15",""),
('totaux_paie_mois',"Chaque dépôt du journal de paie d'un mois, jamais recalculé.",f"{VIT}:74","dossier_id disparaît : plus de dossier non lié."),
('traces_audit',"Adresse IP et navigateur effacés après un an, alors que le journal est en ajout seul.","conservation-et-effacements.md:23",""),
('trajets',"Chaque trajet a sa vie (déposé, validé, extourné).","charges-et-tva.md:52-55","Reçoit les kilomètres déjà indemnisés hors de PILIQI (sorte « reprise »)."),
('transmissions_pdp',"Chaque facture transmise ou reçue par la plateforme.","facture-electronique.md:14,114",""),
('transmissions_propriete',"Chaque transmission de la propriété, avec son lien et ses états.","connexion-et-securite.md:61 ; comptes-et-equipe.md:86",""),
('tva_collectee_des_cadeaux',"Une ligne de charge validée ne change plus : la TVA corrigée plus tard sur une ligne s'écrit à part.","charges-et-tva.md:73 ; prorata-et-credit-de-tva.md:18","Devient « regularisations_tva » avec une colonne « sorte » : elle reçoit aussi la régularisation de chaque ligne mixte au prorata définitif, même sorte de ligne (TVA corrigée sur la déclaration en cours, qui désigne sa ligne de charge) ; aucune table de plus pour le prorata."),
('types_de_charge_de_la_societe',"Les types que la société ajoute à la liste de PILIQI.","charges-et-tva.md:31",""),
('types_de_charge_piliqi',"Référentiel du site daté : la liste des types et leur compte.","comptabilite.md:49 ; charges-et-tva.md:31,50",""),
('users',"Table de base des comptes.","tables-de-la-base.md:55,66","Reçoit identifiant, double authentification, compte de l'expert-comptable déclaré, préférences du tableau de bord et lien « Mot de passe oublié »."),
('vehicules_personnels',"Les véhicules de chaque compte, remplacés sans être changés.","charges-et-tva.md:51",""),
('verifications_societe',"Chaque vérification et son résultat.","inscription-et-verification.md:56,58",""),
('versions_des_regles',"La version des règles fiscales affichée en bas du menu.","developpement.md:50 ; ecrans.md:90",""),
('violations_signalees',"Chaque avis de violation à la société, par étapes datées.","donnees-personnelles.md:41,62",""),
]
for n,r,g,e in G: t(n,'garder','',r,g,e)

# ---------- contrôles ----------
nouveaux={'actions_traitees_societe','commissions_mois','remboursements_commissions','designations_comptes','appareils_de_confiance','prorata_deduction','inscriptions_oss','codes_du_site','taxe_de_sejour_du_site','modeles_de_mentions','calendrier_fiscal'}
assert set(T)==set(B)|nouveaux, (set(B)-set(T), set(T)-set(B)-nouveaux)
partants={n for n,v in T.items() if v[0] in ('fondre','colonne','retirer')}
for n,v in T.items():
    if v[0] in ('fondre','colonne'):
        c=v[1]; assert c in T or c in ACOMP, (n,c)
        assert c not in partants or c=='referentiel_autorisations_etablissement', (n,c)
    if v[0]=='ajouter': assert n in A_AJOUTER or n in nouveaux
    if n in A_AJOUTER: assert v[0] in ('ajouter','fondre')
existants=[n for n in B if n not in A_AJOUTER]
assert len(existants)==97
cnt=collections.Counter(T[n][0] for n in existants)
aj=[n for n,v in T.items() if v[0]=='ajouter']
fondre_tot=sum(1 for v in T.values() if v[0]=='fondre')
assert cnt['garder']+cnt['fondre']+cnt['colonne']+cnt['retirer']==97
apres=cnt['garder']+len(aj)
with open(D+'tri-B.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['table','sort','cible','raison','regles','effet'])
    ordre={'fondre':0,'colonne':1,'retirer':2,'ajouter':3,'garder':4}
    for n in sorted(T,key=lambda x:(ordre[T[x][0]],x)):
        w.writerow([n,*T[n]])
print('existantes',len(existants),dict(cnt),'fondre total',fondre_tot,'ajouter',len(aj),'apres',apres)
