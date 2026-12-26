import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/W29j-travail')
from css import LX, ajoute
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-26/'
# C1 : le bloc « Retiré » du menu du compte n'est qu'une marque de travail (la bande dit déjà ce qui est retiré)
p=EC+'F26.20-menu-du-compte-panneau-proprietaire.html'
s=open(p,encoding='utf-8').read()
a=s.find('<span style="display:block;margin:20px 0 8px;padding:8px 10px;color:var(--tx3);font-size:13.5px">« Administration de la société »')
fin='avec les autres établissements</span><div class="sep"></div>'
b=s.find(fin,a)
assert a>0 and b>a and b-a<400 and s.count(fin)==1
s=s[:a]+s[b+len(fin):]
open(p,'w',encoding='utf-8').write(s)
# C2, C8 : montants et dates coupés au milieu à 1 280 px
for n in ['N26.20-avoirs-fournisseur-panneau-etablissement-vue-s-h','N26.20-devis-panneau-etablissement-vue-s-haddad-proprie']:
    p=EC+n+'.html'; s=open(p,encoding='utf-8').read()
    assert 'lx-t' in s and LX not in s
    open(p,'w',encoding='utf-8').write(ajoute(s,LX))
