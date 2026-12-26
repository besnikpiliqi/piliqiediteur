# Lot WCl : reconstruit les 26 pages depuis les originaux gardés dans avant/.
# Usage : python3 -I faire.py  (relançable ; n'écrit que ce qui change)
import os, re
SC='/tmp/claude-0/s/776445562285/scratchpad/'; EC=SC+'maquette/maquette-et-cahier/en-cours/'
ICI=SC+'etude-w20/travail/vague-c-dessin/WCl/'
M1='images-module-1d/'; M1C='images-module-1c/'; M11='images-module-11/'; M15='images-module-15/'; M18='images-module-18/'; M22='images-module-22/'

def lire(p): return open(ICI+'avant/'+p,encoding='utf8').read()
def ecrire(p,s):
    if not os.path.exists(EC+p) or open(EC+p,encoding='utf8').read()!=s:
        open(EC+p,'w',encoding='utf8').write(s); print('écrit',p)
def une(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:110])
    return s.replace(a,b)
def sub1(rx,b,s,n=1):
    s,k=re.subn(rx,lambda m:b,s,flags=re.S); assert k==n,(k,rx[:110]); return s

INFO='<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
def bande(s,lignes):
    assert 1<=len(lignes)<=5 and '.annotation{' in s
    a='<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">'+INFO+'Annotation de maquette · ne se code pas</p><ul class="annotation__liste">'+''.join('<li>%s</li>'%l for l in lignes)+'</ul></aside>'
    s=re.sub(r'<aside class="annotation".*?</aside>','',s,flags=re.S)
    m=re.search(r'<body\b[^>]*>',s); return s[:m.end()]+a+s[m.end():]
def titre(s,t,desc=None):
    s=sub1(r'<title>.*?</title>','<title>'+t+'</title>',s)
    if desc:
        s=re.sub(r'<meta\b[^>]*name="description"[^>]*>|<meta\b[^>]*content="[^"]*"[^>]*name="description"[^>]*>',lambda m:'<meta content="'+desc+'" name="description"/>',s,count=1)
    return s
def style(s,css): return une(s,'</head>','<style id="wcl">'+css+'</style></head>')

MAIN=r'<main class="main" id="main">(.*?)</main>'
def corps(s): return re.search(MAIN,s,re.S)[1]
def remplacer_corps(s,m): return sub1(MAIN,'<main class="main" id="main">'+m+'</main>',s)
NAV=r'<nav\b[^>]*id="side".*?</nav>'
def nav(s): return re.search(NAV,s,re.S)[0]
def bouton(n,lib):
    x=[b for b in re.findall(r'<button\b(?:(?!</button>).)*</button>',n,re.S) if '<span class="nl">'+lib+'</span>' in b]
    assert len(x)==1,(lib,len(x)); return x[0]
def allumer(s,lib):
    n=nav(s); m=n.replace('class="ni on"','class="ni"')
    b=bouton(m,lib); m=une(m,b,une(b,'class="ni"','class="ni on"'))
    return une(s,n,m)
def section(s,titre_h3):
    x=[m for m in re.findall(r'<section class="card"[^>]*>(?:(?!<section\b|</section>).)*</section>',s,re.S) if '<h3>'+titre_h3 in m]
    assert len(x)==1,(titre_h3,len(x)); return x[0]
CA3_TEL='@media (max-width:640px){.tw table.t.ca3{min-width:0;width:100%}.tw table.t.ca3 th,.tw table.t.ca3 td{padding:7px 3px;font-size:12px;line-height:16px;white-space:normal;overflow-wrap:break-word}.tw table.t.ca3 small{font-size:11px;line-height:15px}.tw table.t.ca3 .num{white-space:nowrap}}'
COMPACT='@media (max-width:640px){.tw.compact{overflow:visible}.tw.compact table,.tw.compact tbody,.tw.compact tr,.tw.compact td{display:block;width:100%;min-width:0}.tw.compact thead{display:none}.tw.compact tr{padding:10px 0;border-top:1px solid var(--ln)}.tw.compact tr:first-child{border-top:0}.tw.compact td{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:3px 0;border:0;text-align:right}.tw.compact td::before{content:attr(data-l);flex:none;color:var(--tx2);font-weight:600;text-align:left}}'
def etiqueter(table):   # data-l sur chaque cellule, pour l'empilement au téléphone
    noms=[re.sub('<[^>]+>','',x) for x in re.findall(r'<th\b[^>]*>(.*?)</th>',table.split('</thead>')[0],re.S)]
    def ligne(tr):
        i=iter(noms)
        return re.sub(r'<td\b([^>]*)>',lambda t:'<td data-l="%s"%s>'%(next(i),t[1]),tr[0])
    tete,reste=table.split('</thead>')
    return tete+'</thead>'+re.sub(r'<tr\b.*?</tr>',ligne,reste,flags=re.S)
def empiler(m,n): return une(m,'<div class="tw"><table class="t">','<div class="tw compact"><table class="t">',n)
def carte(t,c,attr=''): return '<section class="card"%s><div class="ch"><h3>%s</h3></div>%s</section>'%(attr,t,c)

# ------------------------------------------------------------ « Échanges »
SOUS='Vos échanges avec le Cabinet Exemple.'
def tete(h1,sous): return '<header class="ph"><div class="pht"><h1>%s</h1><p class="sub">%s</p></div></header>'%(h1,sous)
def onglets(actif,nombres):
    r=''
    for n in ('Fils','Demandes','Questions','Vos dépôts'):
        k=('<span class="filtre__nombre">%d</span>'%nombres[n]) if nombres else ''
        r+='<button class="filtre%s" type="button">%s%s</button>'%(' filtre--actif' if n==actif else '',n,k)
    return '<div class="filtres" style="margin-bottom:14px">'+r+'</div>'
def nombres(fils=3): return {'Fils':fils,'Demandes':5,'Questions':1,'Vos dépôts':5}
B_PAGE='La société lit ses fils, demandes, questions et dépôts sur sa page « Échanges » (echanges-cabinet-client.md l. 16 et l. 17).'
B_EQUIPE='La société ne lit jamais l’équipe du cabinet ni ses rôles (isolation-cabinets.md l. 52).'
B_PAIE='Un fil « Paie » ne se lit que par le propriétaire et les comptes qui ont « Paie » et tous les établissements ; le propriétaire seul y écrit (echanges-cabinet-client.md l. 21).'

def echanges(s,nb,titre_page,lignes):
    m=corps(s)
    m=sub1(r'<div class="eyebrow">.*?</div>','',m)
    m=sub1(r'<header class="ph">.*?</header>',tete('Échanges',SOUS)+onglets('Fils',nb),m)
    m=sub1(r'<section class="card"><div class="ch"><h3>Votre équipe</h3></div>.*?</section>','',m)
    m=une(m,'<div class="grid g2w">','<div style="margin-top:14px">')
    for role,nom in (('Gestionnaire de paie','Sarah V.'),('Chef de mission','Paul R.'),('Collaboratrice comptable','Inès B.')):
        m=m.replace('title="%s · %s"'%(nom,role),'title="%s · Cabinet Exemple"'%nom)
    m=m.replace('title="S. Haddad · undefined"','title="S. Haddad · Propriétaire"')
    s=remplacer_corps(s,m)
    s=titre(s,titre_page,'PILIQI · page « Échanges » de la société.')
    s=allumer(s,'Échanges')
    return bande(s,lignes)

def fils():
    lire_societe='La société lit ses échanges avec son comptable sur « Échanges » ; le propriétaire y écrit (isolation-cabinets.md l. 56 et l. 58).'
    p=M1+'images-module-15-E15.3-090-fil-paie.html'
    ecrire(p,echanges(lire(p),nombres(),'Échanges · fil « Paie »',[B_PAGE,B_EQUIPE,B_PAIE]))
    p=M1+'images-module-15-E15.3-090-fil-vide.html'
    ecrire(p,echanges(lire(p),nombres(4),'Échanges · fil vide',[B_PAGE,B_EQUIPE,lire_societe,'Un fil par sujet (echanges-cabinet-client.md l. 16).']))
    p=M15+'N15.3-fenetre-nouveau-fil-client-j-morel-j-masson-suje.html'
    s=une(lire(p),'La marque « Paie » ne s’enlève jamais. Seuls le propriétaire et les comptes qui ont l’autorisation « Paie » lisent ce fil, du côté de la société ; du côté du cabinet, le gestionnaire de paie et le signataire du dossier.',
          'La marque « Paie » ne s’enlève jamais. Dans votre société, seuls le propriétaire et les comptes qui ont l’autorisation « Paie » lisent ce fil.')
    ecrire(p,echanges(s,nombres(),'Échanges · nouveau fil',[B_PAGE,'Un fil par sujet, que le sujet nomme (echanges-cabinet-client.md l. 16).',
          '« Concerne la paie » pose la marque « Paie », qui ne s’enlève jamais (echanges-cabinet-client.md l. 21).',B_EQUIPE]))
    p=M15+'N15.3-fenetre-nouveau-fil-client-j-morel-j-masson-suje-apres.html'
    o=une(une(lire(p),'20/12 à 10:12','03/12 à 10:12'),'>20/12 </span>','>03/12 </span>')   # le jour des images
    ecrire(p,echanges(o,nombres(4),'Échanges · fil créé',[B_PAGE,B_EQUIPE,lire_societe,'Un fil par sujet (echanges-cabinet-client.md l. 16).']))
    p=M15+'N15.7-messages-mon-cabinet-vus-r-lambert-administrateu.html'
    ecrire(p,echanges(lire(p),nombres(),'Échanges · administrateur de tous les établissements',[B_PAGE,
          'L’administrateur de tous les établissements lit « Échanges », où le propriétaire seul écrit (comptes-et-equipe.md l. 64, isolation-cabinets.md l. 58).',B_PAIE,B_EQUIPE]))
    p=M22+'F21b.2-F15.7-090-administrateur-bande.html'
    ecrire(p,echanges(lire(p),None,'Échanges · administrateur de tous les établissements',[B_PAGE,
          'L’administrateur de tous les établissements lit « Échanges », où le propriétaire seul écrit (comptes-et-equipe.md l. 64, isolation-cabinets.md l. 58).',B_EQUIPE]))

# ------------------------------------------------------------ variables de paie
def variables():
    p=M18+'N18.4-societe-variables-du-mois.html'; s=lire(p); m=corps(s)
    m=sub1(r'<header class="ph">.*?</header>',tete('Échanges',SOUS)+onglets('Fils',None),m)
    m=une(m,'<div class="ch"><h3>Décembre 2027</h3></div>','<div class="ch"><h3>Variables de décembre 2027 <span class="chip info s">Paie</span></h3></div>')
    m=une(m,'Demande de Sarah V., gestionnaire de paie du cabinet','Demande de Sarah V., Cabinet Exemple')
    m=empiler(m,1)
    s=remplacer_corps(s,m); s=allumer(s,'Échanges')
    s=titre(s,'Échanges · variables de décembre','PILIQI · fil « Paie » des variables de décembre.')
    s=bande(s,['Fil « Paie » des variables de décembre, sur la page « Échanges » (isolation-cabinets.md l. 56).',
      'Le propriétaire seul y écrit (echanges-cabinet-client.md l. 21).',
      'La demande des variables se lit avec le nom de son auteur, jamais son rôle au cabinet (isolation-cabinets.md l. 52).'])
    ecrire(p,s)
    for p in (M1C+'images-module-22-F21b.1-N18.4-societe-compte-paie-en-lecture-seule-bande.html', M22+'F21b.1-N18.4-societe-compte-paie-en-lecture-seule-bande.html'):
        s=lire(p); m=corps(s)
        m=sub1(r'<header class="ph">.*?</header>',tete('Échanges','Variables de décembre 2027 · Cabinet Exemple')+onglets('Fils',None),m)
        m=une(m,'Sarah V. · cabinet · 01/12/2027','Sarah V. · Cabinet Exemple · 01/12/2027')
        s=remplacer_corps(s,m)
        # administrateur de tous les établissements : « Mon expert-comptable » et « Échanges » au menu
        modele=nav(lire(M18+'N18.4-societe-variables-du-mois.html'))
        n=nav(s); a=bouton(n,'Tableau de bord')
        ajout=''.join(bouton(modele,x).replace('class="ni on"','class="ni"') for x in ('Mon expert-comptable','Échanges'))
        s=une(s,n,une(n,a,a+ajout)); s=allumer(s,'Échanges')
        s=titre(s,'Échanges · fil « Paie » en lecture seule','PILIQI · fil « Paie » lu par un administrateur de tous les établissements.')
        s=bande(s,['C. Perrin, administrateur de tous les établissements avec « Paie », lit le fil sans y écrire (echanges-cabinet-client.md l. 21).',
          '« Mon expert-comptable » et « Échanges » sont à son menu (ecrans.md l. 105).',
          'Le propriétaire seul écrit au comptable (isolation-cabinets.md l. 58).'])
        ecrire(p,s)

# ------------------------------------------------------------ « Vos dépôts »
def depots():
    p=M1+'images-module-15-E15.4-091-depots-retirer.html'; s=lire(p); m=corps(s)
    facture=section(m,'Une facture, un ticket de dépense ?')
    i=m.index('<section class="card"><div class="ch"><h3>Vos dépôts</h3></div>'); j=m.index('<section class="card"><div class="ch"><h3>Documents du cabinet</h3>')
    liste=m[i:j]; assert liste.endswith('</section></div>'); liste=liste[:-len('</div>')]
    liste=une(liste,' Le cabinet l’a bien reçu. Inès B. le vérifiera et le comptabilisera.',' Le cabinet l’a bien reçu. Il le vérifiera et le comptabilisera.',4)
    geste='<div class="acts" style="margin:6px 0 0"><button class="b q s" type="button">Retirer</button></div>'
    liste=sub1(r'<div class="ajout"><div class="acts" style="margin:6px 0 0">.*?</div></div>',geste,liste)
    def retirer(x):
        d=x[0]
        if 'Reçu par le cabinet</span>' not in d or '>Retirer</button>' in d: return d
        return d[:-len('</details>')]+geste+'</details>'
    liste=re.sub(r'<details class="er dr".*?</details>',retirer,liste,flags=re.S)
    assert liste.count('>Retirer</button>')==4
    liste=une(liste,'<div class="ch"><h3>Vos dépôts</h3></div>','<div class="ch"><h3>Vos dépôts</h3></div><p class="muted small">« Retirer » tant que le cabinet n’en a rien fait : le dépôt quitte ses listes ; le fichier se garde dix ans.</p>')
    liste=une(liste,'<section class="card">','<section class="card" style="margin-top:14px">')
    n=tete('Échanges',SOUS)+onglets('Vos dépôts',nombres())+facture+liste
    s=remplacer_corps(s,n); s=allumer(s,'Échanges')
    s=titre(s,'Échanges · vos dépôts','PILIQI · onglet « Vos dépôts » de la page « Échanges ».')
    s=bande(s,[B_PAGE,
      'Un dépôt se retire tant que le comptable n’en a rien fait ; il reste dans « Vos dépôts », avec l’auteur et la date du retrait (echanges-cabinet-client.md l. 28).',
      B_EQUIPE])
    ecrire(p,s)

# ------------------------------------------------------------ « TVA »
def tva():
    base=lire('modeles/tva.html')
    mandat='Télétransmise par [partenaire EDI] au titre du mandat de Claire D., expert-comptable inscrite au tableau de l’Ordre de Lyon, n° 14-0042871.'
    etats=(('accord-donne-et-prelevement-prevu','TVA de la société · accord donné','Accord donné','le 14/12/2027'),
           ('depot-qui-remplace-et-rectificative','TVA de la société · dépôt qui remplace','Déposée','le 17/12/2027'),
           ('teletransmise-par-le-partenaire-edi','TVA de la société · CA3 télétransmise','Déposée','le 14/12/2027'))
    for suf,tit,etat,quand in etats:
        p=M18+'F18.14-E17.1-declarations-%s.html'%suf; o=lire(p); om=corps(o)
        etapes=re.search(r'<ol class="steps">.*?</ol>',om,re.S)[0]
        bloc=re.search(r'</ol><div class="ajout">(.*?)</div><div class="acts"><button',om,re.S)[1]
        if etat=='Accord donné':
            bloc=une(bloc,'Le cabinet télétransmet dès l’accord.</p>','Le cabinet télétransmet dès l’accord.</p><p>'+mandat+'</p>')
        else: assert mandat in bloc
        decl=section(om,'Vos déclarations de TVA 2027')
        decl=une(decl,'<h3>Vos déclarations de TVA 2027</h3>','<h3>Déclarations de TVA 2027</h3>')
        decl=decl.replace('Déclarations remises par Cabinet Exemple (jamais par un autre cabinet que celui qui les a déposées).','')
        decl=re.sub(r'<p[^>]*>(?:\s|<svg(?:(?!</svg>).)*</svg>)*</p>','',decl,flags=re.S)
        assert 'remises par' not in decl
        m=corps(base)
        m=sub1(r'<p class="sub">SAS Atelier Morel · CA3.*?</p>','<p class="sub">SAS Atelier Morel · CA3 mensuelle, préparée par votre expert-comptable, déposée après votre accord.</p>',m)
        m=sub1(r'<div class="pc-credit-haut">.*?</div></div></div>','',m)
        m=sub1(r'<div class="tile warn">.*?</div></div>(?=<div class="tile">)','',m)
        m=une(m,'<div class="tv">À préparer</div>','<div class="tv">%s</div><div class="ts">%s</div>'%(etat,quand))
        m=sub1(r'<div class="ts">Dans 18\s+jours</div>','',m)
        m=sub1(r'<div class="ajout"><div class="co info">.*?</div></div></div>','<div class="carte-etat-wcl">'+etapes+bloc+'</div>',m)
        m=sub1(r'<ol class="steps">(?:(?!</ol>).)*</ol><div class="acts"><span class="muted">.*?</span></div>(?=<div class="grid g2w">)','',m)
        if etat=='Déposée':
            m=une(m,'<h3>Déclaration CA3 · calculée en direct depuis la comptabilité</h3>','<h3>Déclaration CA3 · novembre 2027</h3>')
        m=une(m,'Aucun crédit de TVA indiqué pour le moment : tant qu’il manque, la TVA à payer est une estimation sans crédit.','Aucun crédit de TVA indiqué pour le moment.')
        m=sub1(r'<section class="card"><div class="ch"><h3>Déclarations de TVA 2027</h3></div>(?:(?!</section>).)*</section>',decl,m)
        # menu et en-tête : ceux de la page d’origine
        s=une(base,nav(base),nav(o))
        s=remplacer_corps(s,m); s=allumer(s,'TVA')
        css=''.join(x for x in re.findall(r'<style id="p17-etapes">.*?</style>',o,re.S) if x not in s)
        s=une(s,'</head>',css+'</head>')
        s=style(s,'.carte-etat-wcl{display:grid;gap:12px;margin:14px 0;padding:16px;border-radius:12px;background:var(--sf);box-shadow:0 0 0 1px var(--ring,rgba(15,23,42,.08))}.carte-etat-wcl>*{margin:0}')
        s=style(s,CA3_TEL).replace('<style id="wcl">'+CA3_TEL,'<style id="wcl-ca3">'+CA3_TEL)
        s=titre(s,tit,'PILIQI · page « TVA » de la société.')
        l=['La société lit sa CA3 sur sa page « TVA », la même avec ou sans comptable (ecrans.md l. 105).',
           'La CA3 dit le partenaire EDI et le mandat du signataire, avec sa qualité vérifiée (declaration-de-tva.md l. 29).']
        ecrire(p,bande(s,l))

# ------------------------------------------------------------ « Rémunérations »
def remunerations():
    menu=nav(lire(M18+'N18.1-apercu-piece-paie-deposee-bulletins-journal-paie.html'))
    for p,dsn in ((M18+'N18.1-apercu-piece-paie-deposee-bulletins-journal-paie.html',False),(M18+'E18.1-apercu-compte-rendu-dsn-societe.html',True)):
        s=lire(p); m=corps(s)
        m=sub1(r'<div class="eyebrow">.*?</div>','',m)
        m=sub1(r'<header class="ph">.*?</header>',tete('Rémunérations','7 salariés · paie tenue par le cabinet, comptabilisée chaque mois par lui.'),m)
        m=sub1(r'<section class="card"><div class="ch"><h3>Décembre 2027 : vos variables</h3></div>.*?</section>','',m)
        m=une(m,'7 bulletins publiés le 26/11','7 bulletins déposés le 26/11')
        m=une(m,'par Sarah V., gestionnaire de paie du cabinet. PILIQI','par Sarah V., Cabinet Exemple. PILIQI')
        m=une(m,'<div><h4>Pièces de paie de novembre</h4>','</section><section class="card"><div><h4>Pièces de paie de novembre</h4>')
        if dsn:
            m=une(m,'<span class="chip info s">Prête · dépôt avant le 15/12</span>','<span class="chip ok s">Déposée le 13/12/2027</span>')
        else:
            m=une(m,'<b>Fichier de la DSN de novembre</b><small>et son compte rendu</small>','<b>Fichier de la DSN de novembre</b>')
        t=re.search(r'<h3>Bulletins de novembre 2027</h3></div><div class="tw"><table class="t">.*?</table>',m,re.S)[0]
        assert t.count('<th')>=5 and 'colspan' not in t
        k=t.index('<table'); m=une(m,t,t[:k].replace('<div class="tw">','<div class="tw compact">')+etiqueter(t[k:]))
        if dsn: m=empiler(m,1)
        s=remplacer_corps(s,m)
        s=s.replace('class="bctx">Espace client (proposé)<','class="bctx">Administration de la société<')
        s=une(s,nav(s),menu); s=allumer(s,'Rémunérations')
        s=s.replace('Pièces déposées le 26/11/2027 par Sarah V., gestionnaire de paie du cabinet.','Pièces déposées le 26/11/2027 par Sarah V., Cabinet Exemple.')
        if dsn:
            s=titre(s,'Rémunérations · compte rendu de la DSN de novembre 2027')
            l=['Les pièces de paie sont des lignes de la société, lues dans « Rémunérations » (isolation-cabinets.md l. 55).',
               'La DSN se dépose hors de PILIQI et se note avec sa date et son compte rendu, au titre du mandat du signataire (missions-du-cabinet.md l. 29).',
               'PILIQI ne paie rien et ne déplace aucun fonds (missions-du-cabinet.md l. 30).']
        else:
            s=titre(s,'Rémunérations · journal de paie de novembre 2027')
            s=style(s,'.w20-papier table.resp td::before{white-space:normal}')
            l=['Les pièces de paie sont des lignes de la société, lues dans « Rémunérations » (isolation-cabinets.md l. 55).',
               'PILIQI ne calcule aucun bulletin et n’en remet aucun à un salarié (missions-du-cabinet.md l. 19).',
               'Le propriétaire et le comptable déposent les pièces de paie (missions-du-cabinet.md l. 21).']
        ecrire(p,bande(s,l))

# ------------------------------------------------------------ « Associés et dividendes »
def associes():
    mod=corps(lire('modeles/associes.html'))
    cap=section(mod,'Capital et associés'); div=section(mod,'Dividendes')
    regl=re.search(r'<div class="ajout"><h4>Réglages juridiques</h4>(.*?)</div>(?=<section class="card"><div class="ch"><h3>Décisions)',mod,re.S)[1]
    table=re.search(r'<h3>Décisions des associés</h3></div><div class="ajout">(<div class="tw">.*?</table></div>)',mod,re.S)[1]
    table=une(table,'<th>Déposée</th>','<th>Déposée</th><th><span class="sr">Pièce</span></th>')
    table=une(table,'le 25/06/2027 par Marc L.</td>','le 25/06/2027 par Marc L.</td><td data-l="Pièce"><button class="b q s" type="button">Ouvrir la décision</button></td>')
    dec=('<div>'+table+'<div class="acts"><button class="b p s" type="button">Déposer une décision signée</button></div></div>')
    menu=nav(lire(M18+'N18.2-fenetre-noter-formalite-cote-societe.html'))
    for p,tit,l3 in ((M18+'N18.2-fenetre-noter-formalite-cote-societe.html','Noter une formalité · Associés et dividendes','Une formalité se fait sur le guichet unique et se note avec son récépissé (missions-du-cabinet.md l. 36).'),
                     (M18+'N18.2-fenetre-noter-formalite-cote-societe-apres.html','Formalité notée · Associés et dividendes','La formalité notée se lit avec son récépissé (missions-du-cabinet.md l. 36).'),
                     (M18+'E18.2-apercu-document-juridique-depose-societe.html','Associés et dividendes · décision des associés du 24/06/2027','La décision signée se dépose en PDF sur « Associés et dividendes », avec sa date, sa forme et l’affectation du résultat (missions-du-cabinet.md l. 34).')):
        s=lire(p); m=corps(s)
        s=s.replace('par Marc L., juriste du cabinet,','par Marc L., Cabinet Exemple,'); m=corps(s)
        flash=re.findall(r'<div class="flash" role="status">.*?</div></div>',m,re.S)
        formal=section(m,'Formalités')
        n=(''.join(flash)+tete('Associés et dividendes','Le capital, les comptes courants et les distributions.')
           +'<div class="grid g2">'+cap+div+'</div>'+carte('Réglages juridiques',regl)+carte('Décisions des associés',dec)+formal)
        n=empiler(n,2)
        s=remplacer_corps(s,n)
        s=s.replace('class="bctx">Espace client (proposé)<','class="bctx">Administration de la société<')
        s=une(s,nav(s),menu); s=allumer(s,'Associés et dividendes')
        if flash: s=style(s,'.main>.flash{margin-bottom:16px}')
        s=titre(s,tit)
        ecrire(p,bande(s,['La page tient les associés, les réglages juridiques, les décisions déposées et les dividendes (missions-du-cabinet.md l. 49).',
          l3,'PILIQI ne tient pas les registres légaux et ne fait signer aucun procès-verbal (missions-du-cabinet.md l. 34).']))

# ------------------------------------------------------------ tenue de l'exercice
PHRASE='Votre expert-comptable saisit, valide et clôture cet exercice, dans la comptabilité de votre société. Vous la lisez à tout moment.'
B_TENUE='« Tenue par mon expert-comptable » : ce seul comptable saisit, valide et clôture l’exercice, dans la comptabilité de la société (comptabilite.md l. 17).'
B_ACCES='Elle demande tous les établissements, les cases des pièces et la banque en lecture seule (comptabilite.md l. 20).'
def fenetre_tenue(s):
    s=une(s,'Le dossier de votre cabinet bâtit les écritures à partir des seules pièces que le lien lui ouvre ; la société ne saisit ni ne clôture rien de cet exercice.',PHRASE)
    return une(s,'Tenue hors de PILIQI par mon expert-comptable','Tenue hors de PILIQI')
def tenue():
    p=M11+'N11.1-tenue-par-mon-cabinet.html'; s=lire(p)
    s=une(s,'Le dossier de votre cabinet bâtit ses écritures à partir des seules pièces que le lien lui ouvre ; la société ne saisit ni ne clôture rien de cet exercice.',PHRASE)
    s=style(s,'@media (min-width:1000px){.lectures{grid-template-columns:minmax(0,1.1fr) minmax(0,1.4fr) minmax(0,.75fr) minmax(0,.75fr)}}')   # la pastille tient dans sa colonne
    ecrire(p,bande(s,[B_TENUE,B_ACCES]))
    p=M11+'N11.1-conditions-manquantes.html'; s=fenetre_tenue(lire(p))
    s=une(s,'Votre cabinet n’a pas accès à : avoirs fournisseur, charges. La tenue par votre cabinet demande tous ces accès.',
          'Votre expert-comptable n’a pas accès à : avoirs fournisseur, charges. La « Tenue par mon expert-comptable » demande tous ces accès.')
    ecrire(p,bande(s,[B_TENUE,'Les mêmes conditions valent pour le cabinet lié et l’expert-comptable déclaré ; la page dit les accès qui manquent (comptabilite.md l. 20).']))
    p=M11+'N11.1-lien-termine.html'; s=lire(p)
    s=une(s,'Le lien avec votre cabinet a pris fin : l’exercice du 01/01/2028 au 31/12/2028 se reprend dans PILIQI.',
          'Le lien avec votre expert-comptable a pris fin : l’exercice 2028 se poursuit dans PILIQI, avec toutes ses écritures.')
    s=une(s,'PILIQI, à la fin du lien avec votre cabinet','PILIQI, à la fin du lien')
    ecrire(p,bande(s,['À la fin du lien, l’exercice encore ouvert passe « Tenue dans PILIQI », sans qu’aucune écriture ne bouge (comptabilite.md l. 17).']))
    p=M11+'N11.1-changer-la-tenue.html'; s=fenetre_tenue(lire(p))
    ecrire(p,bande(s,['Trois tenues : dans PILIQI, par mon expert-comptable, hors de PILIQI (comptabilite.md l. 15, l. 16 et l. 18).',B_TENUE]))
    p=M11+'N11.12-fec-tenue-par-mon-cabinet.html'; s=lire(p)
    s=sub1(r'<div class="alerte alerte--info" role="status">(?:(?!</div></div>).)*PILIQI ne produit pas son FEC\.</p></div></div>','',s)
    s=une(s,'FEC remis par votre cabinet','FEC de l’exercice 2028')
    s=une(s,'<span class="lecture__libelle">Remis le</span><span class="lecture__valeur">08/02/2029 · Cabinet Martin &amp; Associés</span>',
          '<span class="lecture__libelle">Produit le</span><span class="lecture__valeur">08/02/2029 par Claire D., Cabinet Exemple</span>')
    ecrire(p,bande(s,['Le FEC d’un exercice tenu par le comptable est celui de la société, que ce comptable produit (comptabilite.md l. 17).']))
    p=M11+'N11.2-autre-tenue.html'; s=lire(p)
    s=une(s,'Cet exercice est tenu par votre cabinet : voici vos écritures de gestion ; sa comptabilité est dans son dossier.',
          'Cet exercice est tenu par votre expert-comptable : vous lisez ses écritures, sans en saisir.')
    s=une(s,'Écritures de gestion</h2>','Écritures</h2>')
    # la colonne « État » tient dans la carte sur ordinateur
    s=style(s,'@media (min-width:1000px){.apercu.apercu--defile.apercu--ecritures>.apercu__table>thead>tr>th,.apercu.apercu--defile.apercu--ecritures>.apercu__table>tbody>tr>td{padding-left:8px;padding-right:8px}.apercu.apercu--defile.apercu--ecritures>.apercu__table>tbody>tr>td:nth-child(4){min-width:170px}}')
    ecrire(p,bande(s,[B_TENUE,'Le propriétaire les lit et n’y saisit rien (comptabilite.md l. 17).']))

# ------------------------------------------------------------ TVA et impôts de la société liée
def tva_impots():
    p=M1+'images-module-10-E10.3-tva-copiee-du-cabinet.html'; s=lire(p)
    s=une(s,'CA3 mensuelle, préparée par le cabinet, déposée après votre accord. Vous voyez le même écran que votre comptable.',
          'CA3 mensuelle, préparée par votre expert-comptable, déposée après votre accord.')
    s=une(s,'<th class="ajout-col">Origine</th>','')
    s,k=re.subn(r'<td class="ajout-col" data-l="Origine">.*?</td>','',s,flags=re.S); assert k==10,k
    assert 'Copiée du cabinet' not in corps(s)
    s=s.replace('<th class="ajout-col">Déposée le</th>','<th>Déposée le</th>').replace('<td class="ajout-col" data-l="Déposée le">','<td data-l="Déposée le">')
    s=style(s,CA3_TEL+COMPACT)
    ecrire(p,bande(s,['La comptabilité de la société porte la CA3, sans aucune copie dans le dossier du cabinet (production-comptable-du-cabinet.md l. 16).',
      'La page « TVA » est la même avec ou sans comptable (ecrans.md l. 105).']))
    p=M1+'images-module-10-E10.5-impots-et-taxes-cabinet.html'; s=lire(p)
    s=une(s,'<p class="sub">Les échéances que PILIQI tient.</p>','')
    s=une(s,'Échéance remise par le cabinet lié · ','Échéance notée par Claire D., Cabinet Exemple · ')
    s=une(s,'PILIQI ne montre ici que les échéances qu’il tient : celles que la société note et celles que son cabinet lié remet.',
          'PILIQI montre ici les échéances de votre société, notées par vous ou par votre expert-comptable.')
    ecrire(p,bande(s,['Les échéances sont des lignes de la société, lues avec leur auteur, quel que soit le comptable qui les a écrites (isolation-cabinets.md l. 53).']))

fils(); variables(); depots(); tva(); remunerations(); associes(); tenue(); tva_impots()
