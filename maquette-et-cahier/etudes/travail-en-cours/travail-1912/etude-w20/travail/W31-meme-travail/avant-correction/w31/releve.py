import csv, json, os, collections
ICI = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(ICI)
SRC = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30-fusion'
regles = set(os.listdir(os.path.join(SRC, '.claude', 'rules'))) | {'CLAUDE.md'}
def ligne(f, n):
    p = os.path.join(SRC, f) if f == 'CLAUDE.md' else os.path.join(SRC, '.claude', 'rules', f)
    L = open(p, encoding='utf-8').read().split('\n')
    return L[n-1] if 0 < n <= len(L) else ''
def court(s, n=170):
    s = ' '.join(s.split())
    return s if len(s) <= n else s[:n-1] + '…'
def net(s): return ' '.join(str(s).replace('\t', ' ').split())
rel = json.load(open(os.path.join(ICI, 'releves.json'), encoding='utf-8'))
rap = json.load(open(os.path.join(ICI, 'rapport.json'), encoding='utf-8'))
mq = {'': 'sans marque (consigne de l\'éditeur)', 'décision de Claude': '(décision de Claude)', 'précisée par Claude': '(précisée par Claude)',
      'Q1': 'règle de l\'éditeur, attend sa réponse à Q1', 'Q2': 'règle de l\'éditeur, attend sa réponse à Q2'}
revus = {
 'cabinet-hors-des-etablissements.md:31': "Rien : l'expert-comptable déclaré a les mêmes entrées pour ses personnes ; ce que laisse ouvert un compte retiré au rattachement : cabinets.md l. 93 et echanges-cabinet-client.md l. 20.",
 'cabinets.md:68': "Rien ici : l'expert-comptable déclaré qui part de lui-même est à cabinets.md l. 88, changée.",
 'cabinets.md:89': "Rien : « avec les mêmes autorisations » couvre les cases, les établissements et les partages.",
 'cabinets.md:90': "Rien : ce qui reste ouvert passe au cabinet (cabinets.md l. 93, echanges-cabinet-client.md l. 20).",
 'comptabilite-cloture-banque-et-tresorerie.md:35': "Rien : l'import des relevés de la société est le même pour les deux comptables (aucun des deux) ; le relevé de « Recettes et dépenses » : production-comptable-du-cabinet.md l. 27.",
 'comptabilite-cloture-banque-et-tresorerie.md:39': "Rien : déjà le même partage pour les deux.",
 'comptabilite.md:27': "Rien : l'auteur se nomme comme le dit cabinets.md, « Chaque action ».",
 'comptabilite.md:72': "Rien : « tenu dans PILIQI » comprend désormais « Tenue par mon expert-comptable » (comptabilite.md l. 16).",
 'conservation-et-effacements.md:44': "Rien : les échanges, lignes de la société, s'effacent au bout des dix ans comme ses autres documents ; l'ancien cabinet les lit jusqu'à ce terme.",
 'donnees-personnelles.md:48': "Rien : même effacement au bout des dix ans pour tous les échanges, lignes de la société.",
 'donnees-personnelles.md:50': "Rien : le cas des échanges d'un lien terminé est à donnees-personnelles.md l. 49.",
 'echanges-cabinet-client.md:25': "Rien : accueil du cabinet, outil interne ; l'expert-comptable déclaré a les mêmes entrées sur sa page « Bonjour » (cabinets.md l. 80).",
 'emails-audit-fichiers.md:32': "Rien : plafonds des e-mails qu'envoie le cabinet, pas des avis de PILIQI (l. 15 et 33 changées).",
 'equipe-du-cabinet.md:70': "Rien : la lettre de mission ne retient que la télétransmission et l'attestation, différences admises ; la CA3 peut se déposer hors de PILIQI et se noter (declaration-de-tva.md l. 52).",
 'isolation-cabinets.md:60': "Rien : la lettre de mission est un outil du cabinet (honoraires et lettre de mission), signée par le client (décret n° 2012-432, art. 151).",
 'missions-du-cabinet.md:49': "Rien : lecture des comptes de la société, pas du comptable.",
 'tableau-de-bord.md:50': "Rien : tableau de bord du cabinet, outil interne ; l'expert-comptable déclaré a les mêmes échéances (cabinets.md l. 80, production-comptable-du-cabinet.md l. 33).",
 'tables-de-la-base.md:52': "Rien : forme générale, qui reste pour la lettre de mission ; les échanges et les dépôts n'en ont plus besoin.",
 'tables-de-la-base.md:53': "Rien : la ligne du cabinet que le client écrit reste la signature de la lettre de mission ; les deux colonnes d'auteur des échanges sont à la l. 50.",
 'tables-de-la-base.md:58': "Rien : une colonne par sorte de ligne visée vaut aussi pour les tables communes.",
}
rows = []
faits = set()
for r in rap:
    k = (r['fichier'], r['ligne']); faits.add(k)
    ch = []
    for av, ap in r['morceaux']:
        if av == 'LIGNE ENTIÈRE': ch.append(f'Ligne entière, avant : « {r["avant"].strip()} » ; après : « {ap} »')
        elif av == 'AJOUT EN FIN': ch.append(f'Ajouter à la fin du fichier : « {ap} »')
        elif av == 'MARQUE': ch.append(f'Écrire la marque {ap} après le texte nouveau')
        elif ap == '': ch.append(f'Retirer « {av} »')
        else: ch.append(f'« {av} » → « {ap} »')
    marques = '; '.join(mq[m] for m in r['marques'])
    sor = 'ajout' if r['avant'] == '' else 'écart'
    rows.append((r['fichier'], r['ligne'], court(r['avant'] or r['apres']), sor, net(' ; puis '.join(ch)) + f' [marque : {marques}]', net(' ; '.join(dict.fromkeys(r['raisons'])))))
for k, v in rel['lignes'].items():
    f, n = k.rsplit(':', 1); n = int(n)
    if (f, n) in faits: continue
    so = {x[1] for x in v}
    if f not in regles:
        prop = net(next((x[2] for x in v if x[1] != 'juste'), v[0][2]))
        prop = {
         'declarations_fiscales.md:38': "Retirer la copie : la CA3 et les autres déclarations sont des lignes de la société, rien ne se copie (isolation-cabinets.md l. 68).",
         'documents_remis.md:17': "Seules la plaquette, l'attestation et la lettre de mission signée se remettent (isolation-cabinets.md l. 69).",
         'partie-15-autres-missions-du-cabinet.md:28': "Retirer `estimations_is_societe` : l'estimation est une ligne de `estimations_is`, niveau Société (isolation-cabinets.md l. 70).",
         'plaquettes.md:27': "« publiee » veut dire écrite dans la société à la remise, comme document du cabinet (isolation-cabinets.md l. 69).",
        }.get(k, prop)
        rows.append((f, n, court(v[0][4]), 'plan (hors règles)', prop, "Fichier du plan ou de la maquette : à reprendre après l'accord de l'éditeur, selon conception.md (d) et (g)."))
        continue
    if k in revus: sor, ch, ra = 'juste', revus[k], 'Relu par Claude sur regles-w30-fusion.'
    elif 'différence admise 1' in so: sor, ch, ra = 'différence admise', 'Rien.', "Télétransmission au titre du mandat d'un signataire vérifié, ou acte qu'un seul expert-comptable inscrit signe."
    elif so & {'différence admise 2', 'outil interne du cabinet', 'à garder du cabinet après la fin du lien'}: sor, ch, ra = 'outil interne du cabinet', 'Rien.', "Outil interne du cabinet, que la société ne voit jamais (liste fermée de conception.md (c))."
    else:
        sor, ch = 'juste', 'Rien.'
        ra = net(next((x[3] for x in v if x[1] == 'juste' and x[3]), 'Déjà pareil pour les deux comptables.'))
    rows.append((f, n, court(ligne(f, n)), sor, ch, ra))
# tables
T = []
def t(nom, partie, niv, sor, ch, ra): T.append((f'table {nom}', partie, niv, sor, ch, ra))
fond = {'fils_declaration': 'fils_messages', 'messages_declaration': 'messages', 'demandes_declaration': 'demandes_documents', 'questions_dossier_declaration': 'questions_dossier'}
for a, b in fond.items():
    t(a, 'cabinet/echanges', 'Lien (société cliente) → aucune', 'table fondue', f"Retirer la table, sa fiche, sa migration, son déclencheur et sa ligne au plan ; ses lignes sont celles de `{b}`, la même pour les deux comptables.", "Doublon d'une table d'échanges : même échange, deux tables selon le comptable.")
t('comptes_bancaires_dossier', 'cabinet/banque', 'Cabinet → aucune', 'table retirée', "Retirer ; le comptable lit `comptes_bancaires_societe` par le lien ou la déclaration.", 'Seconde banque, doublon de celle de la société.')
t('operations_bancaires_dossier', 'cabinet/banque', 'Cabinet → aucune', 'table retirée', "Retirer ; le comptable lit et affecte `operations_bancaires` de la société.", 'Idem.')
t('soldes_comptes_dossier_jour', 'cabinet/ecritures', 'Cabinet → aucune', 'table retirée', "Retirer ; le cabinet lit `soldes_comptes_jour` par le lien actif.", 'Une seule comptabilité, une seule table de soldes.')
t('propositions_ecriture', 'cabinet/pieces', 'Cabinet → aucune', 'table retirée', "Retirer ; les écritures générées des documents sont le livre-journal, que le comptable corrige par une écriture saisie.", "Chaque vente serait comptée deux fois (écriture générée et proposition).")
t('pieces_dossier', 'cabinet/pieces', 'Cabinet → aucune', 'table retirée', "Retirer ; les pièces sont celles de la société (pièces de charge, factures d'achat, dépôts).", 'Doublon des pièces de la société.')
t('parametres_fiscaux_dossier', 'cabinet/fiche', 'Cabinet → aucune', 'table retirée', "Retirer ; les réglages fiscaux sont ceux de la société.", 'Doublon des réglages de la société.')
t('ca3_societe', 'societe/declaration-ca3', 'Société → aucune', 'table fondue', "Fondre dans `declarations_fiscales` (niveau Société) : origine « préparée », « télétransmise » ou « notée », une seule ligne par période en vigueur.", 'Plus de copie de la CA3 télétransmise.')
t('estimations_is_societe', 'societe/impots-et-taxes', 'Société → aucune', 'table fondue', "Fondre dans `estimations_is` (niveau Société), écrite par l'un ou l'autre comptable.", "Plus de copie de l'estimation remise.")
soc = [('ecritures', 'ecritures'), ('lignes_ecriture', 'lignes_ecriture'), ('periodes_comptables', 'periodes_comptables'), ('journaux_dossier', 'journaux'), ('comptes_dossier', 'comptes'), ('tiers_dossier', 'tiers'),
       ('lettrages', 'lettrages'), ('lignes_lettrage', 'lignes_lettrage'), ('releves_bancaires', 'releves_bancaires'), ('rapprochements_bancaires', 'rapprochements_bancaires'), ('exercices_dossier', 'exercices'),
       ('clotures_exercice_dossier', 'clotures_exercice'), ('fec_generes', 'fec_generes'), ('imports_ecritures', 'imports_ecritures'), ('travaux_inventaire', 'travaux_inventaire'), ('immobilisations', 'immobilisations'),
       ('annuites_amortissement', 'annuites_amortissement'), ('controles_revision', 'controles_comptabilite'), ('declarations_fiscales', 'declarations_fiscales'), ('valeurs_declaration', 'valeurs_declaration'),
       ('echeances_dossier', 'echeances'), ('estimations_is', 'estimations_is')]
for a, b in soc:
    ren = f", renommée `{b}`" if a != b else ''
    ex = " ; porte la tenue de l'exercice (« Tenue dans PILIQI », « Tenue par mon expert-comptable », « Tenue hors de PILIQI »)" if b == 'exercices' else ''
    t(a, 'société', 'Cabinet (société du cabinet) → Société', 'table passée à la société', f"Niveau Société{ren}, `BelongsToSociete`, sans `dossier_id`, clés (societe_id, …) vers (societe_id, id){ex} ; l'auteur nommé ; lue et écrite par le comptable par son lien ou sa déclaration.", "Une seule comptabilité : celle de la société, la même pour les deux comptables.")
t('lignes_a_lettrer', 'societe/lettrage', 'Société (ou Cabinet pour un dossier) → Société', 'table passée à la société', "Niveau Société seul.", 'Idem.')
for n in ['comptes_bancaires_societe', 'operations_bancaires', 'soldes_comptes_jour']:
    t(n, 'société', 'inchangé', 'juste', "Rien : le comptable la lit par son lien ou sa déclaration ; elle remplace la table du dossier retirée.", 'Une seule banque, un seul solde.')
for n in ['fils_messages', 'messages', 'demandes_documents', 'questions_dossier', 'pieces_jointes_cabinet']:
    t(n, 'cabinet/echanges', 'Cabinet (société du cabinet) → Lien (société cliente)', "table d'échanges commune", "Niveau Lien de la société cliente, sans `dossier_id` ; auteur `auteur_id` (compte de la société, expert-comptable déclaré compris) ou `auteur_cabinet_id`, exactement un, `cabinet_id` rempli si l'auteur est du cabinet ; lue par l'ancien cabinet en lecture seule sur les lignes de son lien.", "Les mêmes échanges pour les deux comptables ; rien à copier au rattachement ni à la fin.")
t('lectures_fils', 'cabinet/echanges', 'Société → Lien (société cliente)', "table d'échanges commune", "Une seule colonne `fil_id` ; lecteur (societe_id, user_id) ou (cabinet_id, user_id) avec le lien.", 'Un seul fil.')
t('suivis_pieces_cabinet', 'cabinet/ventes-et-achats', 'Lien et établissement', 'écart', "Une ligne par pièce, quel que soit le comptable ; une ligne née sous la déclaration reste valable après le rattachement ; l'auteur contrôlé sans dépendre de `cabinet_id`.", 'Le successeur reprend le suivi.')
t('questions_pieces', 'cabinet/ventes-et-achats', 'Lien', 'écart', "Exactement un auteur, sans le lier à `cabinet_id` ; une question née sous la déclaration reste valable après le rattachement.", 'Idem.')
t('variables_paie', 'societe/remunerations', 'Lien', 'écart', "`cabinet_id` facultatif ; acceptée sous la déclaration avec le partage « paie ».", 'Même partage « paie » pour les deux.')
t('documents_remis', 'cabinet/echanges', 'Lien', 'écart', "Retirer les natures de la copie des échanges, des CA3, du FEC, de la liasse et des comptes annuels ; garder la plaquette, l'attestation et la lettre de mission signée.", 'Seuls les documents du cabinet se remettent.')
for n in ['pieces_deposees', 'liens_cabinet', 'comptes_expert_comptable', 'partages_dossier', 'autorisations_cabinet', 'etablissements_cabinet', 'correspondances_liasse', 'pcg_comptes']:
    t(n, '', 'inchangé', 'juste', 'Rien.', 'Déjà commune ou du site.')
for n in ['revisions_cycle', 'visas_revision', 'feuilles_travail', 'points_en_suspens', 'cycles_revision', 'modeles_ecriture', 'regles_affectation', 'correspondances_liasse_cabinet', 'plaquettes', 'attestations', 'chronologies_controle', 'lettres_mission', 'transmissions_edi', 'taches_dossier']:
    t(n, 'cabinet', 'Cabinet (société du cabinet)', 'outil interne du cabinet', "Rien ; elle vise les lignes de la société par le lien et garde ce qu'elle copie (soldes d'un visa), jamais une écriture.", "Outil interne du cabinet, que la société ne voit jamais.")
couvertes = {x[0][6:] for x in T}
for nom, f, l, ex, so, ch, ra in rel['tables']:
    if f.endswith('tables-par-partie.tsv') and ex.strip() in couvertes: continue
    if f.startswith('(') or '/' in f or f.endswith('.json') or f.endswith('.tsv') or f.endswith('.html'):
        T.append((f, l, court(ex, 120), 'plan (hors règles)', net(ch), "À reprendre au plan après l'accord, selon conception.md (d)."))
H = ['fichier', 'ligne', 'extrait', 'sorte', 'ce qui doit changer pour que tout soit pareil', 'raison']
rows.sort(key=lambda r: (r[0] not in regles, r[0], r[1]))
vus = set(); fin = []
for r in rows + T:
    k = (r[0], r[1], r[2] if r[0].startswith('table') is False and r[3] == 'plan (hors règles)' else '')
    if k in vus: continue
    vus.add(k); fin.append(r)
with open(os.path.join(B, 'releve.tsv'), 'w', encoding='utf-8', newline='') as out:
    w = csv.writer(out, delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_NONE, quotechar='\x00', escapechar=None)
    w.writerow(H)
    for r in fin: w.writerow([net(x) for x in r])
c = collections.Counter(r[3] for r in fin)
print(len(fin), c)
