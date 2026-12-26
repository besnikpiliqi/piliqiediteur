"""Parenthèses doublées autour de « décision de Claude » : html (bande comprise) et .md de en-cours, moteur/LISEZMOI.md.
Une marque « (décision de Claude… » ouverte alors qu'une autre parenthèse est encore ouverte dans le même bloc, ou suivie
de « )) », ou deux marques identiques collées. Lecture seule."""
import glob
import html
import os
import re
import sys

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
fichiers = sorted(p for p in glob.glob(EC + 'images-module-*/*.html') if not os.path.basename(p).startswith('depart-'))
fichiers += sorted(glob.glob(EC + '**/*.md', recursive=True))
fichiers += ['/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/LISEZMOI.md']
res = []
for p in fichiers:
    s = open(p, encoding='utf8').read()
    if 'décision de Claude' not in s:
        continue
    if p.endswith('.html'):
        s = s[s.find('<body'):]
        s = re.sub(r'</(li|p|td|dd|div|h\d|tr)>', '\n', s)
        s = html.unescape(re.sub(r'<[^>]+>', '', s))
    for bloc in s.split('\n'):
        if 'décision de Claude' not in bloc:
            continue
        for m in re.finditer(r'\((?:B\d+, |[^()]{0,0})?décision de Claude', bloc):
            d = 0
            for ch in bloc[:m.start()]:
                d = d + 1 if ch == '(' else (max(0, d - 1) if ch == ')' else d)
            fin = bloc.find(')', m.end())
            double_fin = bloc[fin:fin + 2] == '))' if fin >= 0 else False
            if d >= 1 or double_fin or bloc[max(0, m.start() - 2):m.start()] == ', ':
                res.append((p.replace(EC, ''), 'profondeur %d' % d, bloc[max(0, m.start() - 140):m.end() + 50]))
        for m in re.finditer(r'(\(décision de Claude[^()]*\))\s*\1', bloc):
            res.append((p.replace(EC, ''), 'marque répétée', bloc[max(0, m.start() - 80):m.end()]))
print('fichiers lus', len(fichiers), '; trouvés', len(res))
for r in res:
    print(' | '.join(r))
