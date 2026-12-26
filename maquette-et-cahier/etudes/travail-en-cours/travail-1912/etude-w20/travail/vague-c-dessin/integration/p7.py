import sys, re, collections
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
N=pages_nouveau(); c=collections.Counter(); ex=collections.defaultdict(list)
for nn in PARTS:
    inv,dec=decisions.charger(nn); fin=decisions.fusionner(inv,dec)[0]
    for p in inv['pages']:
        for e in p['elements']:
            x=fin[p['page']][e['i']]; lib=commun.norm(e['libelle'])
            if lib=='Caisse':
                k=(e['zone'],x['action'],x.get('cible') or x.get('cible_hors') or x.get('ecran'),p['compte'][:40],p['sp']); c[k]+=1; ex[k].append(nn+':'+p['page'])
for k,v in c.most_common(20): print(v,k,ex[k][0])
print('--- pages avec menu Caisse actif')
for k,p in N.items():
    if 'Caisse' in p['menu_actif']: print(k, p['compte'][:40], p['sp'], p['a_fenetre'], p['titre'][:50])
