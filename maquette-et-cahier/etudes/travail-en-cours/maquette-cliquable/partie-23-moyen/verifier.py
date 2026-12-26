#!/usr/bin/env python3
"""Vérifie la maquette cliquable : chaque href mène à un fichier existant, chaque page est atteignable depuis index.html."""
import os,re,sys,html
D=os.path.dirname(os.path.abspath(__file__))
pages=sorted(f for f in os.listdir(D) if f.endswith('.html'))
HREF=re.compile(r'<a\b[^>]*?\shref="([^"]*)"',re.S)
graph={};bad=[]
for p in pages:
    s=open(os.path.join(D,p),encoding='utf8').read()
    out=set()
    for h in HREF.findall(s):
        h=html.unescape(h)
        if h in('','#') or h.startswith(('http:','https:','mailto:','tel:','data:','javascript:')):
            if h.startswith(('http','javascript','data:')): bad.append((p,h,'lien externe ou script'))
            continue
        t=h.split('#')[0].split('?')[0]
        if not os.path.isfile(os.path.join(D,t)): bad.append((p,h,'fichier absent')); continue
        out.add(t)
    graph[p]=out
seen={'index.html'};todo=['index.html']
while todo:
    for t in graph.get(todo.pop(),()):
        if t not in seen: seen.add(t); todo.append(t)
inacc=[p for p in pages if p not in seen]
nhref=sum(len(HREF.findall(open(os.path.join(D,p),encoding='utf8').read())) for p in pages)
print('pages HTML :',len(pages)); print('href lus   :',nhref)
print('href cassés:',len(bad))
for b in bad[:20]: print('  ',b)
print('pages non atteignables depuis index.html :',len(inacc))
for p in inacc: print('  ',p)
ok=not bad and not inacc
print('RÉSULTAT :','OK' if ok else 'ÉCHEC'); sys.exit(0 if ok else 1)
