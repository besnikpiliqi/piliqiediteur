import re,os,json,glob,html,filecmp
from html.parser import HTMLParser
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
AV=W+'travail/W24a2/avant/'
# (dossier, page, sorte, fond)
LISTE=[('images-module-14','R14.1-journal-achats','principale',None),
('images-module-14','R14.1-journal-encaissements','principale',None),
('images-module-14','R14.1-journal-clotures','principale',None),
('images-module-23','R23.1-ventes-et-achats-encaissements-paiement-en-ligne','principale',None),
('images-module-23','R23.1-ventes-et-achats-clotures-paiement-en-ligne','principale',None),
('images-module-14','R14.1-fenetre-facture-d-achat','fond','R14.1-journal-achats'),
('images-module-14','R14.1-fenetre-facture-d-achat-piece-manquante','fond','R14.1-journal-achats'),
('images-module-14','R14.1-fenetre-rachat','fond','R14.1-journal-achats'),
('images-module-14','R14.1-fenetre-piece-en-question','fond','R14.1-journal-achats'),
('images-module-14','R14.1-fenetre-encaissements','fond','R14.1-journal-encaissements')]
pb=0
EXC_LIENS={('R14.1-journal-encaissements',x) for x in ['TK-LYN-2027-005012','TK-LYN-2027-005013','FAC-LYN-2027-000118','TK-LYN-2027-005021','TK-LYN-2027-005030','TK-LYN-2027-005031','TK-LYN-2027-005044','TK-LYN-2027-005046']}
EXC_DEPART={('images-module-14/R14.1-journal-encaissements.html','TK-LYN-2027-005012')}
PIECES=['TK-LYN-2027-005012','TK-LYN-2027-005013','FAC-LYN-2027-000118','TK-LYN-2027-005021','TK-LYN-2027-005030','TK-LYN-2027-005031','TK-LYN-2027-005044','TK-LYN-2027-005046']
RETIRES={'R14.1-journal-encaissements':PIECES+['Lyon 3e · Guillotière','Ticket au comptoir','Facture réglée'],
 'R14.1-fenetre-encaissements':PIECES+['Lyon 3e · Guillotière','Ticket au comptoir','Facture réglée'],
 'R23.1-ventes-et-achats-encaissements-paiement-en-ligne':PIECES+['FAC-LYN-2027-000121','FAC-LYN-2027-000124','Lyon 3e · Guillotière','Ticket au comptoir','Facture réglée','Facture réglée · PS-3B8C-71D2 · Paiement en ligne (sans vendeur)','Facture réglée · PS-3B8C-71E0 · Paiement en ligne (sans vendeur)']}
def pbl(n,m):
    global pb; pb+=1; print('  PROBLÈME [%s] : %s'%(n,m))
BANDE=r'<aside[^>]*class="annotation".*?</aside>'
def sans(t):
    t=re.sub(BANDE,'',t,flags=re.S)
    t=re.sub(r'<style id="w24a2">.*?</style>','',t,flags=re.S)
    return re.sub(r'<style id="w24a">.*?</style>','',t,flags=re.S)
def texte(t):
    t=re.sub(BANDE,'',t,flags=re.S)
    t=re.sub(r'<(style|script)\b.*?</\1>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t)
    return html.unescape(t)
def nombres(t):
    return set(re.findall(r'\d[\d\u202f\u00a0 ,./:\-]*\d|\d',t))
def nosp(s): return re.sub(r'[\s\u202f\u00a0]+','',s)
def citations(b):
    return set(re.findall(r'([\w\-]+\.md) l\. (\d+)',b))
def lis(b):
    return re.findall(r'<li>(.*?)</li>',b,flags=re.S)
class Elt(HTMLParser):
    def __init__(s,t):
        super().__init__(convert_charrefs=False); s.t=t; s.start=None; s.depth=0; s.end=None
        s.off=[0]
        for l in t.split('\n'): s.off.append(s.off[-1]+len(l)+1)
    def pos(s):
        l,c=s.getpos(); return s.off[l-1]+c
    def handle_starttag(s,tag,attrs):
        if s.end is not None: return
        cl=dict(attrs).get('class') or ''
        if s.start is None and 'voile' in cl.split():
            s.start=s.pos(); s.depth=1; s.tag=tag; return
        if s.start is not None and tag==s.tag: s.depth+=1
    def handle_endtag(s,tag):
        if s.start is not None and s.end is None and tag==s.tag:
            s.depth-=1
            if s.depth==0:
                s.end=s.pos()+len('</%s>'%tag)
def voile(t):
    p=Elt(t); p.feed(t)
    return None if p.start is None else t[p.start:p.end]
LIENS=[]
for f in glob.glob(W+'lots/*liens*.json'):
    try: d=json.load(open(f,encoding='utf-8'))
    except Exception: continue
    if isinstance(d,dict): d=d.get('liens',[])
    for x in d:
        if isinstance(x,dict) and 'page' in x and 'libelle' in x: LIENS.append((x['page'],x['libelle']))
DEPARTS=[]
for f in glob.glob(W+'lots/W*.json'):
    if 'liens' in f: continue
    try: d=json.load(open(f,encoding='utf-8'))
    except Exception: continue
    if isinstance(d,dict):
        for e in d.get('ecrans',[]):
            dp=e.get('depart') or {}
            if dp.get('chemin') and dp.get('libelle'): DEPARTS.append((dp['chemin'],dp['libelle']))
for dos,n,sorte,fond in LISTE:
    print(n,sorte)
    a=open(AV+dos+'/'+n+'.html',encoding='utf-8').read(); b=open(EC+dos+'/'+n+'.html',encoding='utf-8').read()
    ta=re.search(r'<title>(.*?)</title>',a).group(1); tb=re.search(r'<title>(.*?)</title>',b).group(1)
    if ta!=tb: pbl(n,'titre différent')
    sa,sb=sans(a),sans(b)
    k='<div class="bar14">'
    ia,ib=sa.index(k),sb.index(k)
    if sa[:ia]!=sb[:ib]: pbl(n,'HTML avant le choix de l’exercice différent')
    if sorte=='principale':
        m='class="mois14"'
        ja=sa.index('</div>',sa.index(m)); jb=sb.index('</div>',sb.index(m))
        if sa[ia:ja]!=sb[ib:jb]: pbl(n,'choix de l’exercice et mois différents')
    else:
        va=voile(a); vb=voile(b)
        if va is None or va!=vb: pbl(n,'fenêtre changée ou absente')
        ea=sa.index('</main>'); eb=sb.index('</main>')
        if sa[ea:]!=sb[eb:]: pbl(n,'HTML après le fond différent')
        # le fond est la vue de la page refaite
        bb=open(EC+dos+'/'+fond+'.html',encoding='utf-8').read()
        if sb[ib:eb]!=sans(bb)[sans(bb).index(k):sans(bb).index('</main>')]: pbl(n,'le fond n’est pas la vue de '+fond)
    # bande
    ba=re.search(BANDE,a,re.S).group(0); bb_=re.search(BANDE,b,re.S).group(0)
    la,lb=lis(ba),lis(bb_)
    if not lb or not lb[0].startswith('<b>Corrigé le 21/12/2026</b>'): pbl(n,'première ligne de la bande')
    if len(lb)!=len(la)+1: pbl(n,'la bande doit avoir une ligne de plus (%d → %d)'%(len(la),len(lb)))
    for c in sorted(citations(' '.join(la))-citations(' '.join(lb))): pbl(n,'règle citée perdue '+str(c))
    attendu_p='<li><b>Corrigé le 21/12/2026</b> · colonnes de l’écran d’origine ajoutées (' 
    attendu_f='<li><b>Corrigé le 21/12/2026</b> · le fond reprend le journal refait avec les colonnes de l’écran d’origine ; la fenêtre ne change pas (cabinet-hors-des-etablissements.md l. 23).</li>'
    if sorte=='fond' and '<li>'+lb[0]+'</li>'!=attendu_f: pbl(n,'ligne de bande du fond')
    if sorte=='principale' and not ('<li>'+lb[0]+'</li>').startswith(attendu_p): pbl(n,'ligne de bande de la page')
    # nombres
    ta_=texte(a)
    for x in sorted(RETIRES.get(n,[]),key=len,reverse=True): ta_=ta_.replace(x,' ')
    na=nombres(ta_); tb_=nosp(texte(b))
    for x in sorted(na):
        if nosp(x) not in tb_: pbl(n,'nombre perdu '+repr(x))
    # marques de travail
    corps=re.sub(BANDE,'',b,flags=re.S); corps=re.sub(r'<style.*?</style>','',corps,flags=re.S)
    if re.search(r'class="[^"]*\b(ajout[\w-]*|correction[\w-]*|marque[\w-]*|p23-ajl)\b',corps) or 'data-etiquette' in corps or 'outline:2px dashed' in corps: pbl(n,'marque de travail à l’écran')
    if re.search(r'magasin',texte(b),re.I) or re.search(r'magasin',corps,re.I): pbl(n,'« magasin »')
    # liens
    for p,l in LIENS:
        if (p,l) in EXC_LIENS: continue
        if p==n and l not in b and html.escape(l) not in b: pbl(n,'libellé de lien absent '+l)
    for ch,l in DEPARTS:
        if (ch,l) in EXC_DEPART: continue
        if ch.endswith('/'+n+'.html') and l not in b and html.escape(l) not in b: pbl(n,'libellé de départ absent '+l)
    # images
    pg=os.path.getmtime(EC+dos+'/'+n+'.html')
    for v in ['clair','sombre']:
        for w in ['1280','390']:
            f=EC+dos+f'/{n}-{v}-{w}.webp'
            if not os.path.exists(f) or os.path.getmtime(f)<pg: pbl(n,'image absente ou plus ancienne : '+os.path.basename(f))
    # contrôles propres à chaque vue
    tm=re.search(r'<table class="cpt-t fiches" data-journal="[^"]*">.*?</table>',b,re.S)
    if sorte=='principale':
        if b.count('<section class="cpt-card"')!=1: pbl(n,'une seule carte attendue')
        if 'Avoirs<span class="n">' in b: pbl(n,'onglet Avoirs')
    if not tm: pbl(n,'tableau absent'); continue
    tab=tm.group(0)
    heads=re.findall(r'<th[^>]*>([^<]*)</th>',tab)
    rows=[{m.group(2):re.sub(r'<[^>]+>','',m.group(3)) for m in re.finditer(r'<td([^>]*)data-l="([^"]*)">(.*?)</td>',tr,re.S)} for tr in re.findall(r'<tr>(.*?)</tr>',re.search(r'<tbody>(.*?)</tbody>',tab,re.S).group(1),re.S)]
    rawrows=[tr for tr in re.findall(r'<tr>(.*?)</tr>',re.search(r'<tbody>(.*?)</tbody>',tab,re.S).group(1),re.S)]
    tf=re.search(r'<tfoot>(.*?)</tfoot>',tab,re.S).group(1)
    if 'class="cpt-tw defile"' not in b: pbl(n,'le tableau ne défile pas dans sa carte')
    nbcols=len(heads)
    for tr in re.findall(r'<tr>(.*?)</tr>',tab,re.S):
        k=0
        for m in re.finditer(r'<t[dh]([^>]*)>',tr):
            c=re.search(r'colspan="(\d+)"',m.group(1)); k+=int(c.group(1)) if c else 1
        if k!=nbcols: pbl(n,'une ligne n’a pas %d colonnes'%nbcols)
    def M(x):
        x=x.replace('−','-').replace('- ','-'); x=re.sub(r'[^\d,\-]','',x).replace(',','.')
        return round(float(x)*100)
    if n=='R14.1-journal-achats' or n.startswith('R14.1-fenetre-') and fond=='R14.1-journal-achats':
        if heads!=['Date','Pièce','Journal','Libellé','Nom sur la pièce','N° du fournisseur','HT','TVA','TTC','Pièce jointe']: pbl(n,'en-têtes des achats '+str(heads))
        fen={}
        for f in ['R14.1-fenetre-facture-d-achat','R14.1-fenetre-facture-d-achat-piece-manquante','R14.1-fenetre-rachat','R14.1-fenetre-piece-en-question']:
            fw=open(EC+'images-module-14/'+f+'.html',encoding='utf-8').read()
            v=voile(fw); fen[f]=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',v)))
        for d,raw in zip(rows,rawrows):
            num=d['Pièce'].split('Nantes')[0].strip()
            pj=d['Pièce jointe'].strip(); nf=d['N° du fournisseur'].strip()
            if 'manquant' in d['Libellé'] and pj!='Manquante': pbl(n,'pastille « manquant » sans Manquante : '+num)
            if num.startswith(('RB-','DV-')) and nf!='—': pbl(n,'un rachat ou un dépôt-vente a un numéro de fournisseur : '+num)
            if num in('F-2027-0988','F-2027-1011','AV-2027-0044') and (nf=='—' or not nf): pbl(n,'numéro du fournisseur absent : '+num)
            if num=='F-2027-0988':
                w=fen['R14.1-fenetre-facture-d-achat']
                if 'Facture électronique' not in w or pj!='Électronique': pbl(n,'pièce jointe de F-2027-0988 différente de sa fenêtre')
                if 'N° du fournisseur '+nf not in w: pbl(n,'numéro du fournisseur de F-2027-0988 différent de sa fenêtre')
            if num=='F-2027-1011':
                w=fen['R14.1-fenetre-facture-d-achat-piece-manquante']
                if 'Pièce jointe manquante' not in w or pj!='Manquante': pbl(n,'pièce jointe de F-2027-1011 différente de sa fenêtre')
                if 'N° du fournisseur '+nf not in w: pbl(n,'numéro du fournisseur de F-2027-1011 différent de sa fenêtre')
            if pj not in('Électronique','Jointe','Manquante'): pbl(n,'état de pièce jointe inconnu '+pj)
            if ('cpt-pj manque' in raw)!=(pj=='Manquante'): pbl(n,'couleur de la pièce jointe : '+num)
        if len(rows)!=8: pbl(n,'8 lignes attendues')
    if n.endswith('encaissements') or n.endswith('encaissements-paiement-en-ligne'):
        if heads!=['Date','Journal','Mode de paiement','Paiements','Contre-passations','Montant','']: pbl(n,'en-têtes des encaissements '+str(heads))
        cle=set()
        for d in rows:
            k=(d['Date'],d['Mode de paiement'])
            if k in cle: pbl(n,'deux lignes pour une même journée et un même mode '+str(k))
            cle.add(k)
            if d['Détail'].strip()!='Voir': pbl(n,'lien « Voir » absent')
        cb=[d for d in rows if d['Date']=='01/11/2027' and d['Mode de paiement']=='Carte bancaire']
        wf=open(EC+'images-module-14/R14.1-fenetre-encaissements.html',encoding='utf-8').read()
        wt=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',voile(wf))))
        if len(cb)!=1 or cb[0]['Paiements']!='1' or nosp(cb[0]['Montant'])!=nosp('249,00 €') or cb[0]['Contre-passations']!='0': pbl(n,'ligne Carte bancaire du 01/11/2027 fausse')
        elif '1 paiement' not in wt or '249,00 €' not in wt or 'Carte bancaire du 01/11/2027' not in wt: pbl(n,'la fenêtre ne dit pas la ligne Carte bancaire du 01/11/2027')
        sp=sum(int(d['Paiements']) for d in rows); sc=sum(int(d['Contre-passations']) for d in rows)
        tt=re.sub(r'<[^>]+>','|',tf)
        mt=re.search(r'data-l="Contre-passations"><b>(\d+)</b>',tf).group(1)
        mp=re.search(r'data-l="Paiements"><b>(\d+)</b>',tf).group(1)
        enc=int(re.search(r'(\d+) encaissements',tf).group(1))
        if int(mp)+int(mt)!=enc: pbl(n,'total : paiements + contre-passations ≠ encaissements')
        if 'paiement-en-ligne' in n:
            if (enc,mt)!=(161,'1') or 'Total</b> · 161 encaissements' not in tf or nosp('47 035,10 €') not in nosp(tf): pbl(n,'total R23.1')
            if not any(d['Contre-passations']=='1' and d['Montant'].replace(' ','').startswith('−380') or d['Contre-passations']=='1' and nosp(d['Montant'])==nosp('− 380,00 €') for d in rows): pbl(n,'la contre-passation du 07/11 manque')
        else:
            if enc!=158 or mt!='0' or nosp('46 820,10 €') not in nosp(tf): pbl(n,'total R14.1')
            if sc!=0: pbl(n,'contre-passation sur une page qui n’en a pas')
    if 'clotures' in n:
        pel='paiement-en-ligne' in n
        att=['Date','Pièce','Établissement','Journal','Tickets','Ventes nettes TTC','Espèces','Carte bancaire']+(['Paiement en ligne'] if pel else [])+['Encaissé','Clôture']
        if heads!=att: pbl(n,'en-têtes des clôtures '+str(heads))
        modes=['Espèces','Carte bancaire']+(['Paiement en ligne'] if pel else [])
        for d in rows:
            e=sum(M(d[m]) for m in modes)
            if e!=M(d['Encaissé']): pbl(n,'Encaissé ≠ somme des modes '+d['Pièce'])
            if e!=M(d['Ventes nettes TTC']): pbl(n,'Ventes nettes TTC ≠ Encaissé '+d['Pièce'])
            if not (d['Clôture'].startswith('Clôturée par ') or d['Clôture']=='Automatique, à minuit'): pbl(n,'colonne Clôture '+d['Clôture'])
        nong=int(re.search(r'<span class="n">(\d+)</span></button>',re.search(r'class="on"[^>]*>.*?</button>',b[b.index('class="cx-seg cpt-j"'):],re.S).group(0)).group(1))
        if nong!=len(rows) or ('Total</b> · %d clôtures'%len(rows)) not in tf: pbl(n,'total des clôtures ≠ onglet')
        for c in ['Ventes nettes TTC']+modes+['Encaissé']:
            tv=re.search(r'data-l="%s"><b>([^<]*)</b>'%c,tf).group(1)
            if M(tv)!=sum(M(d[c]) for d in rows): pbl(n,'somme fausse '+c)
        if not pel: a14=[d['Encaissé'] for d in rows]
    # fenêtres : le fond est la vue de sa page, et la fenêtre est celle de avant
print('FIN :',pb,'problème' + ('s' if pb>1 else ''))
