import re, json, os

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
D14 = EC + 'images-module-14/'
D17 = EC + 'images-module-17/'
NB = '\u202f'

AM = re.compile(r'([-−]?)(\d{1,3}(?:[\u202f\u00a0 ]\d{3})*|\d+),(\d\d)')


def rd(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)


def once(s, old, new, what=''):
    n = s.count(old)
    if n != 1:
        raise SystemExit('REMPLACEMENT %s : %d occurrence(s) de %r' % (what, n, old[:120]))
    return s.replace(old, new)


def sub1(s, pat, repl, what='', flags=re.S):
    ms = list(re.finditer(pat, s, flags))
    if len(ms) != 1:
        raise SystemExit('REGEX %s : %d correspondance(s) pour %r' % (what, len(ms), pat[:120]))
    m = ms[0]
    r = repl(m) if callable(repl) else repl
    return s[:m.start()] + r + s[m.end():]


def cents(txt):
    m = AM.search(txt)
    if not m:
        raise SystemExit('montant illisible : %r' % txt)
    v = int(re.sub(r'[\u202f\u00a0 ]', '', m.group(2))) * 100 + int(m.group(3))
    return -v if m.group(1) else v


def fmt(c, neg_char='−'):
    sign = neg_char if c < 0 else ''
    c = abs(c)
    ent = '{:,}'.format(c // 100).replace(',', NB)
    return '%s%s,%02d' % (sign, ent, c % 100)


def bump(txt, delta):
    """Ajoute delta (centimes) au premier montant de txt, en gardant ce qui l'entoure."""
    m = AM.search(txt)
    if not m:
        raise SystemExit('pas de montant dans %r' % txt)
    v = cents(m.group(0)) + delta
    return txt[:m.start()] + fmt(v) + txt[m.end():]


def eur(c):
    return fmt(c) + ' €'


def ent_html(c):
    return eur(c)


def bandeau_ok(titre, texte):
    return ('<div class="co ok" role="status"><svg aria-hidden="true" class="i" height="20" viewBox="0 0 24 24" width="20" fill="none" '
            'stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5"><circle cx="12" cy="12" r="9"/>'
            '<path d="m8.5 12.5 2.5 2.5 4.5-5" stroke-width="2"/></svg><div class="cot"><b>%s</b><p>%s</p></div></div>' % (titre, texte))


def set_title(d, titre):
    d = sub1(d, r'<title>.*?</title>', '<title>%s · PILIQI</title>' % titre, 'title')
    d = sub1(d, r'<meta name="description" content="[^"]*">', '<meta name="description" content="PILIQI · maquette · %s">' % titre, 'meta')
    return d


def set_annotation(d, lis):
    return sub1(d, r'(<aside class="annotation"[^>]*>.*?<ul class="annotation__liste">)(.*?)(</ul>)',
                lambda m: m.group(1) + ''.join('<li>%s</li>' % x for x in lis) + m.group(3), 'annotation')


def nouvel(titre, texte):
    return '<b class="marque marque--nouveau">Nouvel écran</b> · %s : %s' % (titre, texte)


def ajout(texte):
    return '<b>Ajout</b> · %s' % texte


def strip_etiquettes(d):
    n = len(re.findall(r'data-etiquette="[^"]*"', d))
    return re.sub(r' data-etiquette="[^"]*"', '', d), n


def add_style(d, css):
    return once(d, '</head>', '<style>%s</style></head>' % css, 'style')


def insert_voile(d, html, classe='voile voile--centre voile--maquette'):
    fin = '</main></div></div></body></html>'
    if not d.endswith(fin):
        raise SystemExit('fin de page inattendue : %r' % d[-80:])
    return d[:-len('</div></body></html>')] + '<div class="%s">%s</div></div></body></html>' % (classe, html)


CSS_SOMBRE = ('.fi-file input[type=file]{display:none}'
              '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .fi-file{background:rgba(255,255,255,.03)}'
              ':root:not([data-theme="light"]) .fi-desc{color:var(--g300)}'
              ':root:not([data-theme="light"]) .fi-in.dis,:root:not([data-theme="light"]) .fi-in.dis input{background:rgba(255,255,255,.04);color:var(--g300)}}'
              ':root[data-theme="dark"] .fi-in.dis,:root[data-theme="dark"] .fi-in.dis input{background:rgba(255,255,255,.04);color:var(--g300)}'
              ':root[data-theme="dark"] .fi-file{background:rgba(255,255,255,.03)}:root[data-theme="dark"] .fi-desc{color:var(--g300)}')

CSS_MAQUETTE = CSS_SOMBRE + ('.voile--maquette{align-items:flex-start;padding-top:72px;padding-bottom:48px}'
                '.voile--maquette .mod{position:relative;margin:0 auto;max-width:100%}'
                '.voile--maquette .mod .mb{max-height:none;overflow:visible}')


def css_w20():
    s = rd(D17 + 'N17.12-apercu-piece-charge.html')
    for b in re.findall(r'<style[^>]*>(.*?)</style>', s, flags=re.S):
        i = b.find('.w20-lec{')
        if i >= 0:
            return b[i:]
    raise SystemExit('css w20 introuvable')


# ---------------------------------------------------------------- grille, liste, totaux, TVA

def grille_types(d):
    return re.findall(r'<tr data-type-de-charge="([^"]+)"><td class="tl">([^<]*)</td>', d)


def case_html(d, dossier, ty, nomtype, ym, mois_txt, etat):
    """clone d'une case existante de cet état dans la page"""
    ref = re.search(r'<button type="button" class="piliqi-charges__case piliqi-charges__case--%s"[^>]*data-case="%s">[^<]*</button>' % (etat, etat), d)
    if not ref:
        raise SystemExit('pas de case %s de référence' % etat)
    h = ref.group(0)
    h = re.sub(r'data-ty="[^"]*"', 'data-ty="%s"' % ty, h)
    h = re.sub(r'data-ym="[^"]*"', 'data-ym="%s"' % ym, h)
    lib = 'Validée' if etat == 'validee' else 'À valider'
    h = re.sub(r'aria-label="[^"]*"', 'aria-label="%s, %s : %s"' % (nomtype, mois_txt, lib), h)
    return h


def vider_case(d, ty, ym, nomtype, mois_txt):
    """une case ✓ ou ! devient la case vide « · »"""
    pat = r'<button type="button" class="piliqi-charges__case piliqi-charges__case--(?:a_valider|validee)"[^>]*data-ty="%s" data-ym="%s"[^>]*>[^<]*</button>' % (ty, ym)
    ref = re.search(r'<button type="button" class="piliqi-charges__rien piliqi-charges__rien--ajout"[^>]*>·</button>', d).group(0)
    dossier = re.search(r'data-d="(\d+)"', ref).group(1)
    nl = nomtype[0].lower() + nomtype[1:]
    h = ('<button type="button" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="%s" data-m="cab" data-ty="%s" data-ym="%s" '
         'title="Rien de saisi : ajouter une charge %s, %s" aria-label="%s, %s : rien de saisi, ajouter une charge">·</button>'
         % (dossier, ty, ym, nl, mois_txt, nomtype, mois_txt))
    return sub1(d, pat, h, 'vider case')


def remplir_case(d, ty, ym, nomtype, mois_txt, etat):
    pat = r'<button type="button" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="(\d+)" data-m="cab" data-ty="%s" data-ym="%s"[^>]*>·</button>' % (ty, ym)
    m = re.search(pat, d)
    if not m:
        raise SystemExit('case vide %s %s introuvable' % (ty, ym))
    return sub1(d, pat, case_html(d, m.group(1), ty, nomtype, ym, mois_txt, etat), 'remplir case')


def lignes_liste(d):
    i = d.find('<tbody>', d.find('id="liste-des-charges"'))
    j = d.find('</tbody>', i)
    return i, j, re.findall(r'<tr class="chx-r" data-charge="[^"]+">.*?</tr>', d[i:j], flags=re.S)


def inserer_ligne(d, row, ty_nom):
    order = [n for _, n in grille_types(d)]
    i, j, rows = lignes_liste(d)
    idx = order.index(ty_nom)
    for r in rows:
        t = re.search(r'<b>([^<]*)</b><small>Pièce du', r).group(1)
        if order.index(t) > idx:
            k = d.find(r, i)
            return d[:k] + row + d[k:]
    return d[:j] + row + d[j:]


def retirer_ligne(d, cid):
    m = re.search(r'<tr class="chx-r" data-charge="%s">.*?</tr>' % cid, d, flags=re.S)
    if not m:
        raise SystemExit('ligne %s introuvable' % cid)
    return d[:m.start()] + d[m.end():]


def cloner_ligne(d, ref_id, new):
    m = re.search(r'<tr class="chx-r" data-charge="%s">.*?</tr>' % ref_id, d, flags=re.S)
    r = m.group(0)
    nid = new['id']
    r = r.replace('data-charge="%s"' % ref_id, 'data-charge="%s"' % nid)
    r = r.replace('data-id="%s"' % ref_id, 'data-id="%s"' % nid)
    r = r.replace('data-k="p:%s"' % ref_id, 'data-k="p:%s"' % nid)
    r = re.sub(r'data-k="e:%s:[a-z_]+"' % ref_id, 'data-k="e:%s:%s"' % (nid, new['ty']), r)
    r = sub1(r, r'<b>[^<]*</b><small>Pièce du [^<]*</small>', '<b>%s</b><small>Pièce du %s</small>' % (new['nom'], new['date']), 'type/date', flags=re.S)
    r = sub1(r, r'(<td class="chx-four" data-l="Fournisseur et n°">).*?(</td>)',
             lambda m: '%s<b>%s</b><small>N° %s</small><small>Saisie du comptable</small>%s' % (m.group(1), new['four'], new['num'], m.group(2)), 'fournisseur')
    if 'etab' in new:
        r = sub1(r, r'(<td class="chx-d" data-l="Établissement">)[^<]*(</td>)', lambda m: m.group(1) + new['etab'] + m.group(2), 'etab')
    r = sub1(r, r'(<td class="r chx-ttc" data-l="TTC"><b>)[^<]*(</b></td>)', lambda m: m.group(1) + eur(new['ttc']) + m.group(2), 'ttc')
    r = sub1(r, r'(<td class="r chx-d" data-l="TVA déductible">)[^<]*(</td>)', lambda m: m.group(1) + eur(new['ded']) + m.group(2), 'ded')
    if 'piece' in new:
        r = re.sub(r'Voir la pièce : [^"]*"', 'Voir la pièce : %s"' % new['piece'], r)
    return r


def pied_du_mois(d, dttc, dded):
    return sub1(d, r'(<td class="r" data-l="TTC">)([^<]*)(</td><td class="r" data-l="TVA déductible">)([^<]*)(</td>)',
                lambda m: m.group(1) + bump(m.group(2), dttc) + m.group(3) + bump(m.group(4), dded) + m.group(5), 'tfoot')


def tuile_an(d, cle, dv=0, dn=0, texte_n=None):
    """tuiles de l'année : montant (dv centimes) et nombre dans le sous-titre"""
    def f(m):
        v = bump(m.group(2), dv) if dv else m.group(2)
        s = m.group(4)
        if dn:
            s = re.sub(r'(\d+)( charges? validées?)', lambda x: str(int(x.group(1)) + dn) + x.group(2), s)
        return m.group(1) + v + m.group(3) + s + m.group(5)
    return sub1(d, r'(data-total="%s"><dt>[^<]*</dt><dd class="v[^"]*">)([^<]*)(</dd><dd class="s">)([^<]*)(</dd>)' % cle, f, 'tuile ' + cle)


def tuile_compte(d, cle, delta):
    return sub1(d, r'(data-total="%s"><dt>[^<]*</dt><dd class="v[^"]*">)(\d+)(</dd>)' % cle,
                lambda m: m.group(1) + str(int(m.group(2)) + delta) + m.group(3), 'compteur ' + cle)


def tva_mois(d, d_reel, d_est, nb_a_valider=0, ded_dans_sous_titre=False, a_valider_texte=None):
    """d_reel : variation de TVA déductible des charges validées ; d_est : variation de TVA déductible de l'estimation (charges à valider comprises)."""
    i = d.find('La TVA du mois</h3>')
    if i < 0:
        raise SystemExit('pas de section TVA du mois')
    head, S = d[:i], d[i:]
    # tuile TVA déductible (réelle)
    def f_ded(m):
        v = bump(m.group(2), d_reel)
        s = m.group(4)
        if 'charges validées' in s and AM.search(s.split('charges validées')[1]):
            a, b = s.split('charges validées')
            s = a + 'charges validées' + bump(b, d_reel)
        return m.group(1) + v + m.group(3) + s + m.group(5)
    S = sub1(S, r'(<dt>TVA déductible</dt><dd class="v">)([^<]*)(</dd><dd class="s">)([^<]*)(</dd>)', f_ded, 'tuile ded')
    S = sub1(S, r'(<dt>TVA du mois \(réelle\)</dt><dd class="v">)([^<]*)(</dd>)',
             lambda m: m.group(1) + bump(m.group(2), -d_reel) + m.group(3), 'tuile reelle')
    def f_est(m):
        s = m.group(4)
        if a_valider_texte:
            s = a_valider_texte(s)
        return m.group(1) + bump(m.group(2), -d_est) + m.group(3) + s + m.group(5)
    S = sub1(S, r'(<dt>TVA du mois \(estimation\)</dt><dd class="v">)([^<]*)(</dd><dd class="s">)([^<]*)(</dd>)', f_est, 'tuile est')
    # tableau
    def ligne(S, cle, dd):
        if dd == 0 or 'data-ligne-du-report="%s"' % cle not in S:
            return S
        def f(m):
            cells = re.findall(r'(<td class="piliqi-credit__montant" data-l="[^"]*">)([^<]*)(</td>)', m.group(0))
            coll, ded, per, cred, pay, rep = [cents(c[1]) for c in cells]
            ded += dd
            per = coll - ded
            net = per - cred
            pay = max(0, net)
            rep = max(0, -net)
            vals = [coll, ded, per, cred, pay, rep]
            out = m.group(0)
            for c, v in zip(cells, vals):
                out = out.replace(c[0] + c[1] + c[2], c[0] + eur(v) + c[2], 1)
            return out
        return sub1(S, r'<tr data-ligne-du-report="%s">.*?</tr>' % cle, f, 'ligne ' + cle)
    S = ligne(S, 'reelle', d_reel)
    S = ligne(S, 'estimee', d_est)
    # phrase de calcul (ligne de la TVA réelle)
    m = re.search(r'<p class="pc-calc">TVA du (trimestre|mois) ([^€]*)€ − crédit reporté ([^€]*)€( = ([^€]*)€ à payer| \(non déclaré\))\.', S)
    if m and d_reel:
        per = cents(m.group(2).strip()) - d_reel
        cred = cents(m.group(3).strip())
        s = 'TVA du %s %s − crédit reporté %s' % (m.group(1), eur(per), eur(cred))
        if m.group(5) is not None:
            s += ' = %s à payer' % eur(max(0, per - cred))
        else:
            s += ' (non déclaré)'
        S = S[:m.start()] + '<p class="pc-calc">' + s + '.' + S[m.end():]
    return head + S
