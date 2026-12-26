"""Version 24 : une entrée de menu portée vers la page d'un autre compte (règle 7 du vérificateur) est reliée à celle du
même compte, sinon laissée à relier.py."""
import sys, re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration')
from commun_v24 import *
parties=sys.argv[1:]
for nn in parties:
    s=open(I+'c/v-%s.txt'%nn).read(); inv,dec=decisions.charger(nn); P={p['page']:p for p in inv['pages']}
    neuves=[]; mauvaises=set()
    for pg,i,lib,cible in re.findall(r'^   (\S+) #(\d+) « (.*?) » : entrée de menu ou d\'en-tête vers (\S+), qui',s,re.M):
        i=int(i); e=P[pg]['elements'][i]; compte=P[pg]['compte']
        if nn=='14' and lib=='Ventes et achats': d={'decision':'page','cible':'N14.1-ventes-et-achats-piece-ouverte'}
        elif nn=='16' and compte.startswith('CD') and lib.startswith('0388'): d={'decision':'page','cible':'R16.4-recettes-et-depenses'}
        elif nn=='18' and compte.startswith('IB') and lib.startswith('0731'):
            d={'decision':'hors','cible_hors':'16:N16.1-dossier-cafe-rivoli-vu-ib-ines-b'}
        else: d={'decision':'hors','cible_hors':None}
        d.update(raison='Vague C : entrée de menu du compte de la page',page=pg,index=i,libelle=e['libelle'],w20='vagueC',w16='nouveau')
        neuves.append(d); mauvaises.add((e.get('cle'),cible))
    cles={(x['page'],x['index']) for x in neuves}
    dec['elements']=[x for x in dec['elements'] if (x['page'],x['index']) not in cles]+neuves
    avant_r=len(dec.get('regles',[]))
    dec['regles']=[r for r in dec.get('regles',[]) if not (isinstance(r,dict) and (r.get('cle'),r.get('cible')) in mauvaises)]
    ecrire(MOT+'parties/%s/decisions.json'%nn,dec)
    w=lire(MOT+'parties/%s/w20.json'%nn); w['entrees']=[x for x in w['entrees'] if (x['page'],x['index']) not in cles]+neuves
    ecrire(MOT+'parties/%s/w20.json'%nn,w)
    print(nn,len(neuves),'entrées,',avant_r-len(dec['regles']),'règles ôtées, erreurs',decisions.fusionner(inv,dec)[1][:3])
