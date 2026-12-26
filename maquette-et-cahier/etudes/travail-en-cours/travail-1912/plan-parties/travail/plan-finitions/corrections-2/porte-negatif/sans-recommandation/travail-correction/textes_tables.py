"""Textes des fichiers du découpage qui parlent des tables, remis d'accord avec la clé « tables »."""


def partie(docs, f, pid):
    return next(p for p in docs[f]['parties'] if p['id'] == pid)


def commun(docs, f, cid):
    return next(c for c in docs[f]['communs_proposes'] if c['id'] == cid)


def remarque(docs, f, debut, nouveau):
    rs = docs[f]['remarques']
    idx = [i for i, r in enumerate(rs) if r.startswith(debut)]
    if len(idx) != 1:
        raise SystemExit(f'remarque introuvable ou en double dans {f} : {debut[:60]}')
    rs[idx[0]] = nouveau


def appliquer(docs, parties, communs, remplacer):
    # ---------------- autres.json ----------------
    p = partie(docs, 'autres', 'acces/connexion')
    p['description'] = remplacer(
        p['description'],
        'Tables : sessions, doubles_authentifications, codes_de_secours, password_reset_tokens, identifiants (et les colonnes de connexion de users).',
        'Tables : doubles_authentifications, codes_de_secours, identifiants (et les colonnes de connexion de users) ; elle décrit aussi les tables de Laravel sessions et password_reset_tokens, rangées dans « tables_techniques ».',
        'acces/connexion')
    p = partie(docs, 'autres', 'editeur/violations-et-demandes')
    p['description'] = remplacer(
        p['description'],
        'Tables : violations_editeur, demandes_personnes.',
        'Table : violations_editeur. La demande transmise s’écrit dans demandes_personnes, table de societe/donnees-personnelles, par l’action de cette partie-là.',
        'editeur/violations-et-demandes')
    remarque(docs, 'autres', 'Chemins des migrations : chaque table de partie a ses deux formes',
             'Chemins des migrations : chaque partie a une clé « tables » (vide si elle n’en tient aucune) et, pour chacune de '
             'ses tables, le seul motif « database/migrations/*_create_<table>_table.php », forme des migrations du code '
             'existant (par exemple 2026_10_02_100002_create_identifiants_table.php) ; la forme « *_<table>.php » est retirée. '
             'Un fichier commun ne tient aucune table et n’a aucun motif de migration (commun/isolation garde « database/** »). '
             'outils/appliquer_decoupage.py le contrôle et écrit donnees/tables-par-partie.tsv. Demande à l’architecte : '
             'CONSIGNES.md (l. 48, exemple des « paths ») donne encore « database/migrations/*_<table>.php » ; y écrire '
             '« database/migrations/*_create_<table>_table.php ».')
    docs['autres']['remarques'].append(
        'Tables, une seule place chacune : la liste complète a 293 tables (les 272 de cahier/2, les 3 des migrations '
        'existantes qui n’y sont pas, et les 18 que citent les règles sans fichier ; un ancien nom de « nom_existant », '
        'comme magasins ou mandats_pdp, compte pour son nouveau nom), plus migrations, la table de Laravel. Chacune a une '
        'seule partie propriétaire, celle dont les actions l’écrivent ; quand plusieurs parties l’écrivent, celle qui la '
        'montre. Une autre partie qui écrit dans une table le fait par l’action de la partie propriétaire, et la cite sous '
        '« Tables d’autres parties ». Les tables de Laravel sont dans « tables_techniques », avec la partie ou le commun qui '
        'les décrit (commun/outillage ; acces/connexion pour sessions et password_reset_tokens). Les tables qu’une règle '
        'retire sont dans « tables_retirees », chacune avec sa ligne de règle : les 5 de l’API, les 3 de l’ancien site de '
        'démonstration, les 14 que cahier/2 dit « ne se crée pas » (paie calculée, registres légaux, revenus du foyer, '
        'secteurs particuliers), connexions_bancaires et signatures_electroniques (services extérieurs non acceptés).')
    docs['autres']['remarques'].append(
        'Fonctions sans table : la porte ne connaît que les tables de cahier/2, des migrations existantes et des règles. '
        'Les tables que cahier/5 demande sans fichier dans cahier/2 ne sont donc dans aucune clé « tables » ; liste non '
        'complète, voir cahier/5, l. 340 à 345 et l’« Entrée » de chaque lot. Leurs motifs de migration, qui ne visaient '
        'aucune table connue, sont retirés des chemins : chantiers et retenues_garantie (L32), tarifs_taxe_sejour, '
        'taxes_sejour et etats_taxe_sejour (L31), depots_garantie (L33), commandes_fournisseur et '
        'lignes_commande_fournisseur (L93). Les autres n’avaient pas de motif : la table des contrats de location (L33), '
        'modeles_produits et le réglage de la remise de fidélité (L96), formules_societe (L90), '
        'motifs_exoneration_societe et referentiel_motifs_exoneration (L10), la table versionnée des codes d’activité '
        '(L09), les cumuls du régime micro (L21, L22, L105), le registre des tables de totaux (L91), les modèles répétés '
        '(L98), les véhicules, les trajets et le barème kilométrique (L100), l’attestation d’assurance décennale (aucun '
        'nom), les versions et les acceptations des conditions générales (remarque de acces/inscription), les contrôles '
        'de la société, et les tables de la comptabilité propre de la société (écritures saisies, lignes, mois figés, '
        'lettrages, FEC produits, imports, relevés et rapprochements, immobilisations, travaux d’inventaire, clôture : '
        'L37, L102, L104). Chacune ira, quand cahier/2 la décrira, à la partie qui porte son lot et son écran.')

    # ---------------- cabinet.json ----------------
    p = partie(docs, 'cabinet', 'cabinet/ecritures')
    p['description'] = remplacer(
        p['description'],
        'Le code des écritures est celui de la société (commun/ecritures-comptables).',
        'Le code des écritures est le même que celui de la société, ses règles dans commun/ecritures-comptables ; la partie '
        'tient les tables du dossier (niveau Cabinet de cahier/2) : ecritures, lignes_ecriture, periodes_comptables, '
        'imports_ecritures, travaux_inventaire, fec_generes et soldes_comptes_dossier_jour.',
        'cabinet/ecritures')
    rs = docs['cabinet']['remarques']
    idx = [i for i, r in enumerate(rs) if r.startswith('À faire par le groupe de la société (decoupage/societe.json')]
    if len(idx) != 1:
        raise SystemExit('remarque « À faire par le groupe de la société » introuvable')
    rs[idx[0]] = remplacer(
        rs[idx[0]],
        "Deux tables sont réclamées des deux côtés : liens_cabinet (cabinet/dossiers et societe/cabinet-comptable) et "
        "invitations_cabinet, invitations_cabinet_etablissements (cabinet/inviter-le-client et societe/cabinet-comptable) : "
        "le cabinet les écrit à l'envoi, la société à l'acceptation ; à trancher à la phase « base ».",
        "Tables tranchées, une seule partie : liens_cabinet est à societe/cabinet-comptable, où la société accepte et termine "
        "le lien (cabinet/dossiers la lit et l'écrit par l'action de cette partie quand le cabinet accepte une demande de "
        "lien) ; invitations_cabinet et invitations_cabinet_etablissements sont à cabinet/inviter-le-client, qui les envoie "
        "(la société les lit et y répond par l'action de cette partie).",
        'cabinet, remarque des tables réclamées')
    rs.append(
        "Tables du dossier (niveau Cabinet de cahier/2, dossier_id non nul), une seule partie chacune, celle dont le bouton "
        "les écrit : cabinet/dossiers (dossiers_cabinet) ; cabinet/fiche (exercices_dossier, parametres_fiscaux_dossier) ; "
        "cabinet/identification-du-client (beneficiaires_effectifs, vigilances_lcbft ; le motif « vigilances_dossier » "
        "ne visait aucune table) ; cabinet/ecritures (ecritures, lignes_ecriture, periodes_comptables, imports_ecritures, "
        "travaux_inventaire, fec_generes, soldes_comptes_dossier_jour) ; cabinet/comptes (comptes_dossier, tiers_dossier, "
        "journaux_dossier, lettrages, lignes_lettrage) ; cabinet/banque (comptes_bancaires_dossier, "
        "operations_bancaires_dossier, releves_bancaires, rapprochements_bancaires) ; cabinet/pieces (pieces_dossier, "
        "propositions_ecriture) ; cabinet/methodes-du-cabinet (modeles_ecriture, regles_affectation, cycles_revision : "
        "réglages du cabinet, qu'un dossier complète) ; cabinet/controles (revisions_cycle, controles_revision, "
        "visas_revision, feuilles_travail, points_en_suspens, clotures_exercice_dossier) ; cabinet/echeancier "
        "(echeances_dossier, taches_dossier, et declarations_fiscales, valeurs_declaration, transmissions_edi, que "
        "préparent la CA3 d'un dossier, la liasse et la 2035, et que montre l'onglet « Déclarations ») ; "
        "cabinet/conseil-et-is (estimations_is, plaquettes, attestations, travaux_conseil, chronologies_controle, et les "
        "référentiels de la liasse formulaires_fiscaux, cases_formulaires, correspondances_liasse, "
        "correspondances_liasse_cabinet) ; cabinet/mission (lettres_mission, missions_dossier, honoraires_dossier, "
        "paiements_sous_mandat) ; cabinet/honoraires-a-facturer (honoraires_a_facturer) ; cabinet/mon-temps (temps_passes, "
        "totaux_temps_jour) ; cabinet/juridique (operations_juridiques, formalites) ; cabinet/foyer-fiscal (foyers_fiscaux, "
        "membres_foyer) ; cabinet/echanges (fils_messages, messages, demandes_documents, questions_dossier, "
        "pieces_jointes_cabinet, lectures_fils, documents_remis, pieces_deposees, variables_paie et les échanges de "
        "l'expert-comptable déclaré : demandes_declaration, fils_declaration, messages_declaration, "
        "questions_dossier_declaration) ; cabinet/ventes-et-achats (questions_pieces, suivis_pieces_cabinet, et "
        "totaux_pieces_jour, que les gestes du client écrivent et que montrent « Ventes et achats » et la page « Bonjour » "
        "de l'expert-comptable déclaré ; aucun geste du cabinet ne l'écrit). immobilisations et "
        "annuites_amortissement restent à societe/immobilisations, seule partie qui les écrit (L61). Tables retirées "
        "(clé « tables_retirees » de decoupage/autres.json) : salaries, contrats_travail, bulletins_paie, lignes_bulletin, "
        "declarations_sociales, registres_juridiques, mouvements_titres, revenus_foyer, biens_immobiliers, fonds_dedies, "
        "perimetres_consolidation, quotes_parts, signatures_electroniques.")

    # ---------------- etablissement.json ----------------
    rs = docs['etablissement']['remarques']
    idx = [i for i, r in enumerate(rs) if r.startswith('Livre de police : les blocs entiers')]
    if len(idx) != 1:
        raise SystemExit('remarque « Livre de police » introuvable')
    rs[idx[0]] = remplacer(
        rs[idx[0]],
        "Les tables de niveau Société `declarations_prealables` et `pieces_declaration_prealable` doivent passer de "
        "`etablissement/livre-de-police` à `societe/stock-et-occasions`, où se saisit le récépissé (E12.2-avant-recepisse) ; "
        "comme `societe/stock-et-occasions` ne les liste pas encore, elles restent ici, pour n’être jamais sans partie "
        "propriétaire, et le générateur les retire de lui-même dès que la partie de la société les liste.",
        "Les tables de niveau Société `declarations_prealables` et `pieces_declaration_prealable` sont à "
        "`societe/stock-et-occasions`, où se saisit le récépissé (E12.2-avant-recepisse) ; `etablissement/livre-de-police` "
        "les lit comme tables d’une autre partie.",
        'etablissement, remarque du livre de police')
    idx = [i for i, r in enumerate(rs) if r.startswith('Tables, une seule partie propriétaire : `changements_fin_exercice`')]
    if len(idx) != 1:
        raise SystemExit('remarque « Tables, une seule partie propriétaire » introuvable')
    rs[idx[0]] = remplacer(
        rs[idx[0]],
        "`societe/banque` la liste encore et doit la retirer de ses chemins pour la lire comme table d’une autre partie",
        "`societe/banque` la lit comme table d’une autre partie",
        'etablissement, remarque des tables')
    idx = [i for i, r in enumerate(rs) if r.startswith('Les tables des chantiers, des retenues, de la taxe de séjour')]
    if len(idx) != 1:
        raise SystemExit('remarque des tables des chantiers introuvable')
    rs[idx[0]] = rs[idx[0]] + (
        " La porte ne connaît que les tables de `cahier/2`, des migrations existantes et des règles : les motifs de "
        "migration de ces tables sont retirés des chemins et leurs noms ne sont pas dans « tables ». Chacune reviendra, "
        "quand `cahier/2` la décrira, à la partie qui porte son écran : `chantiers` à `etablissement/chantiers`, "
        "`retenues_garantie` à `etablissement/retenues-a-encaisser`, `tarifs_taxe_sejour`, `taxes_sejour` et "
        "`etats_taxe_sejour` à `etablissement/taxe-de-sejour`, `depots_garantie` et la table des contrats à "
        "`etablissement/contrats-de-location`, `commandes_fournisseur` et `lignes_commande_fournisseur` (L93) à "
        "`etablissement/commandes-aux-fournisseurs`.")
    rs.append(
        "Tables de totaux d’un établissement (vitesse-et-tables-de-totaux.md:22-35), une seule partie chacune : quand "
        "plusieurs parties l’écrivent, celle qui la montre. `etablissement/tableau-de-bord`, dont les graphiques et les "
        "chiffres clés lisent ces tables (:94) et qui porte L91, tient `totaux_ventes_jour`, `totaux_ventes_taux_jour`, "
        "`totaux_encaissements_jour`, `totaux_produits_jour`, `totaux_clients_jour`, `totaux_achats_jour`, "
        "`totaux_stock_jour` et `totaux_a_encaisser`, que la caisse, les factures, les avoirs, les paiements, les achats, "
        "le stock et le livre de police écrivent par ses actions ; `totaux_avoirs_ouverts` est à `etablissement/avoirs` "
        "(bons d’avoir et crédits ouverts), `totaux_a_payer` à `etablissement/factures-d-achat` (restant à payer des "
        "achats), `totaux_ajustements_stock_jour` reste à `etablissement/produits` (fiches de stock), "
        "`paiements_en_ligne_a_verser` va à `etablissement/paiement-en-ligne`, seule à l’écrire. `totaux_depots_jour` est "
        "à `societe/stock-et-occasions`, où se montre le dépôt-vente ; `totaux_pieces_jour`, écrite par les gestes du "
        "client et montrée dans « Ventes et achats » du cabinet et de l’expert-comptable déclaré (et, en nombres, sur sa "
        "page « Bonjour »), à `cabinet/ventes-et-achats`. `referentiel_autorisations_etablissement` va à "
        "`etablissement/equipe-de-l-etablissement`.")
    p = partie(docs, 'etablissement', 'etablissement/tableau-de-bord')
    p['description'] = p['description'] + (
        ' Elle tient les tables de totaux que plusieurs parties écrivent et que ses graphiques montrent (ventes, ventes '
        'par taux, encaissements, produits, clients, achats, stock, factures à encaisser).')

    # ---------------- societe.json ----------------
    p = partie(docs, 'societe', 'societe/ecritures')
    p['description'] = remplacer(
        p['description'],
        'Les règles des écritures sont dans commun/ecritures-comptables, ses tables aussi.',
        'Les règles des écritures sont dans commun/ecritures-comptables, qui ne tient aucune table ; la partie tient '
        'soldes_comptes_jour ; ecritures et lignes_ecriture de cahier/2 sont les tables d’un dossier du cabinet (niveau '
        'Cabinet, à cabinet/ecritures) ; les tables des écritures propres à la société, que cahier/2 ne décrit pas encore '
        '(cahier/5, L37 et L102), seront à cette partie.',
        'societe/ecritures')
    c = commun(docs, 'societe', 'commun/ecritures-comptables')
    c['sujet'] = remplacer(
        c['sujet'],
        'Seul propriétaire des tables ecritures, lignes_ecriture et pcg_comptes.',
        'Il ne tient aucune table : ecritures et lignes_ecriture sont à cabinet/ecritures (tables d’un dossier, niveau '
        'Cabinet), pcg_comptes à societe/grand-livre-et-balance.',
        'commun/ecritures-comptables')
    rs = docs['societe']['remarques']
    idx = [i for i, r in enumerate(rs) if r.startswith('Partie coupée societe/banque')]
    rs[idx[0]] = remplacer(
        rs[idx[0]],
        '(lot L102, tables lettrages et lignes_lettrage, ',
        '(lot L102, table lignes_a_lettrer ; lettrages et lignes_lettrage sont des tables d’un dossier, à cabinet/comptes ; ',
        'societe, remarque de la banque')
    idx = [i for i, r in enumerate(rs) if r.startswith('Tables, une seule partie propriétaire : retirées des chemins')]
    if len(idx) != 1:
        raise SystemExit('remarque société des tables introuvable')
    r = rs[idx[0]]
    r = remplacer(r, 'ecritures, lignes_ecriture et pcg_comptes (commun/ecritures-comptables seul)',
                  'ecritures et lignes_ecriture (cabinet/ecritures), pcg_comptes (societe/grand-livre-et-balance)',
                  'societe, remarque des tables (écritures)')
    r = remplacer(r, ", à retirer des chemins de etablissement/livre-de-police, où decoupage/etablissement.json les garde encore)",
                  ", retirées des chemins de etablissement/livre-de-police)", 'societe, remarque des tables (livre de police)')
    debut = r.index('Encore réclamées des deux côtés')
    r = r[:debut] + (
        "Tranchées : liens_cabinet à societe/cabinet-comptable, où le propriétaire accepte et termine le lien (cabinet/dossiers "
        "la lit) ; demandes_personnes à societe/donnees-personnelles, où la société note et répond (editeur/violations-et-demandes, "
        "qui transmet une demande, l'écrit par l'action de cette partie).")
    rs[idx[0]] = r
    remarque(docs, 'societe', 'Tables sans partie propriétaire relevées par la relecture',
             "Tables sans partie propriétaire relevées par la relecture, maintenant rangées : estimations_is_societe à "
             "societe/impots-et-taxes, qui la montre (copie à la remise du cabinet lié, ou notée par l'expert-comptable "
             "déclaré) ; totaux_paie_mois, lignes_paie_mois et dsn_societe à societe/remunerations, avec pieces_paie, un "
             "même dépôt les écrivant (cabinet/paie-et-dsn les écrit par l'action de cette partie) ; "
             "reglages_missions_societe à societe/associes-et-dividendes, où se modifient les réglages juridiques ; "
             "demandes_declaration, fils_declaration, messages_declaration, pieces_deposees, questions_dossier_declaration, "
             "documents_remis, lectures_fils et variables_paie à cabinet/echanges, où vont « Messages », « Documents » et "
             "« Échanges » de la société ; notifications à commun/cloche ; etablissements_cabinet, "
             "referentiel_partages_dossier et referentiel_autorisations_cabinet (les huit cases que coche le client) à "
             "societe/cabinet-comptable ; fichiers_en_controle_societe à societe/charges ; echanges_interfaces (journal à "
             "part des échanges de chaque service extérieur, emails-audit-fichiers.md:45, qu'aucun écran ne montre) à societe/facture-electronique, comme le propose la relecture, la plateforme agréée étant l'interface qui y écrit le plus ; "
             "taux_tva_territoires à societe/parametres-fiscaux (L16) ; connexions_stripe_en_cours à societe/integrations ; "
             "soldes_comptes_jour à societe/ecritures ; lignes_a_lettrer à societe/lettrage. connexions_bancaires est "
             "retirée (clé « tables_retirees » de decoupage/autres.json : comptabilite-cloture-banque-et-tresorerie.md:35, "
             "integrations-et-paiement-en-ligne.md:55, cahier/5 L82 et L103).")
    idx = [i for i, r in enumerate(rs) if 'Au groupe de l\'établissement aussi : retirer declarations_prealables' in r]
    if len(idx) != 1:
        raise SystemExit('remarque « Au groupe de l’établissement aussi » introuvable')
    rs[idx[0]] = remplacer(
        rs[idx[0]],
        "Au groupe de l'établissement aussi : retirer declarations_prealables et pieces_declaration_prealable des chemins de "
        "etablissement/livre-de-police, que societe/stock-et-occasions prend à sa demande.",
        "Fait : declarations_prealables et pieces_declaration_prealable sont retirées des chemins de "
        "etablissement/livre-de-police et tenues par societe/stock-et-occasions.",
        'societe, remarque 18')
    rs.append(
        "Tables d'un dossier du cabinet retirées des parties de la société : cahier/2 les décrit au niveau Cabinet "
        "(dossier_id non nul) et partie-13 dit que les écritures de la société sont « dans ses tables, jamais ici ». "
        "lettrages et lignes_lettrage (societe/lettrage) vont à cabinet/comptes ; periodes_comptables et imports_ecritures "
        "(societe/tenue-de-l-exercice), travaux_inventaire (societe/cloture-de-l-exercice) et fec_generes "
        "(societe/fichier-des-ecritures) à cabinet/ecritures ; releves_bancaires et rapprochements_bancaires "
        "(societe/banque) à cabinet/banque ; valeurs_declaration (societe/declaration-ca3) à cabinet/echeancier, avec "
        "declarations_fiscales ; beneficiaires_effectifs (societe/identite) à cabinet/identification-du-client ; "
        "mouvements_titres (societe/associes-et-dividendes) est retirée (missions-du-cabinet.md:34). Les tables propres "
        "de la comptabilité de la société (écritures saisies, lignes, mois figés, lettrages, FEC, relevés, "
        "rapprochements, travaux d'inventaire, clôture), que cahier/2 ne décrit pas encore (cahier/5, L37, L102, L104), "
        "iront à ces parties de la société quand cahier/2 les décrira. immobilisations et annuites_amortissement restent "
        "à societe/immobilisations, seule partie qui les écrit (L61), bien que cahier/2 les mette au niveau Cabinet.")
