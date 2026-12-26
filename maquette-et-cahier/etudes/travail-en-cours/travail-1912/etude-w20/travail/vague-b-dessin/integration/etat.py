"""Éléments encore « à décider » (et erreurs de décision) des parties données, avec les décisions actuelles."""
import collections
import json
import os
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
MOT = R + 'maquette-cliquable/moteur/'
sys.path.insert(0, MOT)
import decisions  # noqa: E402

NOUVEAUX = set()
for x in 'abcdefghi':
    for e in json.load(open(R + 'etude-w20/lots/WB%s.json' % x))['ecrans_nouveaux']:
        n = os.path.basename(e['chemin'])[:-5]
        if n.startswith('images-module-'):
            n = n.split('-', 3)[3]
        NOUVEAUX.add(n)
parts = sys.argv[1:] or '05 06 07 09 11 13 1b 1c 23 24 25 26 2b'.split()
agg = collections.defaultdict(list)
tot = collections.Counter()
for nn in parts:
    inv = json.load(open(MOT + 'parties/%s/inventaire.json' % nn))
    dec = json.load(open(MOT + 'parties/%s/decisions.json' % nn))
    fin, err, _ = decisions.fusionner(inv, dec)
    for x in err[:8]:
        print(nn, 'ERREUR', x)
    tot['erreurs'] += len(err)
    for p in inv['pages']:
        for e in p['elements']:
            if fin[p['page']][e['i']]['source'] == 'a_decider':
                neuve = p['page'] in NOUVEAUX
                tot['neuves' if neuve else 'anciennes'] += 1
                if not neuve:
                    agg[(nn, e['zone'], e['libelle'][:60])].append((p['page'], e['i']))
print(dict(tot))
if '-q' not in os.environ.get('ETAT', ''):
    for k, v in sorted(agg.items(), key=lambda t: (t[0][0], -len(t[1]))):
        print(len(v), k, v[:2])
