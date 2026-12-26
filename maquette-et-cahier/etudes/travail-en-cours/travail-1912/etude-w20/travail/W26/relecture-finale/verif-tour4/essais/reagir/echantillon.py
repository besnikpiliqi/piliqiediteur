# Échantillon de gestes d'affichage : pour chaque sorte (balise, data-a, rôle, dans une fenêtre), jusqu'à 4 pages de la maquette assemblée.
import json, os, re, collections, sys
from html.parser import HTMLParser
M = 'moteur/parties'
man = json.load(open('publie-tout/manifeste.json'))
idx = {nn: {p[0]: i for i, p in enumerate(v['pages'])} for nn, v in man['parties'].items()}
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.st=[]; s.f=[]
    def handle_starttag(s, t, a):
        a = dict(a)
        if a.get('data-essai') == 'affichage':
            cls = (a.get('class') or '').split()
            dial = any('voile' in (x.get('class') or '') or x.get('role') == 'dialog' or 'ov' in (x.get('class') or '').split() for x in s.st)
            s.f.append((t, a.get('data-a') or '', a.get('role') or '', 'dial' if dial else '', ' '.join(c for c in cls if c in ('voile','ov','scrim','ham','fi-bulle','on'))))
        if t not in VOID: s.st.append(a)
    def handle_endtag(s, t):
        if t not in VOID and s.st: s.st.pop()
ech = collections.defaultdict(list)
for nn in sorted(os.listdir(M)):
    so = os.path.join(M, nn, 'sortie')
    if not os.path.isdir(so) or nn not in idx: continue
    for f in sorted(os.listdir(so)):
        if not f.endswith('.html') or f == 'index.html': continue
        nom = f[:-5]
        if nom not in idx[nn]: continue
        p = P(); p.feed(open(os.path.join(so, f), encoding='utf-8').read())
        vus = set()
        for k in p.f:
            if k in vus: continue
            vus.add(k)
            if len(ech[k]) < 4: ech[k].append({'nn': nn, 'i': idx[nn][nom], 'page': nom})
out = [{'sorte': list(k), 'pages': v} for k, v in sorted(ech.items(), key=lambda kv: kv[0])]
json.dump(out, open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour4/essais/reagir/echantillon.json', 'w'), ensure_ascii=False, indent=0)
print(len(out), 'sortes', sum(len(x['pages']) for x in out), 'essais')
