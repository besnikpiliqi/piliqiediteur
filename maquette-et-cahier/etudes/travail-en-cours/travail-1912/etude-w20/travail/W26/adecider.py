"""W26 : éléments « encore à décider » avant le lot (tmp-avant) et maintenant."""
import collections, json, os, sys
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
sys.path.insert(0, M)
os.chdir(M)
import decisions
T = os.environ.get('W26_AVANT') or '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/tmp-avant/parties/'


def liste(base):
    res = collections.Counter()
    for nn in sorted(os.listdir('parties')):
        if not os.path.isfile(base + nn + '/inventaire.json') or not os.path.isfile(base + nn + '/decisions.json'):
            continue
        inv = json.load(open(base + nn + '/inventaire.json'))
        dec = json.load(open(base + nn + '/decisions.json'))
        final = decisions.fusionner(inv, dec)[0]
        for p in inv['pages']:
            for e in p['elements']:
                x = final[p['page']][e['i']]
                if x['source'] == 'a_decider':
                    res[(nn, p['page'], e['libelle'][:50])] += 1
    return res


a = liste(T)
b = liste(M + '/parties/')
print('avant', sum(a.values()), 'maintenant', sum(b.values()))
for k, v in sorted((b - a).items()):
    print('+', k, v)
for k, v in sorted((a - b).items()):
    print('-', k, v)
