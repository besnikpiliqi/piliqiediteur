"""W26 : compte les entrées (page, index, libellé) des decisions.json et w20.json dont le libellé ne correspond plus à
l'élément de l'inventaire de la partie. Usage : python3 -I controle-index.py [dossier parties]"""
import collections, json, os, re, sys

M = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties'


def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


res = collections.Counter()
ex = []
for nn in sorted(os.listdir(M)):
    fi = os.path.join(M, nn, 'inventaire.json')
    if not os.path.isfile(fi):
        continue
    inv = {p['page']: p['elements'] for p in json.load(open(fi))['pages']}
    for nom, cle in (('decisions.json', 'elements'), ('w20.json', 'entrees')):
        f = os.path.join(M, nn, nom)
        if not os.path.isfile(f):
            continue
        for e in json.load(open(f)).get(cle, []):
            p, i, lib = e.get('page'), e.get('index'), e.get('libelle')
            if p is None or not isinstance(i, int) or lib is None or p not in inv:
                continue
            res['total'] += 1
            if i >= len(inv[p]) or norm(inv[p][i]['libelle']) != norm(lib):
                res[(nn, nom)] += 1
                ex.append((nn, nom, p, i, lib, e.get('w20')))
for k, v in sorted(res.items(), key=str):
    print(k, v)
if '--exemples' in sys.argv or os.environ.get('EXEMPLES'):
    for x in ex[:40]:
        print(x)
