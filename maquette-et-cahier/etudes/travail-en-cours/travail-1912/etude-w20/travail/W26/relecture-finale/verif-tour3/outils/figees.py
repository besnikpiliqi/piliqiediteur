"""Pages figées sans fenêtre : en-tête (header.top) ou page (div.shell) inerte, sans fenêtre ni voile dans le HTML. Lecture seule."""
import glob, os, re, sys
from bs4 import BeautifulSoup
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
pages = sorted(p for p in glob.glob(EC + 'images-module-*/*.html') if not os.path.basename(p).startswith('depart-') and not p.endswith('/index.html'))
n_inert = 0; figees = []; inert_bande = []
for p in pages:
    s = open(p, encoding='utf8').read()
    if not re.search(r'\binert\b', s):
        continue
    b = s.find('<body'); so = BeautifulSoup(s[b:] if b >= 0 else s, 'lxml')
    for a in so.select('aside.annotation'):
        a.decompose()
    el = so.select('[inert]')
    if not el:
        continue
    n_inert += 1
    tete = any(e.name == 'header' and 'top' in (e.get('class') or []) for e in el)
    shell = any('shell' in (e.get('class') or []) for e in el)
    fen = so.select('[role=dialog], [role=alertdialog], [aria-modal=true], dialog[open], .voile, .ov')
    if (tete or shell) and not fen:
        figees.append((os.path.relpath(p, EC), 'en-tête' if tete else '', 'page' if shell else '', [ (e.name, e.get('class')) for e in el][:4]))
print('pages avec un élément inerte (hors bande) :', n_inert)
print('pages figées (en-tête ou page inerte) sans fenêtre ni voile :', len(figees))
for f in figees:
    print('  ', f)
