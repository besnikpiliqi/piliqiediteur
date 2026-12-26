import json, glob, sys, collections, os
base = sys.argv[1]
menus = collections.defaultdict(collections.Counter)   # sp -> label count
orders = {}  # (sp, compte) -> list of labels
sps = collections.Counter()
for f in sorted(glob.glob(os.path.join(base, '*/inventaire.json'))):
    d = json.load(open(f))
    for p in d['pages']:
        sp = p.get('sp')
        sps[sp] += 1
        labs = [e['libelle'] for e in p['elements'] if e.get('zone') == 'menu']
        key = (sp, (p.get('compte') or '')[:60])
        if key not in orders or len(labs) > len(orders[key][1]):
            orders[key] = (os.path.basename(os.path.dirname(f)) + ':' + p['page'], labs)
        for l in labs:
            menus[sp][l] += 1
print(sps)
for key, (pg, labs) in sorted(orders.items(), key=lambda x: (str(x[0][0]), -len(x[1][1]))):
    print('==', key, pg, len(labs))
    print(' | '.join(labs))
