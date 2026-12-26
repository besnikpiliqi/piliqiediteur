import os, re, json, sys, collections
EN = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
titres = {}
for l in open('titres.txt', encoding='utf-8'):
    p, t = l.rstrip('\n').split(':<title>', 1)
    titres[p[2:]] = t.replace('</title>', '')
COPIES = {'1b', '1c', '1d', '26b', '26c'}
pages = []
for d in sorted(os.listdir(EN)):
    if not d.startswith('images-module-'): continue
    dd = os.path.join(EN, d)
    if not os.path.isdir(dd): continue
    for f in sorted(os.listdir(dd)):
        if not f.endswith('.html'): continue
        name = f[:-5]
        folder = d[len('images-module-'):]
        rec = {'dossier': folder, 'page': name, 'chemin': 'en-cours/%s/%s' % (d, f), 'titre': titres.get('%s/%s' % (d, f), '')}
        if name == 'index' : rec['sorte'] = 'index'
        elif name.startswith('depart-'): rec['sorte'] = 'depart'
        elif folder in COPIES: rec['sorte'] = 'copie-dossier'
        else: rec['sorte'] = 'ecran'
        pages.append(rec)
json.dump(pages, open('pages.json', 'w'), ensure_ascii=False, indent=0)
c = collections.Counter((p['dossier'], p['sorte']) for p in pages)
for k, v in sorted(c.items()): print(k, v)
# name collisions among ecran pages
byname = collections.defaultdict(list)
for p in pages:
    if p['sorte'] == 'ecran': byname[p['page']].append(p['dossier'])
coll = {k: v for k, v in byname.items() if len(v) > 1}
print('collisions', len(coll))
for k, v in list(coll.items())[:40]: print(k, v)
