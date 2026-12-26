import sys,json,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import *
from bs4 import BeautifulSoup
inv=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/1c/inventaire.json'))
pages={p['page']:p for p in inv['pages']}
nom=sys.argv[1]; idxs=[int(x) for x in sys.argv[2:]]
B='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
m=re.match(r'images-module-([^-]+)-(.*)$',nom)
f=B+'images-module-1d/'+nom+'.html'
import os
if not os.path.exists(f): f=B+'images-module-1c/'+nom+'.html'
if not os.path.exists(f): f=B+'images-module-%s/%s.html'%(m.group(1),m.group(2))
soup=BeautifulSoup(open(f).read(),'html.parser')
els=extraire(soup)
for i in idxs:
    e=els[i]
    el=e['el'] if isinstance(e,dict) else e[1]
    t=el
    for _ in range(3):
        if t.parent is not None and t.parent.name not in ('body','main'): t=t.parent
    print(i,pages[nom]['elements'][i]['libelle'],'::',norm(t.get_text(' '))[:300])
