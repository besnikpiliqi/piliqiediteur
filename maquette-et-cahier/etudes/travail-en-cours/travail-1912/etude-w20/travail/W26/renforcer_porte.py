P_ = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-lot-w26a.py'
def un(a, b, n=1):
    s = open(P_, encoding='utf-8').read()
    assert s.count(a) == n, (a[:80], s.count(a))
    open(P_, 'w', encoding='utf-8').write(s.replace(a, b))

un("#  D. pages nouvelles (53) : présentes,", "#  D. pages nouvelles (56) : présentes,")
un("""#  E. fichiers interdits""", """#  A bis. comparaison indépendante d'onglets.py : page actuelle moins les onglets ajoutés et les lignes de bande = copie
#     « avant » moins ses lignes de bande ;
#  B bis. règle générale : toute ligne de bande qui parle d'un onglet et d'un des trois noms, hors « Changé · Barre des
#     onglets du dossier », ne le dit ni caché, retiré, absent, ni barré (exceptions nommées une à une) ;
#  C bis. cibles des liens : même compte ; un onglet n'ouvre ni fenêtre, ni état d'un autre cas, ni autre dossier
#     (autres exemples déclarés des 302 pages : avertissement) ;
#  D bis. fond de paie sans fenêtre, fenêtres de lecture (fond inchangé, « Fermer » seul), lignes du rôle ;
#  E. fichiers interdits""")

# ---------- A bis et B bis
un("""# ---------- C. liens des onglets
""", """# ---------- A bis. comparaison sans onglets.py
def sans_lignes_de_bande(h):
    def vide(m):
        return re.sub(r'<li\\b[^>]*>.*?</li>', '', m.group(0), flags=re.S)
    return re.sub(r'<aside\\b[^>]*\\bclass="annotation[^"]*"[^>]*>.*?</aside>', vide, h, flags=re.S)
BOUTON_TROIS = re.compile(r'<button\\b[^<>]*(?:<|>)?[^<>]*?class="(?:filtre|tab)\\b[^<>]*>(Paie et DSN|Juridique|Conseil et IS)</button>')
BOUTON_TROIS = re.compile(r'<button(?: aria-current="page")? class="(?:filtre|tab)[^"]*"(?: data-a="go" data-r=\\'[^\\']*\\')?>'
                          r'(Paie et DSN|Juridique|Conseil et IS)</button>')
for chemin in sorted(changees | set(lot['pages_bande_corrigee'])):
    av = os.path.join(O.AVANT, chemin)
    if not os.path.isfile(av):
        continue
    a, c = lire(av), lire(EC + chemin)
    deja = {m.group(1) for m in BOUTON_TROIS.finditer(a)}
    c2 = BOUTON_TROIS.sub(lambda m: m.group(0) if m.group(1) in deja else '', c)
    if sans_lignes_de_bande(c2) != sans_lignes_de_bande(a):
        if chemin in W26B:
            A('%s : autre changement que les onglets et la bande (page aussi corrigée par W26b)' % chemin)
        else:
            P('%s : autre changement que les onglets ajoutés et les lignes de bande (comparaison indépendante)' % chemin)
# ---------- B bis. règle générale des lignes de bande
TU = re.compile(r'«, cach|cach[ée]|masqu|retir|absent|ne montre|n’appara|n\\'appara|barré|ni «', re.I)
# lignes vraies, nommées une à une : (page, début de la ligne, raison)
VRAIES = [
    ('images-module-16/R16.1-synthese-tenue-hors-de-piliqi.html',
     'Ajout · Les onglets « Écritures » et « Comptes » entre « Banque » et « TVA »',
     'elle cite la ligne « Retiré » des onglets « Écritures » et « Comptes », pas des trois onglets'),
]
def lignes_generales(chemin, s):
    out = []
    for a in re.findall(r'<aside\\b[^>]*\\bclass="annotation[^"]*"[^>]*>(.*?)</aside>', s, re.S):
        for li in re.findall(r'<li\\b[^>]*>(.*?)</li>', a, re.S):
            t = sans_balises(li)
            if ('onglet' in t.lower() and any(n in t for n in O.TROIS)
                    and not t.startswith('Changé · Barre des onglets du dossier') and TU.search(t)
                    and not any(chemin == p and t.startswith(d) for p, d, _ in VRAIES)):
                out.append(t)
    return out
a_regarder = [d + '/' + f for d, f in B.pages() if not f.startswith('depart-') and d + '/' + f in ctx]
a_regarder += [e['dossier'] + '/' + e['page_nouvelle'] + '.html' for e in lot['ecrans']]
for chemin in a_regarder:
    if os.path.isfile(EC + chemin):
        for t in lignes_generales(chemin, lire(EC + chemin)):
            nb_fausses += 1
            P('%s : ligne de bande qui parle d’un onglet caché, retiré ou absent : %s' % (chemin, t[:200]))

# ---------- C. liens des onglets
""")

# ---------- C bis, avant la section D
un("""# ---------- D. pages nouvelles
""", """# ---------- C bis. cibles des liens
_vues = {}
def vue(chemin):
    \"\"\"(compte de l'en-tête, fenêtre ouverte, dossier du fil d'Ariane) d'une page.\"\"\"
    if chemin not in _vues:
        h = re.sub(r'<aside\\b[^>]*\\bclass="annotation.*?</aside>', '', lire(EC + chemin), flags=re.S)
        w = re.search(r'<span class="who-t"><b>(.*?)</b>', h)
        corps = re.sub(r'<style.*?</style>|<[^>]+>', ' ', h[h.find('<main'):])
        d = re.search(r'Dossier (\\d{4})', corps)
        _vues[chemin] = (w and sans_balises(w.group(1)), 'class="voile' in h, d and d.group(1))
    return _vues[chemin]
def fichier_cible(cible):
    p, n = cible.split(':', 1)
    f = 'images-module-%s/%s.html' % (p, n)
    return f if os.path.isfile(EC + f) else 'images-module-1d/images-module-%s-%s.html' % (p, n)
ETAT = re.compile(r'suspendu|lien-insuffisant|lien-termine')
nouv = {e['page_nouvelle']: e for e in lot['ecrans']}
chemins = {f[:-5]: d + '/' + f for d, f in reversed(list(B.pages()))}
autres_declares = collections.Counter()
try:
    liens_nouveaux = json.load(open(W + 'lots/W26a-liens.json'))
except (OSError, ValueError):
    liens_nouveaux = []
for nom_fic, liste in (('W26a-liens', liens_nouveaux), ('W26a-liens-pages-corrigees', liens)):
    for l in liste:
        if not isinstance(l, dict) or ':' not in str(l.get('cible')) or 'rang' in l or not trouve(l['cible']):
            continue
        e = nouv.get(l['page']) if nom_fic == 'W26a-liens' else None
        source = (e['dossier'] + '/' + e['page_nouvelle'] + '.html') if e else chemins.get(l['page'])
        if source is None or not os.path.isfile(EC + source):
            P('%s : page de départ %s introuvable' % (nom_fic, l['page'])); continue
        cible = fichier_cible(l['cible'])
        a, b = vue(source), vue(cible)
        lib = l['libelle']
        ici = '%s « %s » (%s) → %s' % (l['page'], lib, nom_fic, l['cible'])
        if a[0] != b[0]:
            P('%s : la cible est du compte %s, la page de %s' % (ici, b[0], a[0]))
        if lib not in O.ORDRE:
            continue
        if b[1]:
            P('%s : un onglet ouvre une page à fenêtre ouverte' % ici)
        m = ETAT.search(os.path.basename(cible))
        if m and not (m.group(0) in l['page'] or (e and cible == e['cadre']) or l.get('issue') == m.group(0)):
            P('%s : un onglet ouvre l’état d’un autre cas (%s)' % (ici, m.group(0)))
        if a[2] != b[2]:
            x = ctx.get(source)
            c = None
            if e is None and x is not None:
                _, _, info = O.plan_page(x, par_cle, depuis_avant=True)
                pers, roles, dos = info['cle']
                c = cellule.get((pers, roles, dos, lib))
            if c is not None and c['autre_exemple'] and c['cible'] == l['cible']:
                autres_declares[(c['compte'], c['dossier'], lib, l['cible'])] += 1
            else:
                P('%s : un onglet ouvre le dossier %s depuis le dossier %s' % (ici, b[2], a[2]))
for (pers, dos, lib, cible), n in sorted(autres_declares.items()):
    A('autre exemple déclaré : %s, %s « %s » → %s (%d liens)' % (pers, dos, lib, cible, n))

# ---------- D. pages nouvelles
""")

# ---------- D bis : lignes du rôle et nouvelles sortes
un("""    if not ri or (ric and sans_balises(ri.group(0)) != sans_balises(ric.group(0))):
        P('%s : ligne du rôle absente ou différente de celle du cadre' % n)""", """    ROLE_ICI = 'Votre rôle dans ce dossier : '
    attendu = {  # lignes du cadre mal écrites : la page nouvelle porte la ligne juste, exigée mot pour mot
        'R18.1-onglets-role-sans-acces-paie-0512-paul-r': 'Chef de mission fige les mois, valide les travaux d’inventaire et produit le FEC',
        'R18.1-onglets-role-sans-acces-juridique-0512-paul-r': 'Chef de mission fige les mois, valide les travaux d’inventaire et produit le FEC',
        'R18.1-onglets-role-sans-acces-paie-0633-ines-b': 'Collaboratrice comptable saisit, valide, extourne, lettre et affecte la banque',
        'R18.1-onglets-role-sans-acces-juridique-0633-ines-b': 'Collaboratrice comptable saisit, valide, extourne, lettre et affecte la banque',
    }.get(n)
    dit = lambda h: re.sub(r'\\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()
    if not ri or (attendu is None and ric and sans_balises(ri.group(0)) != sans_balises(ric.group(0))):
        P('%s : ligne du rôle absente ou différente de celle du cadre' % n)
    elif attendu is not None and dit(ri.group(0)) != ROLE_ICI + attendu:
        P('%s : ligne du rôle « %s », attendu « %s »' % (n, dit(ri.group(0)), ROLE_ICI + attendu))
    if ri:
        sp = [sans_balises(x) for x in re.findall(r'<span\\b[^>]*>(.*?)</span>', ri.group(0), re.S)]
        if any(not x for x in sp) or any(a and b.startswith(a) for a, b in zip(sp[1:], sp[2:])):
            P('%s : ligne du rôle avec un texte vide ou le rôle écrit deux fois' % n)""")

un("""    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):""", """    def corps_nu(h):
        \"\"\"Le corps d'une page sans bande, sans enveloppe de fenêtre ni fenêtre.\"\"\"
        h = h[h.index('<body'):]
        h = re.sub(r'<aside\\b[^>]*\\bclass="annotation.*?</aside>', '', h, flags=re.S)
        ns = []
        p = B.P(h); p.feed(h)
        for x in p.nodes:
            cl = B.classes(x)
            if x['tag'] == 'div' and ('pile-m__voile' in cl or cl[:1] == ['voile']):
                ns.append((x['start'], x['end'], None))
        ext = []
        for a_, z_, _ in sorted(ns):
            if not ext or a_ >= ext[-1][1]:
                ext.append((a_, z_))
        for a_, z_ in reversed(ext):
            h = h[:a_] + h[z_:]
        return h.replace('<div class="pile-m"><div class="pile-m__page">', '').replace('</div></div></body>', '</body>') \\
            if '<div class="pile-m">' in h else h
    if so in ('contenu', 'apercu') and cadre:
        nu, fond = corps_nu(s), corps_nu(cadre)
        if so == 'apercu':
            sans = lambda z: re.sub(r'</div>|\\s', '', z)
            if sans(nu) != sans(fond): P('%s : le fond de la fenêtre n’est pas la page de départ telle quelle' % n)
            v = [x for x in (lambda p: (p.feed(s), p.nodes)[1])(B.P(s)) if x['tag'] == 'div' and 'pile-m__voile' in B.classes(x)]
            if len(v) != 1 or s.count('class="voile') != 1:
                P('%s : une fenêtre de lecture, et une seule, est attendue' % n)
            else:
                vh = s[v[0]['start']:v[0]['end']]
                gestes = [sans_balises(m.group(3)) or (re.search(r'aria-label="([^"]*)"', m.group(2)) or [0, ''])[1]
                          for m in re.finditer(r'<(button|a)\\b([^>]*)>(.*?)</\\1>', vh, re.S)]
                if gestes != ['Fermer', 'Fermer']: P('%s : gestes de la fenêtre %s (attendu la croix et « Fermer »)' % (n, gestes))
                if re.search(r'<(input|select|textarea)\\b', vh): P('%s : champ dans une fenêtre de lecture' % n)
        else:
            if nu != fond: P('%s : la page n’est pas le cadre sans sa fenêtre' % n)
            if 'class="voile' in hors: P('%s : une fenêtre reste ouverte' % n)
            if 'Ce dossier n’a pas de signataire' not in tm: P('%s : « Ce dossier n’a pas de signataire » absent' % n)
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):""")
