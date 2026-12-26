import sys,json,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from bs4 import BeautifulSoup
from commun import *
inv=json.load(open('../inventaire.json'))
nn='17'
pages=[{'page':p['page']} for p in inv['pages']]
src,_=sources(nn,pages)
def ctx(page,idx,up=3,lim=260):
    soup=BeautifulSoup(corps_seul(lire_fichier(src[page][1])),'html.parser')
    el=extraire(soup)[idx]['el']
    n=el
    for _ in range(up):
        if n.parent is not None and n.parent.name not in('body','main','html'): n=n.parent
    t=re.sub(r'\s+',' ',n.get_text(' ',strip=True))
    return t[:lim]
if __name__=='__main__':
    for a in sys.argv[1:]:
        pg,i=a.rsplit(':',1)
        print(a,'→',ctx(pg,int(i)))
