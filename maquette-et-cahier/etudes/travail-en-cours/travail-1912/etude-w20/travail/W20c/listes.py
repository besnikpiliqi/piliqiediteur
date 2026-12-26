import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20c')
from lib import *
ADM='images-module-26/F26.20-menu-du-compte-panneau-administrateur.html'
PRO='images-module-26/F26.20-menu-du-compte-panneau-proprietaire.html'
def model_main(chemin):
    s=lire(chemin)
    if ASIDE.search(s): s=nettoie(s)
    return main_de(s)
def retire_bouton(m,libelle):
    pat=re.compile(r'<button(?:(?!</button>).)*?>(?:(?!</button>).)*?%s(?:<kbd[^>]*>[^<]*</kbd>)?</button>'%re.escape(libelle),re.S)
    r=pat.findall(m); assert len(r)==1,(libelle,len(r))
    return pat.sub('',m,count=1)
def page_liste(dep,nom,label,titre,compte,main,bande_lis,L):
    s=base(dep,titre)
    s=retire_pop(s)
    s=menu_on(s,label)
    s=remplace_main(s,main)
    s=fixc(s)
    s=bande(s,[nouveau(titre,'l’écran « %s » du menu du panneau, vu par %s'%(label,compte),bande_lis[0])]+bande_lis[1:])
    ecrire('images-module-26',nom,s)
    liens(nom,*L)
    print(nom,len(s))
def M(n): return model_main('images-module-26/depart-E26.5-liste-%s-telephone.html'%n)
