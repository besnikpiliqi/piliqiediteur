import json,sys
from bs4 import BeautifulSoup
src=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/23/sources.json'))
for n in sys.argv[2:]:
    f=src[n]; f=f if isinstance(f,str) else f[1]
    s=BeautifulSoup(open(f).read(),'html.parser')
    d=s.select_one('[role=dialog]')
    print('==',n); print(' '.join(d.get_text(' ',strip=True).split())[:int(sys.argv[1])] if d else 'PAS DE FENETRE')
