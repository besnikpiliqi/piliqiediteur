# Remarques et sujets mis à l'état présent ; lu par corriger_relecture.py (exec), qui fournit G, partie, commun,
# remarque, changer_remarque, poser_remarque et remplacer.

# Sujets des fichiers communs qui portent une ligne mère
for cid, texte in [
        ('commun/stock', ' Il porte aussi la ligne mère du thème, achats-et-stock.md:21 (seul un établissement qui a '
                         'coché « Revente d’articles » a des produits suivis en stock, des achats de marchandises et '
                         'un stock).'),
        ('commun/journee-de-caisse', ' Il porte aussi la ligne mère du thème, caisse-et-clotures.md:16 (une seule '
                                     'caisse par établissement).'),
        ('commun/encaissements', ' Il porte aussi la ligne mère du thème, paiements-et-avoirs.md:14 (le montant d’un '
                                 'paiement est égal au total imputé).'),
        ('commun/livre-de-police', ' Il porte aussi la ligne mère du thème, livre-de-police-et-occasion.md:14 (sans '
                                   '« Objets d’occasion », ni livre de police, ni rachat, ni dépôt-vente, ni vente '
                                   'sur la marge).')]:
    commun(cid)['sujet'] += texte

# ------------------------------------------------------------------------------------------------ autres.json
poser_remarque('autres', 'Fichiers communs de ce groupe :', remplacer(
    G['autres']['remarques'][remarque('autres', 'Fichiers communs de ce groupe :')],
    'Fichiers communs de ce groupe : 17 (13 avant, moins commun/calculs, plus commun/espace-de-l-editeur, '
    'commun/ouvertures-de-l-editeur, commun/site-public, commun/double-authentification et '
    'commun/conditions-generales).',
    'Fichiers communs de ce groupe : 15 dans « communs_proposes », dont commun/espace-de-l-editeur, '
    'commun/ouvertures-de-l-editeur, commun/site-public, commun/double-authentification et '
    'commun/conditions-generales ; et 2 entrées « commun/… » de « parties », sans bouton, commun/demandes-repetees et '
    'commun/emails-audit-et-fichiers, qui portent leurs règles et tiennent les tables de tous des jetons et du journal '
    'd’audit (organisation-du-travail.md:54).'))

poser_remarque('autres', 'Lignes mères-titres :',
    'Lignes mères-titres : la clé « meres_titres » (lue par outils/appliquer_decoupage.py) liste les 7 lignes qui ne '
    'sont qu’un titre (texte qui finit par « : » ou d’un seul mot) et dont les sous-puces forment des blocs qui se '
    'lisent seuls et vont dans d’autres parties : connexion-et-securite.md:20, societe-et-etablissements.md:64, '
    'declaration-de-tva.md:12, hebergement-chantiers-location.md:23 et :65, devis.md:16, prix-et-tva-des-achats.md:14. '
    'La porte refuse dans cette clé une ligne qui porte une règle. Une ligne mère qui porte une règle est dans la partie '
    'ou le fichier commun dont c’est la règle ; une sous-puce séparée d’elle n’est acceptée que si sa partie nomme le '
    'fichier commun de la mère, si toutes les parties qui lisent son fichier commun le nomment, ou si sa partie (ou son '
    'fichier commun) cite la mère dans sa clé « meres_en_renvoi », que la porte contrôle (mère connue, sous-puce '
    'vraiment séparée, aucun doublon, aucun renvoi inutile). Mères qui sont dans un fichier commun : '
    'achats-et-stock.md:21 (commun/stock), caisse-et-clotures.md:16 (commun/journee-de-caisse), '
    'paiements-et-avoirs.md:14 (commun/encaissements), livre-de-police-et-occasion.md:14 (commun/livre-de-police), '
    'inscription-et-verification.md:18 (commun/verification-par-courrier), documents-de-vente.md:16 '
    '(commun/documents-de-vente), emails-audit-fichiers.md:14 et :77 (commun/emails-audit-et-fichiers), '
    'prix-et-tva.md:22 (commun/calcul-des-ventes), outillage.md:23 (commun/outillage), '
    'integrations-et-paiement-en-ligne.md:44 (commun/lien-de-paiement) et tableau-de-bord.md:13 (commun/a-faire). '
    'Mères en renvoi : « Points ouverts — mères en renvoi ». societe-et-etablissements.md:64 (« Identité et réglages '
    'communs ») est un titre seul, quoique sa sous-puce :68 commence par « Elle porte aussi les réglages fiscaux '
    'communs » : « Elle » est la société, ce que dit la page de la société qui la porte (societe/parametres-fiscaux) ; '
    'ramener :68 et ses sous-points dans societe/identite viderait « Paramètres fiscaux » de ses règles.')

G['autres']['remarques'].append(
    'Points ouverts — mères en renvoi : ces lignes mères portent une règle et restent dans la partie ou le fichier '
    'commun dont c’est la règle ; des sous-puces sont ailleurs, et la partie ou le fichier commun de chacune cite la mère '
    'dans « meres_en_renvoi » : catalogue.md:18 (etablissement/clients ; renvois dans etablissement/produits, services, '
    'taxe-de-sejour, relances, societe/fournisseurs, commun/encaissements, commun/ecrans-et-gestes, '
    'commun/calcul-des-ventes) ; comptes-et-equipe.md:16 (societe/comptes ; acces/inscription, '
    'etablissement/equipe-de-l-etablissement, etablissement/caisse, societe/remunerations, commun/documents-de-vente, '
    'commun/emails-audit-et-fichiers) ; comptes-et-equipe.md:19 (acces/inscription ; commun/conditions-generales, '
    'societe/cabinet-comptable) ; connexion-et-securite.md:68 (acces/connexion ; etablissement/postes-reconnus) ; '
    'inscription-et-verification.md:64 (acces/inscription ; etablissement/la-societe) ; '
    'societe-et-etablissements.md:36 (societe/etablissements ; societe/parametres-fiscaux, societe/identite) ; et, pour '
    'une sous-puce rangée dans un fichier commun lu par bien plus de parties que celui de sa mère, achats-et-stock.md:21 '
    '(commun/vitesse-et-tables-de-totaux), caisse-et-clotures.md:16 (commun/encaissements, commun/documents-de-vente, '
    'commun/conservation), paiements-et-avoirs.md:14 (commun/lien-de-paiement), livre-de-police-et-occasion.md:14 '
    '(commun/tva-sur-la-marge). Le fichier d’une partie remplace les fichiers de thème (CONSIGNES.md, chemin final '
    '.claude/rules/<espace>/<partie>.md) : la ligne mère citée en renvoi doit donc y être recopiée telle quelle en tête '
    'de son bloc, comme renvoi, sans être rangée dans la partie. outils/assembler.py ne le fait pas encore : il refuse '
    'toute sous-puce dont la mère est dans une autre partie, même sous une mère-titre ou une mère d’un fichier commun '
    'nommé ; il doit accepter les mêmes cas que outils/appliquer_decoupage.py (lire « meres_titres » dans '
    'decoupage/autres.json, « meres_en_renvoi » et « communs » de chaque entrée dans donnees/parties.json) et recopier la mère des '
    'renvois. CONSIGNES.md (« Ses sous-points restent avec elle ») est à compléter de ces exceptions. Le découpage ne '
    'réécrit aucune règle. Proposition à l’architecte : séparer, dans le fichier de règles, le titre de chacune de ces '
    'lignes et sa règle, qui deviendrait une sous-puce à part ; les renvois tomberaient alors.')

changer_remarque('autres', 'Chemins des migrations :',
    'Un fichier commun ne tient aucune table et n’a aucun motif de migration (commun/isolation garde « database/** »).',
    'Un fichier commun de « communs_proposes » ne tient aucune table. Les tables de tous (organisation-du-travail.md:54) '
    'sont tenues par des entrées « commun/… » de « parties », chacune fixée par la porte : commun/demandes-repetees '
    '(actions_traitees, actions_traitees_de_la_societe, actions_traitees_editeur), commun/emails-audit-et-fichiers '
    '(journal_audit, tetes_journal_audit, traces_audit), commun/cloche (notifications) et commun/veille-et-mises-a-jour '
    '(versions_des_regles) ; une entrée « commun/… » ne tient aucune autre table. Seuls « database/** » et « **/*.php » '
    'sont permis comme motifs larges, aux fichiers communs seuls, pour charger les règles dont l’en-tête les porte '
    '(developpement.md, outillage.md, vitesse-et-tables-de-totaux.md, tables-de-la-base.md, laravel-boost.md) ; tout '
    'autre motif, d’une partie ou d’un fichier commun, qui couvre la migration d’une table qu’il ne tient pas est refusé '
    'par la porte.')

changer_remarque('autres', 'Clés lues par outils/appliquer_decoupage.py',
    '« meres_titres » (lignes mères-titres), « ecrans_hors_releve » (pages du site public hors du relevé) et '
    '« lots_transversaux » (lots de cahier/5 sans écran ni table : L85, L89, L109 ; un fichier commun ne porte pas de '
    'lot).',
    '« meres_titres » (lignes mères-titres), « meres_en_renvoi » (dans une partie ou un fichier commun : mères citées '
    'par ses sous-puces séparées), « ecrans_hors_releve » (pages du site public hors du relevé) et « lots_transversaux » '
    '(lots de cahier/5 sans écran ni table : L85, L89, L109 ; un fichier commun de « communs_proposes » ne porte pas '
    'de lot ; une entrée « commun/… » de « parties » porte les lots de ses tables).')

poser_remarque('autres', 'Tables, une seule place chacune :',
    'Tables, une seule place chacune : la liste complète a 306 tables (les 272 de cahier/2, les 3 des migrations '
    'existantes qui n’y sont pas, les 13 des bases du registre et de la démonstration, nommées « registre.<table> » et '
    '« demonstration.<table> », et les 18 que citent les règles sans fichier ; un ancien nom de « nom_existant », comme '
    'magasins ou mandats_pdp, compte pour son nouveau nom), plus migrations, la table de Laravel. Chacune a une seule '
    'partie propriétaire, celle dont les actions l’écrivent (organisation-du-travail.md:54) : quand plusieurs parties '
    'l’écrivent, celle qui porte le lot de son premier écrivain (feuille-de-route.md:21 ; cahier/5 L91 pour les tables '
    'de totaux) ; une table de tous (journal d’audit, jetons, notifications), son entrée « commun/… ». Une autre partie '
    'qui écrit dans une table le fait par l’action de la partie propriétaire et la cite sous « Tables d’autres '
    'parties ». Les tables de Laravel sont dans « tables_techniques », avec la partie ou le commun qui les décrit '
    '(commun/outillage ; acces/connexion pour sessions et password_reset_tokens). Les tables qu’une règle retire sont '
    'dans « tables_retirees », chacune avec sa raison, que la porte contrôle (la raison cite une ligne qui nomme la '
    'table, ou cahier/2, 0-tables-supprimees.md, ou un « ne se crée pas » de cahier/2 ou de cahier/5 ; toute citation '
    'est recopiée exactement de sa source) : les 5 de l’API, les 3 de l’ancien site de démonstration et les 13 des '
    'bases du registre et de la démonstration (demonstration.md:18-19 ; cahier/5 l. 335), les 14 que cahier/2 dit « ne '
    'se crée pas » (paie calculée, registres légaux, revenus du foyer, secteurs particuliers), connexions_bancaires et '
    'signatures_electroniques (services extérieurs non acceptés).')

changer_remarque('autres', 'Fonctions sans table :',
    'les contrôles de la société, et les tables de la comptabilité propre de la société (écritures saisies, lignes, mois '
    'figés, lettrages, FEC produits, imports, relevés et rapprochements, immobilisations, travaux d’inventaire, clôture : '
    'L37, L102, L104). Chacune ira, quand cahier/2 la décrira, à la partie qui porte son lot et son écran.',
    'les contrôles de la société, le compte des factures par jour (L21, etablissement/factures, table de totaux de son '
    'premier écrivain, cahier/5 L91), prorata_deduction (L35, societe/credit-de-tva-et-prorata), les tables du registre '
    'des objets, du dépôt-vente et de la globalisation (L44, etablissement/livre-de-police ; cahier/5 l. 340-345), et '
    'les tables de la comptabilité propre de la société (écritures générées et saisies, lignes, mois figés, lettrages, '
    'FEC produits, imports, relevés et rapprochements, travaux d’inventaire, clôture : L37, L102, L103, L104 ; '
    '« Points ouverts — comptabilité propre de la société » de decoupage/societe.json). Chacune ira, quand cahier/2 la '
    'décrira, à la partie qui porte son lot et son écran.')

# ------------------------------------------------------------------------------------------------ etablissement.json
poser_remarque('etablissement', 'Lignes de niveau 0 dont les sous-points vont dans plusieurs parties :',
    'Lignes de niveau 0 dont les sous-points vont dans plusieurs parties : celles qui portent une règle sont dans le '
    'fichier commun dont c’est la règle, `caisse-et-clotures.md:16` (`commun/journee-de-caisse`), '
    '`paiements-et-avoirs.md:14` (`commun/encaissements`), `livre-de-police-et-occasion.md:14` '
    '(`commun/livre-de-police`), `achats-et-stock.md:21` (`commun/stock`), `documents-de-vente.md:16` '
    '(`commun/documents-de-vente`), `prix-et-tva.md:22` (`commun/calcul-des-ventes`), '
    '`integrations-et-paiement-en-ligne.md:44` (`commun/lien-de-paiement`, avec sa sous-puce `:48`) et '
    '`tableau-de-bord.md:13` (`commun/a-faire`, avec `:14` et ses autres sous-points ; les parties d’ici qui les '
    'suivent le nomment : `tableau-de-bord`, `equipe-de-l-etablissement`, `caisse`, `factures`, `devis`, `paiements`, '
    '`les-caisses`, `paiement-en-ligne`) ; `catalogue.md:18` reste à `etablissement/clients` et '
    '`comptes-et-equipe.md:16` à `societe/comptes`, chaque partie qui suit une de leurs sous-puces les citant dans '
    '« meres_en_renvoi ». `hebergement-chantiers-location.md:23` et `:65` et `devis.md:16`, titres seuls, sont dans la '
    'clé « meres_titres » de `decoupage/autres.json`. Aucun bloc de niveau 1 ou plus n’est coupé.')

poser_remarque('etablissement', 'Tables, une seule partie propriétaire :',
    'Tables, une seule partie propriétaire : `changements_fin_exercice` est à `editeur/a-traiter`, procédure de '
    'l’éditeur qui seule change la fin d’exercice (`caisse-et-clotures.md:93`, geste à deux personnes, '
    '`administration-de-l-editeur.md:30`) ; `comptes_paiement_en_ligne` est à `societe/integrations`, où le '
    'propriétaire seul connecte, coupe et reconnecte le compte (`integrations-et-paiement-en-ligne.md:23`), et que '
    '`etablissement/paiement-en-ligne` lit comme table d’une autre partie ; `preferences_tableau_de_bord` (niveau '
    'Société dans `cahier/2`) est à `societe/tableau-de-bord`, que le tableau de bord de l’établissement lit ; '
    '`versements_prestataire` (niveau Établissement) est à `etablissement/paiement-en-ligne`, qui reçoit les '
    'notifications de Stripe, et `societe/banque` la lit ; `fichiers_en_controle` est à `factures-d-achat` (contrôle des '
    'fichiers de la pièce d’un achat ou d’un avoir fournisseur, `achats-et-stock.md:30`) ; `sequences_documents` à '
    '`factures` ; `actions_traitees`, jetons uniques de l’établissement, est une table de tous de '
    '`commun/demandes-repetees` (`organisation-du-travail.md:54`), que chaque geste de la liste de '
    '`demandes-repetees.md` écrit par les actions de ce fichier commun.')

poser_remarque('etablissement', 'À faire dans `decoupage/societe.json`',
    'Tables et fichiers communs de `decoupage/societe.json` liés à ce groupe : `societe/stock-et-occasions` tient '
    '`declarations_prealables` et `pieces_declaration_prealable` et nomme `commun/livre-de-police` ; `societe/identite` '
    'nomme `commun/chantiers` ; `societe/integrations` tient `comptes_paiement_en_ligne` et nomme '
    '`commun/lien-de-paiement` (lien, passage, contestations et remboursements signalés, que montre l’espace de la '
    'société) ; `societe/tableau-de-bord` tient `preferences_tableau_de_bord` ; `versements_prestataire` est à '
    '`etablissement/paiement-en-ligne`, `societe/banque` la lit.')

poser_remarque('etablissement', 'Tables de totaux d’un établissement',
    'Tables de totaux d’un établissement (vitesse-et-tables-de-totaux.md:22-38), une seule partie chacune : chaque '
    'table naît dans le lot de son premier écrivain (feuille-de-route.md:21, cahier/5 L91) et appartient à la partie '
    'qui porte ce lot ; les autres parties qui l’écrivent le font par l’action de cette partie, dans la transaction de '
    'leur geste. `etablissement/factures` (L21) tient `totaux_ventes_jour`, `totaux_ventes_taux_jour`, '
    '`totaux_produits_jour` et `totaux_clients_jour` ; `etablissement/paiements` (L22) `totaux_encaissements_jour` et '
    '`totaux_a_encaisser` ; `etablissement/avoirs` (L23) `totaux_avoirs_ouverts` ; `etablissement/factures-d-achat` '
    '(L17) `totaux_achats_jour`, `totaux_a_payer` et `totaux_pieces_jour` (pièces du client et celles sans fichier, '
    'écrites à la naissance de chaque pièce par le geste du client, :37 ; aucun geste d’un compte du cabinet ne '
    'l’écrit, :38 ; « Ventes et achats » du cabinet et de l’expert-comptable déclaré et sa page « Bonjour » la lisent) ; '
    '`etablissement/produits` (L17, L78) `totaux_stock_jour` et `totaux_ajustements_stock_jour` ; '
    '`etablissement/paiement-en-ligne` `paiements_en_ligne_a_verser`, seule à l’écrire. `etablissement/tableau-de-bord`, '
    'qui porte L91 et dont les graphiques et les chiffres clés lisent ces tables (:94), n’en tient aucune. '
    '`totaux_depots_jour` est à `societe/stock-et-occasions` (L44), où se montre le dépôt-vente. '
    '`referentiel_autorisations_etablissement` est à `etablissement/equipe-de-l-etablissement`.')

G['etablissement']['remarques'].append(
    'Points ouverts — tables de totaux : cahier/5 L91 nomme le lot de création de chaque table de totaux, sauf '
    '`totaux_pieces_jour` ; elle est rangée à `etablissement/factures-d-achat`, partie de son premier écrivain (L17, '
    'facture d’achat), les factures, tickets, paiements, avoirs, clôtures de caisse et pièces du livre de police l’écrivant '
    'ensuite par son action. « celles du cabinet (L48, L53) » de L91 peut la viser : à trancher par l’architecte, qui '
    'nommera son lot dans L91.')

# ------------------------------------------------------------------------------------------------ societe.json
poser_remarque('societe', 'Tables, une seule partie propriétaire :',
    'Tables, une seule partie propriétaire. Tables tenues hors de la société : versements_prestataire '
    '(etablissement/paiement-en-ligne), invitations_cabinet et invitations_cabinet_etablissements '
    '(cabinet/inviter-le-client), ecritures et lignes_ecriture (cabinet/ecritures), factures_editeur, '
    'lignes_facture_editeur, paiements_factures_editeur, relances_factures_editeur (editeur/abonnements, qui a aussi '
    'series_factures_editeur), suspensions_societe (editeur/societes), ouvertures_editeur et lectures_ouverture '
    '(editeur/ouvertures), sous_traitants_ulterieurs (site-public/sous-traitance), changements_fin_exercice '
    '(editeur/a-traiter, procédure de l’éditeur qui seule change la fin d’exercice, caisse-et-clotures.md:93) ; '
    'journal_audit, tetes_journal_audit et traces_audit (commun/emails-audit-et-fichiers) et '
    'actions_traitees_de_la_societe (commun/demandes-repetees), tables de tous (organisation-du-travail.md:54). Tables '
    'tenues ici : pcg_comptes (societe/grand-livre-et-balance), preferences_tableau_de_bord (societe/tableau-de-bord), '
    'comptes_paiement_en_ligne (societe/integrations), declarations_prealables et pieces_declaration_prealable '
    '(societe/stock-et-occasions, où se saisit le récépissé ; etablissement/livre-de-police les lit), liens_cabinet '
    '(societe/cabinet-comptable, où le propriétaire accepte et termine le lien ; cabinet/dossiers la lit), '
    'demandes_personnes (societe/donnees-personnelles, où la société note et répond ; editeur/violations-et-demandes, '
    'qui transmet une demande, l’écrit par l’action de cette partie).')

changer_remarque('societe', 'Tables sans partie propriétaire relevées par la relecture',
    'echanges_interfaces (journal à part des échanges de chaque service extérieur, emails-audit-fichiers.md:45, '
    'qu\'aucun écran ne montre) à societe/facture-electronique, comme le propose la relecture, la plateforme agréée '
    'étant l\'interface qui y écrit le plus ;',
    'echanges_interfaces (journal à part des échanges de chaque service extérieur, emails-audit-fichiers.md:45, '
    'qu\'aucun écran ne montre) à societe/verification, dont le contrôle au répertoire Sirene l\'écrit le premier (L09), '
    'les autres interfaces (plateforme agréée, envoi recommandé, Stripe) l\'écrivant par l\'action de cette partie ; '
    'codes_confirmation à societe/verification, qui montre, vérifie et refait le code du courrier (le premier code naît '
    'à la création de la société par acces/inscription, ceux de la récupération et du transfert forcé par '
    'editeur/recuperations, chacun par l\'action de cette partie) ;')

changer_remarque('societe', 'Tables sans partie propriétaire relevées par la relecture',
    'Tables sans partie propriétaire relevées par la relecture, maintenant rangées :',
    'Autres tables rangées :')

poser_remarque('societe', 'Sous-puces séparées de leur ligne mère',
    'Sous-puces séparées de leur ligne mère : la porte (outils/appliquer_decoupage.py) n’accepte une sous-puce dont la '
    'mère est ailleurs que si la mère est un titre seul de la clé « meres_titres » de decoupage/autres.json '
    '(ici societe-et-etablissements.md:64, sous-blocs :68-76, :77, :91, :92 à societe/parametres-fiscaux ; '
    'declaration-de-tva.md:12, sous-bloc :26 et suivants à societe/declaration-ca3), si sa partie nomme le fichier '
    'commun de la mère (inscription-et-verification.md:18, dans commun/verification-par-courrier ; achats-et-stock.md:21, '
    'dans commun/stock, que nomment societe/etablissements et societe/stock-et-occasions), ou si sa partie cite la mère '
    'dans « meres_en_renvoi » : societe-et-etablissements.md:36 (societe/etablissements ; sous-blocs :56-63 à '
    'societe/parametres-fiscaux, :64 et :99 à societe/identite), comptes-et-equipe.md:16 (societe/comptes ; :70 à '
    'societe/remunerations), comptes-et-equipe.md:19 (acces/inscription ; :30 à societe/cabinet-comptable), '
    'catalogue.md:18 (etablissement/clients ; :84 à societe/fournisseurs). Liste de toutes les mères en renvoi : '
    '« Points ouverts — mères en renvoi » de decoupage/autres.json. outils/assembler.py refuse encore toute sous-puce '
    'dont la mère est dans une autre partie (« la sous-puce … est ici, sa ligne mère … est dans … ») : il doit accepter '
    'les mêmes cas que la porte et recopier la mère d’un renvoi (même remarque).')

changer_remarque('societe', 'À faire par le groupe du cabinet',
    'sa ligne mère comptes-et-equipe.md:19 reste à acces/inscription et figure dans la clé « meres_titres » de '
    'decoupage/autres.json, sans laquelle la porte refuse cette sous-puce ;',
    'sa ligne mère comptes-et-equipe.md:19 est à acces/inscription, et societe/cabinet-comptable la cite dans '
    '« meres_en_renvoi » ;')

changer_remarque('societe', 'Tables d\'un dossier du cabinet retirées des parties de la société',
    'Les tables propres de la comptabilité de la société (écritures saisies, lignes, mois figés, lettrages, FEC, '
    'relevés, rapprochements, travaux d\'inventaire, clôture), que cahier/2 ne décrit pas encore (cahier/5, L37, L102, '
    'L104), iront à ces parties de la société quand cahier/2 les décrira. immobilisations et annuites_amortissement '
    'restent à societe/immobilisations, seule partie qui les écrit (L61), bien que cahier/2 les mette au niveau Cabinet.',
    'Les tables propres de la comptabilité de la société : « Points ouverts — comptabilité propre de la société ». '
    'immobilisations et annuites_amortissement sont à societe/immobilisations, seule partie qui les écrit (L61, L104).')
G['societe']['remarques'][remarque('societe', 'Tables d\'un dossier du cabinet retirées des parties de la société')] = \
    G['societe']['remarques'][remarque('societe', 'Tables d\'un dossier du cabinet retirées des parties de la société')] \
    .replace('Tables d\'un dossier du cabinet retirées des parties de la société :', 'Tables d\'un dossier du cabinet :') \
    .replace('lettrages et lignes_lettrage (societe/lettrage) vont à cabinet/comptes ; periodes_comptables et '
             'imports_ecritures (societe/tenue-de-l-exercice), travaux_inventaire (societe/cloture-de-l-exercice) et '
             'fec_generes (societe/fichier-des-ecritures) à cabinet/ecritures ; releves_bancaires et '
             'rapprochements_bancaires (societe/banque) à cabinet/banque ; valeurs_declaration (societe/declaration-ca3) '
             'à cabinet/echeancier, avec declarations_fiscales ; beneficiaires_effectifs (societe/identite) à '
             'cabinet/identification-du-client ;',
             'lettrages et lignes_lettrage sont à cabinet/comptes ; periodes_comptables, imports_ecritures, '
             'travaux_inventaire et fec_generes à cabinet/ecritures ; releves_bancaires et rapprochements_bancaires à '
             'cabinet/banque ; valeurs_declaration à cabinet/echeancier, avec declarations_fiscales ; '
             'beneficiaires_effectifs à cabinet/identification-du-client ;')

G['societe']['remarques'].append(
    'Points ouverts — comptabilité propre de la société : cahier/2 décrit au niveau Cabinet (dossier_id non nul, clés '
    'vers dossiers_cabinet, exercices_dossier, journaux_dossier, comptes_dossier, tiers_dossier, pieces_dossier et '
    'comptes_bancaires_dossier) ecritures, lignes_ecriture, periodes_comptables, imports_ecritures, fec_generes, '
    'lettrages, lignes_lettrage, travaux_inventaire, releves_bancaires et rapprochements_bancaires : elles sont aux '
    'parties du cabinet (cabinet/ecritures, cabinet/comptes, cabinet/banque), qui les écrivent. cahier/5 L37 et L102 '
    'disent que les tables propres de la société, « que cahier/2 ne décrit pas encore », naissent dans ces lots, '
    'L102 passant avant L53. Chacune ira, quand cahier/2 la décrira, à la partie de la société qui porte son lot et son '
    'écran : écritures générées et saisies et leurs lignes à societe/ecritures (L37, L102) ; mois figés et imports à '
    'societe/tenue-de-l-exercice (L102) ; FEC produits à societe/fichier-des-ecritures (L37) ; lettrages à '
    'societe/lettrage (L102) ; relevés et rapprochements à societe/banque (L103) ; travaux d’inventaire et clôture à '
    'societe/cloture-de-l-exercice (L104). Les jumeaux existent déjà pour soldes_comptes_jour (societe/ecritures) et '
    'soldes_comptes_dossier_jour (cabinet/ecritures), operations_bancaires (societe/banque) et '
    'operations_bancaires_dossier (cabinet/banque). Proposition : des tables propres à la société, écrites par le même '
    'code que celles d’un dossier (production-comptable-du-cabinet.md:17, « même code et les mêmes règles »). '
    'immobilisations et annuites_amortissement : cahier/2 les met au niveau Cabinet avec dossier_id, alors qu’une '
    'immobilisation est une donnée de la société (comptabilite-cloture-banque-et-tresorerie.md:33) et que cahier/5 L61 '
    'dit que les immobilisations d’un dossier ne se dessinent ni ne se codent ; leurs fiches sont à réécrire au niveau '
    'Société, sans dossier_id (L104) ; elles restent à societe/immobilisations.')

# ------------------------------------------------------------------------------------------------ cabinet.json
changer_remarque('cabinet', 'Tables du dossier (niveau Cabinet de cahier/2',
    'cabinet/ventes-et-achats (questions_pieces, suivis_pieces_cabinet, et totaux_pieces_jour, que les gestes du client '
    'écrivent et que montrent « Ventes et achats » et la page « Bonjour » de l\'expert-comptable déclaré ; aucun geste '
    'du cabinet ne l\'écrit).',
    'cabinet/ventes-et-achats (questions_pieces, suivis_pieces_cabinet ; elle lit totaux_pieces_jour, table de '
    'etablissement/factures-d-achat que seuls les gestes du client écrivent).')
changer_remarque('cabinet', 'Tables du dossier (niveau Cabinet de cahier/2',
    'immobilisations et annuites_amortissement restent à societe/immobilisations, seule partie qui les écrit (L61).',
    'immobilisations et annuites_amortissement sont à societe/immobilisations, seule partie qui les écrit (L61, L104).')

# Remarques écrites à l'état présent
changer_remarque('etablissement', 'Lignes de ce groupe qu’un autre groupe range',
    'Ce fichier ne les liste plus, pour qu’aucune ligne ne soit rangée deux fois, et chaque partie d’ici qui les '
    'suivait nomme ce commun. `tableau-de-bord.md:13` et `:14` quittent donc `commun/documents-de-vente`, que '
    '`tableau-de-bord` et `equipe-de-l-etablissement` ne nomment plus. `tableau-de-bord.md:58` quitte '
    '`commun/lien-de-paiement`, que `tableau-de-bord` ne nomme plus.',
    'Ce fichier ne les liste pas, pour qu’aucune ligne ne soit rangée deux fois, et chaque partie d’ici qui les suit '
    'nomme ce commun.')
changer_remarque('societe', 'Miroir « Le dossier vu par le cabinet »',
    'la partie societe/le-dossier-vu-par-le-cabinet est supprimée (cabinet-hors-des-etablissements.md:39',
    'il n\'a pas de partie à lui (cabinet-hors-des-etablissements.md:39')
changer_remarque('societe', 'Miroir « Le dossier vu par le cabinet »',
    'Le lot L70 (Vue miroir et fin de liaison) quitte societe/cabinet-comptable : au groupe du cabinet de l\'ajouter à '
    'cabinet/synthese.',
    'Le lot L70 (Vue miroir et fin de liaison) est porté par cabinet/synthese, cabinet/dossiers, cabinet/echanges et '
    'cabinet/fiche.')

i = remarque('autres', 'Tables, une seule place chacune :')
G['autres']['remarques'][i] += (
    ' Un référentiel du site, écrit par sa migration ou par une commande de l’éditeur (outillage.md:55), est à la '
    'partie qui porte son lot de création, premier écrivain, la procédure « référentiel » de editeur/a-traiter '
    'l’écrivant par l’action de cette partie : taux_tva_territoires (societe/parametres-fiscaux, L16), '
    'referentiel_autorisations_etablissement (etablissement/equipe-de-l-etablissement, L04), '
    'referentiel_autorisations_societe (societe/comptes, L04), referentiel_autorisations_cabinet et '
    'referentiel_partages_dossier (societe/cabinet-comptable, L49), formules_abonnement (societe/formules-et-fonctions, '
    'L90 ; une formule propre à une société, que crée l’éditeur, administration-de-l-editeur.md:32, s’écrit par '
    'l’action de cette partie).')

G['societe']['remarques'].append(
    'Points ouverts — pcg_comptes : cahier/5 (l. 333) la crée en L54 (plan comptable d’un dossier, M02), qui passe après '
    'L37 et L102, où la société tient déjà son plan de comptes et son grand livre ; elle est à '
    'societe/grand-livre-et-balance, qui porte L37, L102 et L54. À trancher par l’architecte : créer pcg_comptes en L37.')
