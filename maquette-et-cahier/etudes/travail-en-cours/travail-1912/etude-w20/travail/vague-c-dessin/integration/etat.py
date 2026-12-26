"""Éléments encore « à décider » et erreurs de décision, pour les 36 parties."""
import collections, sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
tot=collections.Counter(); agg=collections.defaultdict(list); neuves=collections.Counter()
AV_=pages_avant(); NV={k for k in pages_nouveau() if k not in AV_}
for nn in PARTS:
    inv,dec=decisions.charger(nn); fin,err,_=decisions.fusionner(inv,dec)
    for x in err[:5]: print(nn,'ERREUR',x)
    tot['erreurs']+=len(err)
    for p in inv['pages']:
        for e in p['elements']:
            if fin[p['page']][e['i']]['source']=='a_decider':
                n=(nn,p['page']) in NV
                tot['neuves' if n else 'anciennes']+=1
                agg[(e['zone'], commun.norm(e['libelle'])[:45])].append('%s:%s#%d'%(nn,p['page'],e['i']))
print(dict(tot), 'gestes distincts', len(agg))
m=int(sys.argv[1]) if len(sys.argv)>1 else 60
for k,v in sorted(agg.items(), key=lambda t:-len(t[1]))[:m]: print(len(v),k,v[0])
ecrire(I+'a-decider.json', {'%s|%s'%k:v for k,v in agg.items()})
