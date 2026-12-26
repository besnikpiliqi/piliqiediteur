import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend')
from cherche import *
roots={'cahier':C}
def rel(p): return os.path.relpath(p,B)
allp=[p for p in files(C)]
act=[p for p in allp if not os.path.relpath(p,C).startswith(('6-','7-'))]
gel=[p for p in allp if os.path.relpath(p,C).startswith(('6-','7-'))]
pl=[P+'/CONSIGNES.md']+[P+'/decoupage/%s.json'%x for x in ('autres','cabinet','etablissement','societe')]+list(files(P+'/donnees'))+list(files(P+'/sortie'))
for nom,lst in (('ACTIF',act),('GELE',gel),('PLAN',pl)):
    tot=0
    print('=====',nom)
    for p in lst:
        r=scan(p)
        if r: print(len(r),os.path.relpath(p,B).replace('maquette/maquette-et-cahier/','')); tot+=len(r)
    print('TOTAL',tot)
