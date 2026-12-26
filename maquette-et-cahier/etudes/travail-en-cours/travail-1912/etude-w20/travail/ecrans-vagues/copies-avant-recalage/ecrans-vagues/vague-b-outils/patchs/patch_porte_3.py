"""Tour 2 de la vague B (verification-vague-b-2.md) : contrôles ajoutés à verif/porte-vague-b.py, modifié sur place (copie d'avant :
travail/ecrans-vagues/copies-avant/tour2-vague-b/verif/porte-vague-b.py).
- textes de règle : place restante de C23b, formes « [x] utilisés sur [y] compris » et « 0 Mo restant » (place-des-documents.md l. 22),
  textes du paiement illisible (administration-de-l-editeur.md l. 91) ;
- place dans le panneau d'un établissement (place-des-documents.md l. 18 et l. 22) ; nombre négatif de la place ;
- commission de Logistique Rivage à 0 € (questions.md Q37) ; fiche d'une société vue par l'éditeur sans montant ni place
  (administration-de-l-editeur.md l. 97) ; plafond de la règle (abonnements-formules.md l. 54) ;
- factures de l'année d'une société payée à l'année (abonnements-formules.md l. 48 ; questions.md Q65) ; 490 et 510 (l. 33) ;
- citation d'un titre ; citations glissées (af l. 36, ade l. 66 et l. 90) ; remise d'une hausse du taux (commission-paiement-en-ligne.md
  l. 23) ; recalcul des cas HT-FACTURES-ANNEE et ME-COM-HAUSSE.
Lancer : python3 -I patch_porte_3.py (une seule fois)."""
P = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-vague-b.py'
s = open(P, encoding='utf-8').read()
if 'TOUR 2 DE LA VAGUE B' in s:
    raise SystemExit('déjà appliqué')


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:90], s.count(a))
    s = s.replace(a, b)


# 1. textes de règle
rep('''    ("Le lien avec Cabinet Exemple prendra fin le 01/01/2028.", 'abonnements-formules.md', 45,
     "Le lien avec [cabinet] prendra fin le JJ/MM/AAAA."),
]''', '''    ("Le lien avec Cabinet Exemple prendra fin le 01/01/2028.", 'abonnements-formules.md', 45,
     "Le lien avec [cabinet] prendra fin le JJ/MM/AAAA."),
    # TOUR 2 DE LA VAGUE B : place restante de C23b (questions.md Q66, Q70), formes de la page « Abonnement », paiement illisible
    ("Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo.", 'place-des-documents.md', 18, "Il reste [x] Mo ; cet envoi pèse [y] Mo."),
    ("1,2 Go utilisés sur 1 Go compris", 'place-des-documents.md', 22, "[1,2 Go] utilisés sur [1 Go] compris"),
    ("37 Mo utilisés sur 1 Go compris", 'place-des-documents.md', 22, "[614,4 Mo] utilisés sur [1 Go] compris"),
    ("3,1 Go utilisés sur 5 Go compris", 'place-des-documents.md', 22, "[614,4 Mo] utilisés sur [1 Go] compris"),
    ("0 Mo restant", 'place-des-documents.md', 22, "0 Mo restant"),
    ("Commissions possibles de ce paiement, déjà nées chez PILIQI :", 'administration-de-l-editeur.md', 91,
     "Commissions possibles de ce paiement, déjà nées chez PILIQI :"),
    ("Vérifiez-les à l'onglet « Commissions » avant tout remboursement.", 'administration-de-l-editeur.md', 91,
     "Vérifiez-les à l'onglet « Commissions » avant tout remboursement."),
    ("Aucune commission possible de ce paiement chez PILIQI.", 'administration-de-l-editeur.md', 91,
     "Aucune commission possible de ce paiement chez PILIQI."),
]''')
rep('''                         r"|Le lien avec .{1,60}? prendra fin le|[\\d,]+ [MG]o utilisés · sans limite")''',
    '''                         r"|Le lien avec .{1,60}? prendra fin le|[\\d,]+ [MG]o utilisés · sans limite"
                         r"|[\\d,]+ ?[MG]o utilisés sur|[\\d,]+ ?[MG]o restant|Il reste [\\d,]+ ?[MG]o")''')

# 2. citation d'un titre (« ## … ») : la ligne n'est pas une règle
rep('''            elif not lignes[k - 1].strip():
                probs[gr].append('%s : cite %s l. %s, ligne vide au commit %s' % (ident, fic, ligne, COMMIT))
            else:''', '''            elif not lignes[k - 1].strip():
                probs[gr].append('%s : cite %s l. %s, ligne vide au commit %s' % (ident, fic, ligne, COMMIT))
            elif lignes[k - 1].lstrip().startswith('#'):
                probs[gr].append('%s : cite %s l. %s, un titre au commit %s (« %s »), pas une règle' % (
                    ident, fic, ligne, COMMIT, lignes[k - 1].strip()[:60]))
            else:''')

# 3. recalcul des cas HT-FACTURES-ANNEE et ME-COM-HAUSSE
rep('''    PAR_CAS = {c['cas']: c for c in calc.get('cas', [])}
    for k, v in attendu.items():''', '''    # factures de l'année d'Hôtel des Tilleuls (abonnements-formules.md l. 48 ; questions.md Q65) : année payée du 06/02/2027 au
    # 05/02/2028, hausse de 20 à 50 factures par mois le 03/12/2027 (cas HT-HAUSSE), factures comptées aux dates des écrans
    import datetime
    l48_ = n(regle('abonnements-formules.md')[47]) if len(regle('abonnements-formules.md')) >= 48 else ''
    m48 = re.search(r"\\((\\d+) sans l'option\\)", l48_)
    annee_avant = 12 * 20
    if not m48 or int(m48.group(1)) != annee_avant:
        probs['A'].append('recalcul : abonnements-formules.md l. 48 ne dit plus « (%d sans l’option) »' % annee_avant)
    debut_, fin_, hausse_ = datetime.date(2027, 2, 6), datetime.date(2028, 2, 5), datetime.date(2027, 12, 3)
    jours_annee = (fin_ - debut_).days + 1
    jours_restant = (fin_ - hausse_).days + 1
    de_plus = -((-(50 - 20) * 12 * jours_restant) // jours_annee)
    comptees = {'21/09/2027': 192, '26/10/2027': 241, '31/10/2027': 244, '30/11/2027': 251, '03/12/2027': 255, '07/01/2028': 290}

    def au_dela_de(nb):
        ht_ = Pr['au_dela'] * nb
        tva_ = a_l_unite(ht_ * TAUX_LEGAUX['20'])
        return {'nombre': nb, 'ht': euros_de(ht_), 'tva': euros_de(tva_), 'ttc': euros_de(ht_ + tva_)}
    attendu_ht_annee = {'nombre_de_l_annee_avant': annee_avant, 'de_plus_a_la_hausse': de_plus,
                        'nombre_de_l_annee_apres': annee_avant + de_plus, 'jours_restant': jours_restant,
                        'jours_de_l_annee': jours_annee, 'factures_comptees': comptees,
                        'au_dela_octobre_2027': au_dela_de(comptees['31/10/2027'] - annee_avant),
                        'au_dela_novembre_2027': au_dela_de(comptees['30/11/2027'] - comptees['31/10/2027'])}
    ANNEE_HT = {annee_avant, annee_avant + de_plus}
    # remise d'une hausse du taux (commission-paiement-en-ligne.md l. 23 ; questions.md Q68) : taux fictif de 10,5 % à La Réunion,
    # retenue figée à 0,22 € au passage ; la plus petite remise HT en centimes qui ramène le TTC du taux à ce que Stripe a retenu
    HAUSSE = [('20', Fraction(20, 100), 42, Pr['retenue']['20']), ('10,5', Fraction(105, 1000), 10, Pr['retenue']['8,5']),
              ('0', Fraction(0), 5, Pr['retenue']['0'])]
    ht_h = tva_h = ret_h = remise_h = 0
    for _, taux_, nb_, retenue_ in HAUSSE:
        base_, ret_ = Pr['commission'] * nb_, retenue_ * nb_
        remise_ = 0
        while (base_ - remise_) + a_l_unite((base_ - remise_) * taux_) > ret_:
            remise_ += 1
        ht_h += base_ - remise_
        tva_h += a_l_unite((base_ - remise_) * taux_)
        ret_h += ret_
        remise_h += remise_
    attendu['ME-COM-HAUSSE'] = {'ht': ht_h, 'tva': tva_h, 'ttc': ht_h + tva_h, 'retenu': ret_h}
    PAR_CAS = {c['cas']: c for c in calc.get('cas', [])}
    if 'HT-FACTURES-ANNEE' not in PAR_CAS:
        probs['A'].append('recalcul : cas HT-FACTURES-ANNEE absent de calculs-vague-b.json')
    else:
        for champ, val in attendu_ht_annee.items():
            if (PAR_CAS['HT-FACTURES-ANNEE'].get('donnees') or {}).get(champ) != val:
                probs['A'].append('recalcul : HT-FACTURES-ANNEE, « %s » %s, %s au recalcul' % (
                    champ, (PAR_CAS['HT-FACTURES-ANNEE'].get('donnees') or {}).get(champ), val))
    if 'ME-COM-HAUSSE' in PAR_CAS and PAR_CAS['ME-COM-HAUSSE'].get('remise_d_une_hausse_du_taux') != euros_de(remise_h):
        probs['A'].append('recalcul : ME-COM-HAUSSE, remise %s, %s au recalcul' % (
            PAR_CAS['ME-COM-HAUSSE'].get('remise_d_une_hausse_du_taux'), euros_de(remise_h)))
    for k, v in attendu.items():''')

# 4. contrôles des consignes et des pages (B et C)
rep('''for lot, e in ENTREES:
    ident = e['id']
    c = e['chemin']
    index = c.endswith('/index.html')''', '''# ---------------------------------------------------------------------------------------------- TOUR 2 : contrôles ajoutés
# Place dans le panneau d'un établissement : jamais un chiffre de la place, une barre, une alerte ni le bouton (place-des-documents.md
# l. 18 et l. 22) ; seul le refus d'un envoi, sans chiffre.
PLACE_PANNEAU = re.compile(r"Il reste [\\d,]+ ?[MG]o|[\\d,]+ ?[MG]o (?:utilisés|restant)|Ajouter « Stockage »|sans limite avec « Stockage »"
                           r"|Vos documents déposés occupent|La place de vos documents déposés est pleine|« Stockage » a pris fin")
PLACE_NEGATIVE = re.compile(r"(?<![\\w,])[-−]\\s?\\d[\\d,]*\\s?[MG]o\\b")
LR = 'Logistique Rivage'
TEXTES_COMMISSION = re.compile(r"Chaque paiement réussi par un lien :|Chaque paiement réussi :|J'accepte que Stripe retienne")
FICHE_EDITEUR = re.compile(r'N25\\.4-fiche-societe|N25\\.21-fiche-abonnement')
PLAFOND_TXT = re.compile(r'Plafond de (\\d+) € HT par mois')
HT_SOC = 'Hôtel des Tilleuls'
HT_PAGE = re.compile(r'EM24\\.1[34]-')
HT_MOIS = re.compile(r"Vos factures ce mois-ci|de votre forfait ce mois-ci|\\bsur (?:20|40|50) au \\d|\\bsur les (?:20|40|50) de votre")
HT_ANNEE = re.compile(r"Vos factures de l'année : \\d+ sur (\\d+)|sur les (\\d+) de (?:votre|l')année|factures de l'année pour (\\d+)")
NOMBRES_AVANT = re.compile(r"(?<![\\d,])(?<!\\d )\\b(?:490|510)\\b(?![,\\d]| \\d{3})")
GLISSEES = [
    (re.compile(r"abonnements-formules\\.md l\\. 36 \\(le bon de commande"), None,
     'abonnements-formules.md l. 36 ne dit pas le bon de commande (l. 20 le dit)'),
    (re.compile(r"administration-de-l-editeur\\.md l\\. (?:66|90)\\b"), re.compile(r'N25\\.18-'),
     'administration-de-l-editeur.md l. 66 et l. 90 ne disent pas les statistiques (l. 69 les dit)'),
]
TEXTES_L91 = ["Commissions possibles de ce paiement, déjà nées chez PILIQI :",
              "Vérifiez-les à l'onglet « Commissions » avant tout remboursement.",
              "Aucune commission possible de ce paiement chez PILIQI."]
REMISES = {c_['cas']: c_.get('remise_d_une_hausse_du_taux') for c_ in calc.get('cas', []) if c_.get('remise_d_une_hausse_du_taux')}


def panneau_de(s):
    """Page du panneau d'un établissement : son texte visible commence par « P PILIQI Établissement »."""
    return re.match(r'\\s*P PILIQI Établissement\\b', visible(s)) is not None


def plafonds_permis(calcul):
    out = {PRIX_LUS['plafond'] // 100} if PRIX_LUS else set()
    if 'ME-PRIX-FICTIF' in (calcul or []):
        out.add(84)
    return out


def tour2_b(ident, chemin, compte, a_montrer, calcul, panneau, montre_page):
    """a_montrer : tous les textes que la consigne fait montrer ; montre_page : ceux qui vont sur la page (doit apparaître, HTML)."""
    for t in a_montrer:
        t_ = n(t)
        if panneau:
            m_ = PLACE_PANNEAU.search(t_)
            if m_:
                probs['B'].append('%s : la place dans le panneau d’un établissement (« %s »), que place-des-documents.md l. 18 et l. 22 '
                                  'excluent : seul le refus, sans chiffre' % (ident, m_.group(0)))
        m_ = PLACE_NEGATIVE.search(t_)
        if m_:
            probs['B'].append('%s : place négative « %s » (place-des-documents.md l. 22 : jamais un nombre négatif)' % (ident, m_.group(0)))
        if LR in compte and TEXTES_COMMISSION.search(t_):
            probs['B'].append('%s : commission montrée à Logistique Rivage, dont le forfait propre la met à 0 € (questions.md Q37)' % ident)
        for m_ in PLAFOND_TXT.finditer(t_):
            if int(m_.group(1)) not in plafonds_permis(calcul):
                probs['B'].append('%s : « %s » : le plafond de la règle est %s € HT (abonnements-formules.md l. 54)' % (
                    ident, m_.group(0), ', '.join(str(x) for x in sorted(plafonds_permis(calcul)))))
        m_ = NOMBRES_AVANT.search(t_)
        if m_:
            probs['B'].append('%s : nombre de factures d’avant la carte « %s » (abonnements-formules.md l. 33 : 480 en plus, 500 par mois) : '
                              '« %s »' % (ident, m_.group(0), t_[max(0, m_.start() - 40):m_.end() + 30].strip()))
        if HT_SOC in compte or HT_PAGE.search(chemin):
            m_ = HT_MOIS.search(t_)
            if m_:
                probs['B'].append('%s : société payée à l’année, factures comptées au mois (« %s ») : elles se comptent sur l’année payée '
                                  '(abonnements-formules.md l. 48)' % (ident, m_.group(0)))
            for m_ in HT_ANNEE.finditer(t_):
                nb_ = int(next(g for g in m_.groups() if g))
                if nb_ not in ANNEE_HT_PERMIS:
                    probs['B'].append('%s : nombre de l’année %d, ni %s (abonnements-formules.md l. 48 ; cas HT-FACTURES-ANNEE)' % (
                        ident, nb_, ' ni '.join(str(x) for x in sorted(ANNEE_HT_PERMIS))))
        for rx_, lieu_, pourquoi in GLISSEES:
            if (lieu_ is None or lieu_.search(chemin)) and rx_.search(t_):
                probs['B'].append('%s : citation glissée à montrer : %s' % (ident, pourquoi))
    if FICHE_EDITEUR.search(chemin):
        for t in montre_page:
            t_ = n(t)
            if montants(t_) or EUROS_ENTIERS.search(t_) or re.search(r'[\\d,]+ ?[MG]o utilisés', t_):
                probs['B'].append('%s : montant ou place utilisée sur la fiche d’une société vue par l’éditeur (« %s »), que '
                                  'administration-de-l-editeur.md l. 97 exclut' % (ident, t[:80]))


def tour2_bande_b(ident, chemin, s, bdisp):
    """Bande d'une page pas encore dessinée : chaque citation glissée et chaque 490 ou 510 doivent être dans bande_doit_disparaitre."""
    bd_ = [n(x) for x in bdisp if x]
    for li in lignes_bande(s):
        li_ = n(li)
        for rx_, lieu_, pourquoi in [(NOMBRES_AVANT, None, 'nombre de factures d’avant la carte (abonnements-formules.md l. 33)')] + GLISSEES:
            if lieu_ is not None and not lieu_.search(chemin):
                continue
            for m_ in rx_.finditer(li_):
                if not any(0 <= li_.find(t_) <= m_.start() and li_.find(t_) + len(t_) >= m_.end() for t_ in bd_):
                    probs['B'].append('%s : bande, « %s » : %s, que l’entrée ne remplace pas (bande_doit_disparaitre)' % (
                        ident, li_[max(0, m_.start() - 40):m_.end() + 30].strip(), pourquoi))


def tour2_c(ident, chemin, compte, s, v, nouveaux_montants, doit_manquer, panneau):
    """Page ou écran dessiné."""
    if panneau:
        m_ = PLACE_PANNEAU.search(v)
        if m_:
            probs['C'].append('%s : la place dans le panneau d’un établissement (« %s »)' % (ident, m_.group(0)))
    for t in doit_manquer:
        if n(t) in v:
            probs['C'].append('%s : « %s » est sur l’écran, qui ne doit pas le montrer' % (ident, t))
    m_ = PLACE_NEGATIVE.search(v)
    if m_:
        probs['C'].append('%s : place négative « %s »' % (ident, m_.group(0)))
    if LR in compte and BULLE_PRIX.findall(html_entier(s)):
        probs['C'].append('%s : bulle de la commission à un prix, sur une page de Logistique Rivage (0 € : questions.md Q37)' % ident)
    m_ = NOMBRES_AVANT.search(v) or NOMBRES_AVANT.search(texte_bande(s))
    if m_:
        probs['C'].append('%s : nombre de factures d’avant la carte « %s » (abonnements-formules.md l. 33)' % (ident, m_.group(0)))
    if FICHE_EDITEUR.search(chemin) and nouveaux_montants:
        probs['C'].append('%s : montant nouveau sur la fiche d’une société vue par l’éditeur (%s ; administration-de-l-editeur.md '
                          'l. 97)' % (ident, ', '.join(sorted(nouveaux_montants))))
    for m_ in PLAFOND_TXT.finditer(v):
        if PRIX_LUS and int(m_.group(1)) not in plafonds_permis(['ME-PRIX-FICTIF']):
            probs['C'].append('%s : « %s » à l’écran (abonnements-formules.md l. 54)' % (ident, m_.group(0)))
    bt = texte_bande(s)
    for rx_, lieu_, pourquoi in GLISSEES:
        if (lieu_ is None or lieu_.search(chemin)) and rx_.search(bt):
            probs['C'].append('%s : citation glissée dans la bande : %s' % (ident, pourquoi))


ANNEE_HT_PERMIS = ANNEE_HT if PRIX_LUS else {240, 305}

for lot, e in ENTREES:
    ident = e['id']
    c = e['chemin']
    index = c.endswith('/index.html')''')

# appels : entrées (B)
rep('''    consignes_b(ident, c, e.get('who', ''), app + req + [x['texte'] for x in e.get('bande_doit_apparaitre', [])]
                + list(e.get('ligne_changee_proposee', [])) + list(cible or []), list(e.get('ce_qui_change', [])))''',
    '''    consignes_b(ident, c, e.get('who', ''), app + req + [x['texte'] for x in e.get('bande_doit_apparaitre', [])]
                + list(e.get('ligne_changee_proposee', [])) + list(cible or []), list(e.get('ce_qui_change', [])))
    tour2_b(ident, c, e.get('who', ''), app + req + [x['texte'] for x in e.get('bande_doit_apparaitre', [])]
            + list(e.get('ligne_changee_proposee', [])), e.get('calcul') or [], panneau_de(s), app + req)
    if not dessinee(lot, e):
        tour2_bande_b(ident, c, s, [x['texte'] for x in e.get('bande_doit_disparaitre', [])])''')
# entrées (C)
rep('''    for x in ppl_vendu(s):
        probs['C'].append('%s : %s' % (ident, x))
    bulle_juste(s, ident, 'C')
    ms = menus(s)
    if cible:''', '''    for x in ppl_vendu(s):
        probs['C'].append('%s : %s' % (ident, x))
    bulle_juste(s, ident, 'C')
    tour2_c(ident, c, e.get('who', ''), s, v, montants(v) - montants(va), [], panneau_de(sa))
    ms = menus(s)
    if cible:''')
# écrans nouveaux (B)
rep('''    consignes_b(ident, c, str(x.get('compte', '')), list(x.get('doit_apparaitre', [])) + [str(v_) for v_ in et.values()], [])''',
    '''    consignes_b(ident, c, str(x.get('compte', '')), list(x.get('doit_apparaitre', [])) + [str(v_) for v_ in et.values()], [])
    modele_s = lire(chemin_page(x['modele'])) if existe(x.get('modele', '')) else ''
    if x.get('espace') not in (None, 'panneau', 'societe'):
        probs['B'].append('%s : espace « %s », ni « panneau » ni « societe »' % (ident, x.get('espace')))
    panneau_x = x.get('espace') == 'panneau' or (x.get('espace') is None and bool(modele_s) and panneau_de(modele_s))
    tour2_b(ident, c, str(x.get('compte', '')), list(x.get('doit_apparaitre', [])) + [str(v_) for v_ in et.values()],
            x.get('calcul') or [], panneau_x, list(x.get('doit_apparaitre', [])))
    if x.get('espace') == 'panneau':
        manque_ = [t for t in ('Il reste', 'Ajouter « Stockage »') if t not in x.get('doit_manquer', [])]
        if manque_:
            probs['B'].append('%s : écran du panneau d’un établissement sans « doit_manquer » de %s (place-des-documents.md l. 18)' % (
                ident, ', '.join('« %s »' % t for t in manque_)))
    for t in x.get('doit_manquer', []):
        if any(n(t) in n(a_) for a_ in x.get('doit_apparaitre', [])):
            probs['B'].append('%s : « %s » doit manquer, mais un texte qui doit apparaître le contient' % (ident, t))
    if 'administration-de-l-editeur.md l. 91' in str(x.get('regle', '')):
        for t in TEXTES_L91:
            if t not in x.get('doit_apparaitre', []):
                probs['B'].append('%s : cite administration-de-l-editeur.md l. 91 sans faire montrer « %s »' % (ident, t))
    for cas_ in x.get('calcul') or []:
        if cas_ in REMISES:
            for t in ("Remise d'une hausse du taux", '−' + REMISES[cas_]):
                if t not in x.get('doit_apparaitre', []):
                    probs['B'].append('%s : cas %s, remise d’une hausse du taux, sans « %s » à montrer (commission-paiement-en-ligne.md '
                                      'l. 23)' % (ident, cas_, t))''')
# écrans nouveaux (C)
rep('''    for y in ppl_vendu(s):
        probs['C'].append('%s : %s' % (ident, y))
    bulle_juste(s, ident, 'C')''', '''    for y in ppl_vendu(s):
        probs['C'].append('%s : %s' % (ident, y))
    bulle_juste(s, ident, 'C')
    tour2_c(ident, c, str(x.get('compte', '')), s, v, montants(v) - montants(visible(modele)), x.get('doit_manquer', []), panneau_x)''')
open(P, 'w', encoding='utf-8').write(s)
print('porte : tour 2 appliqué')
