# Lot WCk : « Mon expert-comptable » vue par la société (22 pages).
# Usage : python3 -I faire.py  (relançable ; repart des originaux de avant/ ; n'écrit que ce qui change)
import os, re
SC='/tmp/claude-0/s/776445562285/scratchpad/'; EC=SC+'maquette/maquette-et-cahier/en-cours/'
ICI=SC+'etude-w20/travail/vague-c-dessin/WCk/'; AVANT=ICI+'avant/'
D='images-module-1d/'; M13='images-module-13/'

def lire(p): return open(AVANT+p,encoding='utf8').read()
def ecrire(p,s):
    if not os.path.exists(EC+p) or open(EC+p,encoding='utf8').read()!=s:
        open(EC+p,'w',encoding='utf8').write(s); print('écrit',p)
def une(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90])
    return s.replace(a,b)
def sub1(rx,b,s,n=1):
    s,k=re.subn(rx,lambda m:b,s,flags=re.S); assert k==n,(k,rx[:90]); return s
def main_de(s): return re.search(r'<main\b.*?</main>',s,re.S)[0]
def styles(s): return re.findall(r'<style\b[^>]*>.*?</style>',s,re.S)

INFO='<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
def bande(s,lignes):
    assert 1<=len(lignes)<=5
    a='<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">'+INFO+'Annotation de maquette · ne se code pas</p><ul class="annotation__liste">'+''.join('<li>%s</li>'%l for l in lignes)+'</ul></aside>'
    s=re.sub(r'<aside class="annotation".*?</aside>','',s,flags=re.S)
    m=re.search(r'<body\b[^>]*>',s); return s[:m.end()]+a+s[m.end():]
def titre(s,t):
    s=sub1(r'<title>.*?</title>','<title>Mon expert-comptable · '+t+' · PILIQI</title>',s)
    return sub1(r'<meta\b[^>]*name="description"[^>]*>|<meta\b[^>]*content="[^"]*"[^>]*name="description"[^>]*>',
        '<meta name="description" content="PILIQI · « Mon expert-comptable » · '+t+'."/>',s)

# ------------------------------------------------------------ fenêtres
def code(texte):
    return ('<div class="champ"><label class="champ__libelle" for="confirmation">Code de votre application d’authentification</label>'
            '<input class="champ__saisie champ__saisie--chiffres" id="confirmation" name="confirmation" type="text" value="" inputmode="numeric" placeholder="000 000" aria-describedby="confirmation-aide">'
            '<p class="champ__aide" id="confirmation-aide">'+texte+'</p></div>')
def fenetre(s,titre_f=None,sous=None,corps=None):
    if titre_f: s=sub1(r'(?<=<h2 class="fenetre__titre" id="titre-fenetre">).*?(?=</h2>)',titre_f,s)
    if sous: s=sub1(r'(?<=<p class="fenetre__sous-titre">).*?(?=</p>)',sous,s)
    if corps:
        i=s.index('<div class="fenetre__corps">')+len('<div class="fenetre__corps">')
        j=s.index('<div class="confirmation">')
        s=s[:i]+corps+s[j:]
    return s

# ------------------------------------------------------------ expert-comptable déclaré (SARL Troc Multimédia)
DECL=lire('modeles/declare.html'); LIE=lire('modeles/lie.html')
QNV='Qualité non vérifiée par PILIQI.'
def btns(noms):
    return ('<li style="padding-top:0;background:none"><div style="grid-column:1"></div><span style="display:flex;flex-wrap:wrap;gap:6px">'
            +''.join('<button class="cab13-btn" type="button">%s</button>'%n for n in noms)+'</span></li>')
def etat(e):
    k,t=e
    return '<span class="cab13-etat%s">%s</span>'%(' cab13-etat--'+k if k else '',t)
ACTIF=('ok','Actif'); SUSPENDU=('att','Suspendu'); RETIRE=('','Retiré')
def comptable(qui):
    if qui=='jean': nom,av,mail,conn,e,b='Jean P.','JP','j.petit','Dernière connexion le 03/12/2027 à 08:52',ACTIF,['Remplacer','Envoyer un nouveau lien','Suspendre','Retirer']
    elif qui=='jean-suspendu': nom,av,mail,conn,e,b='Jean P.','JP','j.petit','Dernière connexion le 03/12/2027 à 08:52',SUSPENDU,['Remplacer','Réactiver','Retirer']
    else:
        nom,av='Hélène M.','HM'; conn='Aucune connexion à ce jour'; b=['Remplacer','Corriger l’adresse','Envoyer un nouveau lien','Retirer']
        mail='helene.mercier' if qui=='helene-corrigee' else 'h.mercier'
        e={'helene':('att','Lien envoyé le 02/12/2027, expire le 09/12/2027'),
           'helene-expire':('dan','Lien expiré le 02/12/2027'),
           'helene-corrigee':('att','Lien envoyé le 03/12/2027, expire le 10/12/2027'),
           'helene-renvoye':('att','Lien envoyé le 03/12/2027, expire le 10/12/2027')}[qui]
    return ('<ul class="cab13-liste"><li><span class="av13">%s</span><div><b>%s</b><small>%s@cabinet-voisin.example · %s</small><small>%s</small></div>%s</li>%s</ul>'
            %(av,nom,mail,QNV,conn,etat(e),btns(b)))
MEMBRES=[('LM','Léa M.','compta','Collaboratrice comptable','03/12/2027 à 09:10'),
         ('HT','Hugo T.','assist','Assistant','02/12/2027 à 17:34'),
         ('CT','Camille T.','compta','Collaborateur comptable','26/11/2027 à 14:05'),
         ('YG','Yann G.','lecture','Consultation','12/11/2027 à 10:20')]
def membres(etats):
    # quatre comptes ouverts : un compte suspendu reste utilisé, un compte retiré ne l'est plus
    out=''
    for (av,nom,cl,role,conn),e in zip(MEMBRES,etats):
        b={ACTIF:['Suspendre','Retirer'],SUSPENDU:['Réactiver','Retirer'],RETIRE:['Réintégrer']}[e]
        out+=('<li><span class="av13">%s</span><div><b>%s</b><small>%s</small><span class="roles13"><span class="role13 role13--%s">%s</span></span>'
              '<small>Dernière connexion le %s</small></div>%s</li>%s')%(av,nom,QNV,cl,role,conn,etat(e),btns(b))
    utilises=sum(e!=RETIRE for e in etats)
    return ('<p class="cab13-note" style="margin:0 0 10px">4 comptes ouverts, %d utilisés. Vous fixez ce nombre dans « Changer vos fonctions et vos options ».</p>'
            '<ul class="cab13-liste">%s</ul>')%(utilises,out)
COURANT=[ACTIF,ACTIF,ACTIF,RETIRE]

def page_declare(p,t,qui='jean',etats=COURANT,message=None,lignes=()):
    s=lire(p); assert styles(s)==styles(DECL)
    m=main_de(DECL)
    i=m.index('<p class="cab13-sous">Le comptable</p>')+len('<p class="cab13-sous">Le comptable</p>')
    k=m.index('</div></div></section>',i)
    m=m[:i]+comptable(qui)+'<p class="cab13-sous">Membres de son cabinet</p>'+membres(etats)+m[k:]
    if message:
        al=re.search(r'<div class="alerte alerte--ok" role="status">.*?</div></div>',main_de(s),re.S)[0]
        al=sub1(r'(?<=<p>).*?(?=</p>)',message,al)
        m=une(m,'</header>','</header>'+al)
    s=sub1(r'<main\b.*?</main>',m,s)
    if qui.startswith('helene'):
        s=une(s,'</head>','<style>@media (max-width:640px){.cab13-liste li:has(>.cab13-etat--att,>.cab13-etat--dan){flex-wrap:wrap}.cab13-liste li:has(>.cab13-etat--att,>.cab13-etat--dan)>div{flex:1 1 calc(100% - 46px)}.cab13-liste li>.cab13-etat--att,.cab13-liste li>.cab13-etat--dan{margin-left:46px}}</style></head>')
    return titre(s,t),list(lignes)

L_PAGE='Le propriétaire voit le comptable et chaque membre, son rôle et sa dernière connexion (equipe-du-cabinet.md l. 84).'
L_COMPTES='Il suspend, réactive, retire et réintègre ces comptes ; seul le comptable reçoit un lien ou se voit corriger son adresse (cabinets.md l. 87).'
L_NOMBRE='Il ouvre le nombre de membres : un compte suspendu reste compté, un compte retiré ne l’est plus (equipe-du-cabinet.md l. 82).'
L_DA='Double authentification obligatoire pour chaque personne, dès sa première connexion (connexion-et-securite.md l. 34).'
def finir(p,s,lignes): ecrire(p,bande(s,lignes))

def troc():
    # remplacer le comptable
    p=D+'images-module-13-E13.2-ajouter-une-personne.html'
    s,_=page_declare(p,'remplacer le comptable')
    corps=('<p class="fi-desc">La déclaration a toujours un comptable, et un seul.</p>'
      '<fieldset class="wck-choix"><legend class="lb">Le nouveau comptable</legend>'
      '<label class="wck-radio"><input type="radio" name="remp"/><span>Un membre de son cabinet</span></label>'
      '<div class="wck-sous"><select class="champ__saisie" aria-label="Membre de son cabinet" disabled=""><option>Léa M. · Collaboratrice comptable</option><option>Hugo T. · Assistant</option><option>Camille T. · Collaborateur comptable</option></select></div>'
      '<label class="wck-radio"><input type="radio" name="remp" checked=""/><span>Une nouvelle personne</span></label>'
      '<div class="wck-sous"><div class="fi-fld full"><label class="lb" for="np-nom">Nom</label><input id="np-nom" class="fi-in" type="text" value="Hélène M."></div>'
      '<div class="fi-fld full"><label class="lb" for="np-mail">Adresse e-mail professionnelle</label><input id="np-mail" class="fi-in" type="text" value="h.mercier@cabinet-voisin.example"></div>'
      '<p class="fi-desc">PILIQI lui envoie un lien, valable 7 jours, pour choisir son mot de passe. Sa qualité n’est pas vérifiée par PILIQI.</p></div></fieldset>')
    s=fenetre(s,'Remplacer le comptable',None,corps)
    s=une(s,'Confirmez l’enregistrement avec le code à 6 chiffres.','Confirmez le remplacement avec le code à 6 chiffres.')
    s=sub1(r'(?<=<a class="bouton bouton--principal" href="#">).*?(?=</a></div></section>)','Remplacer',s)
    s=une(s,'</head>','<style>.wck-choix{border:0;margin:0;padding:0;min-width:0;display:flex;flex-direction:column;gap:10px}.wck-choix legend{padding:0;margin-bottom:8px}'
      '.wck-radio{display:flex;gap:8px;align-items:center}.wck-sous{display:flex;flex-direction:column;gap:12px;padding-left:24px;min-width:0}.wck-sous select{width:100%;min-width:0}@media (max-width:640px){.wck-sous{padding-left:0}}</style></head>')
    finir(p,s,['La déclaration a toujours un comptable, et un seul, que le propriétaire remplace par un membre ou une nouvelle personne (cabinets.md l. 88).',
      L_PAGE,'Une personne déclarée n’est jamais présentée comme inscrite à l’Ordre (cabinets.md l. 85).',L_DA])

    p=D+'images-module-13-E13.2-inviter-votre-expert-comptable.html'
    s,_=page_declare(p,'inviter votre expert-comptable')
    finir(p,s,['Le propriétaire seul invite, à une adresse saisie : l’e-mail nomme la société et n’ouvre rien d’elle (cabinets.md l. 73).',
      'Une invitation par adresse tous les 7 jours au plus (cabinets.md l. 73).',L_PAGE,L_DA])

    N=M13+'N13.2-'
    # adresse du comptable
    for suf,qui,msg,t in (('','helene',None,'corriger l’adresse du comptable'),
                          ('-apres','helene-corrigee','L’adresse d’Hélène M. est corrigée : un lien valable 7 jours lui est envoyé.','adresse du comptable corrigée')):
        p=N+'fenetre-corriger-adresse-personne-invitee-expert%s.html'%suf
        s,_=page_declare(p,t,qui,message=msg)
        finir(p,s,[L_PAGE,'L’adresse ne se corrige que tant que le comptable n’a pas choisi son mot de passe ; un nouveau lien de 7 jours part (cabinets.md l. 87).',L_NOMBRE,L_DA])
    # nouveau lien
    for suf,qui,msg,t in (('','helene-expire',None,'envoyer un nouveau lien'),
                          ('-apres','helene-renvoye','Un nouveau lien, valable 7 jours, est envoyé à Hélène M.','nouveau lien envoyé')):
        p=N+'nouveau-lien-envoye-personne-expert-comptable-de%s.html'%suf
        s,_=page_declare(p,t,qui,message=msg)
        if not suf: s=une(s,'<b>Sophie L.</b> · s.laurent@cabinet-voisin.example','<b>Hélène M.</b> · h.mercier@cabinet-voisin.example')
        finir(p,s,[L_PAGE,'Le propriétaire redonne l’accès au comptable par un nouveau lien, valable 7 jours (cabinets.md l. 87).',L_NOMBRE,L_DA])
    # réactivation d'un membre
    for suf,et,msg,t in (('',[ACTIF,ACTIF,SUSPENDU,RETIRE],None,'réactiver un membre'),
                         ('-apres',COURANT,'Le compte de Camille T. est réactivé : la personne se reconnecte.','membre réactivé')):
        p=N+'reactivation-personne-expert-comptable-declare-c%s.html'%suf
        s,_=page_declare(p,t,etats=et,message=msg)
        if not suf: s=une(s,'<b>Camille T.</b> · c.thomas@cabinet-voisin.example','<b>Camille T.</b> · Collaborateur comptable')
        finir(p,s,[L_PAGE,L_COMPTES,L_NOMBRE,'Les sessions d’avant ne reviennent pas : la personne se reconnecte (comptes-et-equipe.md l. 86).',L_DA])
    # retrait puis réintégration d'un membre
    for suf,et,msg,t in (('',[ACTIF,ACTIF,ACTIF,ACTIF],None,'retirer un membre'),
                         ('-apres',COURANT,'Le compte de Yann G. est retiré : toutes ses sessions sont fermées.','membre retiré')):
        p=N+'retrait-personne-expert-comptable-declare-confir%s.html'%suf
        s,_=page_declare(p,t,etats=et,message=msg)
        if not suf:
            s=une(s,'Retirer Jean P.','Retirer Yann G.',2)
            s=une(s,'<b>Jean P.</b> · j.petit@cabinet-voisin.example','<b>Yann G.</b> · Consultation')
            s=une(s,'Son compte garde son rôle et son établissement.','Son compte garde son rôle.')
        finir(p,s,[L_PAGE,L_COMPTES,'Le retrait ferme aussitôt toutes les sessions ; retiré par le propriétaire, le compte ne se réintègre que par lui (comptes-et-equipe.md l. 86).',L_NOMBRE,L_DA])
    for suf,et,msg,t in (('',COURANT,None,'réintégrer un membre'),
                         ('-apres',[ACTIF,ACTIF,ACTIF,ACTIF],'Le compte de Yann G. est réintégré : la personne se reconnecte.','membre réintégré')):
        p=N+'reintegration-personne-retiree-expert-comptable%s.html'%suf
        s,_=page_declare(p,t,etats=et,message=msg)
        if not suf:
            s=une(s,'<b>Yann G.</b> · y.garcia@cabinet-voisin.example','<b>Yann G.</b> · Consultation')
            s=une(s,'PILIQI envoie à cette adresse un lien valable 7 jours, où la personne choisit son mot de passe. Ses sessions d’avant ne reviennent pas.',
                    'Yann G. pourra de nouveau se connecter. Ses sessions d’avant ne reviennent pas : la personne se reconnecte.')
            s=une(s,'Son compte garde son rôle et son établissement.','Son compte garde son rôle.')
        finir(p,s,[L_PAGE,'Le propriétaire seul réintègre un compte qu’il a retiré (equipe-du-cabinet.md l. 84).',L_NOMBRE,
          'Les sessions d’avant ne reviennent pas : la personne se reconnecte (comptes-et-equipe.md l. 86).',L_DA])
    # suspension du comptable
    for suf,qui,msg,t in (('','jean',None,'suspendre le comptable'),
                          ('-apres','jean-suspendu','Le compte de Jean P. est suspendu : toutes ses sessions sont fermées.','comptable suspendu')):
        p=N+'suspension-personne-expert-comptable-declare-con%s.html'%suf
        s,_=page_declare(p,t,qui,message=msg)
        if not suf:
            s=une(s,'<b>Jean P.</b> · j.petit@cabinet-voisin.example','<b>Jean P.</b> · Expert-comptable de la société')
            s=une(s,'ne se connecte plus à votre espace tant que','ne se connecte plus à l’espace comptable tant que')
        finir(p,s,[L_PAGE,L_COMPTES,'La suspension ferme aussitôt toutes les sessions ; seul le propriétaire réactive un compte qu’il a suspendu (comptes-et-equipe.md l. 86).',L_DA])

# ------------------------------------------------------------ cabinet lié
L_LIE='Le cabinet lié : son identité, sa vérification et le signataire, jamais son équipe (isolation-cabinets.md l. 51).'
L_MEME='Établissements et partages se règlent sur la même page, la banque avec tous les établissements seulement (cabinets.md l. 62).'
L_DA1='Double authentification obligatoire dès la première connexion (connexion-et-securite.md l. 34).'
NOTE_DA='La double authentification est obligatoire pour chaque personne, dès sa première connexion. Chaque geste ci-dessus demande votre code de double authentification.'

def page_lie(p,t,main=None):
    s=lire(p)
    # feuilles du modèle, à la place de celles de la page
    a=styles(s); b=styles(LIE); assert len(a)==len(b)
    for x,y in zip(a,b):
        if x!=y: s=une(s,x,y)
    s=sub1(r'<main\b.*?</main>',main or main_de(LIE),s)
    return titre(s,t)

def lebrun():
    p=D+'images-module-13-E13.2-designer-un-autre-cabinet.html'
    s=page_lie(p,'désigner un autre cabinet')
    corps=('<div class="wck-fiche"><p><b>Cabinet Voisin</b></p><p>SIREN 007 479 900 · 69100 Villeurbanne</p><p>inscrit à l’Ordre sous le n° 14-0057310</p>'
      '<span class="cab13-etat cab13-etat--ok">Vérifiée le 12/05/2027 par l’éditeur, sur l’annuaire de l’Ordre</span></div>'
      '<p class="fi-desc">Le lien naît quand le propriétaire du cabinet accepte, dans les 7 jours. <b>Il met alors fin au lien avec Cabinet Exemple</b>, qui perd tout accès, sauf la lecture des échanges de son lien, et garde ses outils internes. Votre société garde tout ce qu’il a fait chez elle, sans copie.</p>')
    s=fenetre(s,None,'Cabinet choisi',corps)
    s=une(s,'Confirmez l’enregistrement avec le code à 6 chiffres.','Confirmez la désignation avec le code à 6 chiffres.')
    s=une(s,'</head>','<style>.wck-fiche{display:flex;flex-direction:column;gap:4px;align-items:flex-start}.wck-fiche p{margin:0}.wck-fiche .cab13-etat{white-space:normal}</style></head>')
    finir(p,s,['La fiche du cabinet choisi montre son identité, sa vérification et son n° d’inscription, jamais son équipe (isolation-cabinets.md l. 51).',
      'Le lien naît quand le propriétaire du cabinet désigné accepte, dans les 7 jours (cabinets.md l. 55).',
      'La société n’a qu’un cabinet à la fois : en lier un autre met fin au précédent (cabinets.md l. 41).',
      'La confirmation dit ce que chacun garde (cabinets.md l. 69).'])

    p=D+'images-module-13-E13.2-declarer-un-autre-expert-comptable.html'
    s=page_lie(p,'déclarer un autre expert-comptable')
    corps=('<div class="champ"><label class="champ__libelle" for="dc-siren">SIREN du cabinet</label><input class="champ__saisie" id="dc-siren" type="text" inputmode="numeric" value="007 479 900"><p class="champ__aide">Cabinet Voisin</p></div>'
      '<fieldset class="wck-comptable"><legend class="lb">Le comptable</legend>'
      '<div class="fi-fld full"><label class="lb" for="dc-nom">Nom</label><input id="dc-nom" class="fi-in" type="text" value="Jean P."></div>'
      '<div class="fi-fld full"><label class="lb" for="dc-mail">Adresse e-mail professionnelle</label><input id="dc-mail" class="fi-in" type="text" value="j.petit@cabinet-voisin.example"></div></fieldset>'
      '<p class="fi-desc">Il ajoute lui-même les membres de son cabinet, dans la limite du nombre que vous ouvrez dans «&nbsp;Changer vos fonctions et vos&nbsp;options&nbsp;».</p>'
      '<p class="fi-desc">Il travaille dans l’espace comptable, jamais dans l’espace de la société.</p>'
      '<p class="fi-desc"><b>Déclarer Cabinet Voisin met fin dès maintenant au lien avec Cabinet Exemple</b>, qui perd tout accès, sauf la lecture des échanges de son lien, et garde ses outils internes. Votre société garde tout ce qu’il a fait chez elle, sans copie.</p>')
    s=fenetre(s,None,'Expert-comptable déclaré',corps)
    s=une(s,'Confirmez l’enregistrement avec le code à 6 chiffres.','Confirmez la déclaration avec le code à 6 chiffres.')
    s=une(s,'</head>','<style>.wck-comptable{border:0;margin:0;padding:0;min-width:0;display:flex;flex-direction:column;gap:12px}.wck-comptable legend{padding:0;margin-bottom:8px;font-weight:600}</style></head>')
    finir(p,s,['Le propriétaire déclare un cabinet par son SIREN et une personne, le comptable (equipe-du-cabinet.md l. 79).',
      'Le comptable crée les comptes de ses membres, dans le nombre ouvert (equipe-du-cabinet.md l. 82).',
      'Déclarer remplace le cabinet lié, après une confirmation qui le nomme (cabinets.md l. 77).',
      'Le comptable n’ouvre jamais l’espace de la société (cabinets.md l. 79).'])

    p=D+'images-module-13-E13.2-fin-du-lien.html'
    s=page_lie(p,'fin du lien')
    s=fenetre(s,None,'Cabinet Exemple','<p class="fi-desc">Cabinet Exemple perd tout accès dès maintenant, sauf la lecture des échanges de son lien, et garde ses outils internes.</p>'
      '<p class="fi-desc"><b>Rien ne se copie : votre société garde sa comptabilité, ses déclarations et ses échanges.</b></p>')
    s=une(s,'Confirmez l’enregistrement avec le code à 6 chiffres.','Confirmez la fin du lien avec le code à 6 chiffres.')
    finir(p,s,['Le propriétaire seul met fin au lien ; l’administrateur de tous les établissements lit la page (cabinets.md l. 59).',
      'À la fin du lien, rien ne se copie, et la confirmation le dit (echanges-cabinet-client.md l. 29).',
      'Le cabinet quitté perd tout accès, sauf les échanges de son lien, et garde ses outils internes (cabinets.md l. 69).',L_DA1])

    p=M13+'N13.2-page-cabinet-comptable-apres-designation-autre-c.html'
    old=main_de(lire(p)); m=main_de(LIE)
    al=re.search(r'<div class="alerte alerte--ok" role="status">.*?</div></div>',old,re.S)[0]
    dem=re.search(r'<p class="cab13-sous" style="margin-top:0">Demande envoyée</p>.*?<p class="cab13-note">.*?</p>',old,re.S)[0]
    m=une(m,'</header>','</header>'+al)
    m=sub1(r'(?=<span class="fi-in pg-recherche">)',dem,m)
    s=page_lie(p,'après la désignation',m)
    finir(p,s,[L_LIE,'Le lien naît quand le propriétaire du cabinet désigné accepte, dans les 7 jours (cabinets.md l. 55).',
      'Jusque-là, la société garde son cabinet lié : elle n’en a qu’un à la fois (cabinets.md l. 41).',L_MEME,L_DA1])

    p=M13+'F13.19-code-avant-enregistrer-et-fin-du-lien.html'
    old=main_de(lire(p)); m=main_de(LIE)
    bloc=re.search(r'<div class="cab13-code correction".*?</div>(?=<div class="pg-btns)',old,re.S)[0]
    bloc=une(bloc,'cab13-code correction','cab13-code')
    bloc=une(bloc,'Demandé avant « Enregistrer » et avant « Mettre fin au lien », même sur un appareil de confiance.',
                  'Demandé avant « Enregistrer », partages compris, et avant « Mettre fin au lien », même sur un appareil de confiance.')
    m=une(m,'<div class="pg-btns pg-mt"><button class="fi-btn" form="f-cabauth"',bloc+'<div class="pg-btns pg-mt"><button class="fi-btn" form="f-cabauth"')
    m=une(m,NOTE_DA,'La double authentification est obligatoire pour chaque personne, dès sa première connexion.')
    s=page_lie(p,'code avant d’enregistrer',m)
    finir(p,s,['Le propriétaire seul règle les cases, les établissements et les partages, et met fin au lien (cabinets.md l. 59).',
      L_MEME,L_LIE,L_DA1])

def mobile():
    m=main_de(LIE)
    m=une(m,'Lié depuis le 10/01/2027.','Lié depuis le 06/01/2027.')
    m=une(m,'Signataire : Claire D.','Signataire : Paul R.')
    m=une(m,'Expert-comptable inscrite au tableau de l’Ordre, qualité vérifiée · n° d’inscription 14-0042871','Expert-comptable inscrit au tableau de l’Ordre, qualité vérifiée · n° d’inscription 14-0051930')
    # la banque est partagée : aucun accès ne manque à la tenue de la comptabilité
    m=sub1(r'<div class="ajout"><p class="cab13-sous" style="margin-top:0">Ce que demande la tenue.*?Il manque : la banque.*?</p></div>','',m)
    li=re.search(r'<li>(?:(?!</li>).)*?data-k="banque"(?:(?!</li>).)*?</li>',m,re.S)[0]
    n=li if re.search(r'<input[^>]*checked[^>]*data-k="banque"|<input[^>]*data-k="banque"[^>]*checked',li) else sub1(r'<input (?=[^>]*data-k="banque")','<input checked="" ',li)
    n=une(n,'<span class="chip s">Non partagé</span>','<span class="chip ok s">Partagé</span>')
    m=une(m,li,n)
    for p,t,lignes in ((D+'images-module-09-E9.14-liaison-et-partage-facture-electronique.html','factures électroniques',
          ['Le partage « Factures électroniques » se règle sur « Mon expert-comptable » (ecrans.md l. 105).',L_MEME,L_LIE,L_DA1]),
        ('images-module-09-exemples/N9.1-cabinet-comptable-societe-vu-proprietaire.html','vu par le propriétaire',
          [L_LIE,'Huit cases, cochées et décochées par le seul propriétaire ; « Télécharger » jamais par défaut (cabinets.md l. 60).',L_MEME,L_DA1])):
        finir(p,page_lie(p,t,m),lignes)

def boulangerie():
    p='images-module-24/N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne.html'
    s=lire(p)
    s=une(s,'</svg> Mon cabinet · Cabinet Exemple</div>','</svg> Cabinet Exemple</div>')
    s=une(s,'<h1>Liaison et partage</h1>','<h1>Mon expert-comptable</h1>')
    s=une(s,'<b>Espace relié au Cabinet Exemple depuis le 16/12/2027</b><p>Dossier n° 0719 · expert-comptable : Claire D.</p>','<b>Lié à Cabinet Exemple depuis le 16/12/2027</b>')
    s=une(s,'Espace relié le 16/12/2027, à l’ajout','Lié le 16/12/2027, à l’ajout')
    s=titre(s,'lien né de l’invitation')
    s=une(s,'</head>','<style>.flash+.eyebrow{margin-top:18px}.who-t small{max-width:260px}</style></head>')
    finir(p,s,['À l’ajout de « Votre comptable », l’invitation en attente devient le lien, sans aucun partage ouvert (cabinets.md l. 52).',
      'La société lit l’identité du cabinet lié, jamais son équipe (isolation-cabinets.md l. 51).',
      'Le propriétaire règle les partages dans « Mon expert-comptable » (cabinets.md l. 52).'])

troc(); lebrun(); mobile(); boulangerie()
