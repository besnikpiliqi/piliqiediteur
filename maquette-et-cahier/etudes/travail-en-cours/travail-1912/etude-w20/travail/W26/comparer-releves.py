"""Compare le relevé W25 (avant W26) et le relevé après W26 par (partie, page, zone, libellé, rang)."""
import collections, json, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import os
os.chdir('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import decisions
B = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
a = json.load(open(B + 'W25/releve-6.json'))
n = json.load(open(B + 'W26/releve-apres-w26.json'))
print(len(a), len(n))
T = B + 'W26/tmp-avant/parties/'


def rangs(els):
    c = collections.Counter()
    r = {}
    for e in els:
        k = (e['zone'], e['libelle'])
        r[e['i']] = (k[0], k[1], c[k])
        c[k] += 1
    return r


cache = {}


def cle(o, avant):
    k = (o['partie'], avant)
    if k not in cache:
        inv = json.load(open(T + o['partie'] + '/inventaire.json')) if avant else decisions.charger(o['partie'])[0]
        cache[k] = {p['page']: rangs(p['elements']) for p in inv['pages']}
    return (o['partie'], o['page']) + cache[k][o['page']][o['i']]


A = {cle(o, True): o for o in a}
N = {cle(o, False): o for o in n}
neuf = [k for k in N if k not in A]
print('nouveaux :', len(neuf))
anc_pages = {(nn, p) for (nn, av), v in cache.items() if av for p in v}
for k in neuf:
    o = N[k]
    print(k[0], k[1][:60], o['i'], k[2], k[3][:40], o['action'], o['cible_hors'], (k[0], k[1]) in anc_pages)
