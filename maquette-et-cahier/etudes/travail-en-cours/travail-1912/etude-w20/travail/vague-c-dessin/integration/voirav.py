"""python3 -I voirav.py nn:page : la page d'avant (ligne et décision)."""
import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
L=lire(I+'lignes.json')
for a in sys.argv[1:]:
    nn,pg=a.split(':',1)
    inv=avant('parties/%s/inventaire.json'%nn); fin=decisions.fusionner(inv,avant('parties/%s/decisions.json'%nn))[0]
    p={x['page']:x for x in inv['pages']}[pg]
    print('## AVANT',a,'|',p['compte'][:50],'|',p['titre'][:60])
    for e in p['elements']:
        if e['zone'] in ('menu','entete','note'): continue
        x=fin[pg][e['i']]; t=x.get('cible') or x.get('cible_hors') or x.get('ecran') or ''
        print(' %d %s «%s» %s %s'%(e['i'],e['zone'][0],commun.norm(e['libelle'])[:30],x.get('action'),str(t)[:60]))
