import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24b')
from commun import *
N='N14.1-ventes-et-achats-case-fermee'
t=open(AV+'images-module-14/'+N+'.html',encoding='utf-8').read()
cc=open(EC+'images-module-14/R14.1-case-close.html',encoding='utf-8').read()
k=t.rfind('<main'); j=t.index('</main>')
main=t[k:j]
a=main.index('<div class="pst"><button type="button" class="b q">Ventes</button>')
assert main.endswith('</div></div>')
old=main[a:-len('</div></div>')]
msg=re.search(r'<div class="co info">(<svg.*?</svg>)<div class="cot"><b>(.*?)</b><p>(.*?)</p></div></div>',old,re.S)
ic,tit,txt=msg.groups()
assert tit=='Non accordé par Troc Multimédia.'
# onglets : ceux de R14.1-case-close (mêmes nombres) 
seg=re.search(r'<div class="cpt-hd"><div class="cx-seg cpt-j".*?</div></div>',cc,re.S).group(0)
assert seg.count('class="ferme"')==2
seg=seg.replace('<span class="n">Non accordé</span>','<span class="n"> · non accordé</span>')
assert seg.count(' · non accordé')==2
vide=f'<div class="cpt-vide">{resize(ic,20)}<div class="cpt-vt"><b>{tit}</b><span>{txt}</span></div></div>'
nmain=main[:a]+f'<section class="cpt-card">{seg}{vide}</section></div></div>'
nt=t[:k]+nmain+t[j:]
nt=ajoute_style(nt,css_commun())
nt=met_bande(nt,LI_VUE,[('un journal fermé reste dans la liste, grisé et dit « non accordé »','un journal fermé reste dans les onglets, grisé et dit « non accordé »')])
assert nt.rstrip().endswith('</html>')
ecrit(EC+'images-module-14/'+N+'.html',nt)
print('ok',len(t),len(nt))
