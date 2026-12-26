import sys, re, os, glob, collections, json
from bs4 import BeautifulSoup
EC = sys.argv[1]
c = collections.Counter(); ex = {}
for f in sorted(glob.glob(EC + 'images-module-*/depart-*.html')):
    t = open(f, encoding='utf-8').read()
    if 'Synthèse' not in t or 'Échanges' not in t: continue
    s = BeautifulSoup(t, 'lxml')
    for el in s.find_all(['nav', 'div', 'ul']):
        kids = el.find_all(['button', 'a'], recursive=False)
        if len(kids) < 5: continue
        labs = [re.sub(r'\s+', ' ', k.get_text(' ', strip=True)) for k in kids]
        if not labs[0].startswith('Synthèse') or not any(l.startswith('Échanges') for l in labs): continue
        i = t.find('<header'); h = re.sub(r'<svg.*?</svg>', '', t[i:i+4000], flags=re.S)
        txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))
        m = re.search(r'Ctrl K (?:\d+ )?[A-Z]{2} (.+?) (?:Membre du cabinet|Propriétaire|Administrat)', txt)
        who = m.group(1) if m else '?'
        k = (who, el.name + '.' + ' '.join(el.get('class') or []), ' | '.join(re.sub(r'\s*\d+$', '', l) for l in labs))
        c[k] += 1; ex.setdefault(k, f.replace(EC, ''))
        break
for k, n in c.most_common(): print(n, '·', k[0], '·', k[1], '·', k[2], '·', ex[k])
