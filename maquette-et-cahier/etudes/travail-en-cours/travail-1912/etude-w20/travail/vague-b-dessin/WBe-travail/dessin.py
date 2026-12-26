# Dessin du lot WBe (C1 à C19) : repart toujours de la copie « avant », écrit dans EC. Peut se relancer.
import json, os, re, shutil, sys
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
LOT = json.load(open(W + '/lots/WBe.json', encoding='utf-8'))
AV = W + '/travail/vague-b-dessin/avant/WBe/'
AVA = W + '/travail/vague-b-dessin/avant/WBa/images-module-24__'
os.makedirs(AV, exist_ok=True)


def lire(f):
    with open(f, encoding='utf-8', newline='') as h:
        return h.read()


def avant(c):
    d = AV + c.replace('/', '__')
    if not os.path.exists(d):
        shutil.copy2(EC + '/' + c, d)
    return lire(d)


def rep(s, a, b, n=1):
    k = s.count(a)
    assert k == n, (a[:120], k, n)
    return s.replace(a, b)


ASIDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
LI = re.compile(r'<li\b[^>]*>.*?</li>', re.S)


def sep(s):
    m = ASIDE.search(s)
    assert m
    return s[:m.start()], m.group(0), s[m.end():]


def plat(x):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x)).strip()


def li_de(bande, contient):
    l = [x for x in LI.findall(bande) if contient in plat(x)]
    assert len(l) == 1, (contient, len(l))
    return l[0]


def changer_li(bande, contient, nouveau):
    vieux = li_de(bande, contient)
    return rep(bande, vieux, '<li>%s</li>' % nouveau if nouveau else '')


def ajouter(bande, lignes):
    i = bande.rindex('</ul>')
    return bande[:i] + ''.join('<li><b>%s</b> · %s</li>' % (t, x) for t, x in lignes) + '\n' + bande[i:]


def changes(e, extra=()):
    l = [('Changé', x.split(' · ', 1)[1]) for x in e['ligne_changee_proposee']]
    return l + list(extra)


def sections(s):
    out = {}
    for m in re.finditer(r'<section\b[^>]*>.*?</section>', s, re.S):
        lab = re.search(r'aria-label="([^"]*)"', m.group(0)[:300])
        if lab:
            assert lab.group(1) not in out
            out[lab.group(1)] = m.group(0)
    return out


def wba(nom):
    return lire(AVA + nom + '.html'), lire(EC + '/images-module-24/' + nom + '.html')


def reprendre_bande(bande, nom):
    """Reprend les lignes de bande que WBa a récrites sur la page « Abonnement » de départ."""
    a, b = wba(nom)
    la, lb = LI.findall(sep(a)[1]), LI.findall(sep(b)[1])
    paires = {}
    for x, y in zip(la, lb):
        if plat(x) != plat(y):
            paires[plat(x)] = y
    for li in LI.findall(bande):
        if plat(li) in paires:
            bande = rep(bande, li, paires[plat(li)])
    return bande


def style_wba(s, nom):
    a, b = wba(nom)
    sa = re.findall(r'<style>.*?</style>', a, re.S)
    for st in re.findall(r'<style>.*?</style>', b, re.S):
        if st not in sa and st not in s:
            s = rep(s, '</head>', st + '\n</head>')
    return s


def rows(sec):
    return re.findall(r'<tr>\s*<td data-l="Ligne">.*?</tr>', sec, re.S)


SOUS = re.compile(r'<p class="p24-sous">(?:(?!</p>).)*?</p>', re.S)


def sous_formule(sec, debut='Formule Complète'):
    l = [x for x in SOUS.findall(sec) if plat(x).startswith(debut)]
    assert len(l) == 1, (debut, len(l))
    return l[0]


def prix(sec):
    m = re.findall(r'<div class="p24-prix">.*?</div>', sec, re.S)
    assert len(m) == 1
    return m[0]


BOUTON = 'Changer vos fonctions et vos options'


def abonnement_me(s):
    """Fond « Abonnement » de SAS Mobile Express : repris de la page dessinée par WBa."""
    a, b = wba('N24.1-abonnement-actif')
    A, B, S = sections(a), sections(b), sections(s)
    v = S['Votre abonnement']
    w = rep(v, sous_formule(v), sous_formule(B['Votre abonnement'], 'Forfait et huit'))
    w = rep(w, prix(w), prix(B['Votre abonnement']))
    if 'Changer votre formule et vos options' in w:
        w = rep(w, 'Changer votre formule et vos options', BOUTON)
    s = rep(s, v, w)
    v = S['Ce mois-ci']
    neuf = rows(B['Ce mois-ci'])
    fin = next(i for i, r in enumerate(neuf) if 'Plafond de 79' in r)
    anciennes = rows(v)
    assert 'Formule Complète' in anciennes[0]
    w = rep(v, anciennes[0], '\n'.join(neuf[:fin + 1]))
    for x, y, k in (('13 comptes, dont 3 compris', '13 comptes, dont 1 compris', 1), ('10 × 5,00 €', '12 × 5,00 €', 1),
                    ('50,00 €', '60,00 €', 1), ('245,00 €', '255,00 €', 1), ('42,70 €', '44,70 €', 1), ('287,70 €', '299,70 €', 1)):
        w = rep(w, x, y, k)
    s = rep(s, v, w)
    v = S['Prochaine facture']
    w = rep(rep(v, '308,12 €', '320,12 €'), '287,70 €', '299,70 €')
    s = rep(s, v, w)
    return s


def reprendre_sections(s, nom, noms):
    a, b = wba(nom)
    A, B, S = sections(a), sections(b), sections(s)
    for k in noms:
        assert re.sub(r'\s+', ' ', S[k]) == re.sub(r'\s+', ' ', A[k]), (nom, k)
        s = s.replace(S[k], B[k])
    return s


def sans_marques(s):
    """Ôte les marques de travail héritées (cadre et étiquette) : l'élément reste."""
    def classe(m):
        mots = [x for x in m.group(1).split() if not re.fullmatch(r'(ajout|correction)(-col|-ligne|--[\w-]+)?', x)]
        return ' class="%s"' % ' '.join(mots) if mots else ''

    def balise(m):
        t = m.group(0)
        if not re.search(r'class="[^"]*\b(ajout|correction)|data-etiquette', t):
            return t
        t = re.sub(r' class="([^"]*)"', classe, t)
        return re.sub(r' data-etiquette="[^"]*"', '', t)

    morceaux = re.split(r'(<(?:style|script)\b.*?</(?:style|script)>)', s, flags=re.S)
    return ''.join(x if i % 2 else re.sub(r'<[a-zA-Z][^>]*>', balise, x) for i, x in enumerate(morceaux))


def ecrire(c, s):
    with open(EC + '/' + c, 'w', encoding='utf-8', newline='') as h:
        h.write(s)


E = {e['id']: e for e in LOT['pages_a_corriger']}
for ident, e in E.items():
    if e['sorte'] == 'index':
        continue
    n = int(ident.split('-C')[1])
    c = e['chemin']
    s = avant(c)
    h, b, t = sep(s)
    plus = []
    if n in (1, 2):
        t = rep(t, 'l’établissement compris dans votre formule', 'l’établissement compris dans votre forfait')
    elif n in (3, 4, 5):
        t = rep(t, '245,28 €', '274,48 €')
        b = rep(b, 'abonnements.md l. 66', 'abonnements.md l. 74')
    elif n in (6, 8):
        t = rep(t, '100,80 €', '112,80 €')
    elif n == 7:
        k = t.count('dans votre formule')
        assert k == 1, k
        t = rep(t, 'dans votre formule', 'dans votre forfait')
        b = rep(b, 'Compris dans votre formule', 'Compris dans votre forfait')
        b = rep(b, li_de(b, 'Compris dans votre forfait'), li_de(b, 'Compris dans votre forfait').replace(
            'abonnements-formules.md l. 29 ; QM158', 'abonnements-formules.md l. 19, l. 29 ; QM158'))
    elif n == 9:
        t = rep(t, '235,20 €', '282,00 €')
    elif n == 16:
        t = rep(t, 'que comprend votre formule', 'que comprend votre forfait')
        b = rep(b, 'que comprend la formule (abonnements.md l. 34 ; abonnements-formules.md l. 33)',
                'que comprend le forfait (abonnements.md l. 34 ; abonnements-formules.md l. 19, l. 33)')
    elif n in (11, 12, 13, 14, 15):
        t = abonnement_me(t)
        h = style_wba(h, 'N24.1-abonnement-actif') if '</head>' in h else h
        b = reprendre_bande(b, 'N24.1-abonnement-actif')
    elif n == 10:
        h2 = style_wba(h, 'N24.1-abonnement-a-l-annee') if '</head>' in h else h
        h = h2
        t = reprendre_sections(t, 'N24.1-abonnement-a-l-annee', ['Votre abonnement', 'Votre année', 'Prochaine facture', 'Votre contrat'])
        m = re.search(r'<p class="p24-sous">Payé à l’année : votre abonnement prend fin.*?</p><p class="p24-sous">Vous pourrez annuler la résiliation jusqu’au 05/02/2028\.</p>', t, re.S)
        assert m
        fen = ('<p class="p24-sous">Payé à l’année : votre abonnement prend fin à la date que vous choisissez. Rien n’est remboursé ; '
               'd’ici là, tout reste ouvert, et votre export et votre départ se font quand vous voulez.</p>'
               '<label class="p24-radio p24-radio--on"><input checked="" name="m" type="radio"/> <span><b>À la fin de l’année payée, le 05/02/2028 au soir</b>'
               '<small>Proposée d’office.</small></span></label>'
               '<label class="p24-radio"><input name="m" type="radio"/> <span><b>Plus tôt, au jour de votre choix : 31/12/2027</b>'
               '<small>Aujourd’hui ou plus tard ; les jours qui restent ne sont pas remboursés.</small></span></label>'
               '<p class="p24-sous">Vous pourrez annuler la résiliation jusqu’à la date choisie.</p>')
        t = t[:m.start()] + fen + t[m.end():]
        b = reprendre_bande(b, 'N24.1-abonnement-a-l-annee')
        b = rep(b, 'abonnements-formules.md l. 60, l. 61', 'abonnements-formules.md l. 52, l. 48')
        b = changer_li(b, 'pas de choix de date', None)
        plus = [('Ajout', 'la date de fin se choisit : la fin de l’année payée, le 05/02/2028 au soir, proposée d’office, ou plus tôt, au jour '
                          'que choisit le propriétaire, aujourd’hui ou plus tard, sans remboursement des jours qui restent ; tout reste ouvert '
                          'jusque-là (abonnements.md l. 78 ; abonnements-formules.md l. 48).'),
                ('Ajout', 'le fond est la page « Abonnement » à l’année : le forfait et les fonctions, « Paiement par lien » nommé dans le forfait '
                          'avec sa bulle (abonnements-formules.md l. 19, l. 26).')]
    elif n in (17, 18, 19):
        t = reprendre_sections(t, 'N24.1-abonnement-resiliee',
                               ['Votre abonnement', 'Ce mois-ci', 'Moyen de paiement', 'Prochaine facture', 'Votre contrat'])
        h = style_wba(h, 'N24.1-abonnement-resiliee') if '</head>' in h else h
        b = reprendre_bande(b, 'N24.1-abonnement-resiliee')
        if n == 17:
            vieux = ('Votre abonnement reprend aujourd’hui dans la formule Complète, avec 1 compte en plus et 20 factures par mois, payé chaque '
                     'mois : il se compte dès ce jour. Vous pourrez ensuite changer votre formule et vos options.')
            neuf = ('Votre abonnement reprend aujourd’hui avec votre forfait et ces fonctions : TVA en temps réel, Charges, Chiffres clés, '
                    'Trésorerie, Stockage, Devis en ligne, Comptabilité et Votre comptable, avec 3 comptes en plus et 20 factures par mois, payé '
                    'chaque mois : il se compte dès ce jour. Vous pourrez ensuite utiliser « Changer vos fonctions et vos options ».')
            t = rep(t, vieux, neuf)
            b = changer_li(b, 'reprend aujourd’hui dans la formule',
                           '<b>Changé</b> · « %s » (abonnements.md l. 81).' % neuf.replace('« Changer vos fonctions et vos options »',
                                                                                         '“Changer vos fonctions et vos options”'))
    if n in (11, 12, 13, 14, 15):
        for li in LI.findall(b):
            if 'abonnements.md l. 87' in li:
                b = rep(b, li, li.replace('l. 53, l. 61', 'l. 53, l. 48').replace('abonnements.md l. 87', 'abonnements.md l. 78'))
    if n == 15:
        li = li_de(b, 'ne se montrent pas')
        b = rep(b, li, li.replace('Changer votre formule et vos options', BOUTON))
    h, t = sans_marques(h), sans_marques(t)
    if n in (7, 16):
        # filtres à 390 px : à la ligne, au lieu d'une rangée qui défile de côté (alerte « élément hors de l'écran », déjà là avant)
        h = rep(h, '</head>', '<style>@media (max-width:959px){.filtres{flex-wrap:wrap;overflow-x:visible;margin:0;padding:2px 0}.filtres__separateur{display:none}}</style>\n</head>')
    if n == 9:
        t = rep(t, ' p24-ligne-aj', '', 3) if t.count(' p24-ligne-aj') == 3 else t
        h = rep(h, '</head>', '<style>@media (max-width:640px){#journal-audit table,#journal-audit tbody{display:block;width:100%}#journal-audit thead{display:none}'
                '#journal-audit tbody tr{display:flex;flex-wrap:wrap;column-gap:10px;row-gap:2px;padding:10px 16px;border-bottom:1px solid var(--ln)}'
                '#journal-audit tbody td,#journal-audit tbody td:first-child,#journal-audit tbody td:last-child{display:block;padding:0;border:0}'
                '#journal-audit tbody td:nth-child(3){flex:0 0 100%}}</style>\n</head>')
    b = ajouter(b, changes(e, plus))
    ecrire(c, h + b + t)
    print(ident, 'ok')
