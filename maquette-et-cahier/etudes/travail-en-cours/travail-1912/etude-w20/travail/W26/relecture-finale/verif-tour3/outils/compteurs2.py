"""Balayage texte (corps et bande) : « Pour information 14 », « Lebrun Mobile 6 », « Tout 44 » ; lignes de la liste « À faire »
de R15.2-a-faire-du-cabinet ; pages au fond inerte sans fenêtre. Lecture seule."""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texte import texte  # noqa: E402

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
pages = sorted(p for p in glob.glob(EC + 'images-module-*/*.html') if not os.path.basename(p).startswith('depart-') and not p.endswith('/index.html'))
motifs = {'Pour information 14': re.compile(r'Pour information\s*»?\s*14\b'), 'Lebrun Mobile 6': re.compile(r'Lebrun Mobile\s*»?\s*6\b'),
          'Tout 44': re.compile(r'\bTout\s*»?\s*44\b'), 'Tous les dossiers 44': re.compile(r'Tous les dossiers\s*»?\s*44\b')}
inertes = []
for p in pages:
    s = open(p, encoding='utf8').read()
    t, m, c, b = texte(p)
    hits = {k: (len(r.findall(c)), len(r.findall(b))) for k, r in motifs.items()}
    if any(x[0] or x[1] for x in hits.values()):
        print('CORPS' if any(x[0] for x in hits.values()) else 'BANDE SEULE', os.path.relpath(p, EC), {k: v for k, v in hits.items() if v[0] or v[1]})
    if re.search(r'class="shell"[^>]* inert|inert[^>]*class="shell"', s) and not re.search(r'role="dialog"|aria-modal="true"|class="voile', s):
        inertes.append(os.path.relpath(p, EC))
print('pages au fond inerte sans fenêtre ni voile :', len(inertes))
for x in inertes:
    print('  ', x)
s = open(EC + 'images-module-1d/images-module-15-R15.2-a-faire-du-cabinet.html', encoding='utf8').read()
i = s.find('Tous les dossiers')
j = s.find('<ul class="liste13', i)
k = s.find('</ul>', j)
print('R15.2-a-faire-du-cabinet : lignes de la liste « À faire » après les puces :', len(re.findall(r'<li[ >]', s[j:k])))
