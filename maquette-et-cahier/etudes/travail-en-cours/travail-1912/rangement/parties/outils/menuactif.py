import json, glob, sys, collections, os
base = sys.argv[1]
c = collections.Counter()
for f in sorted(glob.glob(os.path.join(base, '*/inventaire.json'))):
    part = os.path.basename(os.path.dirname(f))
    d = json.load(open(f))
    for p in d['pages']:
        c[(p.get('sp'), str(p.get('menu_actif')))] += 1
for (sp, m), n in sorted(c.items(), key=lambda x: (str(x[0][0]), -x[1])):
    print(sp, n, m)
