"""Recalage a38cd995 : verif/porte-vague-b.py (règles a38cd995, commission de 0,22 € TTC, HT et TVA tirés de la retenue, rien à rendre)."""
import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-vague-b.py'
s = open(F, encoding='utf-8').read()


def rep(a, b, compte=1):
    global s
    if s.count(a) != compte:
        sys.exit('introuvable ou multiple (%d) : %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)


def coupe(debut, fin, par=''):
    global s
    i = s.index(debut)
    j = s.index(fin, i)
    s = s[:i] + par + s[j:]


rep("Les règles se lisent au commit 348f0bf0 (git show)", "Les règles se lisent au commit a38cd995 (git show)")
rep("vise une ligne non vide du commit 348f0bf0 ;", "vise une ligne non vide du commit a38cd995 ;")
rep("bulle au prix des règles (0,20 € HT)", "bulle au prix des règles (0,22 € TTC), aucun ancien texte de la commission (0,20 € HT, trop retenu,\n   remise d'une hausse du taux)")
rep("COMMIT = '348f0bf0'", "COMMIT = 'a38cd995'")
rep("# ---------------------------------------------------------------------------------------------- règles au commit 348f0bf0",
    "# ---------------------------------------------------------------------------------------------- règles au commit a38cd995")
rep('"""Lignes du fichier de règles au commit 348f0bf0 ; [] s\'il n\'y est pas."""', '"""Lignes du fichier de règles au commit a38cd995 ; [] s\'il n\'y est pas."""')
rep("# Les prix se lisent dans le texte des règles au commit 348f0bf0", "# Les prix se lisent dans le texte des règles au commit a38cd995")

# bulle : prix et unité lus, 0,22 € TTC exigés (commission-paiement-en-ligne.md l. 28)
rep("BULLE_PRIX = re.compile(r'Chaque paiement réussi par un lien : (.{1,12}?) HT pour PILIQI')",
    "BULLE_PRIX = re.compile(r'Chaque paiement réussi par un lien : (.{1,12}?) (HT|TTC) pour PILIQI')\n"
    "# Anciens textes de la commission (règles 348f0bf0) : refusés dans tout texte à montrer et sur toute page dessinée\n"
    "ANCIENNE_COMMISSION = re.compile(r\"0,20 € HT pour PILIQI|0,20 € HT retenus|0,20 € HT, plus la TVA|plus la TVA du territoire de chaque \"\n"
    "                                 r\"établissement|0,24 € retenus|\\(0,20 € HT et TVA\\)|[Tt]rop retenu|retenues en trop|[Ss]omme rendue\"\n"
    "                                 r\"|[Rr]emise d'une hausse du taux|[Nn]oter le virement du trop\")")

# textes de règle de la commission (l. 28) ; trop retenu retiré
rep('''    ("Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de Stripe.", 'commission-paiement-en-ligne.md', 28,
     "Chaque paiement réussi par un lien : [prix HT] HT pour PILIQI, en plus des frais de Stripe."),''',
    '''    ("Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe.", 'commission-paiement-en-ligne.md', 28,
     "Chaque paiement réussi par un lien : [prix] TTC pour PILIQI, en plus des frais de Stripe."),''')
rep('''    ("J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, 0,20 € HT, plus la TVA du territoire de chaque "
     "établissement, en plus de ses propres frais.", 'commission-paiement-en-ligne.md', 28,
     "J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, [prix HT] HT, plus la TVA du territoire de "
     "chaque établissement, en plus de ses propres frais."),
    ("Chaque paiement réussi : 0,24 € retenus par Stripe pour PILIQI (0,20 € HT et TVA), en plus des frais de Stripe.",
     'commission-paiement-en-ligne.md', 28,
     "Chaque paiement réussi : [somme retenue] retenus par Stripe pour PILIQI ([prix HT] HT et TVA), en plus des frais de Stripe."),
    ("Chaque paiement réussi : 0,20 € HT retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe.",
     'commission-paiement-en-ligne.md', 28,
     "Chaque paiement réussi : [prix HT] HT retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe."),''',
    '''    ("J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, 0,22 € TTC, en plus de ses propres frais.",
     'commission-paiement-en-ligne.md', 28,
     "J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, [prix] TTC, en plus de ses propres frais."),
    ("Chaque paiement réussi : 0,22 € TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe.",
     'commission-paiement-en-ligne.md', 28,
     "Chaque paiement réussi : [prix] TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe."),
    ("Chaque paiement réussi : 0,22 € retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe.",
     'commission-paiement-en-ligne.md', 28,
     "Chaque paiement réussi : [prix] retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe."),''')
rep('''    ("0,03 € de commissions retenues en trop vous seront rendus par l'éditeur.", 'commission-paiement-en-ligne.md', 24,
     "[x] € de commissions retenues en trop vous seront rendus par l'éditeur."),
''', '')

# prix de la commission : 0,22 € TTC (l. 22)
rep('''        'commission': re.search(r'le prix HT de la commission, (\\d+,\\d{2}) € HT', l22),
        'retenues': re.search(r'(\\d+,\\d{2}) € en métropole et en Corse, (\\d+,\\d{2}) € en Guadeloupe, en Martinique et à La Réunion, '
                              r'(\\d+,\\d{2}) € en Guyane', l22),''',
    '''        'commission': re.search(r'(\\d+,\\d{2}) € TTC par paiement réussi', l22),
        'meme_partout': re.search(r'la même en métropole, en Corse, en Guadeloupe, en Martinique, à La Réunion, en Guyane, à Mayotte', l22),''')
rep('''            'remise': Fraction(int(lus['remise'].group(1)), 100), 'commission': centimes(lus['commission'].group(1)),
            'retenue': {'20': centimes(lus['retenues'].group(1)), '8,5': centimes(lus['retenues'].group(2)),
                        '0': centimes(lus['retenues'].group(3))}}''',
    '''            'remise': Fraction(int(lus['remise'].group(1)), 100), 'commission': centimes(lus['commission'].group(1))}''')

# recalcul de la facture des commissions selon l. 24
coupe('def recalcul_commissions(Pr, nombres):', 'def euros_de(c):', '''def ht_de_la_retenue(retenu, taux):
    """commission-paiement-en-ligne.md l. 24 : le HT d'un taux est le plus haut B, en centimes, tel que B + arrondi(B × taux) ne dépasse
    pas R, ce que Stripe a retenu sur ses lignes ; la TVA est R − B."""
    b = retenu
    while b > 0 and b + a_l_unite(b * taux) > retenu:
        b -= 1
    return b, retenu - b


def recalcul_commissions(Pr, nombres):
    """nombres : [(taux, paiements)] ; chaque paiement retient le prix TTC de l. 22, le même dans tous les territoires ; HT et TVA de
    chaque taux tirés de la retenue (l. 24) ; montants HT des lignes : différence de deux cumuls ; TTC = retenu, rien à rendre."""
    ht = tva = retenu = 0
    lignes = {}
    for t, nb in nombres:
        r_ = Pr['commission'] * nb
        b_, v_ = ht_de_la_retenue(r_, TAUX_LEGAUX[t])
        ht += b_
        tva += v_
        retenu += r_
        avant, par_ligne = 0, {}
        for k in range(1, nb + 1):
            cumul = a_l_unite(Fraction(b_ * k, nb))
            par_ligne[euros_de(cumul - avant)] = par_ligne.get(euros_de(cumul - avant), 0) + 1
            avant = cumul
        lignes[t] = {'ht': euros_de(b_), 'tva': euros_de(v_), 'retenu': euros_de(r_), 'lignes': par_ligne}
    return {'ht': ht, 'tva': tva, 'ttc': retenu, 'retenu': retenu, 'par_taux': lignes}


''')
# euros_de est défini après : recalcul_commissions ne l'appelle qu'à l'exécution, après sa définition

rep('''    attendu['COM-NOV-TOUTES'] = {k_: attendu['ME-COM-NOV'][k_] + attendu['MF-COM-NOV'][k_] for k_ in ('ht', 'tva', 'ttc', 'retenu')}''',
    '''    attendu['COM-NOV-TOUTES'] = {k_: attendu['ME-COM-NOV'][k_] + attendu['MF-COM-NOV'][k_] for k_ in ('ht', 'tva', 'ttc', 'retenu')}
    # facture complémentaire d'une commission de Montreuil et avoir de la même, remboursée par l'éditeur (l. 23, l. 30 ; questions.md Q73)
    attendu['ME-COM-COMPL'] = recalcul_commissions(Pr, [('20', 1)])
    b_av, v_av = ht_de_la_retenue(Pr['commission'], TAUX_LEGAUX['20'])
    attendu['ME-AVOIR-COM'] = {'ht': -b_av, 'tva': -v_av, 'ttc': -Pr['commission']}''')

# remise d'une hausse du taux retirée (l. 24 : sans remise)
coupe("    # remise d'une hausse du taux (commission-paiement-en-ligne.md l. 23 ; questions.md Q68)", "    PAR_CAS = {c['cas']: c for c in calc.get('cas', [])}")
rep('''    if 'ME-COM-HAUSSE' in PAR_CAS and PAR_CAS['ME-COM-HAUSSE'].get('remise_d_une_hausse_du_taux') != euros_de(remise_h):
        probs['A'].append('recalcul : ME-COM-HAUSSE, remise %s, %s au recalcul' % (
            PAR_CAS['ME-COM-HAUSSE'].get('remise_d_une_hausse_du_taux'), euros_de(remise_h)))
''', '''    for k_ in PAR_CAS:
        if k_ not in attendu and (k_.startswith(('ME-COM', 'MF-COM', 'COM-', 'VERS-')) or 'remise_d_une_hausse_du_taux' in PAR_CAS[k_]
                                  or 'trop_retenu_a_rendre' in PAR_CAS[k_]):
            probs['A'].append('recalcul : cas %s de la commission que la porte ne recalcule pas (ni remise, ni trop retenu : '
                              'commission-paiement-en-ligne.md l. 24)' % k_)
''')
rep('''        if 'retenu' in v and k.startswith(('ME-COM', 'MF-COM', 'COM-')) and euros_de(v['retenu']) != c_.get('retenu_par_stripe'):
            probs['A'].append('recalcul : %s, retenu par Stripe %s, %s au recalcul' % (k, c_.get('retenu_par_stripe'), euros_de(v['retenu'])))''',
    '''        if 'retenu' in v and k.startswith(('ME-COM', 'MF-COM', 'COM-')) and euros_de(v['retenu']) != c_.get('retenu_par_stripe'):
            probs['A'].append('recalcul : %s, retenu par Stripe %s, %s au recalcul' % (k, c_.get('retenu_par_stripe'), euros_de(v['retenu'])))
        if k.startswith(('ME-COM', 'MF-COM')):
            lus_ = {str(x.get('taux', '')).split(' ')[0].replace('hors', '0'): x for x in c_.get('par_taux', [])}
            for t_, at_ in v.get('par_taux', {}).items():
                x_ = lus_.get(t_, {})
                if (x_.get('ht'), x_.get('tva'), x_.get('retenu'), x_.get('montants_ht_des_lignes')) != (at_['ht'], at_['tva'], at_['retenu'], at_['lignes']):
                    probs['A'].append('recalcul : %s, taux %s : %s HT, %s TVA, %s retenus, lignes %s dans calculs-vague-b.json ; %s, %s, %s, '
                                      'lignes %s au recalcul (commission-paiement-en-ligne.md l. 24)' % (
                                          k, t_, x_.get('ht'), x_.get('tva'), x_.get('retenu'), x_.get('montants_ht_des_lignes'),
                                          at_['ht'], at_['tva'], at_['retenu'], at_['lignes']))''')

# bulle : 0,22 € TTC
rep('''    for prix in BULLE_PRIX.findall(h_):
        if n(prix) != '0,20 €':
            probs[gr].append('%s : bulle « Paiement par lien » à %s HT, pas au prix des règles (0,20 € HT)' % (ident, prix))''',
    '''    for prix, unite in BULLE_PRIX.findall(h_):
        if n(prix) != '0,22 €' or unite != 'TTC':
            probs[gr].append('%s : bulle « Paiement par lien » à %s %s, pas au prix des règles (0,22 € TTC)' % (ident, prix, unite))''')

# REMISES retiré
rep("REMISES = {c_['cas']: c_.get('remise_d_une_hausse_du_taux') for c_ in calc.get('cas', []) if c_.get('remise_d_une_hausse_du_taux')}\n", '')
rep('''    for cas_ in x.get('calcul') or []:
        if cas_ in REMISES:
            for t in ("Remise d'une hausse du taux", '−' + REMISES[cas_]):
                if t not in x.get('doit_apparaitre', []):
                    probs['B'].append('%s : cas %s, remise d’une hausse du taux, sans « %s » à montrer (commission-paiement-en-ligne.md '
                                      'l. 23)' % (ident, cas_, t))
''', '')

# anciens textes de la commission : refusés avant (B) et après (C) le dessin
rep('''    """a_montrer : tous les textes que la consigne fait montrer ; montre_page : ceux qui vont sur la page (doit apparaître, HTML)."""
    for t in a_montrer:
        t_ = n(t)''', '''    """a_montrer : tous les textes que la consigne fait montrer ; montre_page : ceux qui vont sur la page (doit apparaître, HTML)."""
    for t in montre_page:
        m_ = ANCIENNE_COMMISSION.search(n(t))
        if m_:
            probs['B'].append('%s : ancien texte de la commission à montrer (« %s ») : 0,22 € TTC retenus, HT et TVA tirés de la retenue, '
                              'rien à rendre (commission-paiement-en-ligne.md l. 22 à l. 24)' % (ident, m_.group(0)))
    for t in a_montrer:
        m_ = ANCIENNE_COMMISSION.search(sans_guillemets(n(t)))
        if m_ and t not in montre_page:
            probs['B'].append('%s : ancien texte de la commission dans la consigne (« %s ») (commission-paiement-en-ligne.md l. 22 à '
                              'l. 24)' % (ident, m_.group(0)))
    for t in a_montrer:
        t_ = n(t)''')
rep('''    """Page ou écran dessiné."""
    if panneau:''', '''    """Page ou écran dessiné."""
    m_ = ANCIENNE_COMMISSION.search(v)
    if m_:
        probs['C'].append('%s : ancien texte de la commission à l’écran (« %s ») (commission-paiement-en-ligne.md l. 22 à l. 24)' % (ident, m_.group(0)))
    if panneau:''')
open(F, 'w', encoding='utf-8').write(s)
print('ok')
