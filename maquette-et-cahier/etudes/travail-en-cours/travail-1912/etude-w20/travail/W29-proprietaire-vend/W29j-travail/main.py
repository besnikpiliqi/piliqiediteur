import os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
AV='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/avant/W29j/'
def rep(s,a,b):
    n=s.count(a)
    assert n==1,(n,a[:80])
    return s.replace(a,b,1)
caisse="<li><b>Changé</b> · « Caisse » en tête du groupe « Ventes » du menu : le propriétaire vend d'office dans chaque établissement de sa société (comptes-et-equipe.md l. 33 ; caisse-et-clotures.md l. 18).</li>"
paie="<li><b>Changé</b> · « Nouveau paiement » : le propriétaire enregistre les encaissements dans chaque établissement (comptes-et-equipe.md l. 33 ; paiements-et-avoirs.md l. 31).</li>"
def band(s,f):
    a=s.find('<aside class="annotation"'); b=s.find('</aside>',a)
    assert a>0 and s.count('<aside class="annotation"')==1
    return a,b
# C8
f='images-module-26/N26.20-devis-panneau-etablissement-vue-s-haddad-proprie.html'
s=open(EC+f,encoding='utf-8').read()
assert os.path.exists(AV+f.replace('/','__'))
s=rep(s,', que « Je vends moi-même ici » soit cochée ou non (comptes-et-equipe.md l. 35).',' (comptes-et-equipe.md l. 35).')
s=rep(s,' (comptes-et-equipe.md l. 35).</li></ul></aside>',' (comptes-et-equipe.md l. 35).</li>'+caisse+'</ul></aside>')
open(EC+f,'w',encoding='utf-8').write(s)
# C12
f='images-module-26/N26.20-paiements-panneau-etablissement-vue-s-haddad-pro.html'
s=open(EC+f,encoding='utf-8').read()
assert os.path.exists(AV+f.replace('/','__'))
ref=open(EC+'images-module-06/N6.10-paiements-etablissement-montreuil-vu-s-haddad-pr.html',encoding='utf-8').read()
i=ref.find('<div class="acts"><button aria-keyshortcuts="N"'); j=ref.find('</button></div></header>',i)
assert i>0 and j>i
btn=ref[i+len('<div class="acts">'):j+len('</button>')]
assert 'Nouveau paiement' in btn and '"g":"MTR"' in btn and len(btn)<900
s=rep(s,'<h1>Paiements</h1></div><div class="acts"></div></header>','<h1>Paiements</h1></div><div class="acts">'+btn+'</div></header>')
s=rep(s,'(comptes-et-equipe.md l. 34 et l. 35 ; paiements-et-avoirs.md).','(comptes-et-equipe.md l. 33 et l. 35 ; paiements-et-avoirs.md l. 31).')
a=s.find('<li><b>Ajout</b> · « Nouveau paiement » n’est pas montré')
b=s.find('</li></ul></aside>',a)
assert a>0 and b>a and s[a+4:b].count('<li')==0
s=s[:a]+caisse+paie+s[b+len('</li>'):]
open(EC+f,'w',encoding='utf-8').write(s)
print(btn)
