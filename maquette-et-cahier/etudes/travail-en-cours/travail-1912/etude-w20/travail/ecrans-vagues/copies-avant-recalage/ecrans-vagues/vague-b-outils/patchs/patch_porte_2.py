"""Ajouts à verif/porte-vague-b.py (vérification de la vague B, tour 1) : recalcul indépendant des cas (défaut 13, défaut 1), contrôles
de section B des consignes (ancien nom de formule, « Paiement par lien » à 20 €, place de la commission, textes de la place : défauts
6 et 12) et citations mortes des bandes prévues dans chaque entrée (défaut 5)."""
P = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-vague-b.py'
s = open(P, encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:90], s.count(a))
    s = s.replace(a, b)


RECALCUL = r'''
# ---------------------------------------------------------------------------------------------- A. recalcul indépendant des cas
# Les prix se lisent dans le texte des règles au commit 348f0bf0 (abonnements-formules.md l. 19, l. 33, l. 48 et l. 54 ;
# commission-paiement-en-ligne.md l. 22), jamais dans calcul_vague_b.py ; les données de chaque cas (fonctions, jours, établissements,
# comptes, factures, paiements) sont écrites ici, d'après le nom du cas. Taux de TVA légaux : 20 % (CGI, art. 278), 8,5 % en
# Guadeloupe, en Martinique et à La Réunion (CGI, art. 296), aucune TVA en Guyane.
from fractions import Fraction


def centimes(texte):
    return int(texte.replace(' ', '').replace(',', ''))


def a_l_unite(x):
    """Arrondi au centime le plus proche, la moitié vers le haut (montants positifs)."""
    x = Fraction(x)
    return int((x + Fraction(1, 2)).__floor__())


def lire_prix():
    af = regle('abonnements-formules.md')
    cpl = regle('commission-paiement-en-ligne.md')
    if len(af) < 54 or len(cpl) < 22:
        probs['A'].append('recalcul : abonnements-formules.md ou commission-paiement-en-ligne.md trop court au commit %s' % COMMIT)
        return None
    l19, l33, l48, l54, l22 = n(af[18]), n(af[32]), n(af[47]), n(af[53]), n(cpl[21])
    lus = {
        'forfait': re.search(r'le forfait, (\d+) € HT par mois', l19),
        'plafond': re.search(r'au plus (\d+) € HT par mois', l54),
        'annee_plafond': re.search(r'soit ([\d ]+,\d{2}) € HT', l54),
        'exemple_total': re.search(r'total (\d+,\d{2}) € HT', l54),
        'etab': re.search(r'chaque établissement ouvert en plus de celui compris, (\d+) € HT', l33),
        'compte': re.search(r'chaque compte en plus de celui compris, (\d+) € HT', l33),
        'facture': re.search(r'(\d+,\d{2}) € HT chacune', l33),
        'au_dela': re.search(r"au-delà du nombre de factures du mois, 20 sans l'option, (\d+,\d{2}) € HT", l33),
        'remise': re.search(r"à l'année, (\d+) % de moins", l48),
        'commission': re.search(r'le prix HT de la commission, (\d+,\d{2}) € HT', l22),
        'retenues': re.search(r'(\d+,\d{2}) € en métropole et en Corse, (\d+,\d{2}) € en Guadeloupe, en Martinique et à La Réunion, '
                              r'(\d+,\d{2}) € en Guyane', l22),
    }
    manquent = [k for k, m in lus.items() if not m]
    fonctions = {f: int(p) * 100 for f, p in re.findall(r'« ([^»]+?) », (\d+) €', l19)}
    if manquent or len(fonctions) != 8:
        probs['A'].append('recalcul : prix introuvables dans les règles (%s ; %d fonctions lues sur 8)' % (', '.join(manquent) or '—',
                                                                                                         len(fonctions)))
        return None
    return {'forfait': int(lus['forfait'].group(1)) * 100, 'fonctions': fonctions, 'plafond': int(lus['plafond'].group(1)) * 100,
            'annee_plafond': centimes(lus['annee_plafond'].group(1)), 'exemple_total': centimes(lus['exemple_total'].group(1)),
            'etab': int(lus['etab'].group(1)) * 100, 'compte': int(lus['compte'].group(1)) * 100,
            'facture': centimes(lus['facture'].group(1)), 'au_dela': centimes(lus['au_dela'].group(1)),
            'remise': Fraction(int(lus['remise'].group(1)), 100), 'commission': centimes(lus['commission'].group(1)),
            'retenue': {'20': centimes(lus['retenues'].group(1)), '8,5': centimes(lus['retenues'].group(2)),
                        '0': centimes(lus['retenues'].group(3))}}


TAUX_LEGAUX = {'20': Fraction(20, 100), '8,5': Fraction(85, 1000), '0': Fraction(0)}


def recalcul_mois(Pr, jours_mois, fonctions, etabs=(), comptes=0, factures=0, au_dela=0, ajouts=(), jours_societe=None, plafond=None):
    """Mois d'abonnement (abonnements-formules.md l. 54) : chaque ligne, prix × jours comptés ÷ jours du mois, arrondie une fois ; la
    ligne du plafond ramène la somme du forfait et des fonctions à la somme, sur les jours comptés, du plus petit de (forfait + fonctions
    du jour) et du plafond, divisée par les jours du mois, si un jour dépasse le plafond et que la somme dépasse ce montant ; le siège
    est en métropole (20 %) ; etabs : [(taux, jours)]."""
    pl = Pr['plafond'] if plafond is None else plafond
    js = jours_mois if jours_societe is None else jours_societe

    def ligne(prix, jours):
        return a_l_unite(Fraction(prix * jours, jours_mois))

    somme = ligne(Pr['forfait'], js) + sum(ligne(Pr['fonctions'][f], js) for f in fonctions) + sum(
        ligne(Pr['fonctions'][f], js - premier + 1) for f, premier in ajouts)
    du_jour = [Pr['forfait'] + sum(Pr['fonctions'][f] for f in fonctions) + sum(Pr['fonctions'][f] for f, premier in ajouts if j >= premier)
               for j in range(1, js + 1)]
    plafonne = a_l_unite(Fraction(sum(min(p, pl) for p in du_jour), jours_mois))
    base = {'20': somme}
    if max(du_jour) > pl and somme > plafonne:
        base['20'] = plafonne
    for t, j in etabs:
        base[t] = base.get(t, 0) + ligne(Pr['etab'], j)
    base['20'] += (ligne(Pr['compte'] * comptes, js) if comptes else 0) + (ligne(Pr['facture'] * factures, js) if factures else 0)
    base['20'] += Pr['au_dela'] * au_dela
    tva = sum(a_l_unite(b * TAUX_LEGAUX[t]) for t, b in base.items())
    ht = sum(base.values())
    return {'ht': ht, 'tva': tva, 'ttc': ht + tva, 'base': base}


def recalcul_annee(Pr, base_mois):
    base = {t: a_l_unite(b * 12 * (1 - Pr['remise'])) for t, b in base_mois.items()}
    tva = sum(a_l_unite(b * TAUX_LEGAUX[t]) for t, b in base.items())
    ht = sum(base.values())
    return {'ht': ht, 'tva': tva, 'ttc': ht + tva, 'par_mois': a_l_unite(Fraction(ht, 12))}


def recalcul_commissions(Pr, nombres):
    """nombres : [(taux, paiements)] ; TVA de chaque taux sur son total ; retenu : paiements × somme retenue du territoire (l. 22)."""
    ht = tva = retenu = 0
    for t, nb in nombres:
        ht_t = Pr['commission'] * nb
        ht += ht_t
        tva += a_l_unite(ht_t * TAUX_LEGAUX[t])
        retenu += Pr['retenue'][t] * nb
    return {'ht': ht, 'tva': tva, 'ttc': ht + tva, 'retenu': retenu}


def euros_de(c):
    if c is None:
        return None
    return ('−' if c < 0 else '') + '{:,}'.format(abs(c) // 100).replace(',', ' ') + ',%02d €' % (abs(c) % 100)


PRIX_LUS = lire_prix()
if PRIX_LUS:
    Pr = PRIX_LUS
    TOUTES_F = list(Pr['fonctions'])
    SAUF = lambda *f: [x for x in TOUTES_F if x not in f]  # noqa: E731
    ME4 = [('20', 31), ('20', 31), ('8,5', 31), ('0', 31)]
    ME_ = dict(comptes=12, factures=180)
    BDQ5 = ['Devis en ligne', 'TVA en temps réel', 'Charges', 'Chiffres clés', 'Trésorerie']
    attendu = {
        'ME-DEC': recalcul_mois(Pr, 31, TOUTES_F, ME4, **ME_),
        'ME-NOV': recalcul_mois(Pr, 30, TOUTES_F, [('20', 30), ('20', 30), ('20', 30), ('8,5', 19), ('0', 29)], au_dela=14, **ME_),
        'ME-SANS-DEVIS': recalcul_mois(Pr, 31, SAUF('Devis en ligne'), ME4, **ME_),
        'ME-SANS-STOCKAGE': recalcul_mois(Pr, 31, SAUF('Stockage'), ME4, **ME_),
        'ME-SANS-VC': recalcul_mois(Pr, 31, SAUF('Votre comptable'), ME4, **ME_),
        'ME-PRIX-FICTIF': recalcul_mois(Pr, 31, TOUTES_F, ME4, plafond=8400, **ME_),
        'AM-SEP': recalcul_mois(Pr, 30, TOUTES_F, comptes=3),
        'AM-OCT': recalcul_mois(Pr, 31, TOUTES_F, comptes=3),
        'AM-NOV': recalcul_mois(Pr, 30, TOUTES_F, comptes=3, jours_societe=13),
        'BQ-BRASSERIE-MOIS': recalcul_mois(Pr, 31, TOUTES_F, [('20', 31)], comptes=2),
        'BQ-ETAPES': recalcul_mois(Pr, 31, [], [('20', 31)], comptes=2),
        'BDQ-SANS-VC-MOIS': recalcul_mois(Pr, 31, BDQ5, [('20', 31)]),
        'BDQ-VC-MOIS': recalcul_mois(Pr, 31, BDQ5 + ['Votre comptable'], [('20', 31)]),
        'SM-NOV': recalcul_mois(Pr, 30, SAUF('Trésorerie'), ajouts=[('Trésorerie', 16)]),
        'SM-DEC': recalcul_mois(Pr, 31, TOUTES_F),
        'AL-MOIS': recalcul_mois(Pr, 31, []),
        'TM-NOV': recalcul_mois(Pr, 30, TOUTES_F, comptes=3, jours_societe=15),
    }
    attendu['ME-ANNEE'] = recalcul_annee(Pr, attendu['ME-DEC']['base'])
    attendu['HT-ANNEE'] = recalcul_annee(Pr, {'20': Pr['plafond']})
    attendu['ME-COM-NOV'] = recalcul_commissions(Pr, [('20', 42), ('8,5', 10), ('0', 5)])
    attendu['MF-COM-NOV'] = recalcul_commissions(Pr, [('20', 25)])
    # versements de Stripe de Mobile Express (questions.md Q56) : (net versé, frais et commission retenus, paiements en métropole),
    # montants de la maquette
    VERSEMENTS = {'VERS-7Q2F-1202': (139146, 2860, 6), 'VERS-9K4D-1130': (67360, 1540, 2), 'VERS-4K9D-1206': (149487, 2353, 3),
                  'VERS-7Q2F-1125': (84217, 1930, 4), 'VERS-7Q2F-1118': (51500, 1180, 2)}
    for k, (net, retenu, nb) in VERSEMENTS.items():
        c_ = recalcul_commissions(Pr, [('20', nb)])
        c_['versement'] = {'paiements': euros_de(net + retenu), 'frais_de_stripe': euros_de(retenu - c_['retenu']),
                           'commission_de_piliqi': euros_de(c_['retenu']), 'net_verse': euros_de(net),
                           'frais_et_commission': euros_de(retenu), 'nombre_de_paiements': nb}
        c_['ttc'] = c_['retenu']
        c_['tva'] = c_['retenu'] - c_['ht']
        attendu[k] = c_
    # les exemples écrits dans la règle elle-même (l. 54) : le mois de 30 jours de l'exemple et le plafond de l'année
    if attendu['SM-NOV']['ht'] != Pr['exemple_total']:
        probs['A'].append('recalcul : l’exemple de abonnements-formules.md l. 54 donne %s HT, le recalcul %s' % (
            euros_de(Pr['exemple_total']), euros_de(attendu['SM-NOV']['ht'])))
    if attendu['HT-ANNEE']['ht'] != Pr['annee_plafond']:
        probs['A'].append('recalcul : abonnements-formules.md l. 54 donne %s HT à l’année au plafond, le recalcul %s' % (
            euros_de(Pr['annee_plafond']), euros_de(attendu['HT-ANNEE']['ht'])))
    PAR_CAS = {c['cas']: c for c in calc.get('cas', [])}
    for k, v in attendu.items():
        c_ = PAR_CAS.get(k)
        if c_ is None:
            probs['A'].append('recalcul : cas %s absent de calculs-vague-b.json' % k)
            continue
        for champ in ('ht', 'tva', 'ttc', 'par_mois'):
            if champ in v and euros_de(v[champ]) != c_.get(champ):
                probs['A'].append('recalcul : %s, %s %s dans calculs-vague-b.json, %s au recalcul depuis les règles' % (
                    k, champ, c_.get(champ), euros_de(v[champ])))
        if 'retenu' in v and k.startswith(('ME-COM', 'MF-COM')) and euros_de(v['retenu']) != c_.get('retenu_par_stripe'):
            probs['A'].append('recalcul : %s, retenu par Stripe %s, %s au recalcul' % (k, c_.get('retenu_par_stripe'), euros_de(v['retenu'])))
        for champ, val in v.get('versement', {}).items():
            if (c_.get('versement') or {}).get(champ) != val:
                probs['A'].append('recalcul : %s, versement « %s » %s, %s au recalcul' % (
                    k, champ, (c_.get('versement') or {}).get(champ), val))
'''

rep("""
# ---------------------------------------------------------------------------------------------- B. conservation""",
    RECALCUL + """
# ---------------------------------------------------------------------------------------------- B. conservation""")

CONSIGNES = r'''

# Commission de chaque paiement en ligne (commission-paiement-en-ligne.md l. 28) : la bulle sur la page « Abonnement », « Changer vos
# fonctions et vos options » et les pages de l'abonnement, la page publique, la page « Intégrations », l'invitation d'un cabinet et les
# conditions ; la case à la connexion du compte Stripe ; le texte de la page « Paiement en ligne » de l'établissement, au propriétaire
# et au responsable ; jamais sur la page ni la fenêtre du lien, ni dans l'e-mail de la facture ou du lien.
LIEU_BULLE = re.compile(r'N24\.|N13\.5-invitation|N23\.5-integrations|site-public/SP(?:8|10)-|N10-politique')
LIEU_PAGE_PEL = re.compile(r'N23\.(?:1|2|6|9)-')
LIEU_CASE = re.compile(r'N23\.(?:6|8)-fenetre-brancher')
SANS_COMMISSION = re.compile(r'E6\.11|E23\.1-fenetre|E23\.3|EM23')


def sortes_commission(t):
    t = n(t)
    out = set()
    if 'Chaque paiement réussi par un lien :' in t or 'Aucune commission pour PILIQI : seuls' in t:
        out.add('bulle')
    if 'Chaque paiement réussi :' in t or re.search(r'Aucune commission pour PILIQI\.(?!\w)', t):
        out.add('page')
    if "J'accepte que Stripe retienne pour PILIQI" in t:
        out.add('case')
    return out


def sans_guillemets(t):
    """Le texte hors des « … » (les citations d'anciens textes), guillemets imbriqués compris."""
    out, prof = [], 0
    for ch in t:
        if ch == '«':
            prof += 1
        elif ch == '»' and prof:
            prof -= 1
        elif not prof:
            out.append(ch)
    return ''.join(out)


def consignes_b(ident, chemin, compte, a_montrer, a_changer):
    """a_montrer : textes que la page ou l'écran doit montrer (doit apparaître, HTML exigé, bande à faire apparaître, ligne « Changé »,
    menu cible, états) ; a_changer : ce qui change (ce_qui_change). Refus en B : ancien nom de formule montré, « Paiement par lien »
    vendu à 20 €, commission là où l. 28 ne la permet pas, texte de la place ou de la fin du lien qui n'est pas celui de sa règle."""
    for t in a_montrer:
        m = ANCIENNE_FORMULE.search(n(t))
        if m:
            probs['B'].append('%s : consigne qui montre un ancien nom de formule : « %s » (abonnements-formules.md l. 19)' % (ident, m.group(0)))
    for t in a_montrer + a_changer:
        t_ = n(t)
        for m in re.finditer(re.escape(PPL), t_):
            if PPL_PRIX.search(t_[max(0, m.start() - 30):m.end() + 40]):
                probs['B'].append('%s : consigne qui vend « Paiement par lien » à 20 € : « %s » (abonnements-formules.md l. 20)' % (
                    ident, t_[max(0, m.start() - 30):m.end() + 40].strip()))
    sortes = set()
    for t in a_montrer:
        sortes |= sortes_commission(t)
    if 'bulle' in sortes and not LIEU_BULLE.search(chemin):
        probs['B'].append('%s : texte de la bulle de la commission sur %s, où commission-paiement-en-ligne.md l. 28 ne le met pas' % (ident, chemin))
    if 'page' in sortes and (not LIEU_PAGE_PEL.search(chemin) or not re.match(r'(Propriétaire|Responsable)\b', compte)):
        probs['B'].append('%s : texte de la page « Paiement en ligne » sur %s (%s), où commission-paiement-en-ligne.md l. 28 ne le met pas' % (
            ident, chemin, compte or 'compte non dit'))
    if 'case' in sortes and (not LIEU_CASE.search(chemin) or not compte.startswith('Propriétaire')):
        probs['B'].append('%s : case de la commission sur %s (%s), où commission-paiement-en-ligne.md l. 28 ne la met pas' % (
            ident, chemin, compte or 'compte non dit'))
    if SANS_COMMISSION.search(chemin):
        for t in a_montrer:
            if re.search(r'[Cc]ommission|pour PILIQI', sans_guillemets(n(t))):
                probs['B'].append('%s : la commission sur %s (page ou fenêtre du lien, e-mail de la facture ou du lien), que '
                                  'commission-paiement-en-ligne.md l. 28 exclut' % (ident, chemin))
                break
    for t in a_montrer:
        t_ = n(t)
        for m in DEBUT_PLACE.finditer(t_):
            reste = t_[m.start():]
            if not any(reste.startswith(k) or k.startswith(reste.rstrip(' »')) for k in TEXTES_CONNUS):
                probs['B'].append('%s : texte de la place ou de la fin du lien qui n’est pas celui de sa règle : « %s »' % (ident, reste[:90]))


def mortes_de_la_ligne(li):
    """Citations mortes d'une ligne de bande : [(début, fin, texte cité)] (fichier absent du commit, ligne vide ou au-delà de la fin)."""
    out = []
    for m in CITATION.finditer(li):
        fic = m.group(1)
        if fic in ('questions.md', 'consignes-ecrans.md') or fic in EN_COURS_MD:
            continue
        lignes = regle(fic)
        nums = [int(x) for x in re.findall(r'\d+', m.group(2))]
        if not lignes or any(k > len(lignes) or not lignes[k - 1].strip() for k in nums):
            out.append((m.start(), m.end(), m.group(0)))
    return out
'''

rep("""

def ppl_vendu(s):""", CONSIGNES + """

def ppl_vendu(s):""")

# appel dans la boucle des entrées
rep("""    for t in app + req:
        if n(t).startswith('Chaque paiement réussi') or n(t).startswith('Aucune commission') or n(t).startswith("J'accepte que Stripe"):
            if n(t) not in TEXTES_CONNUS:
                probs['B'].append('%s : texte de la commission qui n’est pas celui de la règle : « %s »' % (ident, t[:80]))
    if not dessinee(lot, e):""", """    for t in app + req:
        if n(t).startswith('Chaque paiement réussi') or n(t).startswith('Aucune commission') or n(t).startswith("J'accepte que Stripe"):
            if n(t) not in TEXTES_CONNUS:
                probs['B'].append('%s : texte de la commission qui n’est pas celui de la règle : « %s »' % (ident, t[:80]))
    consignes_b(ident, c, e.get('who', ''), app + req + [x['texte'] for x in e.get('bande_doit_apparaitre', [])]
                + list(e.get('ligne_changee_proposee', [])) + list(cible or []), list(e.get('ce_qui_change', [])))
    if not dessinee(lot, e):""")

# citations mortes de la bande prévues (page pas encore dessinée)
rep("""        for x in e.get('bande_doit_apparaitre', []):
            if n(x['texte']) in bt:
                probs['B'].append('%s : « %s » est déjà dans la bande' % (ident, x['texte']))""",
    """        for x in e.get('bande_doit_apparaitre', []):
            if n(x['texte']) in bt:
                probs['B'].append('%s : « %s » est déjà dans la bande' % (ident, x['texte']))
        if not index:
            bdisp_n = [n(x['texte']) for x in e.get('bande_doit_disparaitre', [])]
            for li in lignes_bande(s):
                li_ = n(li)
                for debut, fin, cite in mortes_de_la_ligne(li_):
                    if not any(0 <= li_.find(t_) <= debut and li_.find(t_) + len(t_) >= fin for t_ in bdisp_n if t_):
                        probs['B'].append('%s : citation morte « %s » de la bande, que l’entrée ne remplace pas (bande_doit_disparaitre)'
                                          % (ident, cite))""")

# appel dans la boucle des écrans nouveaux
rep("""    for t in x.get('doit_apparaitre', []):
        if n(t).startswith('Chaque paiement réussi') or n(t).startswith('Aucune commission') or n(t).startswith("J'accepte que Stripe"):
            if n(t) not in TEXTES_CONNUS:
                probs['B'].append('%s : texte de la commission qui n’est pas celui de la règle : « %s »' % (ident, t[:80]))
    if c in vues or c in RETIRES:""", """    for t in x.get('doit_apparaitre', []):
        if n(t).startswith('Chaque paiement réussi') or n(t).startswith('Aucune commission') or n(t).startswith("J'accepte que Stripe"):
            if n(t) not in TEXTES_CONNUS:
                probs['B'].append('%s : texte de la commission qui n’est pas celui de la règle : « %s »' % (ident, t[:80]))
    consignes_b(ident, c, str(x.get('compte', '')), list(x.get('doit_apparaitre', [])) + [str(v_) for v_ in et.values()], [])
    if c in vues or c in RETIRES:""")

open(P, 'w', encoding='utf-8').write(s)
print('ok')
