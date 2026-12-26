import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24b')
from commun import *
N='N14.1-ventes-et-achats-journaux'
t=open(AV+'images-module-14/'+N+'.html',encoding='utf-8').read()
ja=open(EC+'images-module-14/R14.1-journal-achats.html',encoding='utf-8').read()
k=t.rfind('<main'); j=t.index('</main>')
main=t[k:j]
# 1) ce qui vient avant les choix (inchangé) ; 2) rangée des quatre journaux et ancienne carte
a=main.index('<div class="pst"><button type="button" class="b q">Ventes</button>')
b=main.index('<section class="card">')
assert main.endswith('</section></div></div>')
carte_old=main[b:-len('</div></div>')]
# garde-fous : les huit lignes de la page sont celles de la carte refaite
nouv=ja[ja.index('<section class="cpt-card">'):ja.index('</main>')]
assert nouv.endswith('</section></div>')
nouv=nouv[:-len('</div>')]
for x in re.findall(r'<span class="mono">([^<]*)</span>',carte_old):
    assert x in nouv,x
assert 'Achats · novembre 2027' in nouv and re.findall(r'<span class="n">(\d+)</span>',nouv)==['41','8','63','26']
nmain=main[:a]+nouv+'</div></div>'
nt=t[:k]+nmain+t[j:]
nt=ajoute_style(nt,css_commun())
nt=met_bande(nt,LI_VUE)
assert nt.rstrip().endswith('</html>')
ecrit(EC+'images-module-14/'+N+'.html',nt)
print('ok',len(t),len(nt))
