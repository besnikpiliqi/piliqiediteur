"""Pose les fenêtres du dépôt-vente sur la page de l'établissement et met le registre de la société en lecture (--ecrit)."""
import os,re,sys
R='/tmp/claude-0/s/776445562285/scratchpad/'
F=R+'ecrans-manquants/ED4/faire.py'
D1=R+'maquette/maquette-et-cahier/en-cours/images-module-1d/'
src=open(F,encoding='utf-8').read()
g={'__file__':F,'__name__':'depots'}
exec(compile(src[:src.index('if __name__')],'faire','exec'),g)
ECRIT='--ecrit' in sys.argv
OUT=D1 if ECRIT else R+'dossiers-ecrans/essai-depots/'
os.makedirs(OUT,exist_ok=True)
FIN='</div></body></html>'
T={'contrat-de-depot':('Contrat de dépôt','Le contrat signé avec le déposant se lit et s’imprime depuis sa ligne.','l. 83'),
 'prolonger':('Prolonger le dépôt','Le dépôt continue avec une nouvelle date de fin, et un nouveau prix si besoin.','l. 87'),
 'regler-le-deposant':('Régler le déposant','L’objet est vendu : l’établissement note ce qu’il a payé au déposant.','l. 86'),
 'regler-le-deposant-trop':('Régler le déposant · somme trop forte','Un montant plus grand que la somme due est refusé.','l. 86'),
 'rendre-lobjet':('Rendre l’objet','L’objet non vendu repart chez son déposant.','l. 87'),
 'restitution':('Document de restitution','Le document que le déposant signe quand il reprend son objet.','l. 87')}
sorties={}
for o,(t,phrase,ligne) in T.items():
    s=g['Page'](g['DEPOT']+o)
    k=s.position('<div class="pile-m__voile')
    fen=s.corps[k:s.corps.rstrip().rindex(FIN)]
    assert fen.endswith('</div>'); fen=fen[:-6]
    p=g['page_des_depots'](o)
    p.corps=p.corps.rstrip(); assert p.corps.endswith(FIN)
    rep='<div id="app">'; i=p.position(rep)+len(rep)
    p.corps=p.corps[:i]+'<div class="pile-m"><div class="pile-m__page" inert>'+p.corps[i:-len(FIN)]+'</div>'+fen+'</div>'+FIN
    p.annotation(['Chaque geste d’un dépôt se fait dans son établissement (livre-de-police-et-occasion.md l. 87).',
                  phrase+' ('+ligne+')'])
    p.tete=re.sub(r'<title>.*?</title>','<title>Livre de police · '+t+'</title>',p.tete,count=1,flags=re.S)
    ouv,fer=len(re.findall(r'<div\b',p.corps)),p.corps.count('</div>')
    assert ouv==fer,(o,ouv,fer)
    sorties['images-module-12-E12.4-'+o]=p.tete+p.corps
GESTES=re.compile(r'<button class="b q s" type="button">(?:Prolonger|Rendre l’objet|Régler le déposant)</button>')
for o in ('depot-vente','depot-vente-echeance'):
    t=open(D1+'images-module-12-E12.4-'+o+'.html',encoding='utf-8').read()
    u,n=GESTES.subn('',t)
    v=u.replace('Le déposant se règle à part, par « Régler le déposant ».','Chaque geste d’un dépôt se fait dans son établissement, dans son livre de police.')
    if '--ecrit' in sys.argv or n: print(o,n,'gestes ôtés, phrase',u!=v)
    sorties['images-module-12-E12.4-'+o]=v
for n,t in sorties.items():
    open(OUT+n+'.html','w',encoding='utf-8').write(t)
print(len(sorties),'pages →',OUT)
