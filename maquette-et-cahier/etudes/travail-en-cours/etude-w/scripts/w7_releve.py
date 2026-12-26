"""Lot W7 (19/12/2026) : relevé des pages dont l'écran (hors bande) contient un des mots donnés, avec façon et contexte.
Usage : python3 -I w7_releve.py <sortie> <mot> [<mot>...]   (un mot commençant par re: est une expression régulière)"""
import os
import re
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
from lire import lire, ecran, attributs
from w7_facons import facon, EC

HORS = re.compile(r'(^|/)depart-|^essai-factures-recues/|^\.\./|etudes/')
sortie, mots = sys.argv[1], sys.argv[2:]
pages = []
for racine, ds, fs in os.walk(EC):
    for f in fs:
        if f.endswith('.html'):
            rel = os.path.relpath(os.path.join(racine, f), EC)
            if not HORS.search(rel):
                pages.append(rel)
pages.sort()
out = []
compte = {}
for pg in pages:
    t = lire(pg)
    e = ecran(t)
    ea = e + ' ‖ ' + attributs(t)
    for m in mots:
        if m.startswith('re:'):
            trouves = [(x.start(), x.group(0)) for x in re.finditer(m[3:], ea)]
        else:
            trouves = []
            i = ea.find(m)
            while i >= 0:
                trouves.append((i, m))
                i = ea.find(m, i + 1)
        if trouves:
            compte.setdefault(m, set()).add(pg)
            f = facon(pg)
            out.append('== %s [%s → %s] « %s » ×%d' % (pg, f[1], f[0] if f[0] != pg else '', m, len(trouves)))
            for i, g in trouves[:4]:
                out.append('   … %s …' % ea[max(0, i - 150):i + 200])
out.insert(0, '\n'.join('%s : %d pages' % (m, len(compte.get(m, ()))) for m in mots))
open(sortie, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(out[0])
