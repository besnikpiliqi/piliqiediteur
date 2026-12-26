import sys,json
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import *
NN=sys.argv[1]
src=json.load(open(f'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/{NN}/sources.json'))
for page in sys.argv[3:]:
    f=src[page]; f=f if isinstance(f,str) else f[1]
    soup=BeautifulSoup(corps_seul(lire_fichier(f)),'html.parser')
    for t in soup.select('nav.side,header.top,footer'): t.decompose()
    for t in soup.find_all(['style','script']): t.decompose()
    for inp in soup.find_all('input'):
        v=inp.get('value'); 
        if v: inp.replace_with(f'[{v}]')
    print('==',page,'|',' '.join(soup.get_text(' ',strip=True).split())[:int(sys.argv[2])])
