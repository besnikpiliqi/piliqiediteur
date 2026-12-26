"""Vague A : compare les liens effectifs d'avant (v21) et d'après, élément par élément à travers la carte des index du
redessin. Usage : python3 -I comparer_w29.py <avant.json> <apres.json> <ecarts.json>"""
import collections
import json
import sys

sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/integration')
import reindexer_w29 as X  # noqa: E402

fa, fb, fo = sys.argv[1:4]
a = json.load(open(fa, encoding='utf-8'))
b = json.load(open(fb, encoding='utf-8'))
res, ret, nouv, probs = X.cartes()
assert not probs, probs
retirees = {'%s:%s' % k for k in ret}
cartes = {'%s:%s' % k: r['carte'] for k, r in res.items()}
vus, ecarts = set(), []
for k, v in a.items():
    pg, i = k.rsplit('#', 1)
    i = int(i)
    if pg in retirees:
        ecarts.append({'page': pg, 'i': i, 'sorte': 'page retirée', 'zone': v[0], 'libelle': v[1]})
        continue
    j = cartes[pg].get(i) if pg in cartes else i
    nk = '%s#%s' % (pg, j)
    if j is None or nk not in b:
        ecarts.append({'page': pg, 'i': i, 'sorte': 'élément retiré', 'zone': v[0], 'libelle': v[1], 'avant': v[2:4]})
        continue
    vus.add(nk)
    w = b[nk]
    if v[2:4] != w[2:4]:
        ecarts.append({'page': pg, 'i': j, 'sorte': 'cible changée', 'zone': w[0], 'libelle': w[1], 'avant': v[2:4], 'apres': w[2:4],
                       'compte': w[4]})
for k, w in b.items():
    if k not in vus:
        pg, i = k.rsplit('#', 1)
        ecarts.append({'page': pg, 'i': int(i), 'sorte': 'élément nouveau', 'zone': w[0], 'libelle': w[1], 'apres': w[2:4], 'compte': w[4]})
json.dump(ecarts, open(fo, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(a), 'éléments avant,', len(b), 'après,', len(ecarts), 'écarts')
for k, n in collections.Counter(e['sorte'] for e in ecarts).most_common():
    print(' ', n, k)
