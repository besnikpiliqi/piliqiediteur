import re,sys
sys.path.insert(0,'.')
from lib import *

def lignes(main):
    return re.findall(r'<div class="tab13__ligne" role="row">.*?(?=<div class="tab13__ligne" role="row">|</div><p class="petit13">Affichage)',main,re.S)
def code_de(l): return re.search(r'<span class="code13">(\d{4})</span>',l).group(1)
def roles_cell(l,html):
    r,n=re.subn(r'(<div data-l="État et rôle" role="cell">.*?<span style="display:block;margin-top:6px">)<span class="roles13">.*?</span></span>(</span>)',lambda m:m.group(1)+html+m.group(2),l,count=1,flags=re.S)
    assert n==1; return r
def cellule(l,nom,inner):
    r,n=re.subn(r'(<div data-l="%s" role="cell">).*?(</div><div data-l=)'%re.escape(nom),lambda m:m.group(1)+inner+m.group(2),l,count=1,flags=re.S)
    assert n==1,nom; return r
ROLE={'sig':'<span class="role13 role13--sig">Signataire</span>','chef':'<span class="role13 role13--chef">Chef de mission</span>',
 'compta':'<span class="role13 role13--compta">Collaboratrice comptable</span>','paie':'<span class="role13 role13--assist">Gestionnaire de paie</span>','assist':'<span class="role13 role13--assist">Assistante</span>'}
def roles(*k): return '<span class="roles13">'+''.join(ROLE[x] for x in k)+'</span>'

C_VOIT=R('equipe-du-cabinet.md','Un membre du cabinet ne voit que les dossiers où il a un rôle','Chaque membre voit, sur chacun de ses dossiers, son rôle')
C_HEURES=R('equipe-du-cabinet.md','Les honoraires et la rentabilité se lisent')
C_CREER=R('equipe-du-cabinet.md','Le propriétaire seul crée, suspend','Dossiers du cabinet : un cabinet tient ses dossiers')
C_PROP=R('cabinets.md','Du côté du cabinet, seul son propriétaire voit les invitations')
C_MENU=R('ecrans.md','Dans l\'espace du cabinet, le menu est le même pour chaque membre')
C_PAIE=R('equipe-du-cabinet.md','gestionnaire de paie : la paie, la DSN')
C_ROLES=R('equipe-du-cabinet.md','Les autres rôles d\'un dossier')
C_SANS=R('equipe-du-cabinet.md','Sans signataire valable, un dossier n\'accepte que')
C_DSN=R('missions-du-cabinet.md','Un dépôt fait hors de PILIQI se note')
C_VERIF=R('inscription-et-verification.md','La page « Vérification » de la société s\'ouvre en lecture')
C_FIN=R('equipe-du-cabinet.md','la fin de la relation est la date que le propriétaire ou le signataire note')
C_FINLIEN=R('equipe-du-cabinet.md','À la fin d\'un lien, le dossier et son équipe restent')

OWNER=get_main(lire('images-module-13/R13.3-dossiers-proprietaire.html'))
MEMBRE=get_main(lire('images-module-13/R13.3-dossiers-membre.html'))
ROWS_O={code_de(l):l for l in lignes(OWNER)}
ROWS_M={code_de(l):l for l in lignes(MEMBRE)}
assert len(ROWS_O)==9 and len(ROWS_M)==7,(len(ROWS_O),len(ROWS_M))
TETE=re.search(r'<div class="tab13" style="[^"]*" role="table"><div class="tab13__tete" role="row">.*?</div>(?=<div class="tab13__ligne")',MEMBRE,re.S).group(0)
LIGNE_GRISE=re.search(r'<p class="ligne-grise">.*?</p>',MEMBRE,re.S).group(0)

def filtres(*items):
    return ''.join('<button class="filtre%s">%s<span class="filtre__nombre">%d</span></button>'%(' filtre--actif' if i==0 else '',t,n) for i,(t,n) in enumerate(items))

def liste_dossiers(sous,fil,rows,tete=TETE):
    haut=MEMBRE[:MEMBRE.index('<div class="tab13"')]
    haut=re.sub(r'<p class="entete-page__sous-titre">.*?</p>','<p class="entete-page__sous-titre">%s</p>'%sous,haut,count=1)
    haut=re.sub(r'<div class="filtres">.*?</div>','<div class="filtres">%s</div>'%fil,haut,count=1,flags=re.S)
    n=len(rows)
    return haut+tete+''.join(rows)+'</div><p class="petit13">Affichage de 1 à %d sur %d dossiers.</p>%s</div>'%(n,n,LIGNE_GRISE)

def creer(dep,dossier,nom,titre_,main=None,menu=None,lis=None,avant=None,voile=None):
    s=lire(dep)
    s=titre(s,titre_)
    s=sans_inert(s)
    if main is not None: s=main_inner(s,main)
    if avant: s=avant(s)
    if menu: s=menu_on(s,menu)
    if voile: s=avec_fenetre(s,voile)
    s=nettoyer_marques(s)
    s=css_marque(s)
    s=bande(s,lis)
    ecrire(dossier,nom,s)
    return s

D13='images-module-13'
def nom_de(i): return BYID[i]['page_nouvelle']
def dep_de(i): return BYID[i]['depart']['chemin']
def cpt(i): return BYID[i]['depart']['compte']

def fin(i,titre_,sorte,montre,regles,main,lis,menu=None,avant=None,liens=True,**kw):
    e=BYID[i]
    creer(dep_de(i),D13,nom_de(i),titre_,main=main,menu=menu,lis=lis,avant=avant)
    lz(i,D13,nom_de(i),titre_,cpt(i),sorte,montre,regles)
    if liens: liens_main(nom_de(i),main,**kw)

# ---------------- Dossiers ----------------
def dossiers_paul():
    rolesP={'0427':'chef','0512':'chef','0388':'chef','0633':'chef','0641':'sig','0655':'chef','0702':'chef','0731':'chef'}
    rows=[roles_cell(ROWS_O[c],roles(rolesP[c])) for c in rolesP]
    main=liste_dossiers('8 dossiers dont vous faites partie de l’équipe.',filtres(('Tous',8),('Liés',6),('Non liés',1),('Liens terminés',1)),rows)
    lis=[nouveau('Dossiers · chef de mission','les 8 dossiers où Paul R. a un rôle, son rôle sur chaque ligne, sans création de dossier ni invitations',C_VOIT),
         ajout('chaque ligne dit le rôle de Paul R. : signataire de 0641, chef de mission des sept autres',C_VOIT+' ; '+C_MENU),
         ajout('le temps passé (« 118,5 h sur 142 h ») se lit pour les dossiers où il est signataire ou chef de mission',C_HEURES),
         ajout('ni « Nouveau dossier » ni « Invitations et demandes » : créer un dossier, inviter et demander un lien sont au propriétaire du cabinet',C_CREER+' ; '+C_PROP)]
    fin('E024','Dossiers · chef de mission','menu','Les 8 dossiers de Paul R., son rôle sur chacun, les heures de ceux où il est signataire ou chef de mission, sans gestes réservés au propriétaire.',C_VOIT+' ; '+C_HEURES+' ; '+C_CREER+' ; '+C_PROP,main,lis,menu='Dossiers')

def dossiers_sarah():
    rolesS={'0427':('assist','paie'),'0641':('paie',),'0655':('paie',),'0702':('paie',)}
    rows=[]
    for c,r in rolesS.items():
        l=roles_cell(ROWS_M[c],roles(*r))
        if 'assist' not in r: l=cellule(l,'Pièces du mois','—')
        dsn='<b>Paie</b><span class="petit13">15 déc. · DSN de novembre et cotisations sociales · dans 12 jours</span>'
        if c=='0702': dsn+='<span class="petit13">Sans signataire valable : la DSN déposée hors de PILIQI ne se note pas</span>'
        l=cellule(l,'TVA et prochaine échéance',dsn)
        rows.append(l)
    tete=TETE.replace('TVA et prochaine échéance','Prochaine échéance')
    main=liste_dossiers('4 dossiers dont vous faites partie de l’équipe.',filtres(('Tous',4),('Liés',4)),rows,tete)
    lis=[nouveau('Dossiers · assistante et gestionnaire de paie','les 4 dossiers où Sarah V. a un rôle, son rôle sur chaque ligne et la seule échéance de paie que ses rôles lisent',C_VOIT),
         ajout('gestionnaire de paie seule sur 0641, 0655 et 0702, elle ne lit ni les pièces ni la TVA de ces dossiers : la colonne « Pièces du mois » est vide et l’échéance est celle de la DSN',C_PAIE),
         ajout('sur 0427 elle est aussi assistante : les pièces du mois se lisent, la TVA reste hors de ses rôles',C_ROLES),
         ajout('0702 n’a pas de signataire valable : la DSN s’y dépose mais ne se note pas',C_DSN),
         ajout('aucune heure par dossier : seuls le signataire, le chef de mission et le propriétaire les lisent',C_HEURES)]
    fin('E128','Dossiers · assistante et gestionnaire de paie','menu','Les 4 dossiers de Sarah V. avec ses rôles, les pièces de 0427 et l’échéance de paie, sans création de dossier.',C_VOIT+' ; '+C_PAIE+' ; '+C_DSN,main,lis,menu='Dossiers',dossier_cible={'0702':'13:'+nom_de('E281')})

def dossiers_lg():
    haut=MEMBRE[:MEMBRE.index('<div class="barre-outils">')]
    haut=re.sub(r'<p class="entete-page__sous-titre">.*?</p>','<p class="entete-page__sous-titre">0 dossier dont vous faites partie de l’équipe.</p>',haut,count=1)
    vide=get_main(lire(dep_de('E129')))
    carte=re.search(r'<section class="carte">.*?</section>',vide,re.S).group(0)
    carte=carte.replace('<h2 class="carte__titre">'+re.search(r'<h2 class="carte__titre">(?:<svg(?:(?!</svg>).)*</svg>)?(.*?)</h2>',carte,re.S).group(1)+'</h2>','<h2 class="carte__titre">Dossiers</h2>') if False else carte
    main=haut+carte+'</div>'
    lis=[nouveau('Dossiers · membre sans rôle','la liste « Dossiers » de L. Garnier, vide : il n’a aucun rôle dans un dossier',C_VOIT),
         ajout('« Vous n’avez aucun rôle dans un dossier. Vous ne voyez aucun dossier. Le propriétaire du cabinet vous en confie un en composant son équipe. » : un membre ne voit que les dossiers où il a un rôle',C_VOIT)]
    fin('E129','Dossiers · membre sans rôle','menu','La liste « Dossiers » vide d’un membre qui n’a aucun rôle dans un dossier.',C_VOIT,main,lis,menu='Dossiers')

# ---------------- Membres et équipes ----------------
MEMBRES=get_main(lire('images-module-13/R13.4-membres-vue-membre.html'))
def membres_page(i,nb_eq,titre_,montre,vide=False,compte_txt=''):
    m=MEMBRES
    if vide:
        haut=m[:m.index('<div class="tab13"')]
        haut=sub_re(haut,r'<button class="filtre filtre--actif">Membres<span class="filtre__nombre">5</span></button><button class="filtre">Équipes des dossiers<span class="filtre__nombre">7</span></button>','<button class="filtre filtre--actif">Membres<span class="filtre__nombre">0</span></button><button class="filtre">Équipes des dossiers<span class="filtre__nombre">0</span></button>')
        icone=re.search(r'<span class="verif-vide__icone">.*?</span>',get_main(lire(dep_de(i))),re.S).group(0)
        main=haut+'<section class="carte"><div class="verif-vide verif-vide--neutre" style="padding:22px 18px">%s<span><b>Vous n’avez aucun rôle dans un dossier.</b><br>Vous ne voyez aucun autre membre : un membre lit les personnes de ses propres dossiers et leur rôle dans ces dossiers.</span></div></section></div>'%icone
        lis=[nouveau('Membres et équipes · membre sans rôle','la page en lecture de L. Garnier, vide : il n’a aucun dossier, donc aucune équipe à lire',C_VOIT),
             ajout('aucune personne ni aucune équipe ne se lit sans dossier où le membre a un rôle',C_VOIT+' ; '+C_MENU)]
    else:
        main=sub_re(m,r'(<button class="filtre">Équipes des dossiers<span class="filtre__nombre">)7(</span>)',r'\g<1>%d\g<2>'%nb_eq)
        lis=[nouveau('Membres et équipes · membre','les membres de ses dossiers et leurs rôles dans ces dossiers, en lecture, sans « Nouveau membre » ni fiche',C_MENU),
             ajout('ce que lit le membre : les personnes de ses seuls dossiers (%d dossiers) et leur rôle dans ces dossiers'%nb_eq,C_VOIT),
             ajout('aucun geste : la gestion des membres est au propriétaire du cabinet',C_CREER)]
    fin(i,titre_,'menu',montre,C_MENU+' ; '+C_VOIT,main,lis,menu='Membres et équipes')

# ---------------- Identité du cabinet ----------------
IDENT=get_main(lire('images-module-13/R13.5-identite-du-cabinet-membre.html'))
def identite_page(i,titre_):
    lis=[nouveau('Identité du cabinet · membre','l’identité du cabinet lue sans aucun geste : champs en lecture seule, inscription à l’Ordre et code d’activité',C_MENU),
         ajout('ni « Enregistrer » ni gestion de la société : « Seul le propriétaire du cabinet modifie cette page. »',C_MENU),
         ajout('la vérification du cabinet est ouverte en lecture à tout membre du cabinet : « Voir la vérification du cabinet »',C_VERIF)]
    fin(i,titre_,'menu','L’identité du cabinet en lecture seule : identité légale, siège, inscription à l’Ordre vérifiée, code d’activité.',C_MENU+' ; '+C_VERIF,IDENT,lis,menu='Identité du cabinet',autres={'Voir la vérification du cabinet':'2d:VC7-membre-verifiee'})

# ---------------- Dossier 0702 / 0731 vus par un membre ----------------
FICHE0702=get_main(lire('images-module-13/N13.2-dossier-sans-signataire-membre.html'))
FICHE0731=get_main(lire('images-module-13/R13.3-dossier-lien-termine.html'))
def avec_role(m,role_html):
    return sub_re(m,r'(<dl class="donnees13"><div><dt>État</dt>.*?</div>)',lambda mm:mm.group(1)+'<div><dt>Mon rôle</dt><dd>%s</dd></div>'%role_html)
def fiche0702(i,role,qui,roletxt):
    main=avec_role(FICHE0702,ROLE[role])
    lis=[nouveau('Dossier 0702 · %s'%roletxt,'la fiche du dossier 0702 SAS Maison Ferrand vue par %s, avec son rôle et la bannière « Ce dossier n’a pas de signataire »'%qui,C_VOIT),
         ajout('la ligne « Mon rôle » : chaque membre voit son rôle sur chacun de ses dossiers',C_VOIT),
         ajout('la bannière dit ce qui reste possible sans signataire valable ; le membre ne compose pas l’équipe : il demande au propriétaire du cabinet de désigner un signataire',C_SANS)]
    fin(i,'Dossier 0702 · '+roletxt,'menu','La fiche du dossier 0702 Maison Ferrand, sans signataire, avec le rôle du membre et l’équipe du dossier.',C_VOIT+' ; '+C_SANS,main,lis,menu='<span class="nd">0702</span> Maison Ferrand')

def fiche0731(i):
    m=avec_role(FICHE0731,ROLE['compta'])
    m=sub_re(m,r'<dd><span class="select13" style="min-width:150px"><span>30/11/2027</span>(?:<svg(?:(?!</svg>).)*</svg>)?</span> <a class="bouton bouton--principal" href="#">(?:<svg(?:(?!</svg>).)*</svg>)?Noter la date</a><span class="petit13" style="display:block;margin-top:6px">(.*?)</span></dd>',lambda mm:'<dd>30/11/2027<span class="petit13" style="display:block;margin-top:6px">%s</span></dd>'%mm.group(1))
    m=sub_re(m,r'<a class="bouton bouton--principal" href="#">(?:<svg(?:(?!</svg>).)*</svg>)?Composer l’équipe</a>','')
    lis=[nouveau('Dossier 0731 · collaboratrice comptable','la fiche du dossier 0731 SARL Café Rivoli, au lien terminé, vue par Inès B. : en lecture, sans plus aucun accès aux pièces du client',C_FINLIEN),
         ajout('la ligne « Mon rôle » : chaque membre voit son rôle sur chacun de ses dossiers',C_VOIT),
         ajout('la date de fin de la relation se lit : seuls le propriétaire et le signataire du dossier la notent, d’où ni « Noter la date » ni « Composer l’équipe »',C_FIN+' ; '+C_CREER),
         ajout('l’équipe reste au cabinet à la fin du lien : le dossier garde ses travaux et ses livrables, en lecture',C_FINLIEN)]
    fin(i,'Dossier 0731 · lien terminé','menu','La fiche en lecture du dossier 0731 Café Rivoli, au lien terminé, avec le rôle du membre et l’équipe restée au cabinet.',C_FINLIEN+' ; '+C_FIN+' ; '+C_VOIT,m,lis,menu='<span class="nd">0731</span> Café Rivoli')

# ---------------- Accueil d'Inès B. ----------------
def accueil_ines():
    m=net_str(get_main(lire('images-module-13/R13.2-accueil-chef-de-mission.html')))
    m=sub1(m,'<span class="chiffre__libelle">À faire</span><span class="chiffre__valeur">30</span><span class="chiffre__detail">5 urgentes</span>','<span class="chiffre__libelle">À faire</span><span class="chiffre__valeur">29</span><span class="chiffre__detail">4 urgentes</span>')
    m=sub1(m,'<span class="chiffre__libelle">Échéances des 20 jours</span><span class="chiffre__valeur">23</span>','<span class="chiffre__libelle">Échéances des 20 jours</span><span class="chiffre__valeur">22</span>')
    m=sub1(m,'<span class="verif-compte">30</span>','<span class="verif-compte">29</span>')
    m=sub1(m,'<button class="filtre filtre--actif">Tout<span class="filtre__nombre">30</span></button><button class="filtre">Urgent<span class="filtre__nombre">5</span></button>','<button class="filtre filtre--actif">Tout<span class="filtre__nombre">29</span></button><button class="filtre">Urgent<span class="filtre__nombre">4</span></button>')
    m=sub1(m,'<span class="on">Tous les dossiers<small>30</small></span>','<span class="on">Tous les dossiers<small>29</small></span>')
    m=sub1(m,'<span>Maison Ferrand<small>6</small></span>','<span>Maison Ferrand<small>5</small></span>')
    # l'entrée « sans signataire » : à faire du chef de mission et au-dessus
    m,n=re.subn(r'<li><span class="liste13__icone liste13__icone--danger">(?:(?!</li>).)*?n’a pas de signataire(?:(?!</li>).)*?</li>','',m,flags=re.S); assert n==1
    # pas de « Mes signatures »
    m,n=re.subn(r'<section class="carte"><div class="carte__tete"><h2 class="carte__titre">(?:<svg(?:(?!</svg>).)*</svg>)?Mes signatures</h2></div>.*?</section>','',m,flags=re.S); assert n==1
    # Mes dossiers : 7 dossiers, rôle collaboratrice comptable
    m=sub1(m,'<span class="verif-compte">8 dossiers</span>','<span class="verif-compte">7 dossiers</span>')
    i0=m.index('Mes dossiers'); tete,t=m[:i0],m[i0:]
    t,n=re.subn(r'<div class="tab13__ligne" role="row"><div data-l="Dossier" role="cell"><span class="tab13__nom"><span class="dsq[^>]*></span><span class="code13">0388</span>.*?(?=<div class="tab13__ligne" role="row">)','',t,count=1,flags=re.S); assert n==1
    t,n=re.subn(r'(<div data-l="Mon rôle" role="cell">)<span class="roles13">.*?</span></span>(</div>)',lambda mm:mm.group(1)+roles('compta')+mm.group(2),t,flags=re.S); assert n==7,n
    m=tete+t
    t=m[m.index('Mes dossiers'):]; assert 'role13--chef' not in t and 'role13--sig' not in t, 'rôle restant'
    return m
def accueil_ines_page():
    main=accueil_ines()
    lis=[nouveau('Accueil · collaboratrice comptable','l’accueil du cabinet tel que le voit Inès B. : l’« À faire » et « Mes dossiers » bornés à ses 7 dossiers, son rôle sur chaque ligne',R('cabinets.md','Accueil : un seul pour tout compte du cabinet')),
         ajout('« Mes dossiers » : les 7 dossiers où Inès B. est collaboratrice comptable, avec son rôle sur chaque ligne',C_VOIT),
         ajout('pas de « Mes signatures » : elle n’est signataire d’aucun dossier',R('equipe-du-cabinet.md','Signataire : un seul par dossier')),
         ajout('l’« À faire » ne garde que ce que ses rôles lisent : ni les entrées du dossier Dr A. K., où elle n’a pas de rôle, ni « Demandez au propriétaire du cabinet de désigner un signataire »',C_VOIT+' ; '+R('equipe-du-cabinet.md','Tant qu\'un dossier n\'a pas de signataire')),
         ajout('aucune étape, vérification ni démonstration : elles sont au propriétaire du cabinet',R('cabinets.md','Accueil : un seul pour tout compte du cabinet'))]
    e=BYID['E049']
    creer(dep_de('E049'),D13,nom_de('E049'),'Accueil · collaboratrice comptable',main=main,menu=None,lis=lis,avant=lambda s:allume_tenant(s))
    lz('E049',D13,nom_de('E049'),'Accueil · collaboratrice comptable',cpt('E049'),'menu','L’accueil du cabinet d’Inès B. : « À faire », échéances, activité et « Mes dossiers » limités à ses 7 dossiers.',R('cabinets.md','Accueil : un seul pour tout compte du cabinet')+' ; '+C_VOIT)
    liens_main(nom_de('E049'),main)

def allume_tenant(s):
    return menu_on(s,'Accueil')

if __name__=='__main__':
    dossiers_paul(); dossiers_sarah(); dossiers_lg()
    membres_page('E059',8,'Membres et équipes · chef de mission','Les membres des 8 dossiers de Paul R. et leurs rôles, en lecture.')
    membres_page('E196',4,'Membres et équipes · assistante et gestionnaire de paie','Les membres des 4 dossiers de Sarah V. et leurs rôles, en lecture.')
    membres_page('E198',0,'Membres et équipes · membre sans rôle','Page en lecture, vide, d’un membre qui n’a aucun dossier.',vide=True)
    identite_page('E095','Identité du cabinet · collaboratrice comptable')
    identite_page('E197','Identité du cabinet · assistante et gestionnaire de paie')
    identite_page('E199','Identité du cabinet · membre sans rôle')
    fiche0702('E096','compta','Inès B.','collaboratrice comptable')
    fiche0702('E281','paie','Sarah V.','gestionnaire de paie')
    fiche0731('E097')
    accueil_ines_page()
    print('ok')
