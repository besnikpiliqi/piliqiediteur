"""W26 : entrées de w20.json d'avant le lot dont l'élément (index recalé) n'a plus aucune entrée."""
import collections, json, os
R = '/tmp/claude-0/s/776445562285/scratchpad/'
T = R + 'etude-w20/travail/W26/tmp-avant/parties/'
M = R + 'maquette-cliquable/moteur/parties/'
dec = {}
for d in json.load(open(R + 'etude-w20/travail/W26/decalages.json')):
    for z in d['parties']:
        if 'insertions' in z:
            dec[d['page']] = z['insertions']


def sh(p, i):
    return i + sum(x['n'] for x in dec.get(p, []) if i > x['apres_index'])


for nn in sorted(os.listdir(T)):
    if not os.path.isfile(T + nn + '/w20.json'):
        continue
    a = json.load(open(T + nn + '/w20.json'))['entrees']
    b = json.load(open(M + nn + '/w20.json'))['entrees']
    bk = {(e['page'], e['index']) for e in b}
    lost = [e for e in a if (e['page'], sh(e['page'], e['index'])) not in bk]
    if lost:
        print(nn, len(lost), collections.Counter(e.get('w20') for e in lost))
        for e in lost[:30]:
            print('     ', e['page'], e['index'], '->', sh(e['page'], e['index']), e.get('libelle')[:40], e.get('w20'), e.get('decision'))
