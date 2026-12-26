"""Écrans nouveaux de la vague B qu'aucun geste n'atteint depuis une page d'avant (liens-v23.json). Lecture seule."""
import collections
import contextlib
import io
import json
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
I = R + 'etude-w20/travail/vague-b-dessin/integration/'
sys.path.insert(0, I)
sys.path.insert(0, R + 'maquette-cliquable/moteur/')
sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    from galeries_wb import ecrans_nouveaux
N = ['%s:%s' % (e['partie'], e['page']) for e in ecrans_nouveaux()]
L = json.load(open(I + 'liens-v23.json', encoding='utf-8'))
suite, entrants = collections.defaultdict(set), collections.defaultdict(set)
pages = set()
for k, v in L.items():
    src = k.rsplit('#', 1)[0]
    pages.add(src)
    c = (v[2] or '').split('|')[0]
    if ':' in c and c != src:
        suite[src].add(c)
        entrants[c].add(src)
vus = {p for p in pages if p not in N}
pile = list(vus)
while pile:
    for c in suite[pile.pop()]:
        if c not in vus:
            vus.add(c)
            pile.append(c)
sans = [k for k in N if not entrants[k]]
isoles = [k for k in N if entrants[k] and k not in vus]
print('écrans nouveaux :', len(N), '; atteints depuis une page d’avant :', sum(k in vus for k in N))
print('sans aucun lien entrant :', len(sans))
for k in sans:
    print('  ', k)
print('ouverts seulement depuis d’autres écrans eux-mêmes non atteints :', len(isoles))
for k in isoles:
    print('  ', k, '<-', ', '.join(sorted(entrants[k])))
