import sys, collections
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
X=Remplacements()
print(len(X.parties_pages), collections.Counter(X.comment.values()))
for k in X.parties_pages:
    if X.comment[k]!='table': print(X.comment[k],k,'->',X.carte[k], '| table:', (X.vers.get(X.src_v.get(k)) or '')[:70])
ecrire(I+'remplacements.json', {'%s:%s'%k: (('%s:%s'%v) if v else None) for k,v in X.carte.items()})
print('neuves', [k for k in X.neuf if k not in X.vieux])
