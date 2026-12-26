"""Corrections de texte des pages existantes de la maquette. --essai | --ecrit"""
import re,glob,os,sys
from collections import Counter,defaultdict
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
S=r'(?:(?!</svg>).)*'
C=Counter(); PAGES=defaultdict(set)
_t=open(E+'images-module-25/N25.8-liberer-un-siret-saisi-par-erreur.html',encoding='utf8').read()
_j=_t.index('Ce geste se prépare ici ; un autre'); _i=_t.rindex('<div class="',0,_t.rindex('<svg',0,_j)); NOTE=_t[_i:_t.index('<div class="p24-btns">',_j)]
def base(p):
    n=os.path.basename(p)[:-5]; return re.sub(r'^images-module-[0-9]+[a-z]?(?:-exemples)?-','',n)
def sub(b,rx,neuf,p,nom,flags=re.S):
    n,k=re.subn(rx,neuf,b,flags=flags)
    if k: C[nom]+=k; PAGES[nom].add(p)
    return n
_r=open(E+'images-module-16/R16.4-recettes-et-depenses.html',encoding='utf8').read(); _r=_r[_r.index('<body'):]
def importer(b,p):
    if 'recettes et dépenses' in b: return b
    v=b[b.index('<div class="voile voile--centre">'):b.rindex('</div></body>')]
    v=v.replace('Hôtel des Tilleuls · banque non partagée','Dr A. K. · recettes et dépenses, sans partage de la banque').replace('Banque Exemple · compte courant · 512000','Compte professionnel du Dr A. K.').replace('releve-banque-exemple-2027-11.xml','releve-novembre-2027.xml')
    i=v.find('<span>Solde de début')
    if i>0:
        d=v.rindex('<li>',0,i); f=v.index('</ul>',i)
        li=v[d:v.index('</li>',d)+5]
        v=v[:d]+re.sub(r'<span>Solde de début.*?</small>','<span>46 opérations</span><small>Les libellés des crédits sont masqués dès l’import</small>',li,flags=re.S)+v[f:]
    r=_r
    for a,z in (('Les lignes viennent de la banque que le Dr A. K. partage.','Le Dr A. K. ne partage pas sa banque : les lignes viennent des relevés que vous importez ici, pour cet outil seul.'),
                ('Les lignes viennent du partage de la banque ;','Sans partage de la banque, le comptable importe un relevé pour cet outil seul ;')):
        assert r.count(a)==1,a; r=r.replace(a,z)
    j=r.index('</section>',r.index('Ce relevé ne remplace pas'))
    r=r[:j]+'<div class="gestes13"><a class="bouton bouton--secondaire" href="#">Importer un relevé</a></div>'+r[j:]
    C['import d’un relevé']+=1; PAGES['import d’un relevé'].add(p)
    return r[:r.rindex('</div></body>')]+v+r[r.rindex('</div></body>'):]
def corrige(p,b):
    n=base(p)
    # A. le mot technique « jeton »
    b=sub(b,r'<p class="[^"]*">\s*Chaque geste de (?:ce formulaire|cette fenêtre) porte un jeton unique[^<]*</p>','',p,'jeton (phrase seule)')
    b=sub(b,r'\s*Chaque geste(?: de (?:ce formulaire|cette fenêtre))? porte un jeton unique[^.<]*\.','',p,'jeton (phrase)')
    b=sub(b,r'<p class="[^"]*">\s*Chaque transmission porte un jeton unique[^<]*</p>','',p,'jeton (phrase seule)')
    b=sub(b,r' ; le lot porte un jeton unique, lié à son contenu','',p,'jeton (phrase)')
    # B. devis
    if re.match(r'(E7\.2|N7\.3)-',n):
        b=sub(b,r'(data-a="dvacc"[^>]*>)Accepter(</button>)',r'\1Noter l’acceptation\2',p,'devis accepter')
        b=sub(b,r'(data-a="dvref"[^>]*>)Refuser(</button>)',r'\1Noter le refus\2',p,'devis refuser')
    # C. démonstration
    b=sub(b,r'<button class="fi-btn" data-a="demcree" type="button">Créer ma démonstration</button>','<a class="fi-btn" href="#">Voir la démonstration</a>',p,'démonstration')
    b=sub(b,r'<p class="pg-note">Chaque création, renouvellement, ouverture et nouveau départ s’inscrit au journal d’audit de la société, sans jamais le lien\.</p>','',p,'démonstration (note)')
    # D. renvois aux règles dans le texte de l'écran
    i=b.find('</aside>') if '<aside class="annotation"' in b[:400] else 0
    t,q=b[:max(i,0)],b[max(i,0):]
    q=sub(q,r'\s*\((?:[a-z0-9-]+\.md l\. \d+[^)<]{0,60})\)','',p,'renvoi de règle')
    q=sub(q,r'(>[^<]*?)\s*\((?:EM|[NERFCXQ])\d+(?:\.\d+)+(?:, choix a)?\)',r'\1',p,'code interne')
    b=t+q
    # E. types de charge
    b=sub(b,r'Le propriétaire de la société ou l’administrateur coché complète la liste ; le comptable ne touche pas aux types\.','Le propriétaire de la société, l’administrateur coché ou le comptable qui valide les charges complète la liste.',p,'types de charge')
    # F. immobilisation
    if n.startswith('N11.8-ajouter'):
        b=sub(b,r'(id="titre-fenetre">Ajouter une immobilisation</h2><p class="fenetre__sous-titre">)Société</p>',r'\1Un bien apporté ou affecté à l’activité, entré sans facture</p>',p,'immobilisation')
    # G. nouveau produit
    if re.match(r'(E3\.6|F3\.14|E8\.5)-',n) and '>Nouveau produit<' in b:
        b=sub(b,r'<div class="fi-fld full"><label class="fi-tg"><input[^>]*name="suivi"[^>]*/?><span aria-hidden="true" class="sw"></span><span>Suivre le stock</span></label></div><label class="fi-fld"><span class="lb">Seuil d’alerte</span>.*?</label>','',p,'suivre le stock')
        b=sub(b,r'<div class="tt"><h3>Stock</h3></div>','<div class="tt"><h3>Fournisseur</h3></div>',p,'suivre le stock (titre)')
    # I. relevés de banque
    if re.match(r'(R16\.4-banque|N16\.4-(?!importer))',n):
        b=sub(b,r'(</svg>)Importer un relevé(</a>)',r'\1Demander un relevé\2',p,'relevé (bouton)')
    b=sub(b,r'Importés par le cabinet · « Importer un relevé »(?: \(N16\.4\))?','Déposés par la société, page « Banque »',p,'relevé (fiche)')
    # J. pièces
    if re.match(r'[NR]16\.3-',n):
        b=sub(b,r'(</svg>)Rejeter(</a>|</button>)',r'\1Classer sans écriture\2',p,'pièces (bouton)')
        b=sub(b,r'Rejetées(<span class="filtre__nombre")',r'Classées\1',p,'pièces (onglet)')
        b=sub(b,r'>Rejetée<','>Classée<',p,'pièces (état)')
        b=sub(b,r'</span>Rejetée</span>','</span>Classée</span>',p,'pièces (état)')
        b=sub(b,r'>Rejetée par<','>Classée par<',p,'pièces (état)')
        b=sub(b,r'pour une pièce rejetée','pour une pièce classée sans écriture',p,'pièces (état)')
    # K. procédures à deux opérateurs
    if re.match(r'N25\.8-(clore-une-inscription|corriger-le-territoire|liberer-le-siret-d-un-etablissement)',n):
        b=sub(b,r'· un seul opérateur','· à deux opérateurs',p,'deux opérateurs')
        b=sub(b,r'<div class="p24-btns"><a class="bouton bouton--principal" href="#">(<svg'+S+r'</svg>)Faire</a>',lambda m:NOTE+'<div class="p24-btns"><a class="bouton bouton--principal" href="#">'+m[1]+'Préparer</a>',p,'deux opérateurs (note)')
    if n=='N25.8-liste-des-procedures':
        for x in ('Clore une inscription','Libérer le SIRET d’un établissement fermé pour cessation','Corriger le territoire d’un établissement sans document'):
            b=sub(b,r'('+re.escape(x)+r'(?:(?!</tr>).)*?>)Un opérateur<',r'\1Deux opérateurs<',p,'deux opérateurs (liste)')
        b=sub(b,r'(Examiner les pièces déposées(?:(?!</tr>).)*?>)Un opérateur<',r'\1Un opérateur, deux pour un refus<',p,'deux opérateurs (liste)')
    if re.match(r'N25\.8-examiner-les-pieces',n):
        b=sub(b,r'· un seul opérateur(?!, deux)','· un seul opérateur, deux pour un refus',p,'deux opérateurs')
    # M. inventaire
    if n.startswith('N17.1-cloture-etape-3'):
        b=sub(b,r'640,00 € proposés en 486\.','640,00 € saisis en 486.',p,'inventaire')
        b=sub(b,r'1 120,00 € proposés en 408\.','1 120,00 € saisis en 408.',p,'inventaire')
        b=sub(b,r'validé par Paul R\. le 02/12/2027','validé par Paul R. le 10/02/2028',p,'inventaire')
        b=sub(b,r'>Proposée<','>À valider<',p,'inventaire')
        b=sub(b,r'</span>Proposée</span>','</span>À valider</span>',p,'inventaire')
    # N. modèle répété
    if n=='N6.14-modele-repete-nouveau' and 'm-prix' not in b:
        b=sub(b,r'(\(forfait mensuel\)</option></select></div>)',r'\1<div class="champ"><label class="champ__libelle" for="m-prix">Prix TTC de la ligne</label><input class="champ__saisie" id="m-prix" name="m-prix" type="text" value=""><p class="champ__aide">Laissé vide : le prix de la fiche, le jour du brouillon.</p></div>',p,'modèle répété')
        b=sub(b,r'(<option>Après un nombre de factures</option></select></div></div>)',r'\1<div class="champ"><label class="champ__libelle" for="m-periode">Période de la prestation</label><select class="champ__saisie champ__saisie--liste" id="m-periode" name="m-periode"><option selected="">À échoir</option><option>Échue</option></select></div>',p,'modèle répété')
    # banque non partagée
    if n=='R16.4-banque-non-partagee':
        b=sub(b,r'Les opérations arrivent chaque jour : plus besoin d’attendre le relevé PDF du mois\.','Chaque relevé que la société dépose vous arrive aussitôt : plus rien à demander.',p,'banque non partagée')
        b=sub(b,r'Relevé PDF demandé 01/12 à 10:15','Relevé demandé le 01/12 à 10:15',p,'banque non partagée')
    if re.match(r'R15\.2-a-faire',n):
        b=sub(b,r'<p class="ligne-grise">(?:(?!</p>).)*?ne change pas : voir la page « Accueil »(?:(?!</p>).)*?</p>','',p,'note de dessin')
    if n in ('N16.4-importer-un-releve','N16.4-importer-un-releve-deja-importe'): b=importer(b,p)
    # O. pluriel
    b=sub(b,r'([· \u00a0]1[ \u00a0])lignes\b',r'\1ligne',p,'pluriel')
    return b
if __name__=='__main__':
    ecrit='--ecrit' in sys.argv; ch=[]
    for p in sorted(glob.glob(E+'images-module-*/*.html')):
        if '/depart-' in p or p.endswith('/index.html'): continue
        t=open(p,encoding='utf8').read(); i=t.find('<body'); b=t[i:]; n=corrige(p,b)
        if n!=b:
            ch.append(os.path.relpath(p,E)[:-5])
            if ecrit: open(p,'w',encoding='utf8').write(t[:i]+n)
    for k,v in C.items(): print(v,'fois,',len(PAGES[k]),'pages :',k)
    print(len(ch),'pages'); open('/dev/shm/ed/changees.txt','w').write('\n'.join(ch)+'\n')
