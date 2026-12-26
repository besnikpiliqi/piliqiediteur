"""Dessine la page « Aide et contact » du logiciel, au design de l'établissement ou de la société. python3 -I gen.py [brut|relu]
Écrit pages/<espace>.html (la page à essayer, toutes les pages du menu) et pages/ecrans/*.html (les images de la maquette)."""
import json,re,os,sys,html,glob,collections
S='/tmp/claude-0/s/776445562285/scratchpad/'; D=S+'aide-logiciel/'; EC=S+'maquette/maquette-et-cahier/en-cours/'; src=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] not in ('guide','comptable') else 'relu'
E=lambda s:html.escape(s,quote=False); A=lambda s:html.escape(s)
T=json.load(open(D+'titres.json')); P=json.load(open(D+'parties.json')); M=json.load(open(D+'menus.json')); REP={}
for f in sorted(glob.glob(D+src+'/G*.json')):
    if 'ecartes' in f: continue
    for x in json.load(open(f,encoding='utf-8')): x['cle']=x['id']; x['id']=x['id'].removeprefix('plus-'); REP[(x['partie'],x['id'])]=x
SP={'etablissement':{'base':'images-module-1d/images-module-26-E26.1-menu-du-compte-etablissement-ouvert.html','fond':'factures','freq':['faire-facture','corriger-facture','vendre-caisse','cloturer-journee','enregistrer-paiement','mot-de-passe'],
 'ordre':[('','tableau-de-bord la-societe'),('Ventes','caisse les-caisses clients devis factures avoirs paiements clotures-de-caisse e-reporting caisse-securisee telecharger-les-documents'),('Chantiers','chantiers retenues-a-encaisser attestations-d-assurance'),('Hébergement','sejours-en-cours taxe-de-sejour'),('Location','contrats-de-location'),('Occasions','livre-de-police'),('Catalogue','produits services'),('Achats','fournisseurs-etablissement factures-d-achat commandes-aux-fournisseurs avoirs-fournisseur inventaire-d-ouverture'),('Charges','charges-de-l-etablissement'),('Paramètres','coordonnees equipe-de-l-etablissement postes-reconnus reglages-de-la-caisse factures-et-devis prix-de-vente relances paiement-en-ligne donnees-personnelles-etablissement'),('Votre compte','acces/connexion acces/profil')]},
'societe':{'base':'images-module-1d/images-module-26-E26.2-menu-du-compte-societe-ouvert.html','fond':'tva','freq':['creer-responsable-vendeur','changer-fonctions','ajouter-etablissement','declarer-tva','ajouter-charge','lier-comptable'],
 'ordre':[('Pour commencer','acces/inscription verification tableau-de-bord'),('Votre société','identite etablissements comptes parametres-fiscaux'),('Votre comptable','cabinet-comptable echanges-avec-le-comptable'),('Vos établissements','les-caisses-de-la-societe ventes recettes achats-et-depenses fournisseurs stock-et-occasions'),('Charges et TVA','charges tva declaration-ca3 credit-de-tva-et-prorata guichet-unique-oss facture-electronique'),('Finances','banque tresorerie impots-et-taxes remunerations associes-et-dividendes'),('Comptabilité','tenue-de-l-exercice pieces ecritures grand-livre-et-balance lettrage immobilisations controles cloture-de-l-exercice fichier-des-ecritures livres-du-micro-entrepreneur'),('Votre abonnement','abonnement fonctions-et-options integrations assistance'),('Journal et données','telecharger-de-la-societe journal-d-audit donnees-personnelles'),('Votre compte','acces/connexion acces/profil')]},
'comptable':{'base':'images-module-1d/images-module-26-R26.1-menu-du-compte-du-cabinet-ouvert.html','fond':'','freq':['g-importer-la-banque','g-traiter-les-pieces','g-declarer-votre-tva','g-cloturer-l-exercice','double-authentification'],'ordre':[('Votre compte','acces/connexion acces/profil')]}}
NOM={'tableau-de-bord':'Tableau de bord','les-caisses':'Les caisses','la-societe':'La société','factures-et-devis':'Factures et devis','prix-de-vente':'Prix de vente','relances':'Relances','acces/connexion':'Connexion et mot de passe','acces/profil':'Votre profil','acces/inscription':'Inscription','cabinet-comptable':'Mon expert-comptable','declaration-ca3':'Déclaration de TVA (CA3)','credit-de-tva-et-prorata':'Crédit de TVA','fonctions-et-options':'Fonctions et options','coordonnees':'Coordonnées','charges-de-l-etablissement':'Charges et notes de frais','fournisseurs-etablissement':'Fournisseurs','donnees-personnelles-etablissement':'Données personnelles','les-caisses-de-la-societe':'Les caisses','telecharger-de-la-societe':'Télécharger les documents','echanges-avec-le-comptable':'Échanges'}
ICO={'acces/inscription':'Vérification','acces/connexion':'Comptes','acces/profil':'Comptes','declaration-ca3':'TVA','credit-de-tva-et-prorata':'TVA','guichet-unique-oss':'TVA','fonctions-et-options':'Abonnement','commandes-aux-fournisseurs':'Factures d’achat','grand-livre-et-balance':'Grand livre','livres-du-micro-entrepreneur':'Livre des recettes','assistance':'Assistance de PILIQI','charges-de-l-etablissement':'Charges de l’établissement','fournisseurs-etablissement':'Fournisseurs'}
OUVRE={'declaration-ca3':'TVA','credit-de-tva-et-prorata':'TVA','guichet-unique-oss':'','fonctions-et-options':'Abonnement','commandes-aux-fournisseurs':'Factures d’achat','grand-livre-et-balance':'Grand livre','acces/profil':'Votre profil','charges-de-l-etablissement':'Charges de l’établissement','acces/connexion':'','acces/inscription':'','livres-du-micro-entrepreneur':'Livre des recettes','assistance':'Assistance de PILIQI','fournisseurs-etablissement':'Fournisseurs'}
menus={**M['societe'],**M['etablissement']}; TIT={(x['partie'],x['id']):x for x in T}
def bout(c,d,m=False): return m
def bases(sp):
    s=open(EC+SP[sp]['base'],encoding='utf-8').read(); m=s.index('<main'); f=s.index('</main>'); return s,m,f
def fin(t): return re.sub(r' (?=[»?!:;%€])','\u00a0',t.replace('« ','«\u00a0'))
AUTRE={'Ma caisse':'Les caisses','Mes notes de frais':'Charges de l’établissement'}; SUIT={'guichet-unique-oss':'TVA','inscription':'Vérification'}
def entrees(s): n=s[s.index('<nav'):s.index('</nav>')]; return [html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in re.findall(r'<(?:button|a)[^>]*class="ni[^"]*"[^>]*>(.*?)</(?:button|a)>',n,re.S)]
sys.path.insert(0,S+'aide-compta'); import parcours
def guide():
    """Le guide « Faire sa comptabilité pas à pas » : moments, chapitres et, pour chaque chapitre, ses champs."""
    def f(v): return fin(v) if isinstance(v,str) else [f(w) for w in v] if isinstance(v,list) else {k:f(w) if k not in ('id','regles','ecrans','partie','moment') else w for k,w in v.items()} if isinstance(v,dict) else v
    g=f(parcours.donnees())
    for c in g['c']:
        if c['x']:
            for k in ('regles','ecrans','partie','moment','id','titre','fonction'): c['x'].pop(k,None)
            for n,q in enumerate(c['x']['groupes']): q['n']=n
    return g
SOCIETE_SEULE=('choisir-qui-tient-la-comptabilite','regler-votre-tva','regler-votre-exercice')  # réglés par la société seule : le guide n'y mène pas le comptable (ECR122)
def donnees(sp,groupes,menu=None):
    """menu : les entrées du menu de la personne ; seules leurs pages, « Connexion » et « Votre profil » restent (ECR113)."""
    rub=[];qs=[];vus=set()
    for g,l in groupes:
        for p in l.split():
            cle=p if '/' in p else sp+'/'+p; nom=NOM.get(p,P.get(cle,{}).get('titre',p)); u=ICO.get(p,nom); sv=(M.get(sp,{}).get(u) or menus.get(u) or {}).get('svg') or menus['La société']['svg']; o=OUVRE.get(p,nom); i=p.split('/')[-1]
            L=[x for (c,_),x in REP.items() if c==cle]; ordre={x['id']:n for n,x in enumerate(t for t in T if t['partie']==cle)}; L.sort(key=lambda x:ordre.get(x['id'],999))
            if not L: continue
            if menu is not None and i not in ('connexion','profil') and SUIT.get(i,o) not in menu:
                a=next((m for m in menu if AUTRE.get(m)==o),None)
                if not a: continue
                nom=o=a
            rub.append({'i':i,'t':nom,'g':g,'s':sv,'o':o,'n':len(L)})
            for x in L:
                q={'i':x['id'],'p':i,'q':fin(x['q']),'r':[fin(t) for t in x['r']],'s':[fin(t) for t in x['pas']],'m':' | '.join(x['mots'])}
                if x.get('fonction'): q['f']=x['fonction']
                if x['id'] in vus: q['i']=i+'-'+x['id']
                vus.add(q['i']); qs.append(q)
    d={'rub':rub,'q':qs}
    if sp=='societe': d['g']=guide()
    if sp=='comptable':
        d['g']=guide(); d['cab']=1
        for c in d['g']['c']:
            if c['x']: c['x']['page']='' if c['i'] in SOCIETE_SEULE else 'Portefeuille'
    return d
LOUPE='<svg aria-hidden="true" class="i" viewBox="0 0 24 24"><path d="m21 21-4.35-4.35M10.8 17.6a6.8 6.8 0 1 1 0-13.6 6.8 6.8 0 0 1 0 13.6Z"/></svg>'; CHEV='<svg aria-hidden="true" class="i" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>'; X='<svg aria-hidden="true" class="i" width="18" height="18" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg>'
LIVRE='<svg aria-hidden="true" class="i" viewBox="0 0 24 24"><path d="M12 6.04A8.97 8.97 0 0 0 6 3.75c-1.05 0-2.06.18-3 .51v14.25A8.99 8.99 0 0 1 6 18a8.97 8.97 0 0 1 6 2.29m0-14.25A8.97 8.97 0 0 1 18 3.75c1.05 0 2.06.18 3 .51v14.25A8.99 8.99 0 0 0 18 18a8.97 8.97 0 0 0-6 2.29m0-14.25v14.25"/></svg>'
def une(d):
    """La carte du guide, en tête de l’aide de la société."""
    if 'g' not in d: return ''
    t='Le guide que lit aussi votre client : quoi faire à chaque moment de l’année, et quoi écrire dans chaque champ, avec des exemples.' if d.get('cab') else 'Quoi faire au début, chaque jour, chaque mois et en fin d’année, et quoi écrire dans chaque champ, avec des exemples.'
    return f'<button class="gu-une" data-guide type="button"><span aria-hidden="true" class="ai-ic">{LIVRE}</span><span>Faire sa comptabilité pas à pas<small>{t}</small></span>{CHEV}</button>'
def vueguide(d):
    if 'g' not in d: return ''
    g=d['g']; o=[]; n=0; dit='Votre client lit le même guide : « vous » y désigne la société. Les mêmes champs sont dans les onglets de son dossier.' if d.get('cab') else 'Suivez les étapes dans l’ordre. PILIQI passe seul les écritures de vos ventes, de vos achats et de vos paiements ; vous faites le reste, ou votre comptable le fait.'
    dit=fin(dit)
    for m in g['m']:
        L=[]
        for c in g['c']:
            if c['m']!=m['i']: continue
            n+=1; L.append(f'<li><button data-chap="{c["i"]}" type="button"><span class="gu-n">{n}</span><span>{E(c["t"])}<small>{E(c["p"])}</small></span></button></li>')
        o.append(f'<section class="gu-mo"><div><h3>{E(m["t"])}</h3><p>{E(m["p"])}</p></div><ol class="gu-ch">{"".join(L)}</ol></section>')
    return f'''<div class="ai" hidden id="ai-guide"><button class="fi-lk ai-ret" data-accueil type="button">← Toutes les pages</button><div class="ai-hd"><span class="ai-ic" aria-hidden="true">{LIVRE}</span><div class="t"><h2 id="gu-t" tabindex="-1" style="outline:none">Faire sa comptabilité pas à pas</h2><p>{dit}</p></div></div>{"".join(o)}</div>
<div class="ai" hidden id="ai-chapitre"><button class="fi-lk ai-ret" data-guide type="button">← Faire sa comptabilité pas à pas</button><div class="ai-hd"><div class="t"><h2 id="gc-t" tabindex="-1" style="outline:none"></h2><p id="gc-b"></p></div><button class="fi-btn sm" id="gc-o" type="button"></button></div><div class="ai" id="gc-c"></div></div>'''
def corps(sp,d,val=''):
    R={r['i']:r for r in d['rub']}; fond=SP[sp]['fond']; Q={q['i']:q for q in d['q']}; g=collections.OrderedDict()
    for r in d['rub']: g.setdefault(r['g'],[]).append(r)
    ru=lambda r:f'<button type="button" data-rub="{r["i"]}"><span aria-hidden="true" class="ai-ic">{r["s"]}</span><span>{E(r["t"])}<small>{r["n"]} réponse{"s" if r["n"]>1 else ""}</small></span></button>'
    C={'g-'+c['i']:c for c in d.get('g',{}).get('c',[])}
    li=lambda L:''.join(f'<button type="button" data-chap="{i[2:]}">{E(C[i]["t"])}</button>' if i in C else f'<button type="button" data-q="{i}">{E(Q[i]["q"])}</button>' for i in L if i in Q or i in C)
    ici=[q['i'] for q in d['q'] if q['p']==fond and q['i'] not in SP[sp]['freq']][:5]
    fo=R.get(fond)
    return f'''<header class="fi-hd"><div class="tt"><h1>Aide et contact</h1></div></header><div class="ai">
<section class="ai-tete" role="search"><label for="ai-champ">Que voulez-vous faire ?</label><div class="ai-ch">{LOUPE}<input autocomplete="off" id="ai-champ" placeholder="Un mot ou une question" type="search" value="{A(val)}"/><button aria-label="Effacer la recherche" hidden id="ai-vider" type="button">{X}</button></div><div aria-label="Questions fréquentes" class="ai-sug" id="ai-freq" role="group">{li(SP[sp]['freq'])}</div></section>
<div class="ai" id="ai-accueil">'''+une(d)+(f'''<section class="ai-gr"><div class="ai-hd"><div class="t"><h2>Vous étiez sur « {E(fo['t'])} »</h2></div><button class="fi-lk" data-rub="{fond}" type="button">Voir les {fo['n']} réponses</button></div><div class="ai-sug" style="margin-top:0">{li(ici)}</div></section>''' if fo and ici else '')+''.join(f'<section class="ai-gr">'+(f'<h3>{E(k)}</h3>' if k else '')+f'<div class="ai-ru">{"".join(map(ru,v))}</div></section>' for k,v in g.items())+f'''</div>
<div class="ai" hidden id="ai-rubrique"><button class="fi-lk ai-ret" data-accueil type="button">← Toutes les pages</button><div class="ai-hd"><span id="ai-ric"></span><div class="t"><h2 id="ai-rt" tabindex="-1" style="outline:none"></h2><p id="ai-rn"></p></div><button class="fi-btn gray sm" id="ai-ro" type="button"></button></div><div class="ai-li" id="ai-rl"></div></div>
'''+vueguide(d)+f'''<div class="ai" hidden id="ai-trouve"><div role="status"><h2 id="ai-tt"></h2></div><div class="ai-li" id="ai-tl"></div><div class="ai-li ai-vide" hidden id="ai-rien"><p style="margin-top:0">Essayez un autre mot, plus court, ou choisissez une page.</p><button class="fi-btn gray" data-accueil type="button">Toutes les pages</button></div></div>
<section class="ai-pied"><div class="t"><h2>Vous ne trouvez pas ?</h2><p>Écrivez à l’éditeur : une personne vous répond.</p></div><button class="fi-btn" data-a="ecrire" type="button">Écrire à l’éditeur</button></section></div><span hidden id="ai-chev">{CHEV}</span><script type="application/json" id="ai-donnees">'''+json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+'</script>'
def nav(sp,s,complet):
    a=s.index('<nav'); b=s.index('</nav>'); n=re.sub(r'class="ni on"','class="ni"',s[a:b])
    if complet:
        t=re.search(r'^.*?</button>',n,re.S).group(0); o=[]; pg=None
        ordre=(['Tableau de bord','La société','Charges de l’établissement'] if sp=='etablissement' else [])
        L=[(v['g'],k,v['svg']) for k,v in M[sp].items() if k not in ('Clôtures','Registre sécurisé','Réglages des factures','À faire','Messages','Documents','Après votre départ') and 'Règles fiscales' not in k]
        gr=list(dict.fromkeys(['','Ventes','Chantiers','Hébergement','Location','Occasions','Catalogue','Achats','Paramètres','Finances','Comptabilité'])); L.sort(key=lambda x:gr.index(x[0]))
        for g,k,v in L:
            if g!=pg and g: o.append(f'<div class="ng">{E(g)}</div>')
            pg=g; o.append(f'<button class="ni" data-nav="{A(k)}" type="button">{v}<span class="nl">{E(k)}</span></button>')
        n=t+''.join(o)
    return s[:a]+n+s[b:]
def page(sp,d,titre,val='',complet=False,script=True,desc='',fonds=None,debut=''):
    s=nav(sp,fonds or bases(sp)[0],complet); m=s.index('<main'); m2=s.index('>',m)+1; f=s.index('</main>'); p=s.index('<div class="pop wide" id="pop"')
    fin=s[f:p]+'</div></body></html>'; s=s[:m2]+corps(sp,d,val).replace('id="ai-donnees">','id="ai-donnees"'+(f' data-debut="{debut}"' if debut else '')+'>')+fin
    s=re.sub(r'<title>.*?</title>',f'<title>{E(titre)}</title>',s,count=1,flags=re.S); s=re.sub(r'(<meta content=")[^"]*(" name="description")',lambda x:x.group(1)+A(desc or titre)+x.group(2),s,count=1)
    s=s.replace('</head>','<style id="aide">'+open(D+'ecran/aide.css').read()+(open(D+'ecran/guide.css').read() if 'g' in d else '')+'</style></head>',1).replace('</body>','<script id="ai-prog">'+open(D+'ecran/aide.js').read()+'</script></body>',1)
    if complet:
        ch='<nav aria-label="Page à essayer" class="ai-choix"><span>Page à essayer</span>'+''.join(f'<a href="{f}"'+(' aria-current="page"' if k==sp else '')+f'>{t}</a>' for k,f,t in (('etablissement','index.html','Dans un établissement'),('societe','societe.html','Dans l’espace de la société')))+'</nav>'
        i=s.index('<div id="app">'); s=s[:i]+ch+s[i:]
        s=s.replace('</head>','<style id="essai">'+open(D+'ecran/essai.css').read()+'</style></head>',1).replace('</body>','<script>'+open(D+'ecran/essai.js').read()+'</script></body>',1)
    return s
TROMBONE='<path stroke-linecap="round" stroke-linejoin="round" d="m18.4 12.7-7.7 7.7a4.5 4.5 0 0 1-6.4-6.4l10.4-10.4a3 3 0 1 1 4.3 4.3L8.6 18.3a1.5 1.5 0 0 1-2.1-2.1l7.8-7.8"/>'
def avec_pieces(n):
    """L'entrée « Pièces » du propriétaire qui tient la comptabilité, avant « Écritures »."""
    if '>Pièces<' in n: return n
    m=re.search(r'<button (?:(?!<button ).)*?>Écritures</span></button>',n,re.S); t=re.sub(r'(<svg[^>]*>).*?(</svg>)',lambda q:q.group(1)+TROMBONE+q.group(2),m.group(0),count=1,flags=re.S).replace('>Écritures<','>Pièces<')
    return n[:m.start()]+t+n[m.start():]
def images(sortie):
    """Les écrans du guide, dans le menu complet du propriétaire : python3 -I gen.py guide <dossier>"""
    lit=lambda p:open(EC+p,encoding='utf-8').read(); so=lit(SP['societe']['base']); w=lit('images-module-1d/images-module-24-WC11-avis-du-depart-chez-le-client.html'); so=so[:so.index('<nav')]+avec_pieces(w[w.index('<nav'):w.index('</nav>')])+so[so.index('</nav>'):]
    for f,deb,val,t in (('aide-societe','','','Aide et contact · société'),('guide-comptabilite','guide','','Aide · faire sa comptabilité pas à pas'),('guide-ajouter-une-charge','g-ajouter-une-charge','','Aide · ajouter une charge, champ par champ'),('guide-recherche-d-un-champ','','date de paiement','Aide · la recherche trouve un champ')):
        d=donnees('societe',SP['societe']['ordre'],entrees(so)); o=page('societe',d,t,val=val,fonds=so,debut=deb,desc=t); open(sortie+'/images-module-26-N26.23-'+f+'.html','w',encoding='utf-8').write(o); print(f,len(o)//1024,'Ko')
def comptable(sortie):
    """L'aide de l'espace comptable (ECR122) : python3 -I gen.py comptable <dossier>"""
    b=bases('comptable')[0]; b=re.sub(r'<aside class="annotation".*?</aside>','',b,count=1,flags=re.S)
    for f,deb,t in (('aide-comptable','','Aide et contact · espace comptable'),('aide-comptable-guide','guide','Aide · espace comptable, faire sa comptabilité pas à pas')):
        d=donnees('comptable',SP['comptable']['ordre'],entrees(b)); o=page('comptable',d,t,fonds=b,debut=deb,desc=t); open(sortie+'/images-module-26-N26.23-'+f+'.html','w',encoding='utf-8').write(o); print(f,len(d['q']),'réponses',len(o)//1024,'Ko')
if src in ('guide','comptable'): src='relu'
if __name__=='__main__' and len(sys.argv)>2 and sys.argv[1]=='comptable': os.makedirs(sys.argv[2],exist_ok=True); comptable(sys.argv[2]); sys.exit()
if __name__=='__main__' and len(sys.argv)>2 and sys.argv[1]=='guide': os.makedirs(sys.argv[2],exist_ok=True); images(sys.argv[2]); sys.exit()
if __name__=='__main__':
    os.makedirs(D+'pages/ecrans',exist_ok=True); M1={'etablissement':'Paramètres','societe':'x'}
    for sp in ('etablissement','societe'):
        d=donnees(sp,SP[sp]['ordre']); n={'etablissement':'index','societe':'societe'}[sp]; open(D+f'pages/{n}.html','w',encoding='utf-8').write(page(sp,d,'Aide du logiciel PILIQI',complet=True)); print(sp,len(d['rub']),'pages',len(d['q']),'réponses',os.path.getsize(D+f'pages/{n}.html')//1024,'Ko')
    # les écrans de la maquette, chacun avec les seules pages du menu de la personne
    DEST=EC+'images-module-1d/images-module-26-N26.23-'; lit=lambda p:open(EC+p,encoding='utf-8').read(); et=lit(SP['etablissement']['base']); ve=lit('images-module-26/N26.8-menu-compte-ouvert-vu-t-girard-vendeur-vincennes.html'); so=lit(SP['societe']['base']); w=lit('images-module-1d/images-module-24-WC11-avis-du-depart-chez-le-client.html')
    so=so[:so.index('<nav')]+avec_pieces(w[w.index('<nav'):w.index('</nav>')])+so[so.index('</nav>'):]
    for f,sp,fd,val,deb,t in (('aide-etablissement','etablissement',et,'','','Aide et contact · établissement'),('aide-etablissement-reponses-d-une-page','etablissement',et,'','faire-facture','Aide et contact · établissement, les réponses d’une page'),('aide-etablissement-reponse-date-d-un-paiement','etablissement',et,'','quelle-date-mettre-paiement-recu','Aide et contact · établissement, la date d’un paiement reçu'),('aide-etablissement-recherche','etablissement',et,'un client ne paie pas','','Aide et contact · établissement, une recherche'),('aide-etablissement-sans-reponse','etablissement',et,'girafe','','Aide et contact · établissement, aucune réponse'),('aide-etablissement-vendeur','etablissement',ve,'','','Aide et contact · établissement, vu par un vendeur'),('aide-societe','societe',so,'','','Aide et contact · société'),('aide-societe-recherche','societe',so,'ajouter un vendeur','','Aide et contact · société, une recherche')):
        d=donnees(sp,SP[sp]['ordre'],entrees(fd)); o=page(sp,d,t,val=val,fonds=fd,debut=deb,desc=t); open(DEST+f+'.html','w',encoding='utf-8').write(o); print(f,len(d['rub']),'cartes',len(d['q']),'réponses',len(o)//1024,'Ko')
