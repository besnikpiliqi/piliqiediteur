import sys, collections
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
import reindexer as RX
from commun_v24 import *
lignes=lire(I+'lignes.json')
c=collections.Counter(); ex={}; lab=collections.Counter()
for nn in PARTS:
    iv={p['page']:p for p in avant('parties/%s/inventaire.json'%nn)['pages']}
    ine={p['page']:p for p in lire(MOT+'parties/%s/inventaire.json'%nn)['pages']}
    for pg,p in ine.items():
        if pg not in iv: continue
        l=lignes[nn][pg]
        cv=[(a,b,x,tuple(d)) for a,b,x,d in l['v']]; cn=[(a,b,x,tuple(d)) for a,b,x,d in l['n']]
        car=RX.apparier(iv[pg]['elements'],p['elements'],cv,cn)
        ven=[j for j in range(len(p['elements'])) if j not in car.values()]
        for e in iv[pg]['elements']:
            if e['i'] not in car and e['zone']!='note':
                k=(e['zone'],RX.norm(e['libelle'])[:40]); c[k]+=1; ex.setdefault(k,(nn,pg,e['i'],[(p['elements'][j]['zone'],p['elements'][j]['libelle'][:30]) for j in ven][:6]))
        for i,j in car.items():
            a,b=iv[pg]['elements'][i],p['elements'][j]
            if a['zone']!='menu' and RX.sans_chiffres(RX.norm(a['libelle']))!=RX.sans_chiffres(RX.norm(b['libelle'])):
                lab[(RX.norm(a['libelle'])[:40],RX.norm(b['libelle'])[:40])]+=1
print(sum(c.values()))
for k,n in c.most_common(60): print(n,k,ex[k])
print('libellés changés',sum(lab.values())); print(lab.most_common(40))
