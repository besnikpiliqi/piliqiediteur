# Lot WCa : reconstruit les 12 pages depuis le commit 406e1970. Relançable.
import re, subprocess
SC='/tmp/claude-0/s/776445562285/scratchpad/'; MQ=SC+'maquette/'; EC=MQ+'maquette-et-cahier/en-cours/'; REF='406e1970'
M1='images-module-1d/'
def lire(p): return subprocess.run(['git','-C',MQ,'show',REF+':maquette-et-cahier/en-cours/'+p],capture_output=True,check=True).stdout.decode('utf8')
def ecrire(p,s): open(EC+p,'w',encoding='utf8').write(s)
def une(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90])
    return s.replace(a,b)
def entre(s,debut,fin,nouveau,avec_fin=False):
    i=s.index(debut); assert s.count(debut)==1,debut[:80]
    j=s.index(fin,i+len(debut))
    if avec_fin: j+=len(fin)
    return s[:i]+nouveau+s[j:]
INFO='<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
def bande(s,lignes):
    a='<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">'+INFO+'Annotation de maquette · ne se code pas</p><ul class="annotation__liste">'+''.join('<li>%s</li>'%l for l in lignes)+'</ul></aside>'
    assert '<aside class="annotation"' not in s
    m=re.search(r'<body\b[^>]*>',s); return s[:m.end()]+a+s[m.end():]
def titre(s,t,desc=None):
    s,n=re.subn(r'<title>.*?</title>',lambda m:'<title>'+t+'</title>',s,count=1,flags=re.S); assert n==1
    if desc:
        s=re.sub(r'<meta\b[^>]*name="description"[^>]*>',lambda m:'<meta content="'+desc+'" name="description"/>',s,count=1)
    return s
def style(s,css): return une(s,'</head>','<style id="wca">'+css+'</style></head>') if css else s
def texte_ref(s,p):
    return entre(s,'<h2 class="carte__titre">À quoi sert cette page</h2></div><p>','</p></section>','<h2 class="carte__titre">À quoi sert cette page</h2></div><p>'+p)
PIED='« Règles fiscales 2027.4 · Veille et mises à jour »'
NAV=re.compile(r'<nav\b[^>]*id="side".*?</nav>',re.S)
def nav(s): return NAV.search(s)[0]
def bouton(n,lib):
    for t in re.findall(r'<button\b.*?</button>',n,re.S):
        x=re.sub(r'<small.*?</small>','',re.sub(r'<svg.*?</svg>','',t,flags=re.S),flags=re.S)
        if re.sub(r'<[^>]+>','',x).strip()==lib: return t
    raise KeyError(lib)

# ------------------------------------------------------------ pages de référence des menus
# REF-1
p=M1+'REF-1-menu-proprietaire-espace-de-la-societe.html'; s=lire(p)
s=texte_ref(s,'Cette page dessine le menu complet de S. Haddad, propriétaire de SAS Mobile Express, dans l’administration de la société, avec le pied '+PIED+'. Ce menu est celui d’une société qui a « Votre comptable », avec un cabinet lié comme avec un expert-comptable déclaré ; sans cette fonction, « Mon expert-comptable » et « Échanges » n’y sont pas.')
s=bande(s,['Menu de référence du propriétaire d’une société : le code le donne à chacun de ses écrans (nouveau-piliqi.md l. 35).',
  '« Mon expert-comptable » puis « Échanges » suivent « Tableau de bord », avec « Votre comptable » (ecrans.md l. 105).'])
ecrire(p,s)
# REF-3
p=M1+'REF-3-menu-administratrice-de-tous-les-etablissements.html'; s=lire(p)
s=texte_ref(s,'Cette page dessine le menu complet de L. Fontaine, administratrice de tous les établissements de SAS Mobile Express, dans l’administration de la société. « Mon expert-comptable » et « Échanges » s’y lisent, sans aucun geste. « Fichier des écritures » n’y est pas : ce compte lit la comptabilité sans la tenir. Le menu finit par le pied '+PIED+'.')
s=bande(s,['Menu de référence de l’administrateur de tous les établissements (nouveau-piliqi.md l. 35).',
  '« Mon expert-comptable » en lecture, puis « Échanges », avec « Votre comptable » (ecrans.md l. 105).'])
ecrire(p,s)
# REF-11
p=M1+'REF-11-menu-proprietaire-espace-du-cabinet.html'; s=lire(p); REF11=nav(s)
s=texte_ref(s,'Cette page dessine le menu complet de Claire D., propriétaire de Cabinet Exemple, dans l’espace comptable : ses pages, la liste des dossiers et le groupe « Cabinet », avec le pied '+PIED+'. « Inviter un client » est le bouton de « Dossiers » et d’« Invitations et demandes », sans entrée de menu.')
s=bande(s,['Menu de référence du propriétaire d’un cabinet, dans l’espace comptable (ecrans.md l. 100).',
  'Lui seul voit les invitations et les demandes et invite un client (cabinets.md l. 43).',
  'Le menu ne liste que les dossiers liés ou au lien terminé (equipe-du-cabinet.md l. 61).'])
ecrire(p,s)
# REF-12
p=M1+'REF-12-menu-membre-chef-de-mission-espace-du-cabinet.html'; s=lire(p)
s=texte_ref(s,'Cette page dessine le menu complet de Paul R., membre du cabinet, chef de mission et signataire du dossier 0641. Le menu d’un membre est celui du propriétaire, sans ses pages de gestion. « Mes dossiers » ne liste que les dossiers où ce membre a un rôle ; « Membres et équipes » et « Identité du cabinet » s’y lisent sans aucun geste.')
TOUS='Synthèse · Fiche · Pièces · Ventes et achats · Charges · Banque · Écritures · Comptes · TVA · Contrôles'
lignes=[('Propriétaire, signataire',TOUS+' · Paie et DSN · Juridique · Conseil et IS · Mission · Échanges'),
 ('Chef de mission, collaborateur comptable, assistant',TOUS+' · Conseil et IS · Mission · Échanges<span class="petit13">Dans « Mission », le collaborateur et l’assistant ne lisent que leur temps.</span>'),
 ('Gestionnaire de paie','Synthèse · Fiche · Paie et DSN · Échanges'),
 ('Juriste','Synthèse · Fiche · Juridique · Échanges'),
 ('Consultation','Synthèse · Fiche · Ventes et achats · Charges'),
 ('Expert-comptable déclaré','Ceux du propriétaire, sans « Mission » ; « Fiche » en lecture<span class="petit13">Ses membres : les onglets de leur rôle, sans « Mission ».</span>'),
 ('Dossier au lien terminé','Fiche · Contrôles · Mission · Échanges, en lecture')]
tab=('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Onglets d’un dossier selon le rôle</h2></div>'
 '<div class="tab13" style="--cols:minmax(0,1fr) minmax(0,3fr)" role="table"><div class="tab13__tete" role="row"><span role="columnheader">Qui</span><span role="columnheader">Onglets</span></div>'
 +''.join('<div class="tab13__ligne" role="row"><div role="cell"><b>%s</b></div><div role="cell">%s</div></div>'%l for l in lignes)+
 '</div><p class="petit13" style="margin:10px 0 0">La barre d’un dossier au régime de la déclaration contrôlée a « Recettes et dépenses » et « Déclaration », sans « Paie et DSN », « Juridique » ni « Conseil et IS ».</p></section>')
s=une(s,'</p></section>','</p></section>'+tab)
s=bande(s,['Menu de référence d’un membre du cabinet : le même pour chaque membre, sans les pages de gestion du propriétaire (ecrans.md l. 100).',
  'Les onglets d’un dossier suivent le rôle du membre (missions-du-cabinet.md l. 15).'])
ecrire(p,s)
# REF-13
p=M1+'REF-13-menu-proprietaire-panneau-du-cabinet.html'; s=lire(p); n=nav(s); m=n
for lib in ('Caisse','Devis','Les caisses','Produits','Postes reconnus','Réglages de la caisse'): m=une(m,bouton(n,lib),'')
for a,b in (('Clôtures de caisse','Clôtures'),('Caisse sécurisée','Registre sécurisé'),('Factures et devis','Réglages des factures')):
    m=une(m,'>'+a+'</span>','>'+b+'</span>')
s=une(s,n,m)
t='Menu de référence · Claire D., propriétaire, dans le panneau de Cabinet Exemple · Lyon 2e'
s=titre(s,t,'PILIQI · menu complet de Claire D. dans le panneau de Cabinet Exemple · Lyon 2e.')
s,k=re.subn(r'<h1>.*?</h1>','<h1>'+t+'</h1>',s,count=1,flags=re.S); assert k==1
s=texte_ref(s,'Cette page dessine le menu complet de Claire D., propriétaire de Cabinet Exemple, dans le panneau de Cabinet Exemple · Lyon 2e. L’établissement d’un cabinet n’a ni activité, ni caisse, ni devis, ni produit, ni stock, ni fournisseur, ni poste reconnu : son catalogue n’a que ses services. Le panneau d’un établissement n’a pas de pied « Règles fiscales ».')
s=bande(s,['Établissement d’un cabinet : ni caisse, devis, produit, stock, fournisseur, activité ni poste reconnu (cabinets.md l. 100).',
  'Il garde ses clients liés, ses factures, ses paiements, ses clôtures, son registre sécurisé et « Paiement en ligne » (cabinets.md l. 101).',
  'Du groupe « Achats », il n’a que « Factures d’achat », réduite aux factures reçues (ecrans.md l. 101).'])
ecrire(p,s)
# REF-14
p=M1+'REF-14-menu-proprietaire-administration-du-cabinet.html'; s=lire(p); n=nav(s); m=n
for lib in ('Les caisses','Achats et dépenses','Fournisseurs'): m=une(m,bouton(n,lib),'')
ref1=nav(lire(M1+'REF-1-menu-proprietaire-espace-de-la-societe.html'))
m=une(m,bouton(n,'Clôture de l’exercice'),bouton(ref1,'Contrôles')+bouton(n,'Clôture de l’exercice'))
s=une(s,n,m)
t='Menu de référence · Claire D., propriétaire, dans l’administration de la société du cabinet'
s=titre(s,t,'PILIQI · menu complet de Claire D. dans l’administration de la société de Cabinet Exemple.')
s,k=re.subn(r'<h1>.*?</h1>','<h1>'+t+'</h1>',s,count=1,flags=re.S); assert k==1
s=texte_ref(s,'Cette page dessine le menu complet de Claire D., propriétaire de Cabinet Exemple, dans l’administration de la société du cabinet, du « Tableau de bord » à « Intégrations », avec le pied '+PIED+'. Cette administration ne s’ouvre qu’à Claire D. : aucun membre du cabinet n’y entre. Son menu est celui du propriétaire d’une société, sans « Mon expert-comptable », « Échanges », « Les caisses », « Fournisseurs », « Achats et dépenses » ni « Stock et occasions », et sans les pages qui ne sont que dans l’espace comptable : « Vérification », « Identité », « Journal d’audit », « Données personnelles », « Abonnement » et « Assistance de PILIQI ». « Comptes » n’y liste que les membres du cabinet, sans autre geste que « Transmettre la propriété ».')
s=bande(s,['Administration de la société d’un cabinet : ouverte à son seul propriétaire (ecrans.md l. 102).',
  'Elle n’a ni « Les caisses », ni « Fournisseurs », ni « Achats et dépenses » (cabinets.md l. 102).'])
ecrire(p,s)
# REF-5 : la coquille de l'espace comptable, prise de la page de référence du propriétaire d'un cabinet
p=M1+'REF-5-menu-expert-comptable-declare.html'; s=lire(M1+'REF-11-menu-proprietaire-espace-du-cabinet.html')
t='Menu de référence · Jean P., expert-comptable déclaré'
s=titre(s,t,'PILIQI · menu complet de Jean P., expert-comptable déclaré, dans l’espace comptable.')
s,k=re.subn(r'<h1>.*?</h1>','<h1>'+t+'</h1>',s,count=1,flags=re.S); assert k==1
s=une(s,'<span class="badge">5</span>','')
s=une(s,'title="Claire D. · Propriétaire du cabinet">CD</span><span class="who-t"><b>Claire D.</b><small>Propriétaire du cabinet</small>',
  'title="Jean P. · Expert-comptable déclaré · Cabinet Voisin">JP</span><span class="who-t"><b>Jean P.</b><small>Expert-comptable · Cabinet Voisin</small>')
v=re.search(r'<button class="ni ni--version".*?</button>',nav(s),re.S)[0]
m=('<nav aria-label="Menu principal" class="side" id="side"><button class="fi-ten"><span class="tav">CV</span><span style="min-width:0"><b>Cabinet Voisin</b><small>Expert-comptable déclaré</small></span></button>'
 +''.join(bouton(REF11,l) for l in ('Accueil','Membres et équipes','Échéancier','Messagerie','Télécharger les documents'))
 +'<div class="ng">Mon dossier</div><button class="ni"><span aria-hidden="true" class="dsq c-f"></span><span class="nl">SARL Troc Multimédia</span><span class="ld on" title="Déclaré"></span></button>'
 +v+'</nav>')
s=une(s,nav(s),m)
s=texte_ref(s,'Cette page dessine le menu complet de Jean P., expert-comptable déclaré par SARL Troc Multimédia, quand la déclaration accorde le téléchargement des documents ; les membres de son cabinet ont le même menu, « Membres et équipes » en lecture. L’expert-comptable déclaré travaille dans l’espace comptable, avec les membres de son cabinet, sur le dossier de la seule société qui l’a déclaré.')
s=bande(s,['Menu de référence de l’expert-comptable déclaré, dans l’espace comptable (ecrans.md l. 100).',
  'Il n’ouvre jamais l’espace de la société et n’y a que le dossier de sa société (cabinets.md l. 79).',
  'Il crée lui-même les membres de son cabinet dans « Membres et équipes » (equipe-du-cabinet.md l. 79).'])
ecrire(p,s)

# ------------------------------------------------------------ accueil du cabinet (et sa variante)
for p in (M1+'images-module-26b-F26.22-R13.1-accueil-proprietaire.html','images-module-26b/F26.22-R13.1-accueil-proprietaire.html'):
    s=lire(p)
    s=une(s,'>Nouveau dossier</a>','>Inviter un client</a>')
    s=une(s,'Vos étapes : les huit sont faites','Vos étapes : les cinq sont faites'); s=une(s,'8 sur 8','5 sur 5')
    s=une(s,'<span class="chiffre__libelle">À faire</span><span class="chiffre__valeur">43</span>','<span class="chiffre__libelle">À faire</span><span class="chiffre__valeur">41</span>')
    s=une(s,'<span class="verif-compte">43</span>','<span class="verif-compte">41</span>')
    s=une(s,'>Tout<span class="filtre__nombre">43</span>','>Tout<span class="filtre__nombre">41</span>')
    s=une(s,'>En attente<span class="filtre__nombre">22</span>','>En attente<span class="filtre__nombre">20</span>')
    s=une(s,'Tous les dossiers<small>43</small>','Tous les dossiers<small>41</small>')
    s=une(s,'<span>Dr A. K.<small>2</small></span>',''); s=une(s,'<span>Boulangerie des Quais<small>1</small></span>','')
    lis=re.findall(r'<li>(?:(?!</li>).)*</li>',s,re.S)
    def li(mot):
        x=[l for l in lis if mot in l]; assert len(x)==1,(mot,len(x)); return x[0]
    s=une(s,li('Inviter le Dr A. K.'),'')
    s=une(s,li('Demande de lien reçue de'),'')
    a=li('expire dans 2 jours</span>')
    b=a.replace(re.search(r'<span class="liste13__texte">.*?<span class="liste13__gestes">',a,re.S)[0],'<span class="liste13__texte"><span><b>1 invitation expire le 05/12/2027</b></span><small>SARL Boulangerie des Quais · envoyée le 28/11/2027</small></span><span class="liste13__gestes">')
    b=une(b,'>Ouvrir</a>','>Invitations et demandes</a>')
    s=une(s,a,b)
    # Charges à valider : une ligne « À faire » par dossier que « Vos clients » montre
    modele=li('2 charges à valider · Lebrun Mobile')
    ajout=''
    for num,nom in (('0427','Atelier Morel'),('0512','Hôtel des Tilleuls')):
        x=une(modele,'>0633<','>'+num+'<'); ajout+=une(x,'2 charges à valider · Lebrun Mobile','2 charges à valider · '+nom)
    s=une(s,modele,ajout+modele)
    s=une(s,'<span class="chiffre__libelle">À faire</span><span class="chiffre__valeur">41</span>','<span class="chiffre__libelle">À faire</span><span class="chiffre__valeur">43</span>')
    s=une(s,'<span class="verif-compte">41</span>','<span class="verif-compte">43</span>')
    s=une(s,'>Tout<span class="filtre__nombre">41</span>','>Tout<span class="filtre__nombre">43</span>')
    s=une(s,'>En attente<span class="filtre__nombre">20</span>','>En attente<span class="filtre__nombre">22</span>')
    s=une(s,'Tous les dossiers<small>41</small>','Tous les dossiers<small>43</small>')
    s=une(s,'Atelier Morel<small>9</small>','Atelier Morel<small>10</small>')
    s=une(s,'Hôtel des Tilleuls<small>5</small>','Hôtel des Tilleuls<small>6</small>')
    # Vos clients
    s=une(s,'<span class="verif-compte">9 dossiers</span>','<span class="verif-compte">8 dossiers</span>')
    s=entre(s,'<button class="filtre filtre--actif">Tous<span class="filtre__nombre">9</span></button>','<span class="select13"',
      '<button class="filtre filtre--actif">Tous<span class="filtre__nombre">8</span></button><button class="filtre">Liés<span class="filtre__nombre">7</span></button><button class="filtre">Liens terminés<span class="filtre__nombre">1</span></button></div>')
    tr=re.findall(r'<tr><td><span class="nom13">.*?</tr>',s,re.S); assert len(tr)==9
    t388=[t for t in tr if '>0388<' in t][0]; t719=[t for t in tr if '>0719<' in t][0]
    n=re.sub(r'<td data-l="État de la société">.*?</td>','<td data-l="État de la société"><span class="pastille pastille--ok"><span class="pastille__point"></span>Active</span></td>',t388,flags=re.S)
    n=une(n,'<td data-l="Fin d’exercice">—</td>','<td data-l="Fin d’exercice">Décembre</td>')
    n=une(n,'data-l="Établissements">Aucun</td>','data-l="Établissements">1</td>')
    n=une(n,'data-l="Lié depuis">—</td>','data-l="Lié depuis">03/12/2027</td>')
    s=une(s,t388,n); s=une(s,t719,'')
    for num,a,b in (('0427',5,2),('0641',5,4)):
        t=[x for x in re.findall(r'<tr><td><span class="nom13">.*?</tr>',s,re.S) if '>'+num+'<' in x][0]
        s=une(s,t,une(t,'%d charges à valider'%a,'%d charges à valider'%b))
    s=bande(s,['Un seul accueil pour tout compte du cabinet, chaque bloc montré selon les rôles qui le lisent (cabinets.md l. 40).',
      'Cinq étapes : code du courrier, Ordre, membres et experts-comptables, clients invités, équipes (cabinets.md l. 30).',
      'Seul le propriétaire voit les invitations et les demandes ; « Inviter un client » ouvre l’invitation (cabinets.md l. 43).',
      '« Vos clients » ne liste que les dossiers liés ou au lien terminé (equipe-du-cabinet.md l. 61).'])
    ecrire(p,s)

# ------------------------------------------------------------ dossiers
p='images-module-26b/F26.22-R13.3-dossiers-proprietaire.html'; s=lire(p)
s=une(s,'9 dossiers suivis par le cabinet','8 dossiers suivis par le cabinet')
s=une(s,'>Nouveau dossier</a>','>Inviter un client</a>')
s=entre(s,'<button class="filtre filtre--actif">Tous<span class="filtre__nombre">9</span></button>','<span class="select13"',
  '<button class="filtre filtre--actif">Tous<span class="filtre__nombre">8</span></button><button class="filtre">Liés<span class="filtre__nombre">7</span></button><button class="filtre">Liens terminés<span class="filtre__nombre">1</span></button></div>')
morceaux=s.split('<div class="tab13__ligne" role="row">'); assert len(morceaux)==10
fin=morceaux[-1]; k=fin.index('<p class="petit13">Affichage'); 
dern=fin[:k]; reste=fin[k:]; lignes=morceaux[1:-1]+[dern]
tete=morceaux[0]
out=[]
for l in lignes:
    if '>0719<' in l: continue
    if '>0388<' in l:
        l=une(l,'aucun établissement ouvert<br>Demande de lien reçue le 01/12/2027','1 établissement ouvert<br>Fin d’exercice décembre · lié depuis le 03/12/2027')
        l=une(l,'<span class="pastille pastille--attention"><span class="pastille__point"></span>Demande reçue</span>','<span class="pastille pastille--ok"><span class="pastille__point"></span>Lié</span>')
    out.append(l)
assert len(out)==8
# la liste se ferme après sa dernière ligne ; les invitations et les demandes ont leur page
x=reste.index('Invitations et demandes</h2>'); y=reste.rindex('<section class="carte">',0,x); z=reste.index('</section>',x)+len('</section>')
reste=reste[:y]+reste[z:]
reste=une(reste,'Affichage de 1 à 9 sur 9 dossiers','Affichage de 1 à 8 sur 8 dossiers')
s=tete+''.join('<div class="tab13__ligne" role="row">'+l for l in out)+reste
s=une(s,'minmax(0,1.3fr) auto"','minmax(0,1.3fr) 72px"')
s=bande(s,['Un dossier est « lié » ou « au lien terminé » : aucun ne naît d’une invitation ni d’une demande (equipe-du-cabinet.md l. 61).',
  'Chaque dossier porte un établissement de facturation du cabinet, que la liste filtre (equipe-du-cabinet.md l. 63).',
  'Les invitations et les demandes sont sur la page « Invitations et demandes », réservée au propriétaire (cabinets.md l. 43).'])
ecrire(p,s)

# ------------------------------------------------------------ Mon expert-comptable
def partages(coches):
    T=[('banque','Compte bancaire, en lecture seule','Les opérations de votre compte professionnel, chaque jour. Aucun paiement possible. Ne s’offre qu’avec « Tous les établissements, présents et futurs ».'),
       ('pieces','Justificatifs déposés','Les photos et PDF que vous déposez : tickets, factures papier, notes de frais.'),
       ('fact','Factures électroniques','Vos factures reçues et émises par la plateforme agréée.'),
       ('paie','Paie','Les variables du mois et les documents du personnel.'),
       ('jur','Juridique','Associés et dividendes : associés, décisions déposées, distributions.')]
    li=''
    for k,t,d in T:
        on=k in coches
        li+=('<li><label class="tog"><input %sdata-k="%s" type="checkbox"/><span aria-hidden="true" class="sw"></span><span class="sr">%s</span></label><div><b>%s</b><p>%s</p></div>%s</li>'
             %('checked="" ' if on else '',k,t,t,d,'<span class="chip ok s">Partagé</span>' if on else '<span class="chip s">Non partagé</span>'))
    return '<p class="cab13-sous" style="margin:18px 0 4px">Ce que vous partagez</p><ul class="shl">'+li+'</ul>'
PHRASE='<p class="cab13-note" style="margin-top:12px">La double authentification est obligatoire pour chaque personne, dès sa première connexion. Chaque geste ci-dessus demande votre code de double authentification.</p>'
def declarer(s):
    return une(s,'PILIQI crée un compte pour chaque personne que vous nommez, qui choisit son mot de passe par un lien valable 7 jours envoyé à son adresse professionnelle.',
      'PILIQI crée le compte de votre comptable, qui crée ceux des membres de son cabinet ; votre comptable choisit son mot de passe par un lien valable 7 jours envoyé à son adresse professionnelle.')
# cabinet lié
p=M1+'images-module-13-E13.2-cabinet-comptable-cabinet-lie-verifie.html'; s=lire(p)
s=titre(s,'Mon expert-comptable · cabinet lié vérifié','PILIQI · écran « Mon expert-comptable » d’une société liée à un cabinet vérifié.')
s=une(s,'<p>Ont accès à votre société : Claire D., Paul R., Inès B., Sarah V., Marc L.</p>',
  '<p class="cab13-sous" style="margin-top:14px">Signataire : Claire D.</p><p>Expert-comptable inscrite au tableau de l’Ordre, qualité vérifiée · n° d’inscription 14-0042871 · conseil régional Auvergne-Rhône-Alpes.</p>')
s=une(s,'</form><div class="ajout"><p class="cab13-sous" style="margin-top:0">Ce que demande la tenue',
  '</form>'+partages({'pieces','fact','paie','jur'})+'<div class="ajout"><p class="cab13-sous" style="margin-top:0">Ce que demande la tenue')
s=une(s,'À cocher dans « Ce que vous partagez » de « Liaison et partage »','À cocher dans « Ce que vous partagez », ci-dessus')
i=s.index('>Mettre fin au lien</button>'); j=s.index('</div>',i)+len('</div>')
s=s[:j]+PHRASE+s[j:]
s=declarer(s)
s=bande(s,['Le cabinet lié : son identité, sa vérification et le signataire, jamais son équipe (isolation-cabinets.md l. 51).',
  'Huit cases, cochées et décochées par le seul propriétaire ; « Télécharger » jamais par défaut (cabinets.md l. 60).',
  'Établissements et partages se règlent sur la même page, la banque avec tous les établissements seulement (cabinets.md l. 62).',
  'Double authentification obligatoire dès la première connexion (connexion-et-securite.md l. 34).'])
ecrire(p,s)
# expert-comptable déclaré
p=M1+'images-module-13-E13.2-cabinet-comptable-expert-comptable-declare.html'; s=lire(p)
s=titre(s,'Mon expert-comptable · expert-comptable déclaré','PILIQI · écran « Mon expert-comptable » d’une société qui a un expert-comptable déclaré.')
QNV='Qualité non vérifiée par PILIQI.'
def personne(ini,nom,info,role,cnx,gestes):
    return ('<li><span class="av13">%s</span><div><b>%s</b><small>%s</small>%s<small>%s</small></div><span class="cab13-etat cab13-etat--ok">Actif</span></li>'
      '<li style="padding-top:0;background:none"><div style="grid-column:1"></div><span style="display:flex;flex-wrap:wrap;gap:6px">%s</span></li>'
      %(ini,nom,info,role,cnx,''.join('<button class="cab13-btn" type="button">%s</button>'%g for g in gestes)))
def role(c,t): return '<span class="roles13"><span class="role13 %s">%s</span></span>'%(c,t)
ICONE=re.search(r'<h3>\s*(<svg.*?</svg>)',lire(M1+'images-module-13-E13.2-cabinet-comptable-cabinet-lie-verifie.html'),re.S)[1]
qui=('<section class="fi-sec"><div class="sh2"><div class="tt"><h3>'+ICONE+' Votre expert-comptable déclaré : Cabinet Voisin</h3></div></div><div class="sb"><div class="ajout">'
 '<p class="cab13-note" style="margin-top:0">SIREN 007 479 900 · déclaré le 15/02/2027. Il travaille dans l’espace comptable, jamais dans l’espace de la société.</p>'
 '<p class="cab13-sous">Le comptable</p><ul class="cab13-liste">'
 +personne('JP','Jean P.','j.petit@cabinet-voisin.example · '+QNV,'','Dernière connexion le 03/12/2027 à 08:52',['Remplacer','Suspendre','Retirer'])+
 '</ul><p class="cab13-sous">Membres de son cabinet</p>'
 '<p class="cab13-note" style="margin:0 0 10px">2 comptes ouverts, 2 utilisés. Vous fixez ce nombre dans « Changer vos fonctions et vos options ».</p><ul class="cab13-liste">'
 +personne('LM','Léa M.',QNV,role('role13--compta','Collaboratrice comptable'),'Dernière connexion le 03/12/2027 à 09:10',['Suspendre','Retirer'])
 +personne('HT','Hugo T.',QNV,role('role13--assist','Assistant'),'Dernière connexion le 02/12/2027 à 17:34',['Suspendre','Retirer'])+
 '</ul></div></div></section>')
s=une(s,'<div class="fi-stack"><section class="fi-sec"><div class="sb">','<div class="fi-stack">'+qui+'<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Ce que voit votre expert-comptable</h3></div></div><div class="sb">')
s=une(s,'</form></div>','</form>'+partages({'banque','pieces','fact','paie','jur'})+'</div>')
i=s.index('>Enregistrer</button>'); j=s.index('</div>',i)+len('</div>')
s=s[:j]+PHRASE+s[j:]
s=declarer(s)
a=s.index('<div class="ajout"><p class="cab13-sous" style="margin-top:0">Expert-comptable déclaré : Cabinet Voisin</p>')
b=s.index('<section class="fi-sec">',a); c=s.rindex('</section>',a,b)
s=s[:a]+'</div>'+s[c:]
s=bande(s,['Le propriétaire voit le comptable et chaque membre, son rôle et sa dernière connexion (equipe-du-cabinet.md l. 84).',
  'Il ouvre le nombre de membres ; le comptable les crée dans ce nombre (equipe-du-cabinet.md l. 82).',
  'Aucune personne déclarée n’est présentée comme inscrite à l’Ordre : « Qualité non vérifiée par PILIQI. » (cabinets.md l. 85).',
  'Tant que la déclaration attend son cabinet, le propriétaire suspend ou retire chaque compte (cabinets.md l. 87).',
  'Double authentification obligatoire pour chaque personne, dès sa première connexion (connexion-et-securite.md l. 34).'])
ecrire(p,s)

# ------------------------------------------------------------ Échanges
p=M1+'images-module-15-E15.3-090-messages.html'; s=lire(p)
s=titre(s,'Échanges · fils','PILIQI · écran « Échanges » d’une société : fils, demandes, questions et dépôts.')
a=s.index('<div class="eyebrow">'); b=s.index('<div class="ajout"><section class="card"><div class="ch"><h3>Vos fils</h3>')
onglets=''.join('<button class="filtre%s" type="button">%s<span class="filtre__nombre">%s</span></button>'%(' filtre--actif' if i==0 else '',l,n) for i,(l,n) in enumerate((('Fils',3),('Demandes',5),('Questions',1),('Vos dépôts',5))))
s=s[:a]+'<header class="ph"><div class="pht"><h1>Échanges</h1><p class="sub">Vos échanges avec le Cabinet Exemple.</p></div></header><div class="filtres" style="margin-bottom:14px">'+onglets+'</div>'+s[b:]
s=une(s,'<div class="grid g2w"><section class="card"><div class="ch"><h3>Conversation','<section class="card" style="margin-top:14px"><div class="ch"><h3>Conversation')
a=s.index('<section class="card"><div class="ch"><h3>Votre équipe</h3>'); b=s.index('</section>',a)+len('</section>')
assert s[b:b+6]=='</div>'
s=s[:a]+s[b+6:]
s=une(s,'title="Inès B. · Collaboratrice comptable"','title="Inès B. · Cabinet Exemple"')
s=bande(s,['Une seule page « Échanges » : fils, demandes, questions et dépôts, en onglets (echanges-cabinet-client.md l. 17).',
  'La société ne lit jamais l’équipe du cabinet ni ses rôles (isolation-cabinets.md l. 52).',
  'Elle y lit ses échanges avec son comptable, le propriétaire y écrivant (isolation-cabinets.md l. 56).'])
ecrire(p,s)
print('ok')
