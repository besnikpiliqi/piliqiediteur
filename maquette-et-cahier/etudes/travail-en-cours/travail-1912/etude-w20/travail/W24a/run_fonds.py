import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24a')
from commun import *
FONDS=[('R14.1-fenetre-facture-d-achat','R14.1-journal-achats'),('R14.1-fenetre-facture-d-achat-piece-manquante','R14.1-journal-achats'),('R14.1-fenetre-rachat','R14.1-journal-achats'),('R14.1-fenetre-piece-en-question','R14.1-journal-achats'),('R14.1-fenetre-encaissements','R14.1-journal-encaissements')]
def vue(t): return t[t.index('<div class="bar14">'):t.index('</main>')]
for n,base in FONDS:
    t=open(AV+'images-module-14/'+n+'.html',encoding='utf-8').read()
    ob=open(AV+'images-module-14/'+base+'.html',encoding='utf-8').read()
    nb=open(EC+'images-module-14/'+base+'.html',encoding='utf-8').read()
    assert vue(t)==vue(ob),n
    i=t.index('<div class="bar14">'); j=t.index('</main>')
    nt=t[:i]+vue(nb)+t[j:]
    nt=ajoute_style(nt,CSS_COMMUN)
    nt=met_bande(nt,LI_FOND%base,[])
    open(EC+'images-module-14/'+n+'.html','w',encoding='utf-8').write(nt)
    print('ok',n,len(t),len(nt))
