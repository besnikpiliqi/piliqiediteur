import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20e')
from lib import *
D='images-module-11'

def e158():
    m=load(D+'/N11.4-grand-livre-telecharger.html')
    j=m.index('<div class="fenetre__corps">')+len('<div class="fenetre__corps">'); k=m.index('<div class="fenetre__pied">')
    corps=m[j:k].rstrip()
    assert corps.endswith('</div>'); corps=corps[:-6]
    pied=('<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">'+ICON_DL18+'Télécharger</a>')
    s=load(D+'/C11.1-grand-livre-de-l-expert-comptable-declare.html')
    s=set_title(s,'Télécharger le grand livre · expert-comptable déclaré · PILIQI')
    s=strip_marks(s); s=ensure_marque(s)
    s=set_band(s,[nouveau('Télécharger le grand livre','la fenêtre « Télécharger » du grand livre du compte 411, ouverte par C. Martin, expert-comptable déclaré de SAS Mobile Express, au choix PDF, CSV ou XLSX','comptabilite.md l. 35'),
      ajout('le grand livre s’édite en PDF, centralisé par mois ; le CSV a une ligne par écriture ; le tableur désamorce les cellules qui commenceraient par =, +, - ou @','comptabilite.md l. 35'),
      ajout('l’expert-comptable déclaré a, sur la comptabilité de la société, les mêmes droits que le propriétaire, donc le même téléchargement ; chaque téléchargement s’inscrit au journal d’audit de la société','comptabilite.md l. 14')])
    s=add_voile(s,voile('Télécharger le grand livre','411 · Clients',corps,pied,icone=ICON_DL))
    write(D,'N11.1-fenetre-telecharger-grand-livre-vu-expert-compta',s)
    n='N11.1-fenetre-telecharger-grand-livre-vu-expert-compta'
    lien(n,'Fermer','depart'); lien(n,'Annuler','depart'); lien(n,'Télécharger','depart')
    for l in ('PDF','CSV','XLSX'): lien(n,l,'affichage')


def e156():
    mod=load(D+'/N11.7-banque-operations-a-affecter.html')
    m=mod[mod.index('<main'):mod.index('</main>')+7]
    # pas d'import de relevé : seuls le propriétaire et l'administrateur de tous les établissements le font
    m,n=re.subn(r'<a class="bouton bouton--principal" href="#"><svg.*?</svg>Importer un relevé</a>','',m,count=1,flags=re.S); assert n==1
    # pas de colonne « Cabinet » : le partage est celui du propriétaire avec son cabinet
    m=rep(m,'<th class="">Cabinet</th>','')
    m,n=re.subn(r'<td class="" data-l="Cabinet">.*?</td>','',m,count=1,flags=re.S); assert n==1
    # références de documents : texte simple (aucun écran de ce compte à ouvrir)
    m=re.sub(r'<a class="lien-action" href="#">([^<]*)</a>',r'\1',m)
    # liens des gestes
    out=[];pos=0
    sec=m.index('Remboursements à rapprocher</h2>')
    cibles=[]
    for mm in re.finditer(r'>Affecter</a>|Contre-passer l’affectation</button>',m):
        if mm.group(0).startswith('>Affecter'):
            if mm.start()>sec: c='11:N11.7-affecter-un-remboursement'
            else:
                row=m[m.rindex('<tr',0,mm.start()):mm.start()]
                c='11:N11.7-affecter-a-classer' if 'À classer' in row else '11:N11.7-affecter-une-operation'
            cibles.append(('Affecter',c))
        else: cibles.append(('Contre-passer l’affectation','11:N11.7-contre-passer-l-affectation'))
    s=load(D+'/C11.1-fec-de-l-expert-comptable-declare.html')
    s=set_title(s,'Banque de la société · expert-comptable déclaré · PILIQI')
    s=swap_main(s,m[len('<main class="main" id="main">') if m.startswith('<main class="main" id="main">') else m.index('>')+1:-len('</main>')])
    s=menu_on(s,'Banque')
    s=strip_marks(s); s=ensure_marque(s)
    s=set_band(s,[nouveau('Banque de la société','la banque de SAS Mobile Express lue et affectée par C. Martin, expert-comptable déclaré : comptes, relevés importés, opérations à affecter, remboursements à rapprocher','comptabilite-cloture-banque-et-tresorerie.md l. 39'),
      ajout('le partage « banque en lecture seule » ouvre les relevés de la société à l’expert-comptable déclaré ; il affecte les opérations, comme le propriétaire, quand il tient la comptabilité','comptabilite-cloture-banque-et-tresorerie.md l. 39 ; comptabilite.md l. 19'),
      ajout('pas de bouton « Importer un relevé » : seuls le propriétaire et l’administrateur de tous les établissements déposent un fichier','comptabilite-cloture-banque-et-tresorerie.md l. 35'),
      ajout('la liste « Remboursements à rapprocher » et l’alerte du compte 4711 vont à qui voit la banque de la société','comptabilite.md l. 64 ; comptabilite-cloture-banque-et-tresorerie.md l. 40')])
    n='N11.1-banque-societe-vue-expert-comptable-declare-c-ma'
    write(D,n,s)
    lien(n,'Télécharger','affichage')
    for l,c in cibles: lien(n,l,c)
    for l in ('Toutes','À affecter','Affectées','À classer'): pass
    return s

def build():
    e158(); e156()
