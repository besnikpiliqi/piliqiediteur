import sys, re, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24d')
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24e')
import gen as g
from lib24e import *

ICO = g.ICO
GRID, CREDIT_CARD, CREDIT_HAUT, PH2, BULLE, DARK, EXTRA = g.GRID, g.CREDIT_CARD, g.CREDIT_HAUT, g.PH2, g.BULLE, g.DARK, g.EXTRA
finaliser = g.finaliser

BANDE_P = '<li><b>Corrigé le 21/12/2026</b> · même écran que la page de la société, celui de la maquette unique, avec tout ce que l’écran modernisé y avait ajouté ; seuls les gestes suivent les droits du rôle (declaration-de-tva.md l. 22).</li>'
BANDE_F = '<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R17.1-tva-dossier-non-lie refaite dans ce lot ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (declaration-de-tva.md l. 22).</li>'

def strip(s): return re.sub(r'<[^>]+>', '', s)

def steps_old(old):
    ol = re.search(r'<ol class="circuit17".*?</ol>', old, re.S).group(0)
    items = re.findall(r'<li class="([^"]*)"><span class="n17">(\d)</span><b>(.*?)</b>(?:<small>(.*?)</small>)?</li>', ol)
    assert items
    h = '<ol class="steps">'
    for cl, n, lab, small in items:
        c = {'fait': 'done', 'encours': 'cur', '': ''}[cl]
        sn = (ICO['check12'] + '<span class="sr">%s</span>' % n) if c == 'done' else n
        sm = ('<small class="blk muted">%s</small>' % small) if small else ''
        h += '<li class="%s"><span class="sn">%s</span><span class="sl">%s%s</span></li>' % (c, sn, lab, sm)
    return h + '</ol>'

def ph2_old(old, tiles):
    m = re.search(r'<h2 class="carte__titre"><svg.*?</svg>(.*?)(?:<details|</h2>)', old, re.S)
    titre = m.group(1)
    p = re.search(r'</div></div>?', '')  # inutile
    seg = old[old.index('</h2>'):old.index('<div class="chiffres">')]
    seg = re.sub(r'<details.*?</details>', '', seg, flags=re.S)
    sub = re.search(r'<p class="petit13">(.*?)</p>', seg, re.S).group(1).strip()
    amt = tiles[0][2]
    return ('<div class="ph2"><div><h2>%s</h2><p class="sub">%s %s</p></div><div class="big-amt"><small>Montant à payer</small><b>%s</b></div></div>'
            % (titre, sub, BULLE, amt))

def grid_for(old):
    grid = g.sub_ligne32(GRID, old)
    return grid

def regles_card():
    i = GRID.index('<section class="card "><div class="ch"><h3>Règles appliquées</h3>')
    j = GRID.index('</section>', i) + 10
    return GRID[i:j]

def full(old, d, fige=None, notes_seg=True):
    tl = g.tiles_from(old)
    h = CREDIT_HAUT + ph2_old(old, tl) + g.tiles_html(tl) + steps_old(old)
    seg = old[old.index('</ol>') + 5: old.index('</section>')]
    notes, acts = g.notes_and_gestes(seg)
    h += notes
    if acts: h += g.acts_html(acts, d)
    grid = grid_for(old)
    if fige:
        grid = g.sub(grid, 'enregistrées</h3></div>', 'enregistrées</h3></div><p class="muted small" style="margin:-6px 0 10px">Montants figés à la préparation, le %s.</p>' % fige)
    h += grid + CREDIT_CARD + g.annee_card(old)
    return h

# ---------- cartes de blocs ----------
def balanced(s, i, tag='div'):
    """index de fin (après la balise fermante) de l'élément qui commence en i"""
    depth = 0
    for m in re.finditer(r'<(/?)%s\b[^>]*>' % tag, s[i:]):
        depth += -1 if m.group(1) else 1
        if depth == 0: return i + m.end()
    raise AssertionError

CHIP = {'ok': 'ok', 'neutre': '', 'attention': 'warn', 'info': 'info', 'danger': 'bad'}
def cell_val(c):
    m = re.search(r'<span class="pastille pastille--(\w+)"><span class="pastille__point"></span>(.*?)</span>', c, re.S)
    if m: return '<span class="chip %s">%s</span>' % (CHIP[m.group(1)], m.group(2))
    m = re.search(r'<span class="monnaie14">(.*?)</span>', c)
    if m: return m.group(1)
    return c

def table_html(tabhtml):
    heads = re.findall(r'<span role="columnheader"(?: class="(r)")?>(.*?)</span>', tabhtml)
    rows = []
    for rm in re.finditer(r'<div class="tab13__ligne" role="row">', tabhtml):
        e = balanced(tabhtml, rm.start())
        row = tabhtml[rm.start():e]
        cells = re.findall(r'<div data-l="([^"]*)" role="cell">(.*?)</div>', row, re.S)
        rows.append([(l, cell_val(c), c) for l, c in cells])
    assert rows and all(len(r) == len(heads) for r in rows)
    numcol = []
    for k, (r, lab) in enumerate(heads):
        vals = [strip(row[k][1]) for row in rows]
        numcol.append(bool(r) or all(re.fullmatch(r'[\d \u202f\xa0,]+(?: €)?|—', v) for v in vals))
    h = '<div class="tw defile"><table class="t"><thead><tr>'
    for k, (r, lab) in enumerate(heads):
        h += '<th class="%s">%s</th>' % ('num' if numcol[k] else '', lab)
    h += '</tr></thead><tbody>'
    for row in rows:
        h += '<tr class="">'
        for k, (l, v, raw) in enumerate(row):
            h += '<td class="%s" data-l="%s">%s</td>' % ('num' if numcol[k] else '', l, v)
        h += '</tr>'
    return h + '</tbody></table></div>'

def card_from_carte(sec, icon_off=True):
    """section.carte (hors lignes17) -> section.card : titre, bulle, paragraphes, tableaux"""
    t = re.search(r'<h2 class="carte__titre">(?:<svg.*?</svg>)?(.*?)(<details.*?</details>)?</h2>', sec, re.S)
    titre, bulle = t.group(1), (t.group(2) or '')
    ti = sec.index('<div class="carte__tete">')
    body = sec[balanced(sec, ti): sec.rindex('</section>')]
    out = ''
    pos = 0
    while pos < len(body):
        if body.startswith('<div class="tab13', pos):
            e = balanced(body, pos)
            out += table_html(body[pos:e]); pos = e; continue
        m = re.match(r'<p class="petit13">(.*?)</p>', body[pos:], re.S)
        if m:
            out += '<p class="muted small">%s</p>' % m.group(1); pos += m.end(); continue
        raise AssertionError('segment : ' + body[pos:pos + 120])
    return '<section class="card "><div class="ch"><h3>%s</h3>%s</div>%s</section>' % (titre, bulle, out)

def kv_card(sec):
    t = re.search(r'<h2 class="carte__titre"><svg.*?</svg>(.*?)</h2>', sec, re.S)
    titre = t.group(1)
    rows = ''
    for m in re.finditer(r'<div class="ligne17"><span>(.*?)<small>(.*?)</small></span><span class="ligne17__droite">(?:<span class="pastille pastille--(\w+)"><span class="pastille__point"></span>(.*?)</span>|<b>(.*?)</b>)</span></div>', sec, re.S):
        a, s_, cl, lab, val = m.groups()
        right = ('<span class="chip %s">%s</span>' % (CHIP[cl], lab)) if cl else val
        rows += '<li><span>%s<small class="blk muted">%s</small></span><b>%s</b></li>' % (a, s_, right)
    assert rows
    return '<section class="card "><div class="ch"><h3>%s</h3></div><ul class="kv">%s</ul></section>' % (titre, rows)

def sections(main):
    out = []; pos = 0
    for m in re.finditer(r'<section class="carte">', main):
        e = main.index('</section>', m.start()) + 10
        out.append(main[m.start():e])
    return out

def co_info(text, kind='info'):
    return g.callout(kind, '<p class="coq">%s</p>' % text)

def ph2_simple(titre):
    return '<div class="ph2"><div><h2>%s</h2></div></div>' % titre

# ---------- écriture ----------
def ecrire_page(dos, n, build, bande, edits=()):
    av = lire(dos, n)
    ft = fin_tete(av); q = av.rindex('</div></main>')
    tete, old, queue = av[:ft], av[ft:q], av[q:]
    d = re.search(r'Dossier (\d{4})', tete).group(1)
    c = finaliser(build(old, d))
    for a, b in edits: tete = sub(tete, a, b)
    tete = sub(tete, '<ul class="annotation__liste">', '<ul class="annotation__liste">' + bande)
    nv = tete + DARK + EXTRA + c + queue
    open(EC + dos + '/' + n + '.html', 'w', encoding='utf-8').write(nv)
    return len(av), len(nv)
