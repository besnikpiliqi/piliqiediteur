import sys, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24d')
from lib24 import *

G = open(T + 'gabarit-a-preparer.html', encoding='utf-8').read()
ICO = json.load(open(T + 'icones.json'))
gi = G.index('<div class="pc-credit-haut">')
DARK = G[fin_tete(G):gi]                      # style sombre repris tel quel
gq = G.rindex('</div></main>')
GC = G[gi:gq]
CREDIT_HAUT = GC[:GC.index('<div class="ph2">')]
PH2 = GC[GC.index('<div class="ph2">'):GC.index('<div class="tiles">')]
GRID = GC[GC.index('<div class="grid g2w">'):GC.index('<div id="credit-de-tva">')].replace('<div class="tw">', '<div class="tw defile">')
CREDIT_CARD = GC[GC.index('<div id="credit-de-tva">'):GC.index('<section class="card "><div class="ch"><h3>Déclarations de TVA 2027')]
BULLE = re.search(r'<details class="bulle-i">.*?</details>', PH2, re.S).group(0)
OKSVG = re.search(r'<span class="sti ok">(<svg.*?</svg>)</span>', GC, re.S).group(1)
CLOCK = ICO['clock14']
EXTRA = ('<style>.tile.info .tv{color:var(--info)}.sti.info{background:var(--info-s);color:var(--info)}.sti.neutre{background:var(--sf3);color:var(--tx3)}'
         '.steps li.rej .sn{background:var(--bad-s);border-color:var(--bad);color:var(--bad);box-shadow:0 0 0 4px var(--bad-s)}'
         '.steps li.rej .sl{color:var(--bad);font-weight:600}.steps .sl small{display:block;margin-top:2px;font-weight:400}'
         '.steps li .sl{max-width:170px}.steps + .stepnote{margin:-6px 0 14px}'
         '.cot .coq{margin:3px 0 0;color:var(--tx2)}'
         '@media (max-width:640px){.steps{flex-direction:column;align-items:stretch;overflow:visible;margin:8px 0 12px}'
         '.steps li{flex-direction:row;align-items:flex-start;text-align:left;gap:10px;padding:6px 0}.steps li + li::before{display:none}'
         '.steps li:not(.cur) .sl{position:static;width:auto;height:auto;overflow:visible;clip-path:none;white-space:normal}.steps li .sl{max-width:none}'
         '.steps .sn{flex:none}}</style>')

def eurn(s): return s
def svgsz(svg, n):
    return re.sub(r'width="\d+" height="\d+"', 'width="%d" height="%d"' % (n, n), svg, count=1)

def strip(s): return re.sub(r'<[^>]+>', '', s)

def tiles_from(old):
    out = []
    for m in re.finditer(r'<div class="chiffre"><span class="chiffre__icone(?: chiffre__icone--(\w+))?">.*?</span><div class="chiffre__texte"><span class="chiffre__libelle">(.*?)</span><span class="chiffre__valeur">(.*?)</span>(?:<span class="chiffre__detail">(.*?)</span>)?</div></div>', old, re.S):
        out.append(m.groups())
    assert len(out) == 4, len(out)
    return out
def tiles_html(tl):
    cmap = {'attention': 'warn', 'info': 'info', 'danger': 'bad', 'ok': 'ok', None: ''}
    h = '<div class="tiles">'
    for ic, lab, val, det in tl:
        h += '<div class="tile %s"><div class="tl">%s</div>%s%s</div>' % (cmap[ic], lab, ('<div class="tv">%s</div>' % val) if val else '', ('<div class="ts">%s</div>' % det) if det else '')
    return h + '</div>'

def steps_from(old):
    out = []
    for m in re.finditer(r'<li class="([^"]*)"><span class="n17">(\d)</span><b>(.*?)</b>(?:<small>(.*?)</small>)?</li>', old):
        out.append(m.groups())
    assert len(out) == 6
    return out
def steps_html(st, cur, rej=None):
    """cur : numéro (1 à 6) de l'étape en cours, 7 = tout fait ; rej : numéro de l'étape rejetée"""
    h = '<ol class="steps">'; note = ''
    for k, (cl, n, lab, small) in enumerate(st, 1):
        if rej:
            c = 'done' if k < rej else ('rej' if k == rej else '')
        else:
            c = 'done' if k < cur else ('cur' if k == cur else '')
        sn = (ICO['check12'] + '<span class="sr">%d</span>' % k) if c == 'done' else str(k)
        sm = ''
        if small:
            if ' · ' in small and k in (5,) and 'partenaire EDI' in small:
                a, b = small.split(' · ', 1)
                small = a; note = b
            sm = '<small class="blk muted">%s</small>' % small
        h += '<li class="%s"><span class="sn">%s</span><span class="sl">%s%s</span></li>' % (c, sn, lab, sm)
    h += '</ol>'
    if note: h += '<p class="muted small stepnote">%s</p>' % note
    return h

def callout(kind, body_html, action=''):
    ic = {'warn': ICO['warn20'], 'bad': ICO['warn20'], 'ok': ICO['check20'], 'info': ICO['info20'], '': ICO['info20']}[kind]
    return '<div class="co %s">%s<div class="cot">%s%s</div></div>' % (kind, ic, body_html, ('<div class="coa">%s</div>' % action) if action else '')

def notes_and_gestes(seg):
    """seg : tout ce qui suit </ol> jusqu'à la fin de la première carte (hors </section>)"""
    html = ''; acts = ''; pos = 0
    kmap = {'dan': 'bad', 'ok': 'ok', 'inf': 'info', 'att': 'warn', None: ''}
    seg = seg.strip()
    while seg:
        m = re.match(r'<p class="note17(?: note17--(\w+))?">(.*?)</p>', seg, re.S)
        if m:
            txt = re.sub(r' \((?:[\w-]+\.md l\. \d+)\)', '', m.group(2)); k = kmap[m.group(1)]
            if k and '<b>' not in txt: body = '<p class="coq">%s</p>' % txt
            else: body = '<p class="coq">%s</p>' % txt
            html += callout(k, body); seg = seg[m.end():]; continue
        m = re.match(r'<div class="note17 note17--(\w+)">(.*?)(?:<div class="barre17"><a class="bouton bouton--secondaire" href="#">(<svg.*?</svg>)(.*?)</a></div>)?</div>', seg, re.S)
        if m:
            txt = m.group(2); k = kmap[m.group(1)]
            # le premier <b>…</b> reste le titre
            mb = re.match(r'<b>(.*?)</b>(.*)', txt, re.S)
            body = ('<b>%s</b><p class="coq">%s</p>' % (mb.group(1), mb.group(2).strip())) if mb else '<p class="coq">%s</p>' % txt
            act = ''
            if m.group(4): act = '<button type="button" class="b q s">%s</button>' % m.group(4)
            html += callout(k, body, act); seg = seg[m.end():]; continue
        m = re.match(r'<div class="gestes13">(.*?)</div>', seg, re.S)
        if m:
            for a in re.finditer(r'<a class="bouton bouton--(principal|secondaire)" href="#">(<svg.*?</svg>)(.*?)</a>|<span class="geste-refuse13">(<svg.*?</svg>)(.*?)</span>', m.group(1), re.S):
                if a.group(1):
                    cl = 'p' if a.group(1) == 'principal' else 'q'
                    acts += '@@BTN|%s|%s|%s@@' % (cl, svgsz(a.group(2), 16), a.group(3))
                else:
                    acts += '<span class="geste-refuse13">%s%s</span>' % (a.group(4), a.group(5))
            seg = seg[m.end():]; continue
        raise AssertionError('segment non reconnu : ' + seg[:200])
    return html, acts

DATAA = {'Valider et envoyer au client': 'tvasend', 'Recalculer': 'tvarecalc', 'Télétransmettre': 'tvaedi', 'Préparer la déclaration': 'tvaprep'}
def acts_html(acts, d):
    def rep(m):
        cl, svg, txt = m.group(1), m.group(2), m.group(3)
        a = DATAA.get(txt.strip())
        return '<button type="button" class="b %s"%s>%s%s</button>' % (cl, (' data-a="%s" data-d="%s"' % (a, d)) if a else '', svg, txt)
    return '<div class="acts">' + re.sub(r'@@BTN\|(\w)\|(.*?)\|(.*?)@@', rep, acts, flags=re.S) + '</div>'

def annee_rows(old):
    i = old.index('Déclarations de TVA 2027')
    rows = []
    for m in re.finditer(r'<div class="tab13__ligne" role="row">(.*?)</div></div>(?=<div class="tab13__ligne"|</div>)', old[i:], re.S):
        r = m.group(1)
        per = re.search(r'<b style="font-weight:600">(.*?)</b><span class="petit13">(.*?)</span>', r, re.S).groups()
        mon = re.findall(r'<span class="monnaie14">(.*?)</span>', r)
        et = re.search(r'class="pastille pastille--(\w+)"><span class="pastille__point"></span>(.*?)</span>', r).groups()
        assert len(mon) == 4, r[:300]
        rows.append((per, mon, et))
    return rows
def annee_card(old):
    def etat(cl, lab):
        m = {'ok': ('ok', OKSVG), 'info': ('info', ICO['info14']), 'attention': ('warn', CLOCK), 'danger': ('bad', ICO['warn14']), 'neutre': ('neutre', ICO['info14'])}[cl]
        return '<td class="" data-l="État"><span style="display:inline-flex;align-items:center;gap:6px"><span class="sti %s">%s</span><span>%s</span></span></td>' % (m[0], m[1], lab)
    rows = ''
    for (per, sub), mon, (cl, lab) in annee_rows(old):
        rows += ('<tr class=""><td class="" data-l="Période">%s<small class="blk muted">%s</small></td><td class="num" data-l="Ventes HT">%s</td><td class="num" data-l="Collectée">%s</td>'
                 '<td class="num" data-l="Déductible">%s</td><td class="num" data-l="Payée ou crédit">%s</td>%s</tr>' % ((per, sub) + tuple(mon) + (etat(cl, lab),)))
    return ('<section class="card "><div class="ch"><h3>Déclarations de TVA 2027</h3></div><div class="tw compact defile"><table class="t"><thead><tr><th class="">Période</th><th class="num">Ventes HT</th>'
            '<th class="num">Collectée</th><th class="num">Déductible</th><th class="num">Payée ou crédit</th><th class="">État</th></tr></thead><tbody>' + rows + '</tbody></table></div></section>')

def historique_card(old):
    i = old.index('Historique des dépôts de la période')
    j = old.index('</section>', i)
    seg = old[i:j]
    rows = ''
    for m in re.finditer(r'<div class="ligne17"><span>(.*?)<small>(.*?)</small></span><span class="ligne17__droite"><span class="pastille pastille--(\w+)"><span class="pastille__point"></span>(.*?)</span></span></div>', seg, re.S):
        t, s, cl, lab = m.groups()
        chip = {'ok': 'ok', 'neutre': '', 'attention': 'warn', 'info': 'info', 'danger': 'bad'}[cl]
        rows += '<li><span>%s<small class="blk muted">%s</small></span><b><span class="chip %s">%s</span></b></li>' % (t, s, chip, lab)
    foot = ''
    m = re.search(r'<p class="petit13">(.*?)</p>', seg)
    if m: foot = '<p class="muted small">%s</p>' % m.group(1)
    return '<section class="card "><div class="ch"><h3>Historique des dépôts de la période</h3></div><ul class="kv">' + rows + '</ul>' + foot + '</section>'

def sub_ligne32(grid, old):
    m = re.search(r'<b style="font-weight:600">Total à payer</b><span class="petit13">(.*?)</span>', old)
    nouv = m.group(1)
    return sub(grid, 'Payé par le télérèglement joint à la déclaration, sur le compte que J. Morel choisira dans son accord.', nouv)

BANDE0 = '<li><b>Corrigé le 21/12/2026</b> · même écran que la page de la société, celui de la maquette unique, avec tout ce que l’écran modernisé y avait ajouté ; seuls les gestes suivent les droits du rôle (declaration-de-tva.md l. 22).</li>'

def finaliser(c):
    c = c.replace('\u202f', ' ').replace('\xa0', '&nbsp;')
    c = re.sub(r'(\d) (\d{3})(?!\d)', lambda m: m.group(1) + TH + m.group(2), c)
    c = c.replace('&nbsp;€', '\xa0€')
    c = re.sub(r'(\d) €', lambda m: m.group(1) + '\xa0€', c)
    return c

PREPAREE = {'R17.1-tva-preparee', 'R17.1-tva-collaboratrice-prepare-sans-valider', 'R17.1-tva-sans-chef-de-mission', 'R17.1-tva-sans-signataire'}
CUR = {'R17.1-tva-preparee': 2, 'R17.1-tva-collaboratrice-prepare-sans-valider': 2, 'R17.1-tva-sans-chef-de-mission': 2, 'R17.1-tva-sans-signataire': 2,
       'R17.1-tva-envoyee-pour-accord': 3, 'R17.1-tva-relance-envoyee': 3, 'R17.1-tva-accord-donne': 4, 'R17.1-tva-lettre-de-mission-non-signee': 4,
       'R17.1-tva-teletransmise': 7, 'R17.1-tva-remplace-un-depot': 7}

def construire(n, av):
    ft = fin_tete(av); q = av.rindex('</div></main>')
    tete, old, queue = av[:ft], av[ft:q], av[q:]
    d = re.search(r'Dossier (\d{4})', tete).group(1)
    rect = 'rectificative' in n
    seg = old[old.index('</ol>') + 5: old.index('</section>')] if not rect else None
    if not rect:
        tl = tiles_from(old); st = steps_from(old)
        rej = 5 if n in ('R17.1-tva-rejetee', 'R17.1-tva-rejetee-apres-l-echeance') else None
        notes, acts = notes_and_gestes(seg)
        h = CREDIT_HAUT + PH2 + tiles_html(tl) + steps_html(st, CUR.get(n, 0), rej)
        if n in PREPAREE:
            h += callout('warn', '<b>5&nbsp;charges de la période sont à valider.</b><p class="coq">Leur TVA n’entre dans la déclaration qu’une fois validées.</p>')
        h += notes + acts_html(acts, d)
        grid = sub_ligne32(GRID, old)
        dprep = re.search(r'Le (\d\d/\d\d/\d{4})', st[1][3] or '')
        if dprep:
            grid = sub(grid, 'enregistrées</h3></div>', 'enregistrées</h3></div><p class="muted small" style="margin:-6px 0 10px">Montants figés à la préparation, le %s.</p>' % dprep.group(1))
        h += grid
        if n in ('R17.1-tva-remplace-un-depot',): h += historique_card(old)
        h += CREDIT_CARD + annee_card(old)
    else:
        h = rectificative(n, old, d)
    c = finaliser(h)
    return tete, c, queue, d

def ligne17(old, sect_title):
    i = old.index('<section class="carte">'); j = old.index('</section>', i)
    seg = old[i:j]
    rows = []
    for m in re.finditer(r'<div class="ligne17"><span>(.*?)<small>(.*?)</small></span><span class="ligne17__droite">(?:<span class="pastille pastille--(\w+)"><span class="pastille__point"></span>(.*?)</span>|<b>(.*?)</b>)</span></div>', seg, re.S):
        rows.append(m.groups())
    return seg, rows

def rectificative(n, old, d):
    old = old.replace('\u202f', ' ').replace('\xa0', ' ')
    seg, rows = ligne17(old, 'Rectificative de ')
    titre = re.search(r'<h2 class="carte__titre"><svg.*?</svg>(.*?)</h2>', seg, re.S).group(1)
    per = titre.replace('Rectificative de ', '')
    (t1, s1, c1, l1, _), (t2, s2, c2, l2, _), (t3, s3, _, _, v3) = rows[:3]
    dep, pay = re.search(r'TVA nette due : (.*?) € · payée (.*?) €', s1).groups()
    sign, ecart = re.search(r'Différence avec la CA3 déposée : ([−+]) (.*?) €', s3).groups()
    notes_seg = seg[seg.index('<p class="note17'):]
    notes, acts = notes_and_gestes(notes_seg.replace('</section>', ''))
    sdate = t1.replace('CA3 déposée le ', '')
    if n.endswith('a-la-baisse'):
        calc2 = ('<li><span>− TVA déductible oubliée<small class="blk muted">sur une facture de matériel de 3 000 € HT</small></span><b>600 €</b></li>')
        tile2det = 'Différence avec la CA3 déposée : − 600 €'
    else:
        calc2 = ('<li><span>+ TVA collectée sur une recette omise<small class="blk muted">recette omise de 21 000 € HT à 20 %</small></span><b>4 200 €</b></li>')
        tile2det = 'Différence avec la CA3 déposée : + 4 200 €'
    st = [('', str(k), lab, None) for k, lab in enumerate(['À préparer', 'Préparée', 'Envoyée au client', 'Accord du client', 'Télétransmise', 'Accusé DGFiP'], 1)]
    etat_det = s2 if False else ('À préparer')
    tl = [('ok', 'CA3 déposée', dep + ' €', 'Le %s · payée %s €' % (sdate, pay)),
          ('attention', 'TVA nette due après correction', v3, tile2det),
          ('info', 'État de la déclaration', l2, etat_det)]
    h = CREDIT_HAUT
    h += ('<div class="ph2"><div><h2>TVA de %s · CA3</h2><p class="sub">%s</p></div><div class="big-amt"><small>TVA nette due après correction</small><b>%s</b></div></div>' % (per, t2, v3))
    h += tiles_html(tl).replace('class="tile ok"', 'class="tile "') + steps_html(st, 1)
    h += notes + acts_html(acts, d)
    left = ('<section class="card "><div class="ch"><h3>%s</h3></div><ul class="kv vb">' % titre
            + '<li><span>%s<small class="blk muted">%s</small></span><b><span class="chip ok">%s</span></b></li>' % (t1, s1, l1)
            + '<li><span>%s<small class="blk muted">%s</small></span><b><span class="chip info">%s</span></b></li>' % (t2, s2, l2)
            + '<li class="tot"><span>%s<small class="blk muted">%s</small></span><b>%s</b></li></ul></section>' % (t3, s3, v3))
    calc = ('<section class="card "><div class="ch"><h3>Comment ce montant est calculé</h3></div><ul class="kv vb">'
            '<li><span>CA3 déposée le %s<small class="blk muted">TVA nette due</small></span><b>%s €</b></li>' % (sdate, dep) + calc2
            + '<li class="tot"><span>= TVA nette due après correction</span><b>%s</b></li></ul></section>' % v3)
    h += '<div class="grid g2w">' + left + '<div class="col">' + calc + '</div></div>'
    if 'Historique des dépôts de la période' in old: h += historique_card(old)
    h += CREDIT_CARD + annee_card(old)
    return h

def ecrire(n, dos='images-module-17'):
    av = lire(dos, n)
    tete, c, queue, d = construire(n, av)
    tete = sub(tete, '<ul class="annotation__liste">', '<ul class="annotation__liste">' + BANDE0)
    nv = tete + DARK + EXTRA + c + queue
    open(EC + dos + '/' + n + '.html', 'w', encoding='utf-8').write(nv)
    return len(av), len(nv)

if __name__ == '__main__':
    for n in sys.argv[1:]:
        print(n, ecrire(n))
