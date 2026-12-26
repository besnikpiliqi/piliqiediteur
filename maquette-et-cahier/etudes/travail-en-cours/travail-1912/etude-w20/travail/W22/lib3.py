import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from lib2 import *
D17='images-module-17/'
D16='images-module-16/'
SRC={'paul':'images-module-17/R17.2-revision-cycles-et-visas','ines':'images-module-16/R16.4-banque-tenue-par-mon-cabinet','claire':'images-module-17/N17.6-lettre-de-mission-modele-et-rubriques','sarah':'images-module-16/R16.3-pieces-assistante'}
def set_tab(s,actif):
    j=s.rfind('</style>'); a=s.index('<div class="bloc-onglets13">',j); b=s.index('</div></div>',a)
    blk=s[a:b].replace(' filtre--actif','')
    assert '>%s</button>'%actif in blk,(actif)
    blk=blk.replace('class="filtre">%s</button>'%actif,'class="filtre filtre--actif">%s</button>'%actif)
    return s[:a]+blk+s[b:]
def dossier(compte,actif,contenu,role=None,sans_ines=False):
    s=lire(SRC[compte]); j=s.rfind('</style>')
    i=s.index('<p class="roles-ici13">',j); e=s.index('</p>',i)+4
    if role: s=s[:i]+role+s[e:]; e=i+len(role)
    k=s.rfind('</div></main>')
    s=s[:e]+contenu+s[k:]
    s=set_tab(s,actif)
    if sans_ines:
        n=s.count('<span class="av13" title="Inès B.">IB</span>'); assert n==1
        s=s.replace('<span class="av13" title="Inès B.">IB</span>','')
    return s
def mkd(dossier_,nom,id_,tg,sorte,quoi,regles,s,lis,compte_txt,css='',hautes=False,fenetre=None):
    if fenetre: s=avec_fenetre(s,fenetre)
    s=finalise(s,tg+' · PILIQI',lis,css)
    s=set_desc(s,'%s : %s'%(tg,quoi))
    if hautes: s=haute(s)
    ecrit(dossier_,nom,s,{'id':id_,'titre':tg,'compte':compte_txt,'sorte':sorte,'quoi':quoi,'regles':regles})
