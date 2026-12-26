# Passe de la vague C : en-tête, menus et textes communs. Usage : python3 -I passe_c.py [--appliquer]
import re, csv, sys, os, collections, json
from multiprocessing import Pool
SC='/tmp/claude-0/s/776445562285/scratchpad/'; EC=SC+'maquette/maquette-et-cahier/en-cours/'
exec(open(SC+'vcg.py',encoding='utf8').read())
T=list(csv.DictReader(open(SC+'etude-w20/travail/ecrans-vagues/vague-c-table.tsv',encoding='utf8'),delimiter='\t'))
RET={r['page_vivante'] for r in T if r['sorte']=='retirer'}
D719={r['page_vivante'] for r in T if r['lot']=='WCe' and r['sorte']=='corriger' and re.search('0719',r['page_vivante']+r['quoi_faire'])}
AVEC={'MOBILE EXPRESS','LEBRUN MOBILE','TROC MULTIMÉDIA','ATELIER MOREL','MAISON FERRAND','HÔTEL DES TILLEULS','HOTEL DES TILLEULS'}
AVEC_PAGES=re.compile(r'N24\.1-abonnement-(fonction-ajoutee|place-au-dela)|N24\.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne')
SANS_PAGES=re.compile(r'sans-votre-comptable|retirer-votre-comptable|abonnement-forfait-seul')
TOUS={'L. Fontaine','R. Lambert','A. Bernard'}
esp=r'[\s\u00a0\u202f]+'
def E(a): return ''.join(esp if c==' ' else "['’]" if c in "'’" else re.escape(c) for c in a)
TX=[('Tenue par mon cabinet','Tenue par mon expert-comptable'),
 ('Vous tenez la comptabilité dans votre dossier ; le FEC que vous remettez devient celui de la société.','Vous tenez la comptabilité de la société, dans son propre grand livre.'),
 (' · copiée dans la société',''),
 ('retrouve dans « Mon cabinet »','retrouve dans « Échanges »'),('retrouvent dans « Mon cabinet »','retrouvent dans « Échanges »'),
 ('Bulletins, DSN et variables du mois sont dans « Mon cabinet › Paie ».','Bulletins et DSN sont dans « Rémunérations », les variables du mois dans « Échanges ».'),
 ('sont sous « Mon cabinet › Paie »','sont dans « Rémunérations »'),
 ('Ouvrir « Mon cabinet »','Ouvrir « Échanges »'),
 (' ; ceux d’un dossier non lié se saisissent',''),
 ('Avant cela, il crée et travaille ses dossiers non liés.','Avant cela, il prépare son équipe, ses méthodes et ses modèles : il n’invite, ne lie ni ne lit aucun client.'),
 ('En attendant, vous créez et travaillez vos dossiers non liés ; vous n’invitez','En attendant, préparez votre équipe, vos méthodes et vos modèles ; vous n’invitez'),
 ('En attendant, vous créez et travaillez vos dossiers non liés.','En attendant, préparez votre équipe, vos méthodes et vos modèles.'),
 ('Le cabinet lié le produit depuis le dossier de son client, dans l’espace de son cabinet ; l’expert-comptable déclaré, ici, dans l’espace de la société.','Votre expert-comptable, cabinet lié ou déclaré, le produit depuis le dossier de la société, dans l’espace comptable.'),
 ('Dans l’espace de la société ; le cabinet lié, depuis le dossier de son client','Dans l’espace de la société ; l’expert-comptable, depuis le dossier de la société, dans l’espace comptable'),
 ('Espace relié depuis le','Lié depuis le')]
TX=[(re.compile(E(a)),b) for a,b in TX]
BR=[(r'(<h3>\s*)Cabinet comptable(</h3>)',r'\1Mon expert-comptable\2'),
 (r'(<div class="eyebrow[^"]*">\s*)Mon cabinet · Cabinet Exemple(</div><header class="ph"><div class="pht"><h1>Banque)',r'\1Finances\2'),
 (r'(<div class="eyebrow[^"]*">\s*)Mon cabinet · Cabinet Exemple(</div>)',r'\1Échanges · Cabinet Exemple\2'),
 (r'«(\s)Mon cabinet(\s)» reste fermé',r'«\1Échanges\2» reste fermé'),
 (r'(<h3>\s*)Mon cabinet(</h3>)',r'\1Échanges\2'),
 (r'message dans «(\s)Mon cabinet(\s)»',r'message dans «\1Échanges\2»'),
 (r'(<b>|<h1>)Cabinet comptable(</b><small>|</h1>)',r'\1Mon expert-comptable\2'),
 (r'(<title>|écran « |écran «\u00a0)Mon cabinet · Comptabilité',r'\1Comptabilité'),
 (r'À faire de Mon cabinet',r'À faire'),(r'À faire · Mon cabinet',r'À faire'),
 (r'(<title>|écran « |écran «\u00a0)Cabinet comptable sans',r'\1Mon expert-comptable sans'),
 (r'Données personnelles : espace du cabinet',r'Données personnelles : espace comptable'),
 (r'(>)Espace du cabinet(<)',r'\1Espace comptable\2')]
BR.append((r'Le client voit dans «\sMon cabinet\s» les personnes affectées à son dossier et leur rôle, avec la qualité vérifiée du signataire. Il ne voit jamais les droits internes ni le temps passé par personne.',r'Le client lit l’identité de votre cabinet et le signataire que nomme la lettre de mission. Il ne voit jamais votre équipe, vos rôles ni le temps passé.'))
BR=[(re.compile(x),y) for x,y in BR]
def nbsp(b): return re.sub(r' (?=[»;:›])|(?<=«) ','\u00a0',b)
VID=re.compile(r'<nav\b[^>]*id="side".*?</nav>',re.S)
TOK=re.compile(r'<button\b.*?</button>|<div\b.*?</div>',re.S)
def lab(t):
    t=re.sub(r'<small.*?</small>','',t,flags=re.S) if 'ni--version' not in t else t
    return re.sub(r'\s+',' ',re.sub('<.*?>','',re.sub(r'<svg.*?</svg>','',t,flags=re.S))).strip()
CAB=['Accueil','Dossiers','Invitations et demandes','Portefeuille','Juridique','Échéancier','Messagerie','#D','#G','Membres et équipes','Identité du cabinet','Méthodes du cabinet','Vérification','Télécharger les documents','Honoraires à facturer','Mon temps','Journal des dossiers','Journal d’audit','Données personnelles','Abonnement','Assistance de PILIQI']
HORSM={'Invitations et demandes','Méthodes du cabinet','Journal d’audit','Données personnelles','Abonnement','Assistance de PILIQI'}
SV='<svg class="ico" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.7" viewBox="0 0 24 24" width="20" aria-hidden="true">'
def modele(ic): return lambda l,on=False: f'<button class="ni{" on" if on else ""}" data-a="go" type="button">{ic[l]}<span class="nl">{l}</span></button>'
def icones():
    ic={}
    for p in ('images-module-1d/REF-11-menu-proprietaire-espace-du-cabinet.html','images-module-1d/REF-1-menu-proprietaire-espace-de-la-societe.html','images-module-16/N16.7-cycles-de-revision-apres.html'):
        for t in TOK.findall(VID.search(open(EC+p,encoding='utf8').read())[0]):
            s=re.search(r'<svg.*?</svg>',t,re.S)
            if s: ic.setdefault(lab(t),s[0])
    base=re.match(r'<svg[^>]*>',ic['Dossiers'])[0]
    ic['Invitations et demandes']=base+'<path d="M3 7l9 6 9-6M4 5h16a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Z"/></svg>'
    ic['Mon expert-comptable']=ic['Cabinet comptable'] if 'Cabinet comptable' in ic else ic['Mon expert-comptable']
    ic['Échanges']=ic['Messages'] if 'Messages' in ic else ic['Échanges']
    return ic
ICF=SC+'etude-w20/travail/vague-c-dessin/icones-menu.json'
if os.path.exists(ICF): IC=json.load(open(ICF,encoding='utf8'))
else: IC=icones(); json.dump(IC,open(ICF,'w',encoding='utf8'),ensure_ascii=False)
B=modele(IC)
def cab(nav,q,who,sig):
    ouv=re.match(r'<nav[^>]*>',nav)[0]; tk=TOK.findall(nav); par={lab(t):t for t in tk if t.startswith('<button')}; membre='Membre' in who or '[Mes dossiers]' in sig
    dos=[t for t in tk if re.search(r'class="nd"',t)]; tete=tk[0]; pied=[t for t in tk if 'ni--version' in t]
    if not pied: return None
    actif=[lab(t) for t in tk if re.match(r'<button[^>]*class="ni[^"]* on\b',t)]
    out=[tete]
    for l in CAB:
        if l=='#D':
            out.append('<div class="ng">Mes dossiers</div>' if membre else '<div class="ng">Dossiers</div>')
            for t in dos:
                n=re.search(r'class="nd"[^>]*>(\d+)',t)[1]
                if n=='0719' and q not in EX719 and '0719' not in ''.join(actif): continue
                etat='<span class="ld" title="Lien terminé"></span>' if n=='0731' else '<span class="ld on" title="Lié"></span>'
                t2=re.sub(r'<span class="ld[^"]*"[^>]*></span>',etat,t)
                if t2==t and 'class="ld' not in t: t2=t.replace('</button>',etat+'</button>')
                out.append(t2)
        elif l=='#G': out.append('<div class="ng">Cabinet</div>')
        elif membre and l in HORSM and l not in actif: continue
        elif l in par: out.append(par[l])
        elif l=='Invitations et demandes' and 'Nouveau dossier' in actif: out.append(B(l,True))
        else: out.append(B(l))
    p=pied[0]
    if 'Veille et mises à jour' in actif and ' on"' not in p: p=p.replace('class="ni ni--version"','class="ni ni--version on"')
    out.append(p); return ouv+''.join(out)+'</nav>'
MC1={'Vue d’ensemble','Mission et honoraires','Liaison et partage','Le dossier vu par le cabinet','Cabinet comptable','Après votre départ'}
def soc(nav,q,who,tete):
    ouv=re.match(r'<nav[^>]*>',nav)[0]; tk=TOK.findall(nav); out=[]; dans=False; act=None
    nom=re.split(r'\s*\|',who)[0].strip()
    avec=((tete in AVEC and not SANS_PAGES.search(q)) or bool(AVEC_PAGES.search(q))) and ('Propriétaire' in who or nom in TOUS)
    for t in tk:
        l=lab(t); on=bool(re.match(r'<button[^>]*class="ni[^"]* on\b',t))
        if t.startswith('<div'):
            dans=bool(re.search(r'class="ng"',t)) and l=='Mon cabinet'
            if dans: continue
        if 'ni--version' in t: dans=False
        if dans or l in ('Cabinet comptable','API et webhooks'):
            if on: act=l
            continue
        out.append(t)
    if avec and not any(lab(t)=='Mon expert-comptable' for t in out):
        i=next((k for k,t in enumerate(out) if lab(t)=='Tableau de bord'),0)
        a1=act in MC1; a2=act is not None and not a1 and act!='API et webhooks'
        out[i+1:i+1]=[B('Mon expert-comptable',a1),B('Échanges',a2)]; act=None if act!='API et webhooks' else act
    return ouv+''.join(out)+'</nav>',act
EX719=D719|{p for p in VIV if 'R17.1-tva-noter-le-depot' in p}
EX719|={v for p in list(EX719) if p in VIV for v in VIV[p][0]}
GARDER={r['page_vivante'] for r in T if 'R18.1-onglets' in r['page_vivante']}
TABS=re.compile(r'<button class="filtre( filtre--actif)?">Comptabilité</button>')
TOUTS=['Synthèse','Fiche','Pièces','Ventes et achats','Charges','Banque','Écritures','Comptes','TVA','Contrôles','Paie et DSN','Juridique','Conseil et IS','Mission','Échanges']
PROD=[x for x in TOUTS if x not in ('Paie et DSN','Juridique')]
ROLES={'Signataire':TOUTS,'Propriétaire du cabinet':TOUTS,'Chef de mission':PROD,'Collaborateur comptable':PROD,'Collaboratrice comptable':PROD,'Assistant':PROD,'Assistante':PROD,'Gestionnaire de paie':['Synthèse','Fiche','Paie et DSN','Échanges'],'Juriste':['Synthèse','Fiche','Juridique','Échanges'],'Consultation':['Synthèse','Fiche','Ventes et achats','Charges']}
BARRE=re.compile(r'(?:<button class="filtre[^"]*">[^<]*</button>\s*){10,}')
ROLE=re.compile(r'Votre rôle dans ce dossier :</span>((?:<span class="role13[^"]*">[^<]*</span>)+)')
def barre(s,who,notes):
    m=BARRE.search(s); r=ROLE.search(s)
    if not m or '>Synthèse<' not in m[0] or not r: return s,0
    ro=re.findall(r'>([^<]+)</span>',r[1]); inc=[x for x in ro if x not in ROLES]
    if inc: notes.append('rôle inconnu : '+str(inc)); return s,0
    ok=set(TOUTS) if 'Propriétaire' in who else {x for y in ro for x in ROLES[y]}
    bt=re.findall(r'<button class="filtre[^"]*">[^<]*</button>',m[0]); out=[]
    for t in bt:
        l=re.sub('<.*?>','',t); on='filtre--actif' in t
        if l in ok or on: out.append(t)
        if on and l not in ok: notes.append('onglet ouvert hors du rôle : '+l+' · '+' + '.join(ro))
    x=''.join(out)
    return (s[:m.start()]+x+s[m.end():],1) if x!=m[0] else (s,0)
def f(a):
    p,q,app=a; s0=s=open(EC+q,encoding='utf8').read(); n=collections.Counter(); notes=[]
    who=(o.get(p) or {}).get('who') or ''
    b=re.search(r'(class="bctx"[^>]*>)(.*?)(</span>)',s,re.S); ctx=b[2].strip() if b else ''
    m=VID.search(s)
    if m and ctx=='Espace du cabinet':
        sig=''.join('['+lab(t)+']' for t in TOK.findall(m[0]))
        x=cab(m[0],q,who,sig)
        if x is None: notes.append('menu sans pied')
        elif x!=m[0]: s=s[:m.start()]+x+s[m.end():]; n['menu du cabinet']+=1
    if m and ctx.startswith('Administration'):
        h=re.search(r'<b>(.*?)</b>',m[0],re.S); x,act=soc(m[0],q,who,re.sub('<.*?>','',h[1]).strip() if h else '')
        if x!=m[0]: s=s[:m.start()]+x+s[m.end():]; n['menu de la société']+=1
        if act: notes.append('entrée active ôtée : '+act)
    if m and ctx=='Établissement':
        x=''.join(['' if lab(t)=='API et webhooks' else t for t in TOK.findall(m[0])])
        if 'API et webhooks' in m[0]: s=s[:m.start()]+re.match(r'<nav[^>]*>',m[0])[0]+x+'</nav>'+s[m.end():]; n['menu de l’établissement']+=1
    s,k=re.subn(r'(class="bctx"[^>]*>)\s*(?:Espace du cabinet|Expert-comptable déclaré)\s*(</span>)',r'\1Espace comptable\2',s); n['en-tête']+=k
    for i,(r,b_) in enumerate(TX):
        s,k=r.subn(nbsp(b_),s)
        if k: n['texte %d'%i]+=k
    for i,(r,b_) in enumerate(BR):
        s,k=r.subn(b_,s)
        if k: n['mise en page %d'%i]+=k
    s,k=TABS.subn(lambda z:f'<button class="filtre{z[1] or ""}">Écritures</button><button class="filtre">Comptes</button>',s); n['onglet']+=k
    if 'Espace comptable</span>' in s and p not in GARDER:
        s,k=barre(s,who,notes); n['barre d’onglets selon le rôle']+=k
    v=re.sub(r'<(script|style|svg)\b.*?</\1>','',s,flags=re.S)
    if '<aside' in v: v=re.sub(r'<aside class="annotation".*?</aside>','',v,flags=re.S)
    v=re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',v)).replace('\u00a0',' ')
    for w in ('Mon cabinet','Cabinet comptable','Nouveau dossier','Non relié','Espace relié','Espace du cabinet','API et webhooks','non liés','non lié '):
        for z in re.finditer(re.escape(w),v,re.I if w=='Espace du cabinet' else 0): notes.append(w+' : '+v[max(0,z.start()-60):z.end()+60])
    if s!=s0 and app:
        t=EC+q+'.tmp-passe'; open(t,'w',encoding='utf8').write(s); os.replace(t,EC+q)
    return q,s!=s0,+n,notes
if __name__=='__main__':
    app='--appliquer' in sys.argv
    L=[(p,q,app) for p,(va,vf) in VIV.items() if p not in RET and not p.endswith('index.html') for q in [p]+list(va)]
    C=collections.Counter(); ch=[]; N=[]
    with Pool(8) as z:
        for q,x,n,notes in z.imap_unordered(f,L,32):
            C.update(n)
            if x: ch.append(q)
            for y in notes: N.append((q,y))
    d=SC+'etude-w20/travail/vague-c-dessin/'
    open(d+'passe-pages.txt','w').write('\n'.join(sorted(ch))+'\n'); open(d+'passe-restes.tsv','w').write('\n'.join(q+'\t'+y for q,y in sorted(N))+'\n')
    print(len(L),'pages lues',len(ch),'changées'); print(dict(C)); print(collections.Counter(y.split(' : ')[0] for q,y in N))
