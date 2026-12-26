"""W26 : remet les w20.json et decisions.json d'avant le lot (tmp-avant), index recalés par decalages.json, pour
relancer la chaîne d'intégration une seule fois (integrer.py suite n'est pas rejouable : une seconde passe retire les
entrées « suite » qui avaient remplacé celles d'un lot)."""
import json, os
R = '/tmp/claude-0/s/776445562285/scratchpad/'
T = R + 'etude-w20/travail/W26/tmp-avant/parties/'
M = R + 'maquette-cliquable/moteur/parties/'
dec = {}
for d in json.load(open(R + 'etude-w20/travail/W26/decalages.json')):
    for z in d['parties']:
        if 'insertions' in z:
            dec[d['page']] = z['insertions']
n = 0
for nn in sorted(os.listdir(T)):
    for nom, cle in (('decisions.json', 'elements'), ('w20.json', 'entrees')):
        f = T + nn + '/' + nom
        if not os.path.isfile(f):
            continue
        d = json.load(open(f, encoding='utf8'))
        for e in d.get(cle, []):
            p, i = e.get('page'), e.get('index')
            if isinstance(i, int) and p in dec:
                j = i + sum(x['n'] for x in dec[p] if i > x['apres_index'])
                if j != i:
                    e['index'] = j
                    n += 1
        with open(M + nn + '/' + nom, 'w', encoding='utf8') as h:
            json.dump(d, h, ensure_ascii=False, indent=1)
print(n, 'entrées recalées')
