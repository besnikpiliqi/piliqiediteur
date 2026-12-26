# Lot WCb : reconstruit les 18 pages depuis les copies de avant/.
# Usage : python3 -I faire.py  (relançable ; n'écrit que ce qui change)
import os, re
SC='/tmp/claude-0/s/776445562285/scratchpad/'; EC=SC+'maquette/maquette-et-cahier/en-cours/'
ICI=SC+'etude-w20/travail/vague-c-dessin/WCb/'
M1='images-module-1d/'; M13='images-module-13/'; M21='images-module-21/'; M26='images-module-26/'; M26B='images-module-26b/'

def lire(n): return open(ICI+'avant/'+os.path.basename(n),encoding='utf8').read()
def ecrire(p,s):
    if not os.path.exists(EC+p) or open(EC+p,encoding='utf8').read()!=s:
        open(EC+p,'w',encoding='utf8').write(s); print('écrit',p)
def une(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90])
    return s.replace(a,b)
def sub1(rx,b,s,n=1):
    s,k=re.subn(rx,lambda m:b,s,flags=re.S); assert k==n,(k,rx[:90]); return s

INFO='<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
def bande(s,lignes):
    assert 1<=len(lignes)<=5
    a='<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">'+INFO+'Annotation de maquette · ne se code pas</p><ul class="annotation__liste">'+''.join('<li>%s</li>'%l for l in lignes)+'</ul></aside>'
    s=re.sub(r'<aside class="annotation".*?</aside>','',s,flags=re.S)
    m=re.search(r'<body\b[^>]*>',s); return s[:m.end()]+a+s[m.end():]
def titre(s,t,desc=None):
    s=sub1(r'<title>.*?</title>','<title>'+t+'</title>',s)
    if desc:
        s=re.sub(r'<meta\b[^>]*name="description"[^>]*>|<meta\b[^>]*content="[^"]*"[^>]*name="description"[^>]*>',lambda m:'<meta content="'+desc+'" name="description"/>',s,count=1)
    return s
def style(s,css): return une(s,'</head>','<style id="wcb">'+css+'</style></head>')
CROIX='<button type="button" class="bouton-fermer" aria-label="Fermer"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18 18 6M6 6l12 12"/></svg></button>'
def voile(icone,t,sous,corps,pied,role='dialog'):
    return ('<div class="voile voile--centre"><section class="fenetre" role="%s" aria-modal="true" aria-labelledby="titre-fenetre">'
            '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2>'
            '<p class="fenetre__sous-titre">%s</p></div>%s</div><div class="fenetre__corps" style="display:grid;gap:14px">%s</div>'
            '<div class="fenetre__pied">%s</div></section></div>')%(role,icone,t,sous,CROIX,corps,pied)
def ic(chemin,n=20): return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'%(n,n,chemin)

# ------------------------------------------------------------ menus de référence
NAV=r'<nav\b[^>]*id="side".*?</nav>'
def nav_de(ref): return re.search(NAV,lire(ref),re.S)[0]
REF13=nav_de('REF-13-menu-proprietaire-panneau-du-cabinet.html')
REF14=nav_de('REF-14-menu-proprietaire-administration-du-cabinet.html')
REF11=nav_de('REF-11-menu-proprietaire-espace-du-cabinet.html')
def actif(n,lib):
    n=n.replace('class="ni on"','class="ni"')
    x=[b for b in re.findall(r'<button\b(?:(?!</button>).)*</button>',n,re.S) if '>'+lib+'</span>' in b]
    assert len(x)==1,(lib,len(x))
    return une(n,x[0],x[0].replace('class="ni"','class="ni on"'))
def menu(s,ref,lib): return sub1(NAV,actif(ref,lib),s)
def borne(lib_gardes):
    # menu d'un membre : les entrées de ses autorisations, les titres de groupe vides ôtés
    tete=REF13[:REF13.index('<button class="ni"')]
    corps=REF13[len(tete):-len('</nav>')]
    out=[]
    for t in re.findall(r'<button\b.*?</button>|<div class="ng">.*?</div>',corps,re.S):
        if t.startswith('<div'): out.append(t); continue
        if re.search(r'<span class="nl">(.*?)</span>',t)[1] in lib_gardes: out.append(t)
    out=[t for i,t in enumerate(out) if not (t.startswith('<div') and (i+1==len(out) or out[i+1].startswith('<div')))]
    return tete+''.join(out)+'</nav>'

def qui(s,ini,nom,role,cloche=False):
    s=sub1(r'<span class="av av-soc" title="[^"]*">[^<]*</span><span class="who-t"><b>[^<]*</b><small>[^<]*</small></span>',
        '<span class="av av-soc" title="%s · %s">%s</span><span class="who-t"><b>%s</b><small>%s</small></span>'%(nom,role,ini,nom,role),s)
    if not cloche: s=re.sub(r'(data-a="notifs"[^>]*>(?:(?!</button>).)*?)<span class="badge">\d+</span>',r'\1',s,flags=re.S)
    return s
CLAIRE=('CD','Claire D.','Propriétaire · Cabinet Exemple')
MENU_ENTIER='@media (min-width:1025px){.side{height:auto;overflow:visible}}'
COMPTES_TEL=('@media (max-width:640px){#liste-des-comptes thead{display:none}#liste-des-comptes table,#liste-des-comptes tbody{display:block;width:100%;min-width:0}'
  '#liste-des-comptes tr{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;padding:14px 16px;border-top:1px solid var(--ln)}'
  '#liste-des-comptes td{display:block;position:static;width:auto;padding:0;border:0;white-space:normal;box-shadow:none}'
  '#liste-des-comptes td:first-child{flex:1 0 100%;font-weight:600}#liste-des-comptes td:last-child{flex:1 0 100%;text-align:left}}')
TRIS_TEL=('@media (max-width:640px){.lx-t thead{overflow:visible}.lx-t thead tr{flex-wrap:wrap;width:auto}}')
FICHES_TEL=('@media (max-width:640px){.cx-t thead{display:none}.cx-t,.cx-t tbody{display:block;width:100%;min-width:0}'
  '.cx-t tbody tr{display:flex;flex-wrap:wrap;gap:6px 10px;padding:14px 16px;border-top:1px solid var(--ln)}'
  '.cx-t tbody td{display:flex;justify-content:space-between;gap:12px;flex:1 0 100%;position:static;width:auto;padding:0;border:0;box-shadow:none;background:none;text-align:right}'
  '.cx-t tbody td:first-child{display:none}.cx-t tbody td:nth-child(2){justify-content:flex-start;text-align:left}'
  '.cx-t tbody td:nth-child(3)::before{content:"À encaisser";color:var(--tx3)}.cx-t tbody td:nth-child(4)::before{content:"Solde créditeur";color:var(--tx3)}'
  '.cx-t tbody td:nth-child(5)::before{content:"Dernier achat";color:var(--tx3)}.cx-t tbody td:last-child{justify-content:flex-end}}')
LIGNES_TEL=('@media (max-width:640px){.pg-t thead{display:none}.pg-t,.pg-t tbody{display:block;width:100%;min-width:0}'
  '.pg-t tbody tr{display:grid;gap:6px;padding:4px 0}.pg-t tbody td{display:flex;justify-content:space-between;gap:12px;padding:0;border:0;white-space:normal;text-align:right}'
  '.pg-t tbody td::before{content:attr(data-l);color:var(--tx3);text-align:left}.pg-t tbody td:first-child{display:block;text-align:left;font-weight:600}'
  '.pg-t tbody td:first-child::before{content:none}}')
def sans_ajout(s):
    # ôte les classes d'étiquette de travail, hors des feuilles de style
    def cls(m):
        c=' '.join(x for x in m[1].split() if not re.fullmatch(r'ajout(--[\w-]+)?',x))
        return 'class="%s"'%c if c else ''
    i=s.index('<body')
    return s[:i]+re.sub(r'class="([^"]*\bajout\b[^"]*)"',cls,s[i:])
def principal(s,corps): return sub1(r'<main class="main" id="main">.*?</main>','<main class="main" id="main">'+corps+'</main>',s)
def sans_voile(s): # ôte la fenêtre de la page de départ et l'inertie de la page derrière
    i=s.find('<div class="voile')
    if i>=0: s=s[:i]+'</div></body></html>'
    return s.replace(' inert=""','')
def fenetre(s,f): # la fenêtre reste dans « app », la page derrière est inerte
    s=une(s,'</div></body>',f+'</div></body>')
    return s if '<header class="top" inert="">' in s else s.replace('<header class="top">','<header class="top" inert="">')

# ------------------------------------------------------------ établissement : pages corrigées
def nc3():
    p=M1+'NC3-factures-d-achat-recues-cabinet.html'
    s=menu(lire(p),REF13,'Factures d’achat'); s=qui(s,*CLAIRE)
    s=bande(s,['Établissement d’un cabinet : « Factures d’achat » réduite à son onglet « Reçues », sans facture d’achat à saisir (ecrans.md l. 101).',
      'Les factures électroniques reçues s’y lisent, et l’onglet montre le nombre de celles à traiter (facture-electronique.md l. 37).',
      'Menu de l’établissement d’un cabinet : ni caisse, devis, produit, stock ni fournisseur (cabinets.md l. 100).'])
    s=style(s,TRIS_TEL)
    ecrire(p,s)

def e43():
    p=M1+'images-module-04-E4.3-fiche-client-reprendre-l-identite.html'
    s=menu(lire(p),REF13,'Clients'); s=qui(s,*CLAIRE); s=sans_ajout(s)
    s=sub1(r'<button class="fi-btn gray" data-a="clvente" data-id="cl1" data-k="devis" type="button">Nouveau devis</button>','',s)
    s=une(s,'<dt>Code service</dt><dd><span class="cx-ph">—</span></dd></div></dl></div>',
      '<dt>Code service</dt><dd><span class="cx-ph">—</span></dd></div></dl><p class="phrase-grise">Dénomination, SIREN et adresse viennent du dossier du client.</p></div>')
    s=bande(s,['La fiche naît du dossier d’un client lié : dénomination, SIREN et adresse se lisent, sans saisie (cabinets.md l. 26).',
      '« Reprendre l’identité du dossier » les recopie, lus au moment du geste, pour le propriétaire et l’équipe du dossier (cabinets.md l. 27).',
      'Un établissement d’un cabinet n’a pas de devis : « Nouvelle facture » seule (cabinets.md l. 100).'])
    s=style(s,MENU_ENTIER)
    ecrire(p,s)

def n261():
    p=M26+'N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html'
    s=menu(lire(p),REF13,'Tableau de bord'); s=qui(s,*CLAIRE,cloche=True)
    icone=re.search(r'<button class="ni(?: on)?"[^>]*>(<svg(?:(?!</svg>).)*</svg>)<span class="nl">Factures</span>',s,re.S)[1]
    s=sub1(r'<button class="fi-btn gray" data-a="go" data-r=\'\{"v":"m","g":"LY2","t":"devis","x":"new"\}\' type="button">.*?Nouveau devis</button>',
      '<button class="fi-btn gray" type="button">'+icone+'Nouvelle facture</button>',s)
    s=une(s,'data-t="Les ventes émises aujourd’hui dans cet établissement, nettes des avoirs, et les paiements reçus aujourd’hui, par mode."',
      'data-t="Les factures émises aujourd’hui dans cet établissement, nettes des avoirs, les paiements reçus aujourd’hui, par mode, et les factures d’honoraires qui restent à encaisser."')
    s=une(s,'data-t="Les ventes HT émises dans cet établissement, moins les avoirs émis.','data-t="Le montant HT des factures émises dans cet établissement, moins les avoirs émis.')
    s=une(s,'<span class="l">Ventes du jour</span>','<span class="l">Factures du jour</span>')
    s=une(s,'0,00 € HT · 0 ticket, 0 facture','0,00 € HT · 0 facture')
    i=s.index('<div class="db-k"><span class="db-kic">',s.index('<span class="l">Encaissé</span>'))
    j=s.index('</section>',i)
    euro=icone.replace('class="i"','class="i"')
    s=s[:i]+('<div class="db-k"><span class="db-kic">'+euro+'</span><div class="db-kt"><span class="l">Honoraires à encaisser</span>'
             '<span class="v">6 516,00 €</span><span class="s">7 factures ouvertes, dont 1 en retard</span></div></div></div>')+s[j:]
    s=style(s,'.db-ks{grid-template-columns:repeat(3,minmax(0,1fr))}'
              '@media (max-width:1100px){.db-ks{grid-template-columns:repeat(2,minmax(0,1fr))}.db-ks>.db-k:last-child{grid-column:1/-1}}'
              '@media (max-width:640px){.db-pills{flex-wrap:wrap;overflow:visible}}')
    s=bande(s,['Tableau de bord de l’établissement où le cabinet facture ses honoraires à ses seuls clients liés (cabinets.md l. 25).',
      'Ni caisse, ticket de vente ni devis : trois tuiles, et « Nouvelle facture » pour seul raccourci de création (cabinets.md l. 100).',
      'Les chiffres et l’« À faire » ne comptent que ses factures, ses avoirs et ses paiements (cabinets.md l. 102).'])
    ecrire(p,s)

# ------------------------------------------------------------ administration de la société
def sans_postes(s):
    return sub1(r'<li data-a-faire="mots_de_passe">(?:(?!</li>).)*</li>','',s)
B_REF14='Administration de la société d’un cabinet, ouverte à son seul propriétaire (ecrans.md l. 102).'
def societe():
    for suf in ('','-apres'):
        p=M13+'R13.1-credit-de-tva-de-depart-societe-du-cabinet%s.html'%suf
        s=menu(lire(p),REF14,'Tableau de bord'); s=sans_postes(s)
        assert 'non vérifié par un comptable' in s
        s=bande(s,[B_REF14,'La société d’un cabinet n’a pas de comptable lié : son crédit de départ est « non vérifié par un comptable » (prorata-et-credit-de-tva.md l. 45).',
          'Un cabinet n’a ni poste reconnu ni caisse : son « À faire » n’en dit rien (cabinets.md l. 100).'])
        ecrire(p,s)
    for suf in ('','-apres'):
        p=M13+'R13.1-regime-de-tva-societe-du-cabinet%s.html'%suf
        s=menu(lire(p),REF14,'Paramètres fiscaux')
        if not suf: s=une(s,'d’un territoire de la TVA ne peut vendre.','d’un territoire de la TVA ne peut facturer.')
        s=une(s,'Obligatoire avant toute vente, facture, avoir, encaissement ou devis numéroté','Obligatoire avant toute facture, tout avoir ou tout encaissement')
        s=une(s,'aucune vente, facture, avoir, encaissement ni devis numéroté réel n’est possible.','aucune facture, aucun avoir ni aucun encaissement réel n’est possible.')
        s=bande(s,[B_REF14,'Le régime se choisit avant que l’établissement du cabinet, en territoire de la TVA, facture (tva-exigible-et-regimes.md l. 62).',
          'Rien n’y parle de devis : un cabinet n’en a pas (cabinets.md l. 102).'])
        ecrire(p,s)
    p=M13+'R13.5-etablissements-societe-du-cabinet.html'
    s=menu(lire(p),REF14,'Établissements')
    s=bande(s,[B_REF14,'Les établissements d’un cabinet n’ont ni activité ni caisse : leurs fiches n’en disent rien (cabinets.md l. 100).'])
    ecrire(p,s)
    p=M26+'N25.2-administration-societe-cabinet-vue-proprietaire.html'
    s=menu(lire(p),REF14,'Tableau de bord'); s=sans_postes(s)
    s=bande(s,[B_REF14,'Un cabinet n’a ni poste reconnu ni caisse : son « À faire » n’en dit rien (cabinets.md l. 100).'])
    ecrire(p,s)
    for p in (M26B+'N26.22-administration-societe-cabinet-page-comptes.html',M1+'NC2-comptes-administration-du-cabinet.html'):
        s=menu(lire(p),REF14,'Comptes')
        s=bande(s,['« Comptes » ne liste que les membres du cabinet, sans autre geste que « Transmettre la propriété » (ecrans.md l. 102).',
          'Leurs comptes se gèrent dans « Membres et équipes » (ecrans.md l. 102).'])
        s=style(s,COMPTES_TEL)
        ecrire(p,s)
    p=M1+'NC1-menu-du-compte-administration-du-cabinet.html'
    s=menu(lire(p),REF14,'Tableau de bord'); s=sans_ajout(s)
    s=sub1(r'<span\s+style="display:block;margin:26px 0 8px">','<span style="display:block">',s)
    s=une(s,'> Espace du cabinet</button>','> Espace comptable</button>')
    s=bande(s,['Le menu du compte de l’administration de la société propose « Espace comptable » juste avant « Mes établissements » (ecrans.md l. 103).',
      B_REF14])
    ecrire(p,s)

# ------------------------------------------------------------ espace comptable : « Noter une demande »
def n211():
    for suf in ('','-apres'):
        p=M21+'N21.1-fenetre-noter-demande-espace-cabinet%s.html'%suf
        s=menu(lire(p),REF11,'Données personnelles')
        if not suf: s=une(s,'<span>Au comptoir</span>','<span>En personne</span>')
        lignes=['« Données personnelles » de l’espace comptable s’ouvre au propriétaire, pour les données du cabinet (donnees-personnelles.md l. 20).',
          'La demande se note avec la personne, sa nature, sa date de réception et son canal (donnees-personnelles.md l. 18).']
        if not suf: lignes.append('Un cabinet n’a pas de comptoir de vente : le canal se lit « En personne » (cabinets.md l. 100).')
        s=bande(s,lignes)
        ecrire(p,s)

# ------------------------------------------------------------ WC1 : la page « Factures » vue par Paul R.
def wc1():
    s=lire('images-module-06-E6.2-factures-nature-et-recherche.html'); s=sans_ajout(s)
    s=sub1(NAV,actif(borne(('Tableau de bord','Clients','Factures','Avoirs','Paiements','Services')),'Factures'),s)
    s=qui(s,'PR','Paul R.','Membre du cabinet · Cabinet Exemple')
    m=re.search(r'<main class="main" id="main">(.*?)</main>',s,re.S)[1]
    m=sub1(r'<div[^>]*><button class="fi-btn gray" type="button">(?:(?!</button>).)*?Modèles répétés</button></div>','',m)
    tuiles=re.findall(r'<button aria-pressed="false" class="cx-tile[^"]*".*?</button>',m,re.S); assert len(tuiles)==4
    def tuile(t,lib,val,sous,on=False):
        t=sub1(r'(?<=</span>)[^<]*</span><span class="v">.*?</span><span class="s">.*?</span>',
               '%s</span><span class="v">%s</span><span class="s">%s</span>'%(lib,val,sous),t)
        if on: t=t.replace('aria-pressed="false"','aria-pressed="true"').replace('class="cx-tile','class="cx-tile on')
        return t
    neuves=[tuile(tuiles[0],'Factures','7','7 factures affichées'),tuile(tuiles[1],'À émettre','1','1 brouillon pas encore émis'),
            tuile(tuiles[2],'À encaisser','6 516,00 €','7 factures ouvertes',True),tuile(tuiles[3],'En retard','936,00 €','1 facture échue')]
    for a,b in zip(tuiles,neuves): m=une(m,a,b)
    m=sub1(r'<div aria-label="Type" class="cx-seg" role="group">.*?</div>','',m)
    m=une(m,'<option selected="" value="">Toutes</option><option value="brouillon">','<option value="">Toutes</option><option value="brouillon">')
    m=une(m,'<option value="encaisser">À encaisser</option>','<option selected="" value="encaisser">À encaisser</option>')
    m=une(m,'<option value="">Toutes les dates</option>','<option selected="" value="">Toutes les dates</option>')
    m=une(m,'<option selected="" value="mois">','<option value="mois">')
    m=sub1(r'<label class="cx-lab">Vendeur<select.*?</select></label>','',m)
    m=une(m,'<option>Tickets</option>','')
    m=une(m,'aria-label="Rechercher une facture ou un ticket"','aria-label="Rechercher une facture"')
    m=une(m,'type="search" value="TK-MTR-2027-008192"/>','type="search" value=""/>')
    ligne=re.search(r'<tr class="lx-clic".*?</tr>',m,re.S)[0]
    oeil=re.search(r'<svg(?:(?!</svg>).)*</svg>',ligne,re.S)[0]
    def rang(num,jour,client,ttc,ech,retard=False):
        st='<span class="fi-badge danger">En retard</span>' if retard else '<span class="fi-badge info">Émise</span>'
        n='FAC-CAB-2027-%s'%num
        return ('<tr class="lx-clic"><td class="" data-l="Numéro"><div class="lx-v"><div class="lx-doc"><span class="lx-num">'+n+'</span><div class="cx-sub"><span class="cx-tag pro">Facture</span><span>'+jour+'</span></div></div></div></td>'
          '<td class="" data-l="Client"><div class="lx-v">'+client+'</div></td><td class="" data-l="Statut"><div class="lx-v">'+st+'</div></td>'
          '<td class="r" data-l="TTC"><div class="lx-v"><b>'+ttc+'</b></div></td><td class="r" data-l="Reste dû"><div class="lx-v">'+ttc+'</div></td>'
          '<td class="" data-l="Échéance"><div class="lx-v">'+ech+'</div></td><td class="" data-l="Créée par"><div class="lx-v">Claire D.</div></td><td class="" data-l="À faire"><div class="lx-v"></div></td>'
          '<td class="lx-ra"><div class="cx-ra"><button aria-label="Voir '+n+'" class="cx-ib" title="Voir" type="button">'+oeil+'</button></div></td></tr>')
    rangs=(rang('000294','19/11/2027','SAS Mobile Express','540,00 €','19/12/2027')+rang('000293','18/11/2027','SAS Mobile Express','1 320,00 €','25/12/2027')
      +rang('000292','18/11/2027','SAS Maison Ferrand','936,00 €','25/12/2027')+rang('000291','18/11/2027','SARL Troc Multimédia','780,00 €','25/12/2027')
      +rang('000290','18/11/2027','SAS Lebrun Mobile','936,00 €','25/12/2027')+rang('000289','18/11/2027','SAS Atelier Morel','1 068,00 €','25/12/2027')
      +rang('000268','18/10/2027','SAS Maison Ferrand','936,00 €','17/11/2027',True))
    m=une(m,ligne,rangs)
    m=une(m,'Affichage de 1 à 1 sur 1 résultat','Affichage de 1 à 7 sur 7 résultats')
    m=une(m,'Total TTC : <b>39,80 €</b>','Total TTC : <b>6 516,00 €</b>')
    m=une(m,'<th class="">À faire</th>','')
    m=une(m,'<td class="" data-l="À faire"><div class="lx-v"></div></td>','',7)
    s=principal(s,m)
    s=titre(s,'Factures · Paul R., membre du cabinet · PILIQI','PILIQI · factures de l’établissement d’un cabinet vues par un membre qui a « Facturer ».')
    s=bande(s,['Paul R. a « Facturer » dans cet établissement : il y crée et émet des factures et y enregistre des encaissements (cabinets.md l. 25).',
      'Son menu s’arrête à ses autorisations : ni « La société » ni « Paramètres » (equipe-du-cabinet.md l. 15) (décision de Claude, option recommandée).',
      'Aucun ticket, vendeur ni facture répétée dans l’établissement d’un cabinet (cabinets.md l. 100).'])
    s=style(s,TRIS_TEL)
    ecrire(M1+'WC1-etablissement-du-cabinet-vu-par-un-membre-qui-facture.html',s)

# ------------------------------------------------------------ WC2 : équipe de l'établissement du cabinet
def wc2():
    s=lire('images-module-04-E4.3-fiche-client-reprendre-l-identite.html')
    s=sans_voile(sans_ajout(s)); s=menu(s,REF13,'Équipe de l’établissement'); s=qui(s,*CLAIRE)
    b=lire('images-remises-p1-p2-B-equipe.html')
    m=re.search(r'<main class="main" id="main">(.*?)</main>',b,re.S)[1]
    m=sub1(r'<p class="sh">.*?</p>','<p class="sh">Les membres du cabinet et ce que chacun fait dans cet établissement. Leurs comptes se gèrent dans « Membres et équipes ».</p>',m)
    m=sub1(r'<div class="acts">.*?</div>','',m)
    m=sub1(r'<div class="tri-pastilles".*?</div>','<div class="tri-pastilles" role="group" aria-label="Trier par"><span>Trier par</span><button type="button" class="chip-tri">Nom</button><button type="button" class="chip-tri">Identifiant</button></div>',m)
    membres=(('Paul R.','40718263'),('Inès B.','61937205'),('Sarah V.','25849031'),('Marc L.','87160342'),('L. Garnier','28406157'))
    rangs=''.join('<tr><td class="" data-l="Nom">%s</td><td class="num rf-auto" data-l="Identifiant">%s</td><td class="" data-l="Autorisations"><span class="wcb-gris">Aucune</span></td>'
      '<td class="c-act"><div class="ra"><button type="button" class="fi-lk ">Autorisations</button></div></td></tr>'%x for x in membres)
    m=sub1(r'<table>.*?</table>','<table><thead><tr><th class="rf-tri" tabindex="0" title="Trier">Nom</th><th class="num rf-auto rf-tri" tabindex="0" title="Trier">Identifiant</th>'
      '<th>Autorisations</th><th><span class="sr">Actions</span></th></tr></thead><tbody>'+rangs+'</tbody></table>',m)
    m=une(m,'Affichage de 1 à 2 sur 2 résultats','Affichage de 1 à 5 sur 5 résultats')
    s=principal(s,m)
    css=''.join(x for x in re.findall(r'<style id="(?:remise|bande-c2|tableau-a-1280)">.*?</style>',b,re.S))
    css=''
    for i in ('remise','tableau-a-1280'):
        css+=re.search(r'<style id="%s">.*?</style>'%i,b,re.S)[0]
    s=une(s,'</head>',css+'</head>')
    corps=('<p class="fenetre__texte">Vous, propriétaire du cabinet, facturez d’office dans cet établissement.</p>'
      '<label class="wcb-case" for="au-facturer"><input type="checkbox" id="au-facturer"/><span><b>Facturer : créer et émettre une facture, enregistrer un encaissement</b></span></label>')
    pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><button class="bouton bouton--principal" type="button">Enregistrer</button>'
    s=fenetre(s,voile(ic('M15 19.128a9.38 9.38 0 0 0 2.625.372 9.337 9.337 0 0 0 4.121-.952 4.125 4.125 0 0 0-7.533-2.493M15 19.128v-.003c0-1.113-.285-2.16-.786-3.07M15 19.128v.106A12.318 12.318 0 0 1 8.624 21c-2.331 0-4.512-.645-6.374-1.766l-.001-.109a6.375 6.375 0 0 1 11.964-3.07M12 6.375a3.375 3.375 0 1 1-6.75 0 3.375 3.375 0 0 1 6.75 0Z'),
      'Autorisations de Paul R.','Cabinet Exemple · Lyon 2e',corps,pied))
    s=style(s,MENU_ENTIER+'.wcb-case{display:flex;gap:12px;align-items:flex-start;padding:12px 14px;border:1px solid var(--ln);border-radius:12px;cursor:pointer}'
      '.wcb-case input{width:18px;height:18px;margin:2px 0 0;flex:none}.wcb-gris{color:var(--tx3)}')
    s=titre(s,'Autorisations de Paul R. · Équipe de l’établissement · PILIQI','PILIQI · autorisations d’un membre du cabinet dans un établissement du cabinet.')
    s=bande(s,['Le propriétaire coche à chaque membre ses autorisations d’établissement, jamais précochées (equipe-du-cabinet.md l. 15).',
      'La seule case montrée est « Facturer » : aucune case de caisse, de devis, de stock ni de prix (cabinets.md l. 100).',
      'Le propriétaire y facture d’office, sans rien cocher (cabinets.md l. 25).',
      'Les comptes des membres se créent et se gèrent dans « Membres et équipes » (equipe-du-cabinet.md l. 16).'])
    ecrire(M1+'WC2-equipe-de-l-etablissement-du-cabinet.html',s)

# ------------------------------------------------------------ WC3 : « Nouveau client » depuis un dossier
def wc3():
    s=lire('images-module-04-E4.3-fiche-client-reprendre-l-identite.html')
    s=sans_voile(sans_ajout(s)); s=menu(s,REF13,'Clients'); s=qui(s,*CLAIRE)
    l=lire('images-module-04-E4.1-clients-societe-non-validee.html'); l=sans_ajout(l)
    m=re.search(r'<main class="main" id="main">(.*?)</main>',l,re.S)[1]
    m=sub1(r'<div[^>]*><div class="alerte alerte--info" role="status">.*?</div></div></div>','',m)
    def tuile(m,lib,val,sous):
        return sub1(r'(?<=</span>)'+lib+r'</span><span class="v">.*?</span><span class="s">.*?</span>',
          '%s</span><span class="v">%s</span><span class="s">%s</span>'%(lib,val,sous),m)
    m=tuile(m,'Clients','7','7 professionnels'); m=tuile(m,'À encaisser','6 516,00 €','5 clients ont une facture ouverte')
    m=tuile(m,'En retard','936,00 €','1 facture échue · 1 client'); m=tuile(m,'Crédit d’avoir','90,00 €','1 avoir non utilisé')
    for lib,n in (('Tous',7),('Particuliers',0),('Professionnels',7)):
        m=sub1(r'(?<=type="button">)'+lib+r'<span class="n">\d+</span>','%s<span class="n">%d</span>'%(lib,n),m)
    ligne=re.search(r'<tr class="" data-id="cl1">.*?</tr>',m,re.S)[0]
    boutons=re.findall(r'<svg(?:(?!</svg>).)*</svg>',ligne,re.S)[:2]
    def rang(ini,teinte,nom,sir,ville,du,solde,dernier):
        sous='<span class="cx-tag pro">Professionnel</span><span>SIREN '+sir+'</span>'+('<span>'+ville+'</span>' if ville else '')
        du_h=('<b>%s</b><small>%s</small>'%du) if du else '<span class="cx-ph">—</span>'
        return ('<tr class=""><td class="cx-ck"><input aria-label="Sélectionner '+nom+'" type="checkbox"/></td>'
          '<td><div class="cx-who"><span aria-hidden="true" class="cx-av" style="--h:'+teinte+';--s:36px">'+ini+'</span><div style="min-width:0"><button class="cx-nm" type="button">'+nom+'</button><div class="cx-sub">'+sous+'</div></div></div></td>'
          '<td class="r">'+du_h+'</td><td class="r">'+(solde if solde else '<span class="cx-ph">0,00 €</span>')+'</td>'
          '<td>'+dernier+'</td><td><div class="cx-ra"><button aria-label="Voir '+nom+'" class="cx-ib" title="Voir" type="button">'+boutons[0]+'</button>'
          '<button aria-label="Modifier '+nom+'" class="cx-ib" title="Modifier" type="button">'+boutons[1]+'</button>'
          '<button aria-haspopup="true" aria-label="Autres actions pour '+nom+'" class="cx-ib" title="Autres actions" type="button">⋯</button></div></td></tr>')
    rangs=(rang('AM','#b45309','SAS Atelier Morel','001 122 332','Lyon',('1 068,00 €','1 facture'),'','18/11/2027')
      +rang('CR','#475569','SARL Café Rivoli','009 663 345','',None,'','18/10/2027')
      +rang('HT','#1d4ed8','SARL Hôtel des Tilleuls','002 233 443','Beaune',None,'','18/10/2027')
      +rang('LM','#0f766e','SAS Lebrun Mobile','004 459 954','Lyon',('936,00 €','1 facture'),'90,00 €','18/11/2027')
      +rang('MF','#6d28d9','SAS Maison Ferrand','007 788 995','',('1 872,00 €','2 factures'),'','18/11/2027')
      +rang('ME','#be123c','SAS Mobile Express','005 569 900','Montreuil',('1 860,00 €','2 factures'),'','19/11/2027')
      +rang('TM','#4d7c0f','SARL Troc Multimédia','006 679 310','Nantes',('780,00 €','1 facture'),'','18/11/2027'))
    m=sub1(r'(?<=<tbody>).*?(?=</tbody>)',rangs,m)
    m=une(m,'<th>Contact</th>','')
    m=une(m,'Affichage de 1 à 11 sur 11 résultats','Affichage de 1 à 7 sur 7 résultats')
    s=principal(s,m)
    corps=('<fieldset class="champ wcb-groupe"><legend class="champ__libelle">Depuis un dossier</legend>'
      '<p class="champ__aide">Dossiers liés qui n’ont pas encore de fiche dans cet établissement.</p>'
      '<label class="wcb-case"><input type="radio" name="dossier"/><span><b>0388 · Dr A. K.</b><small>SIREN 003 344 553</small><small>5 rue des Lilas, 63000 Clermont-Ferrand</small></span></label></fieldset>'
      '<p class="fenetre__texte">La dénomination, le SIREN et l’adresse viennent du dossier.</p>')
    pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><button class="bouton bouton--principal" type="button">Créer la fiche</button>'
    s=fenetre(s,voile(ic('M19 7.5v3m0 0v3m0-3h3m-3 0h-3m-2.25-4.125a3.375 3.375 0 1 1-6.75 0 3.375 3.375 0 0 1 6.75 0ZM4 19.235v-.11a6.375 6.375 0 0 1 12.75 0v.109A12.318 12.318 0 0 1 10.374 21c-2.331 0-4.512-.645-6.374-1.766Z'),
      'Nouveau client','Cabinet Exemple · Lyon 2e',corps,pied))
    s=style(s,MENU_ENTIER+FICHES_TEL+'.wcb-groupe{border:0;padding:0;margin:0;min-width:0}.wcb-groupe legend{padding:0;margin-bottom:6px}'
      '.wcb-case{display:flex;gap:12px;align-items:flex-start;padding:12px 14px;border:1px solid var(--ln);border-radius:12px;cursor:pointer}'
      '.wcb-case input{width:18px;height:18px;margin:2px 0 0;flex:none}.wcb-case span{display:grid;gap:2px}.wcb-case small{color:var(--tx2);font-size:13px}')
    s=titre(s,'Nouveau client depuis un dossier · PILIQI','PILIQI · fenêtre « Nouveau client » d’un établissement d’un cabinet.')
    s=bande(s,['La fiche client d’un établissement d’un cabinet ne naît que du dossier d’un client lié : un seul choix, « Depuis un dossier », sans saisie ni import (cabinets.md l. 26).',
      'La dénomination, le SIREN et l’adresse sont lus dans l’identité légale du client, jamais saisis (cabinets.md l. 26).',
      'La liste ne montre que les dossiers liés sans fiche ici ; aucun n’est choisi d’avance (cabinets-suite.md l. 22) (décision de Claude, option recommandée).'])
    ecrire(M1+'WC3-nouveau-client-depuis-un-dossier.html',s)

# ------------------------------------------------------------ WC4 : émission refusée, client sans lien
def wc4():
    s=lire('images-module-07-E7.2-fiche-devis-brouillon.html'); s=sans_ajout(s)
    s=menu(s,REF13,'Factures'); s=qui(s,*CLAIRE)
    m=re.search(r'<main class="main" id="main">(.*?)</main>',s,re.S)[1]
    alerte=re.search(r'<svg(?:(?!</svg>).)*</svg>',m[m.index('fi-banner'):],re.S)[0]
    corbeille=ic('m14.74 9-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 0 1-2.244 2.077H8.084a2.25 2.25 0 0 1-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 0 0-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 0 1 3.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 0 0-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 0 0-7.5 0',18)
    def dl(cols,paires):
        return '<dl class="fi-il" style="--cols:%d">'%cols+''.join('<div><dt>%s</dt><dd>%s</dd></div>'%x for x in paires)+'</dl>'
    def sec(t,c): return '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>%s</h3></div></div><div class="sb">%s</div></section>'%(t,c)
    n=('<header class="fi-hd"><div class="tt"><nav aria-label="Fil d’Ariane" class="fi-bc"><button type="button">Factures</button>'
      +re.search(r'<nav aria-label="Fil d’Ariane".*?(<svg(?:(?!</svg>).)*</svg>)',m,re.S)[1]+'<span>Brouillon</span></nav><h1>Facture (brouillon)</h1></div>'
      '<div class="acts"><button class="fi-btn danger" type="button">'+corbeille+'Supprimer</button></div></header><div class="fi-stack">'
      '<div class="alerte alerte--danger" role="alert">'+alerte+'<div class="alerte__texte"><p>Seul un client lié à votre cabinet a une fiche et des factures ici.</p></div></div>'
      +sec('Facture',dl(2,[('Numéro','<span class="ph">Brouillon (pas encore émise)</span>'),('Statut','<span class="fi-badge gray">Brouillon</span>'),
            ('Client','SARL Café Rivoli'),('SIREN','009 663 345'),('Créée le','25/11/2027'),('Créée par','Claire D.')]))
      +sec('Lignes','<div class="pg-tw"><table class="pg-t"><thead><tr><th>Désignation</th><th class="r">Quantité</th><th class="r">PU HT</th><th class="r">Taux TVA</th><th class="r">Total HT</th><th class="r">TVA</th><th class="r">Total TTC</th></tr></thead>'
            '<tbody><tr><td>Honoraires de novembre 2027 · forfait mensuel</td>'
            +''.join('<td class="r" data-l="%s">%s</td>'%x for x in (('Quantité','1'),('PU HT','650,00 €'),('Taux TVA','20 %'),('Total HT','650,00 €'),('TVA','130,00 €'),('Total TTC','780,00 €')))
            +'</tr></tbody></table></div>')
      +sec('Totaux',dl(3,[('Total HT','650,00 €'),('Total TVA','130,00 €'),('Total TTC','<b>780,00 €</b>')]))
      +'</div>')
    s=principal(s,n)
    s=titre(s,'Facture (brouillon) · émission refusée · PILIQI','PILIQI · brouillon d’un client dont le lien a pris fin : émission refusée.')
    s=bande(s,['L’émission d’un brouillon au nom d’un client dont le lien a pris fin est refusée : le brouillon se supprime seulement (equipe-du-cabinet.md l. 72).',
      'Le refus dit toujours la même phrase, sans nommer la société ni son état (cabinets-suite.md l. 22).',
      'Un brouillon n’a pas de numéro (documents-de-vente.md l. 25).'])
    s=style(s,LIGNES_TEL)
    ecrire(M1+'WC4-facture-refusee-client-non-lie.html',s)

for f in (nc3,e43,n261,societe,n211,wc1,wc2,wc3,wc4):
    f()
