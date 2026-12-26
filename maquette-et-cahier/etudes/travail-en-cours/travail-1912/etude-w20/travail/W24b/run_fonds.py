import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24b')
from commun import *
base=open(EC+'images-module-14/R14.1-journal-ventes.html',encoding='utf-8').read()
def vue(t): return t[t.index('<div class="bar14">'):t.index('</main>')]
css=css_commun()
for n in ['R14.1-export','R14.1-zip-du-mois']:
    t=open(AV+'images-module-14/'+n+'.html',encoding='utf-8').read()
    i=t.index('<div class="bar14">'); j=t.index('</main>')
    nt=t[:i]+vue(base)+t[j:]
    nt=ajoute_style(nt,css)
    nt=met_bande(nt,LI_FOND)
    assert nt.endswith('</html>') or nt.rstrip().endswith('</html>')
    ecrit(EC+'images-module-14/'+n+'.html',nt)
    print('ok',n,len(t),len(nt))
