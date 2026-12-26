import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24a')
import refaire
from refaire import *
from commun import *
GEN=('journaux en onglets à puces de nombre, tableau qui devient des fiches au téléphone.','journaux en onglets à puces de nombre, dans une seule carte avec leur tableau, qui devient des fiches au téléphone.')
PAGES=[
 ('images-module-14','R14.1-journal-achats',{}),
 ('images-module-14','R14.1-journal-encaissements',{}),
 ('images-module-14','R14.1-journal-clotures',{'rep':[('se listent sous la ligne et chacun s’ouvre','se listent sous le tableau, dans la même carte, et chacun s’ouvre')]}),
 ('images-module-23','R23.1-ventes-et-achats-encaissements-paiement-en-ligne',{'nogen':True}),
 ('images-module-23','R23.1-ventes-et-achats-clotures-paiement-en-ligne',{'nogen':True}),
 ('images-module-14','R14.1-case-close',{'ferme':True,'client':'Troc Multimédia','rep':[('un journal fermé reste dans la liste, grisé, avec','un journal fermé reste dans les onglets, grisé, avec')]}),
 ('images-module-14','R14.1-huit-cases-fermees',{'ferme':True,'client':'Lebrun Mobile','suivant':True,'nogen':True}),
 ('images-module-14','R14.1-cabinet-non-verifie',{'ferme':True,'nogen':True}),
 ('images-module-14','R14.1-societe-suspendue',{'suspendue':True,'nogen':True,'rep':[('la lecture continue, avec un bandeau.','la lecture continue, avec un bandeau ; le journal « Ventes » montré est celui de R14.1-journal-ventes, même dossier et même mois.')]}),
]
sel=sys.argv[1:] 
for dos,n,cfg in PAGES:
    if sel and n not in sel: continue
    t=open(AV+dos+'/'+n+'.html',encoding='utf-8').read()
    i0=t.index('<div class="bar14">')
    if cfg.get('suspendue'):
        i=t.index('<div class="jx14"'); j=t.index('</div></main>')
        vt=open(EC+'images-module-14/R14.1-journal-ventes.html',encoding='utf-8').read()
        a=vt.index('<section class="cpt-card" data-journal="ventes">'); b=vt.index('</div></main>')
        card=vt[a:b]
        # les onglets viennent de la page de départ : mêmes nombres (60, 6, 158, 52)
        old=t[i:j]; assert re.findall(r'<small>(\d+)</small>',old)==['60','6','158','52']
        assert re.findall(r'<span class="n">(\d+)</span>',card)==['60','6','158','52']
    else:
        suivant=''
        if cfg.get('suivant'):
            i=t.index('<div class="jx14"'); j=t.index('</div></main>')
            m=re.search(r'<div class="barre-outils"><a class="bouton bouton--secondaire" href="#">(<svg.*?</svg>)(Ouvrir « Mois par mois »)</a></div>',t[i:j],re.S)
            suivant=f'<div class="cpt-plus"><button type="button" class="fi-btn gray sm">{resize(m.group(1),20)}{m.group(2)}</button></div>'
        i,j,card=vue_nouvelle(t,cfg.get('client'),cfg.get('ferme',False),suivant)
    nt=t[:i]+card+t[j:]
    # R23 : marques de travail
    nt=nt.replace(' style="outline:2px dashed var(--m1-accent-trait);outline-offset:2px"','')
    nt=re.sub(r'<span class="ajout ajout--inline" data-etiquette="Ajout">','<span>',nt)
    nt=nt.replace('class="tab13__ligne p23-ajl"','class="tab13__ligne"')
    nt=ajoute_style(nt,CSS_COMMUN)
    rep=list(cfg.get('rep',[]))
    if not cfg.get('nogen') and GEN[0] in nt: rep.append(GEN)
    nt=met_bande(nt,LI_VUE,rep)
    open(EC+dos+'/'+n+'.html','w',encoding='utf-8').write(nt)
    print('ok',n,len(t),len(nt))
