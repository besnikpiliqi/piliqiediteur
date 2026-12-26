"""Relevé v23 et v24 : boutons de même page et de même libellé qui menaient à une page et n'en mènent plus à aucune (la cible
de la version 23 qui est retirée est lue comme sa remplaçante), et compte des éléments par sorte."""
import sys,json,collections
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
a=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-b-dessin/integration/liens-v23.json'))
b=json.load(open(I+'liens-v24.json'))
def ix(d):
    o=collections.defaultdict(list)
    for k,v in d.items(): o[(k.split('#')[0],v[0],v[1])].append((v[2],int(k.split('#')[1])))
    return o
A,B=ix(a),ix(b); n=0
vide=lambda t: t is None or str(t).startswith('a_dess')
for k,vs in B.items():
    if k not in A or any(vide(t) for t,_ in A[k]): continue
    old=[t for t,_ in A[k] if ':' in str(t)]
    perdus=[i for t,i in vs if vide(t)]
    if old and perdus:
        n+=len(perdus); print(k, perdus, old[0])
c=collections.Counter()
for k,(z,lib,t,m,cp) in b.items():
    c['total']+=1
    c['sans cible' if t is None else t if t in ('affichage','sans_effet') else 'a_dessiner' if str(t).startswith('a_dess') else 'page']+=1
print('perdus',n); print(dict(c))
