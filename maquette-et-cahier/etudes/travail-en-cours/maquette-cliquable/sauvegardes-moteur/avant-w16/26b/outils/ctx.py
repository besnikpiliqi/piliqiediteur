import sys,json,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import commun
from bs4 import BeautifulSoup
nn="26b"
pg=commun.galerie(nn)
src,_=commun.sources(nn,pg[1])
def ctx(page,idxs,up=4):
    soup=BeautifulSoup(commun.corps_seul(commun.lire_fichier(src[page][1])),'html.parser')
    el=commun.extraire(soup)
    for i in idxs:
        e=el[i]['el']; node=e
        for _ in range(up):
            if node.parent is None or node.parent.name in('body','main'): break
            node=node.parent
            t=commun.norm(node.get_text(' '))
            if len(t)>40 and node is not e: break
        print(i,repr(commun.norm(e.get_text(' '))[:30]),'<-',commun.norm(node.get_text(' '))[:230])
if __name__=='__main__':
    ctx(sys.argv[1],[int(x) for x in sys.argv[2:]])
