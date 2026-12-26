"""Instantané des w20.json (argument 1 : fichier) ou comparaison avec lui (--comparer fichier [--remettre])."""
import json, glob, sys
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'
etat = {}
for f in glob.glob(M + '*/w20.json'):
    etat[f.split('/')[-2]] = {'%s#%s' % (x['page'], x['index']): x for x in json.load(open(f))['entrees']}
if sys.argv[1] != '--comparer':
    json.dump(etat, open(sys.argv[1], 'w'), ensure_ascii=False)
    print(sum(map(len, etat.values())), 'entrées')
    raise SystemExit
av = json.load(open(sys.argv[2]))
sig = lambda x: (x.get('decision'), x.get('cible'), x.get('cible_hors'), x.get('w20'))
ajoutees = remplacees = perdues = 0
for nn in set(av) | set(etat):
    a, b = av.get(nn, {}), etat.get(nn, {})
    ch = [k for k in a if k in b and sig(a[k]) != sig(b[k])]
    pe = [k for k in a if k not in b]
    aj = [k for k in b if k not in a]
    ajoutees += len(aj); remplacees += len(ch); perdues += len(pe)
    for k in (ch + pe)[:12]:
        print(nn, k, a[k].get('w20'), sig(a[k]), '->', b.get(k, {}).get('w20'), sig(b.get(k, {})))
    for k in aj[:12]:
        print(nn, '+', k, b[k].get('w20'), sig(b[k]))
    if '--remettre' in sys.argv and (ch or pe):
        f = M + nn + '/w20.json'
        d = json.load(open(f))
        d['entrees'] = [x for x in d['entrees'] if '%s#%s' % (x['page'], x['index']) not in set(ch + pe)] + [a[k] for k in ch + pe]
        brut = open(f).read()
        ind = 1
        json.dump(d, open(f, 'w'), ensure_ascii=False, indent=ind)
print('ajoutées', ajoutees, 'remplacées', remplacees, 'perdues', perdues)
