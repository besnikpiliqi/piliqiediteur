import json, os, re, sys, collections
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
import barres as B, matrice as M
W = os.path.dirname(os.path.dirname(ICI)); EC = B.EC.rstrip('/') + '/'
lot = json.load(open(W + '/lots/W26a.json'))
mat = json.load(open(ICI + '/matrice.json'))
cell = {(c['compte'], tuple(c['roles']), c['dossier'], c['onglet']): c for c in mat['cellules']}
chemin = {}
for d, f in B.pages():
    chemin.setdefault(f[:-5], d + '/' + f)
cache = {}
def info(p):
    if p not in cache:
        s = open(EC + p, encoding='utf-8').read()
        h = re.sub(r'<aside\b[^>]*\bclass="annotation.*?</aside>', '', s, flags=re.S)
        w = re.search(r'<span class="who-t"><b>(.*?)</b>', h)
        cache[p] = (w and w.group(1), 'class="voile' in h)
    return cache[p]
def fichier(c):
    p, n = c.split(':', 1)
    f = 'images-module-%s/%s.html' % (p, n)
    return f if os.path.isfile(EC + f) else 'images-module-1d/images-module-%s-%s.html' % (p, n)
ecr = {e['page_nouvelle']: e for e in lot['ecrans']}
for nom in ('W26a-liens.json', 'W26a-liens-pages-corrigees.json'):
    res = collections.defaultdict(list)
    for l in json.load(open(W + '/lots/' + nom)):
        if l['cible'] in ('depart', 'affichage') or 'rang' in l: continue
        src = (ecr[l['page']]['dossier'] + '/' + l['page'] + '.html') if l['page'] in ecr else chemin[l['page']]
        t = fichier(l['cible'])
        a, b = info(src), info(t)
        pb = []
        if a[0] != b[0]: pb.append('compte %s->%s' % (a[0], b[0]))
        if b[1]: pb.append('voile')
        if re.search(r'suspendu|lien-insuffisant|lien-termine', t): pb.append('etat')
        for x in pb:
            res[(x, l['libelle'], l['cible'])].append(l['page'])
    print('=====', nom)
    for k, v in sorted(res.items()):
        print(k, len(v), v[:2])
if '--autres' in sys.argv:
    print('===== autres exemples des pages nouvelles')
    for l in json.load(open(W + '/lots/W26a-liens.json')):
        e = ecr[l['page']]
        c = cell.get((e['depart']['compte'].split(' · ')[0], tuple(e['roles']), re.search(r'-(\d{4})-', l['page']).group(1), l['libelle']))
        if c and c['autre_exemple']:
            print(l['page'].replace('R18.1-onglets-', ''), '|', l['libelle'], '|', l['cible'])
