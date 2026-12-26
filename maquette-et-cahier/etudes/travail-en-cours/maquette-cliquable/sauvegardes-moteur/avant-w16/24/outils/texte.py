import json,sys,os
from bs4 import BeautifulSoup
src=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/24/sources.json'))
def texte(n,lim=2500,sans_menu=True):
    v=src[n]; f=v if isinstance(v,str) else v[1]
    s=BeautifulSoup(open(f).read(),'html.parser')
    for t in s(['style','script']): t.decompose()
    for t in s.select('nav.side'): 
        if sans_menu: t.decompose()
    for t in s.select('header.top'): t.decompose()
    for t in s.select('aside'):
        if 'annotation' in ' '.join(t.get('class',[])): t.decompose()
    x=' '.join(s.get_text(' ',strip=True).split())
    return x[:lim]
if __name__=='__main__':
    lim=int(sys.argv[1])
    for n in sys.argv[2:]:
        print('==',n); print(texte(n,lim))
