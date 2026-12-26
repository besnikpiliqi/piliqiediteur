import sys, re, os, glob, collections, json
from bs4 import BeautifulSoup
EC = sys.argv[1]; out = sys.argv[2]
ROOTS = ['Synthèse']
res = []
for f in sorted(glob.glob(EC + 'images-module-*/*.html')):
    b = os.path.basename(f)
    if b.startswith('depart-'): continue
    t = open(f, encoding='utf-8').read()
    if 'Synthèse' not in t or 'Échanges' not in t: continue
    s = BeautifulSoup(t, 'lxml')
    found = []
    for el in s.find_all(['nav', 'div', 'ul']):
        kids = [k for k in el.find_all(['button', 'a'], recursive=False)]
        if len(kids) < 5: continue
        labs = [re.sub(r'\s+', ' ', k.get_text(' ', strip=True)) for k in kids]
        if not labs or not labs[0].startswith('Synthèse'): continue
        if not any(l.startswith('Échanges') for l in labs): continue
        on = [i for i, k in enumerate(kids) if ('on' in (k.get('class') or [])) or k.get('aria-current') or k.get('aria-pressed') == 'true' or k.get('aria-selected') == 'true']
        found.append({'tag': el.name, 'cls': ' '.join(el.get('class') or []), 'aria': el.get('aria-label'), 'labs': labs, 'on': on,
                      'kcls': ' '.join(kids[0].get('class') or []), 'dr': kids[0].get('data-r')})
    if found:
        res.append({'f': f.replace(EC, ''), 'bars': found})
json.dump(res, open(out, 'w'), ensure_ascii=False)
c = collections.Counter(); ex = {}
for r in res:
    for bar in r['bars']:
        k = (bar['tag'] + '.' + bar['cls'], ' | '.join(re.sub(r'\s*\d+$', '', l) for l in bar['labs']))
        c[k] += 1; ex.setdefault(k, r['f'])
print('pages :', len(res), '· barres :', sum(c.values()))
for k, n in c.most_common():
    print(n, '·', k[0], '·', k[1], '·', ex[k])
