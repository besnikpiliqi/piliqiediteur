# Lot WCd : reconstruit les 15 pages depuis le commit 406e1970. Relançable ; n'écrit que ce qui change.
# Usage : python3 -I faire.py
import os, re, subprocess
SC='/tmp/claude-0/s/776445562285/scratchpad/'; MQ=SC+'maquette/'; EC=MQ+'maquette-et-cahier/en-cours/'; REF='406e1970'
M1='images-module-1d/'; M13='images-module-13/'; M16='images-module-16/'; M24='images-module-24/'; M26='images-module-26b/'

def lire(p): return subprocess.run(['git','-C',MQ,'show',REF+':maquette-et-cahier/en-cours/'+p],capture_output=True,check=True).stdout.decode('utf8')
def courant(p): return open(EC+p,encoding='utf8').read()
def ecrire(p,s):
    if courant(p)!=s:
        open(EC+p,'w',encoding='utf8').write(s); print('écrit',p)
def une(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90])
    return s.replace(a,b)
def entre(s,debut,fin,nouveau,avec_fin=False):
    assert s.count(debut)==1,(s.count(debut),debut[:80])
    i=s.index(debut); j=s.index(fin,i+len(debut))
    if avec_fin: j+=len(fin)
    return s[:i]+nouveau+s[j:]

INFO='<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
def bande(s,lignes):
    a='<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">'+INFO+'Annotation de maquette · ne se code pas</p><ul class="annotation__liste">'+''.join('<li>%s</li>'%l for l in lignes)+'</ul></aside>'
    s=re.sub(r'<aside class="annotation".*?</aside>','',s,flags=re.S)
    m=re.search(r'<body\b[^>]*>',s); return s[:m.end()]+a+s[m.end():]
def titre(s,t,desc):
    s,n=re.subn(r'<title>.*?</title>',lambda m:'<title>'+t+'</title>',s,count=1,flags=re.S); assert n==1
    s,n=re.subn(r'<meta\b[^>]*name="description"[^>]*>',lambda m:'<meta content="'+desc+'" name="description"/>',s,count=1); assert n<=1
    return s
def style(s,css): return une(s,'</head>','<style id="wcd">'+css+'</style></head>')

NAV=re.compile(r'<nav\b[^>]*id="side".*?</nav>',re.S)
MAIN=re.compile(r'<main\b[^>]*>.*?</main>',re.S)
BOUTON=re.compile(r'<button\b[^>]*>(?:(?!</button>).)*</button>',re.S)
def nav_de(page,actif,sans_388=False,sans_dossiers=False):
    n=NAV.search(courant(page))[0]
    b=[x for x in BOUTON.findall(n) if '<span class="nl">%s</span>'%actif in x]; assert len(b)==1,actif
    n=une(n,b[0],b[0].replace('class="ni"','class="ni on" aria-current="page"',1))
    if sans_388 or sans_dossiers:
        for x in BOUTON.findall(n):
            if 'class="nd">' in x and (sans_dossiers or '>0388<' in x): n=une(n,x,'')
    if sans_dossiers: n=une(n,'<div class="ng">Dossiers</div>','')
    return n
REF11=M1+'REF-11-menu-proprietaire-espace-du-cabinet.html'
REF12=M1+'REF-12-menu-membre-chef-de-mission-espace-du-cabinet.html'
def poser(s,nav,main):
    s,n=NAV.subn(lambda m:nav,s,count=1); assert n==1
    s,n=MAIN.subn(lambda m:main,s,count=1); assert n==1
    return s

# ------------------------------------------------------------ icônes prises des pages du commit de départ
SRC=lire(M26+'N26.22-retrait-invitation-ou-demande-rattachement-envoy.html')
def icones_li():
    m=MAIN.search(SRC)[0]; r={}
    for li in re.findall(r'<li>.*?</li>',m,re.S):
        nom=re.search(r'<b>(.*?)</b>',li)[1]
        r[nom]=re.search(r'<span class="liste13__icone[^"]*">(<svg.*?</svg>)',li,re.S)[1]
    return r
IC=icones_li()
IC_RECUE=IC['Dr A. K., médecin']; IC_ATT=IC['SARL Boulangerie des Quais']; IC_NON=IC['Garage Dubois']
IC_REFUS=IC['Atelier du Port']; IC_CLOS=IC['Atelier Berthier']; IC_LIEN=IC['Cabinet Voisin']
IC_PLUS=re.search(r'<a class="bouton bouton--principal" href="#">(<svg.*?</svg>)Nouveau dossier</a>',SRC,re.S)[1]
IC_CAD=re.search(r'<p class="ligne-grise">(<svg.*?</svg>)',lire(M26+'F26.22-R13.3-dossiers-membre.html'),re.S)[1]

def nf(x): return '<span class="nombre-fixe">%s</span>'%x
def pastille(t,c): return '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span>'%(c,t)
def retirer(): return '<a class="bouton bouton--secondaire" href="#">Retirer</a>'
def li(icone,teinte,nom,detail,gestes):
    return ('<li><span class="liste13__icone%s">%s</span><span class="liste13__texte"><span><b>%s</b></span><small>%s</small></span>'
            '<span class="liste13__gestes">%s</span></li>')%(' liste13__icone--'+teinte if teinte else '',icone,nom,detail,gestes)
def carte(t,intro,lignes):
    return ('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">%s</h2></div>'
            '<p class="petit13" style="margin:0 0 6px">%s</p><ul class="liste13">%s</ul></section>')%(t,intro,''.join(lignes))

AIDE='Une invitation refusée, retirée ou expirée ne laisse aucun dossier ; la vigilance que vous avez déjà faite reste chez vous cinq ans.'

def main_invitations(boulangerie=True,refusee=False,alerte=None):
    if refusee:
        recue=li(IC_RECUE,'info','Dr A. K., médecin','Lyon · SIREN %s · reçue le 01/12/2027'%nf('003 344 553'),
                 pastille('Refusée le 03/12/2027','danger'))
    else:
        recue=li(IC_RECUE,'info','Dr A. K., médecin','Lyon · SIREN %s · reçue le 01/12/2027 · expire le 08/12/2027'%nf('003 344 553'),
                 '<a class="bouton bouton--principal" href="#">Accepter</a><a class="bouton bouton--secondaire" href="#">Refuser</a>')
    env=[]
    if boulangerie:
        env.append(li(IC_ATT,'attention','SARL Boulangerie des Quais','SIREN %s · envoyée le 28/11/2027 · expire le 05/12/2027'%nf('004 981 270'),
                      pastille('Envoyée','info')+retirer()))
    env+=[
      li(IC_ATT,'attention','SARL Fleurs du Parc','SIREN %s · envoyée le 15/11/2027'%nf('006 482 194'),pastille('En attente','attention')+retirer()),
      li(IC_NON,'attention','Garage Dubois','SIREN %s · envoyée le 29/11/2027 · expire le 06/12/2027'%nf('003 506 474'),pastille('Non activée','attention')+retirer()),
      li(IC_REFUS,'danger','Atelier du Port','SIREN %s · refusée le 27/11/2027 · vous pourrez l’inviter de nouveau à partir du 04/12/2027'%nf('004 021 184'),pastille('Refusée','danger')),
      li(IC_CLOS,'','Atelier Berthier','SIREN %s · envoyée le 12/11/2027'%nf('001 929 116'),pastille('Close','neutre')),
      li(IC_CLOS,'','Garage Lemoine','SIREN %s · expirée le 20/11/2027'%nf('005 273 412'),pastille('Expirée','neutre'))]
    ratt=[li(IC_LIEN,'info','SIREN '+nf('009 245 630'),'Envoyée le 30/11/2027 · expire le 07/12/2027 · attend la réponse du client',retirer())]
    a='<div class="alerte alerte--ok" role="status">'+INFO+'<div class="alerte__texte"><p>%s</p></div></div>'%alerte if alerte else ''
    return ('<main class="main" id="main"><div class="page-m1">'+a+
      '<header class="entete-page"><div class="entete-page__titres"><div class="entete-page__titre"><h1 class="titre-nu">Invitations et demandes</h1></div>'
      '<p class="entete-page__sous-titre">Les invitations à vos clients et les demandes de lien.</p></div>'
      '<div class="entete-page__actions"><a class="bouton bouton--principal" href="#">'+IC_PLUS+'Inviter un client</a></div></header>'
      +carte('Demandes reçues','Les entreprises qui ont désigné votre cabinet. Une demande sans réponse expire 7 × 24 heures après son envoi.',[recue])
      +carte('Invitations envoyées','Les entreprises que votre cabinet a invitées à PILIQI quand elles n’y étaient pas encore inscrites. Au plus 50 invitations et demandes de lien sur 24 heures.',env)
      +carte('Demandes de rattachement envoyées','Aux entreprises déjà inscrites à PILIQI : votre cabinet n’en lit que le SIREN jusqu’à ce que le lien naisse.',ratt)
      +'<p class="ligne-grise">'+IC_CAD+'<span>'+AIDE+'</span></p></div></main>')

B_PAGE=['Seul le propriétaire du cabinet voit les invitations et les demandes (cabinets.md l. 43).',
 'Aucun dossier ne naît d’une invitation ni d’une demande : un dossier naît avec le lien (equipe-du-cabinet.md l. 61).']

# ------------------------------------------------------------ fenêtres
def fermer(s): return re.search(r'<button[^>]*class="bouton-fermer"[^>]*>.*?</button>',s,re.S)[0]
def voile(s,nouveau):
    i=s.index('<div class="voile'); assert s.count('<div class="voile')==1
    j=s.index('</section></div>',i)+len('</section></div>')
    return s[:i]+nouveau+s[j:]
def icone_fenetre(s): return re.search(r'<span class="fenetre__icone[^"]*">.*?</span>',s,re.S)[0]
def tete(s,t,sous):
    return ('<div class="fenetre__tete">'+icone_fenetre(s)+'<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2>'
            '<p class="fenetre__sous-titre">%s</p></div>'%(t,sous)+fermer(s)+'</div>')

RET=M26+'N26.22-retrait-invitation-ou-demande-rattachement-envoy'
REFUS=M26+'N16.10-refus-demande-lien-dr-k'
INV=M1+'images-module-13-R13.3-inviter-sur-piliqi.html'
LIM=M1+'images-module-13-R13.3-inviter-limite-du-jour.html'

def base_invitations(s,**k): return poser(s,nav_de(REF11,'Invitations et demandes',sans_388=True),main_invitations(**k))

# la liste seule
def page_liste():
    p=M24+'N24.14-dossiers-invitation-en-attente.html'; s=lire(p)
    s=base_invitations(s)
    s=titre(s,'Invitations et demandes','PILIQI · page « Invitations et demandes » du cabinet.')
    s=bande(s,B_PAGE+[
      '« En attente », « Close » et « Non activée » se montrent sans la raison (cabinets.md l. 46).',
      'D’une demande envoyée, le cabinet ne lit que le SIREN qu’il a saisi (isolation-cabinets.md l. 43).',
      'Sans réponse, une invitation ou une demande expire après 7 × 24 heures, hors « En attente » (cabinets.md l. 45).'])
    ecrire(p,s)

def page_accepter():
    p=M24+'R24.1-dossiers-invitations-envoyees-qui-paie.html'; s=lire(p)
    s=base_invitations(s)
    assert '<div class="voile' not in s
    w=lire(REFUS+'.html')
    radio=lambda v:'<label class="case13"><input type="radio" name="etab" value="%s"/><span><b>Cabinet Exemple · %s</b></span></label>'%(v,v)
    f=('<div class="voile voile--centre"><section class="fenetre" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
       '<div class="fenetre__tete"><span class="fenetre__icone">'+IC_RECUE+'</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Accepter la demande du Dr A. K.</h2>'
       '<p class="fenetre__sous-titre">Dr A. K., médecin · Lyon · SIREN '+nf('003 344 553')+' · reçue le 01/12/2027</p></div>'+fermer(w)+'</div>'
       '<div class="fenetre__corps" style="display:grid;gap:14px"><fieldset class="champ wcd-groupe"><legend class="champ__libelle">Établissement de facturation</legend>'
       '<div class="cases13">'+radio('Lyon 2e')+radio('Lyon 7e')+'</div></fieldset>'
       '<div class="champ"><label class="champ__libelle" for="code">Code de double authentification</label>'
       '<input class="champ__saisie" id="code" type="text" inputmode="numeric" autocomplete="one-time-code" placeholder="6 chiffres"/></div>'
       '<p class="fenetre__texte">Un dossier naît, sans équipe, dès votre acceptation.</p></div>'
       '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">Accepter</a></div></section></div>')
    s=une(s,'</div></body>',f+'</div></body>')   # la fenêtre reste dans « app », comme sur les autres pages
    # la fenêtre a les styles de la fenêtre de refus
    css=[x for x in re.findall(r'<style\b[^>]*>.*?</style>',w,re.S) if x not in s]
    s=une(s,'</head>',''.join(css)+'</head>')
    s=style(s,'.wcd-groupe{border:0;padding:0;margin:0;min-width:0}.wcd-groupe legend{padding:0;margin-bottom:6px}')
    s=titre(s,'Accepter la demande du Dr A. K.','PILIQI · fenêtre d’acceptation d’une demande de lien, avec l’établissement de facturation.')
    s=bande(s,['Seul le propriétaire du cabinet accepte une demande (cabinets.md l. 43).',
      'L’établissement de facturation se choisit à l’acceptation, proposé d’office seulement quand le cabinet n’en a qu’un (equipe-du-cabinet.md l. 63).',
      'Le dossier naît, sans équipe, dans la transaction du lien (equipe-du-cabinet.md l. 61).'])
    ecrire(p,s)

def page_refuser():
    p=REFUS+'.html'; s=lire(p)
    s=base_invitations(s)
    f=('<div class="voile voile--centre"><section class="fenetre" role="alertdialog" aria-modal="true" aria-labelledby="titre-fenetre" aria-describedby="texte-fenetre">'
       +tete(s,'Refuser la demande du Dr A. K.','Dr A. K., médecin · SIREN '+nf('003 344 553')+' · demande reçue le 01/12/2027')+
       '<div class="fenetre__corps"><p class="fenetre__texte" id="texte-fenetre">Aucun dossier ne naît. Le Dr A. K. ne pourra vous envoyer une nouvelle demande que 7 × 24 heures après ce refus.</p></div>'
       '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">Refuser la demande</a></div></section></div>')
    s=voile(s,f)
    s=titre(s,'Refuser la demande du Dr A. K.','PILIQI · fenêtre de refus d’une demande de lien.')
    s=bande(s,['Seul le propriétaire du cabinet refuse une demande (cabinets.md l. 43).',
      'Une nouvelle demande de la même société attend 7 × 24 heures après le refus (cabinets.md l. 96).',
      'Aucun dossier ne naît d’une demande refusée (equipe-du-cabinet.md l. 61).'])
    ecrire(p,s)

def page_refusee():
    p=REFUS+'-apres.html'; s=lire(p)
    s=base_invitations(s,refusee=True)
    s=titre(s,'Invitations et demandes · demande refusée','PILIQI · page « Invitations et demandes » après le refus d’une demande.')
    s=bande(s,B_PAGE+['La société refusée ne renouvelle sa demande que 7 × 24 heures après (cabinets.md l. 96).'])
    ecrire(p,s)

def page_retrait():
    p=RET+'.html'; s=lire(p)
    s=base_invitations(s)
    s=une(s,'<p class="fenetre__texte" id="texte-fenetre">L’invitation envoyée le 28/11/2027 à SARL Boulangerie des Quais sort de la liste « Invitations envoyées ». Le dossier 0719 reste dans vos dossiers, non lié.</p>',
            '<p class="fenetre__texte" id="texte-fenetre">L’invitation envoyée le 28/11/2027 à SARL Boulangerie des Quais sort de la liste « Invitations envoyées ».</p>')
    s=titre(s,'Retirer l’invitation','PILIQI · fenêtre de retrait d’une invitation envoyée par le cabinet.')
    s=bande(s,['Seul le propriétaire du cabinet retire une invitation ou une demande (cabinets.md l. 43).',
      'Une invitation se retire tant qu’aucun lien n’en est né (cabinets.md l. 45).',
      'Une invitation retirée ne laisse aucun dossier (equipe-du-cabinet.md l. 60).'])
    ecrire(p,s)
    p=RET+'-apres.html'; s=lire(p)
    s=base_invitations(s,boulangerie=False,alerte='L’invitation est retirée.')
    s=titre(s,'Invitations et demandes · invitation retirée','PILIQI · page « Invitations et demandes » après le retrait d’une invitation.')
    s=bande(s,B_PAGE+['Une invitation retirée ne laisse aucun dossier (equipe-du-cabinet.md l. 60).'])
    ecrire(p,s)

ACTIVITES=['Revente d’articles','Objets d’occasion','Restauration','Hébergement','Chantiers','Location']
def etablissement(ville,siret,cochees):
    cases=''.join('<label class="case13"><input type="checkbox"%s/><span>%s</span></label>'%(' checked=""' if a in cochees else '',a) for a in ACTIVITES)
    return ('<div class="wcd-etab"><label class="case13"><input type="checkbox" checked=""/><span><b>Boulangerie des Quais · %s</b>'
            '<small>SIRET %s · activité principale 10.71H</small></span></label>'
            '<div class="wcd-activites" role="group" aria-label="Activités de %s">%s</div></div>')%(ville,nf(siret),ville,cases)

def fenetre_inviter(s,refus):
    oeil=re.search(r'<button[^>]*class="champ__oeil"[^>]*>.*?</button>',lire(INV),re.S)[0]
    radio=lambda v:'<label class="case13"><input type="radio" name="etab" value="%s"/><span><b>Cabinet Exemple · %s</b></span></label>'%(v,v)
    al=('<div class="alerte alerte--danger" role="alert">'+INFO+'<div class="alerte__texte"><p>Vous avez envoyé 50 invitations en 24 heures : réessayez plus tard.</p></div></div>') if refus else ''
    return ('<div class="voile voile--centre"><section class="fenetre" style="width:min(680px,100%)" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
      +tete(s,'Inviter un client','Cabinet Exemple')+
      '<div style="display:grid;gap:14px">'+al+
      '<p class="fenetre__texte">Votre client paie son propre abonnement ; votre cabinet ne paie rien pour lui.</p>'
      '<div class="champ"><label class="champ__libelle" for="inv-siren">SIREN</label><input class="champ__saisie" id="inv-siren" type="text" inputmode="numeric" value="004 981 270"/></div>'
      '<div class="champ"><label class="champ__libelle" for="inv-mail">Adresse e-mail du représentant</label><input class="champ__saisie" id="inv-mail" type="text" value="gerance@boulangerie-des-quais.example"/>'
      '<p class="champ__aide">L’invitation part à cette adresse ; sans réponse, elle expire 7 × 24 heures après son envoi.</p></div>'
      '<div class="champ"><span class="champ__libelle">Établissements et activités (répertoire Sirene) · SARL Boulangerie des Quais</span>'
      +etablissement('Lyon 2e','004 981 270 00012',{'Revente d’articles','Restauration'})
      +etablissement('Villeurbanne','004 981 270 00020',{'Revente d’articles'})+
      '</div><fieldset class="champ wcd-groupe"><legend class="champ__libelle">Établissement de facturation</legend><div class="cases13 cases13--deux">'+radio('Lyon 2e')+radio('Lyon 7e')+'</div></fieldset>'
      '<div class="champ"><label class="champ__libelle" for="inv-mdp">Votre mot de passe</label><div class="champ__rangee"><input class="champ__saisie" id="inv-mdp" type="password" value="••••••••••"/>'+oeil+'</div></div>'
      '<p class="champ__aide">'+AIDE+'</p></div>'
      '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">Envoyer l’invitation</a></div></section></div>')

CSS_INV=('.wcd-groupe{border:0;padding:0;margin:0;min-width:0}.wcd-groupe legend{padding:0;margin-bottom:6px}'
 '.wcd-etab{border:1px solid var(--m1-trait);border-radius:12px;padding:10px 12px;margin-top:8px;display:grid;gap:8px}'
 '.wcd-activites{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:4px 12px;padding-left:28px}'
 '@media (max-width:640px){.wcd-activites{padding-left:0}}')

def pages_inviter():
    for p,v,refus in ((INV,M13+'R13.3-inviter-sur-piliqi.html',False),(LIM,M13+'R13.3-inviter-limite-du-jour.html',True)):
        for q in (p,v):
            s=lire(q)
            # la variante du module 13 est la même page : mêmes chemins relatifs, même contenu
            s=base_invitations(s,boulangerie=False)
            s=voile(s,fenetre_inviter(s,refus))
            css=[x for x in re.findall(r'<style\b[^>]*>.*?</style>',lire(INV),re.S) if x not in s]
            s=une(s,'</head>',''.join(css)+'</head>') if css else s
            s=style(s,CSS_INV)
            if refus:
                s=titre(s,'Inviter un client · limite atteinte','PILIQI · refus de la fenêtre « Inviter un client » au-delà de 50 envois en 24 heures.')
                s=bande(s,['Au plus 50 invitations et demandes de lien par cabinet sur les 24 heures qui précèdent (cabinets.md l. 96).',
                  'La fenêtre redemande le mot de passe avant tout envoi (cabinets-suite.md l. 27).'])
            else:
                s=titre(s,'Inviter un client','PILIQI · fenêtre « Inviter un client » du cabinet.')
                s=bande(s,['« Inviter un client » ne demande aucun téléphone ; elle est la même que le SIREN soit inscrit ou non (cabinets-suite.md l. 27).',
                  'La société invitée est une « Entreprise » ; le cabinet choisit ses établissements et leurs activités au répertoire Sirene (cabinets.md l. 48).',
                  'L’établissement de facturation n’est proposé d’office que si le cabinet n’en a qu’un (equipe-du-cabinet.md l. 63).',
                  'L’aide dit ce que laisse une invitation sans suite (cabinets-suite.md l. 28).'])
            ecrire(q,s)

# ------------------------------------------------------------ listes de dossiers
def lignes_dossiers(s):
    m=MAIN.search(s)[0]
    morceaux=m.split('<div class="tab13__ligne" role="row">')
    tete_=morceaux[0]; dern=morceaux[-1]; k=dern.index('<p class="petit13">Affichage')
    corps=dern[:k]; assert corps.endswith('</div>'); corps=corps[:-6]
    return tete_,morceaux[1:-1]+[corps],'</div>'+dern[k:]
def lier_388(l):
    l=une(l,'aucun établissement ouvert<br/>Demande de lien reçue le 01/12/2027','1 établissement ouvert<br/>Fin d’exercice décembre · lié depuis le 03/12/2027') if '<br/>Demande de lien' in l else \
      une(l,'aucun établissement ouvert<br>Demande de lien reçue le 01/12/2027','1 établissement ouvert<br>Fin d’exercice décembre · lié depuis le 03/12/2027')
    return une(l,pastille('Demande reçue','attention'),pastille('Lié','ok'))
def filtres(tous,lies,finis):
    return ('<div class="filtres"><button class="filtre filtre--actif">Tous<span class="filtre__nombre">%d</span></button>'
            '<button class="filtre">Liés<span class="filtre__nombre">%d</span></button>'
            '<button class="filtre">Liens terminés<span class="filtre__nombre">%d</span></button></div>')%(tous,lies,finis)
def liste_dossiers(s,attendus,sous_titre,pied,pied_neuf):
    tete_,lignes,fin=lignes_dossiers(s)
    out=[]
    for l in lignes:
        if '>0719<' in l: continue
        if '>0388<' in l and 'Demande reçue' in l: l=lier_388(l)
        out.append(l)
    codes=[re.search(r'<span class="code13">(\d+)</span>',l)[1] for l in out]
    assert codes==attendus,codes
    finis=sum('Lien terminé</span>' in l for l in out)
    tete_=entre(tete_,'<div class="filtres">','<span class="select13"',filtres(len(out),len(out)-finis,finis))
    tete_,n=re.subn(r'<p class="entete-page__sous-titre">.*?</p>','<p class="entete-page__sous-titre">%s</p>'%sous_titre,tete_); assert n==1
    tete_=une(tete_,'minmax(0,1.3fr) auto"','minmax(0,1.3fr) 72px"')
    fin=une(fin,pied,pied_neuf)
    m=tete_+''.join('<div class="tab13__ligne" role="row">'+l for l in out)+fin
    return MAIN.sub(lambda _:m,s,count=1)

HUIT=['0427','0512','0388','0633','0641','0655','0702','0731']

def page_portefeuille_proprietaire():
    p=M13+'N13.6-portefeuille-proprietaire.html'; s=lire(p)
    sept=[c for c in HUIT if c!='0702']
    s=liste_dossiers(s,sept,'7 dossiers où vous tenez un rôle · un clic ouvre le dossier.',
      'Affichage de 1 à 8 sur 8 dossiers · 50 par page.','Affichage de 1 à 7 sur 7 dossiers · 50 par page.')
    s=NAV.sub(lambda _:nav_de(REF11,'Portefeuille'),s,count=1)
    s=titre(s,'Portefeuille','PILIQI · portefeuille du propriétaire du cabinet.')
    s=bande(s,['« Portefeuille » liste les seuls dossiers où le compte tient lui-même un rôle : Claire D. n’en a aucun dans 0702 (ecrans.md l. 100).',
      '« Dossiers » reste la liste de tous les dossiers que le compte ouvre (ecrans.md l. 100).',
      'Un dossier est « lié » ou « au lien terminé » (equipe-du-cabinet.md l. 61).'])
    ecrire(p,s)

def page_portefeuille_membre():
    p=M16+'N16.1-portefeuille-cabinet-entree-menu.html'; s=lire(p)
    s=liste_dossiers(s,HUIT,'8 dossiers où vous tenez un rôle · un clic ouvre le dossier.',
      'Affichage de 1 à 8 sur 8 dossiers · 50 par page.','Affichage de 1 à 8 sur 8 dossiers · 50 par page.')
    s=NAV.sub(lambda _:nav_de(REF12,'Portefeuille'),s,count=1)
    s=titre(s,'Portefeuille','PILIQI · portefeuille d’un membre du cabinet.')
    s=bande(s,['Le menu d’un membre est celui du propriétaire, sans ses pages de gestion (ecrans.md l. 100).',
      '« Portefeuille » liste les seuls dossiers où le membre tient un rôle, avec ce rôle (ecrans.md l. 100).',
      'Un dossier est « lié » ou « au lien terminé » (equipe-du-cabinet.md l. 61).'])
    ecrire(p,s)

def page_dossiers_membre():
    p=M26+'F26.22-R13.3-dossiers-membre.html'; s=lire(p)
    s=liste_dossiers(s,[c for c in HUIT if c!='0388'],'7 dossiers dont vous faites partie de l’équipe.',
      'Affichage de 1 à 7 sur 7 dossiers.','Affichage de 1 à 7 sur 7 dossiers.')
    s=une(s,'Les invitations, les demandes de lien et la création d’un dossier sont au propriétaire du cabinet.',
            'Les invitations et les demandes de lien sont au propriétaire du cabinet.')
    s=NAV.sub(lambda _:nav_de(REF12,'Dossiers',sans_388=True),s,count=1)
    s=titre(s,'Dossiers','PILIQI · liste « Dossiers » d’un membre du cabinet.')
    s=bande(s,['Un membre ne voit que les dossiers où ses rôles l’ouvrent, sans « Inviter un client » (ecrans.md l. 100).',
      'Les invitations et les demandes sont au seul propriétaire du cabinet (cabinets.md l. 43).',
      'Un dossier est « lié » ou « au lien terminé » (equipe-du-cabinet.md l. 61).'])
    ecrire(p,s)

def page_dossiers_vide():
    p=M13+'R13.3-dossiers-vide.html'; s=lire(p)
    m=MAIN.search(s)[0]
    vide=re.search(r'<section\b.*</section>',m,re.S)[0]
    ic=re.findall(r'<svg.*?</svg>',vide,re.S)
    plus='<a class="bouton bouton--principal" href="#">'+IC_PLUS+'Inviter un client</a>'
    n=('<main class="main" id="main"><div class="page-m1"><header class="entete-page"><div class="entete-page__titres"><div class="entete-page__titre"><h1 class="titre-nu">Dossiers</h1></div>'
       '<p class="entete-page__sous-titre">Aucun dossier.</p></div><div class="entete-page__actions">'+plus+'</div></header>'
       '<section class="carte"><div class="vide15"><b>Aucun dossier.</b><span>Un dossier naît quand un client accepte votre invitation ou quand vous acceptez sa demande.</span></div></section></div></main>')
    s=poser(s,nav_de(REF11,'Dossiers',sans_dossiers=True),n)
    s=style(s,'.vide15{display:grid;gap:6px;justify-items:center;text-align:center;padding:32px 16px;color:var(--tx2)}.vide15 b{color:var(--tx);font-size:16px}')
    s=titre(s,'Dossiers · aucun dossier','PILIQI · liste « Dossiers » d’un cabinet sans dossier.')
    s=bande(s,['Aucun dossier ne se crée à la main : un dossier naît seulement dans la transaction d’un lien (equipe-du-cabinet.md l. 59).',
      '« Inviter un client » est au seul propriétaire du cabinet (cabinets.md l. 43).'])
    ecrire(p,s)

# ------------------------------------------------------------ page publique de l'invitation
def page_invitation_publique():
    p=M13+'N13.5-invitation-du-cabinet.html'; s=lire(p)
    assert s.count('Votre compte et votre formule')>=2
    s=s.replace('Votre compte et votre formule','Votre compte et vos fonctions')
    # le cabinet n'a saisi que le SIREN et l'adresse : elle est l'adresse de connexion, montrée plus bas
    s=entre(s,'<fieldset class="choix-groupe n135-bloc"><legend class="choix-groupe__legende">Vos coordonnées, saisies par Cabinet Exemple</legend>','</fieldset>','',avec_fin=True)
    bulle='<details class="bulle-i"><summary aria-label="Aide" class="bulle-i__bouton">i</summary><div class="bulle-i__texte" role="note">Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe.</div></details>'
    def fonction(nom,prix,texte,coche=False,fixe=False,plus=None):
        return ('<label class="p24-radio%s"><input type="checkbox"%s%s/> <span><b>%s · %s € HT</b><small>%s</small>%s</span></label>'
                %(' p24-radio--on' if coche else '',' checked=""' if coche else '',' disabled=""' if fixe else '',nom,prix,texte,
                  '<small>%s</small>'%plus if plus else ''))
    fonctions=(
      fonction('Devis en ligne','8,00','Envoi par e-mail, lien, acceptation et signature en ligne.',True)
     +fonction('TVA en temps réel','8,00','La page « TVA » : la TVA de chaque mois estimée, la CA3 et ses lignes préparées.',True)
     +fonction('Charges','8,00','Chaque charge avec sa pièce et sa TVA déductible, notes de frais et indemnités kilométriques.',True,True,
               'Ajoutée avec « TVA en temps réel » ou « Comptabilité », elle ne se retire pas tant que l’une d’elles est prise.')
     +fonction('Chiffres clés','5,00','Chiffres clés, graphiques, marge brute et meilleurs produits.',True)
     +fonction('Trésorerie','5,00','Banque, espèces, factures à encaisser, échéances et semaines à venir.',True)
     +fonction('Stockage','5,00','La place des documents déposés sans limite.')
     +fonction('Comptabilité','15,00','Comptabilité générale, clôture, comptes annuels, liasse fiscale et FEC.')
     +fonction('Votre comptable','15,00','Le lien avec votre cabinet d’expertise comptable dans PILIQI.',True,False,
               'Cochée d’office : Cabinet Exemple vous invite.'))
    champ=lambda l,v,a='': '<div class="champ"><span class="champ__libelle">%s</span><div class="champ__valeur">%s</div>%s</div>'%(l,v,'<p class="champ__aide">%s</p>'%a if a else '')
    note=lambda t:'<div class="p24-note">'+INFO+'<div>%s</div></div>'%t
    paiement=re.search(r'<div class="champ"><span class="champ__libelle">Paiement</span>.*?</label></div></div>',s,re.S)[0]
    lien=re.search(r'<p class="p24-sous">Les conditions générales.*?</p>',s,re.S)[0]
    carte_=('<section aria-label="Vos fonctions" class="p24-carte"><div class="p24-carte__tete"><div class="p24-carte__id"><div><h2>Vos fonctions</h2>'
      '<p class="p24-sous">Ajoutez au forfait les fonctions qu’il vous faut.</p></div></div></div><div class="p24-ligne">'
      '<div class="p24-radio p24-radio--on"><span><b>Forfait · 13,00 € HT par mois</b>'
      '<small>Toujours compris : vendre, devis, acomptes et chantiers, encaisser avec la caisse, acheter et stocker, facture électronique, équipe et établissements, 1 Go de documents déposés.</small>'
      '<small>1 établissement, 1 compte en plus de celui du propriétaire et 20 factures par mois compris.</small>'
      '<small>Dans votre forfait : Paiement par lien '+bulle+'</small></span></div>'
      '<div class="wcd-fonctions" role="group" aria-label="Vos fonctions">'+fonctions+'</div>'
      '<p class="p24-sous"><b>Plafond de 79 € HT par mois.</b></p>'
      +note('Sans « Votre comptable », l’invitation de votre cabinet attend que vous l’ajoutiez.')
      +note('Les documents que Cabinet Exemple déposera chez vous compteront dans la place de vos documents ; ses dépôts ne sont jamais refusés.')
      +paiement
      +champ('Factures par mois','20','Par dizaine, de 30 à 480 en plus des 20 comprises (de 50 à 500 par mois), 0,20 € HT chacune ; plus de 500 par mois, sur devis.')
      +champ('Établissements','2, dont 1 compris : 20,00 € HT pour Villeurbanne')
      +champ('Comptes','aucun en plus du vôtre, 1 compris')
      +note('<b>Votre abonnement dès la validation : 82,00 € HT (98,40 € TTC) par mois.</b>')
      +lien+note('Rien n’est facturé avant la validation ; vous changez votre choix jusque-là.')
      +'</div></section>')
    s=entre(s,'<section aria-label="Votre formule" class="p24-carte">','<div class="info-courte">',carte_)
    texte=('Cabinet Exemple utilise PILIQI gratuitement, hors une commission de 0,22 € TTC sur chacun de ses propres paiements en ligne, et ne reçoit rien de l’éditeur pour vous inviter. '
      'Votre abonnement permet à Cabinet Exemple de suivre votre dossier dans PILIQI sans frais pour lui. Vous payez votre abonnement, dont « Votre comptable » (<span class="a-remplir">[prix]</span> HT par mois). '
      'Vous pouvez refuser. Si vous retirez « Votre comptable » ou changez de cabinet, vous gardez votre compte et vos données.')
    s=une(s,'<div class="pub-actions">','<div class="wcd-info">'+note(texte)+'</div><div class="pub-actions">')
    s=style(s,'.wcd-fonctions{display:grid;gap:8px}.wcd-info{margin:0 0 16px}')
    s=titre(s,'Cabinet Exemple vous invite sur PILIQI','PILIQI · page de l’invitation d’un cabinet, étape 1 : compte et fonctions.')
    s=bande(s,['La personne invitée lit les établissements en lecture seule et choisit son mot de passe, ses fonctions, ses options et son paiement (cabinets.md l. 48).',
      '« Votre comptable » est cochée d’office ; sans elle, l’invitation passe « En attente » (cabinets.md l. 52).',
      'Le forfait et les huit fonctions, chacune à son prix (abonnements-formules.md l. 19).',
      'Au-dessus du bouton, ce que le client doit savoir du cabinet (cabinets-suite.md l. 31).',
      'La phrase sur la place des documents déposés par le cabinet (place-des-documents.md l. 22).'])
    ecrire(p,s)

for f in (page_liste,page_accepter,page_refuser,page_refusee,page_retrait,pages_inviter,
          page_portefeuille_proprietaire,page_portefeuille_membre,page_dossiers_membre,page_dossiers_vide,page_invitation_publique):
    f()
