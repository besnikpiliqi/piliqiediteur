import sys, collections
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
X=Remplacements()
rel=avant('_reliure.json')['liens']
inc=collections.defaultdict(list)
for nn in PARTS:
    inv=avant('parties/%s/inventaire.json'%nn); dec=avant('parties/%s/decisions.json'%nn,{})
    fin,err,_=decisions.fusionner(inv,dec)
    for p in inv['pages']:
        if (nn,p['page']) not in X.neuf: continue
        for e in p['elements']:
            x=fin[p['page']][e['i']]; t=None
            r=rel.get(nn,{}).get(p['page'],{}).get(str(e['i']))
            if x['action']=='page': t=(nn,x['cible'])
            elif x['action']=='hors':
                s=(r[:-2] if r and r.endswith('|x') else r) or x.get('cible_hors')
                if s and ':' in s: t=tuple(s.split(':',1))
            if t and t not in X.neuf and t in X.vieux: inc[t].append((nn,p['page'],e['i'],e['zone'],e['libelle'][:40]))
tot=sum(map(len,inc.values()))
print('liens depuis les pages restantes vers des pages parties :',tot,'vers',len(inc),'pages')
for k,v in sorted(inc.items(), key=lambda t:-len(t[1])):
    if X.comment[k]!='table' or len(v)>40 or (X.carte[k] is None):
        print(len(v), k, '->', X.carte[k], v[:2])
