import json, glob, sys, collections, os, re
base = sys.argv[1]
order = collections.defaultdict(dict)
for f in sorted(glob.glob(os.path.join(base, '*/inventaire.json'))):
    d = json.load(open(f))
    for p in d['pages']:
        sp = p.get('sp')
        comp = p.get('compte') or ''
        if 'Opérateur' in comp or 'éditeur' in comp: sp = 'editeur'
        elif 'Expert-comptable' in comp: sp = 'soc-ec'
        labs = [re.sub(r'\s+\d+$', '', e['libelle']) for e in p['elements'] if e.get('zone') == 'menu']
        for i, l in enumerate(labs):
            if l not in order[sp]: order[sp][l] = [0, 0]
            order[sp][l][0] += 1; order[sp][l][1] += i
for sp, dct in order.items():
    print('==', sp)
    items = sorted(dct.items(), key=lambda x: x[1][1] / x[1][0])
    print(' | '.join('%s(%d)' % (k, v[0]) for k, v in items if not re.match(r'^\d{4} ', k)))
