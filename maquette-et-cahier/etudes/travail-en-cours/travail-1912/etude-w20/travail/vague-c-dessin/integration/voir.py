"""python3 -I voir.py nn:page [nn:page...] : éléments hors menu et en-tête avec leur ligne et leur décision."""
import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
L=lire(I+'lignes.json'); C={}
for a in sys.argv[1:]:
    nn,pg=a.split(':',1)
    if nn not in C:
        inv,dec=decisions.charger(nn); C[nn]=({p['page']:p for p in inv['pages']}, decisions.fusionner(inv,dec)[0])
    p,fin=C[nn]
    if pg not in L.get(nn,{}):
        import reindexer as X
        L.setdefault(nn,{})[pg]={'n':X.lire_neuf(sources_presentes(nn)[pg])}
    print('##',a,'|',p[pg]['compte'][:50],'|',p[pg]['titre'][:60])
    vu=None
    for e in p[pg]['elements']:
        if e['zone'] in ('menu','entete','note'): continue
        x=fin[pg][e['i']]
        t=x.get('cible') or x.get('cible_hors') or x.get('ecran') or ''
        lg=L[nn][pg]['n'][e['i']][2][:100]
        print(' %d %s «%s» %s %s%s'%(e['i'],e['zone'][0],commun.norm(e['libelle'])[:40],x.get('action') or '??',str(t)[:60], (' || '+lg) if lg!=commun.norm(e['libelle']) and x.get('action') in (None,) else ''))
