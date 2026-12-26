import sys, collections, json
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
CACHE={}
N=lire(I+'nouveaux.json')
c=collections.Counter(); ex={}
for k,v in N.items():
    nn,pg=k.split(':',1)
    p=None
    inv=CACHE.setdefault(nn,{x['page']:x for x in lire(MOT+'parties/%s/inventaire.json'%nn)['pages']})
    for i in v:
        e=inv[pg]['elements'][i]
        key=(e['zone'], commun.norm(e['libelle'])[:45], e['decision'].get('action'))
        c[key]+=1; ex.setdefault(key,k+' #%d'%i)
print(len(c))
for key,n in c.most_common(90): print(n,key,ex[key][:80])
