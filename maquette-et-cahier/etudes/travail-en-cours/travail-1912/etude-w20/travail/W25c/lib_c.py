import sys, re, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25a')
from lib import *

def ec(p):
    return EC + p

def head_of(d):
    return d[:d.find('<body')]

def get_nav(d):
    m = re.search(r'<nav[^>]*id="side"[^>]*>.*?</nav>', d, flags=re.S)
    if not m:
        raise SystemExit('nav introuvable')
    return m.group(0)

def get_header(d):
    m = re.search(r'<header class="top"[^>]*>.*?</header>', d, flags=re.S)
    if not m:
        raise SystemExit('header introuvable')
    return m.group(0)

def allume(nav, libelle):
    """allume l'entrée de menu dont le libellé est donné, éteint les autres"""
    nav = re.sub(r'<button class="ni on"', '<button class="ni"', nav)
    pat = r'(<button class="ni)("[^>]*><svg(?:(?!<svg|</svg>).)*</svg><span class="nl">%s</span>)' % re.escape(libelle)
    ms = list(re.finditer(pat, nav, flags=re.S))
    if len(ms) != 1:
        raise SystemExit('entrée %s : %d' % (libelle, len(ms)))
    m = ms[0]
    return nav[:m.start()] + m.group(1) + ' on' + m.group(2) + nav[m.end():]

def get_main(d):
    a = d.find('<main class="main" id="main">')
    b = d.find('</main>') + len('</main>')
    if a < 0 or b < 8:
        raise SystemExit('main introuvable')
    return d[a:b]

def replace_main(d, new):
    a = d.find('<main class="main" id="main">')
    b = d.find('</main>') + len('</main>')
    return d[:a] + new + d[b:]

def replace_nav(d, new):
    m = re.search(r'<nav[^>]*id="side"[^>]*>.*?</nav>', d, flags=re.S)
    return d[:m.start()] + new + d[m.end():]

def replace_header(d, new):
    m = re.search(r'<header class="top"[^>]*>.*?</header>', d, flags=re.S)
    return d[:m.start()] + new + d[m.end():]

def strip_marques(d):
    """enlève classes de travail et étiquettes hors de la bande"""
    a = d.find('<aside class="annotation"')
    b = d.find('</aside>') + len('</aside>')
    head, aside, tail = d[:a], d[a:b], d[b:]
    def cls(m):
        allc = m.group(1).split()
        c = [x for x in allc if x not in ('ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite')]
        if len(c) == len(allc):
            return m.group(0)
        return 'class="%s"' % ' '.join(c) if c else ''
    def fix(t):
        t = re.sub(r' data-etiquette="[^"]*"', '', t)
        t = re.sub(r'class="([^"]*)"', cls, t)
        t = t.replace('<div >', '<div>').replace('<p >', '<p>')
        return t
    # on ne touche pas aux <style>
    parts = re.split(r'(<style[^>]*>.*?</style>)', tail, flags=re.S)
    parts = [p if p.startswith('<style') else fix(p) for p in parts]
    return head + aside + ''.join(parts)

def bande(d, lis):
    return set_annotation(d, lis)

MARQUES_CSS = '.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}.marque--nouveau{color:var(--m1-accent-texte)}'

def ensure_css(d, css, test):
    if test in d[:d.find('<body')]:
        return d
    return add_style(d, css)

def ok_alert(texte):
    return ('<div class="alerte alerte--ok" role="status"><svg aria-hidden="true" class="i" height="20" viewBox="0 0 24 24" width="20" fill="none" '
            'stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5"><circle cx="12" cy="12" r="9"/>'
            '<path d="m8.5 12.5 2.5 2.5 4.5-5" stroke-width="2"/></svg><div class="alerte__texte"><p>%s</p></div></div>' % texte)

def set_title(d, titre):
    d = sub1(d, r'<title>.*?</title>', '<title>%s · PILIQI</title>' % titre, 'title')
    desc = 'PILIQI · maquette · %s' % titre
    m = re.search(r'<meta content="[^"]*" name="description"\s*/?>', d)
    if m:
        d = d[:m.start()] + '<meta content="%s" name="description"/>' % desc + d[m.end():]
    else:
        m = re.search(r'<meta name="description" content="[^"]*"\s*/?>', d)
        if m:
            d = d[:m.start()] + '<meta name="description" content="%s">' % desc + d[m.end():]
    return d
