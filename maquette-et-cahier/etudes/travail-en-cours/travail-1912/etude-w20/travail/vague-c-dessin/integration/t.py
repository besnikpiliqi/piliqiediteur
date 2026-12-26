import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
X=Remplacements()
for k in [('15','R15.1-echanges-consultation'),('14','R14.3-stock-et-occasions-retire'),('26b','F26.22-R13.1-accueil-proprietaire'),('26b','F26.22-R13.3-dossiers-proprietaire')]:
    p=X.vieux.get(k) or X.neuf.get(k)
    print(k, p and (p['compte'],p['titre'],p['menu_actif'],p['ecran']), k in X.neuf)
for k,p in X.neuf.items():
    if k[0] in ('15','14') and ('changes' in p['titre'] and k[0]=='15' and commun.famille_du_compte(p['compte'])=='cabinet' or k[0]=='14' and 'Stock' in p['titre']):
        print('  ',k,p['compte'][:40],p['titre'][:70],p['menu_actif'])
