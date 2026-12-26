import re,os,json,glob,html,filecmp
from html.parser import HTMLParser
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
AV=W+'travail/W24a/avant/'
# (dossier, page, sorte, fond)
LISTE=[('images-module-14','R14.1-journal-achats','principale',None),
('images-module-14','R14.1-journal-encaissements','principale',None),
('images-module-14','R14.1-journal-clotures','principale',None),
('images-module-23','R23.1-ventes-et-achats-encaissements-paiement-en-ligne','principale',None),
('images-module-23','R23.1-ventes-et-achats-clotures-paiement-en-ligne','principale',None),
('images-module-14','R14.1-case-close','principale',None),
('images-module-14','R14.1-huit-cases-fermees','principale',None),
('images-module-14','R14.1-cabinet-non-verifie','principale',None),
('images-module-14','R14.1-societe-suspendue','principale',None),
('images-module-14','R14.1-fenetre-facture-d-achat','fond','R14.1-journal-achats'),
('images-module-14','R14.1-fenetre-facture-d-achat-piece-manquante','fond','R14.1-journal-achats'),
('images-module-14','R14.1-fenetre-rachat','fond','R14.1-journal-achats'),
('images-module-14','R14.1-fenetre-piece-en-question','fond','R14.1-journal-achats'),
('images-module-14','R14.1-fenetre-encaissements','fond','R14.1-journal-encaissements')]
pb=0
def pbl(n,m):
    global pb; pb+=1; print('  PROBLÈME [%s] : %s'%(n,m))
BANDE=r'<aside[^>]*class="annotation".*?</aside>'
def sans(t):
    t=re.sub(BANDE,'',t,flags=re.S)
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
    if sorte=='fond':
        nom=[x for x in re.findall(r'R\d+\.\d+-[\w\-]+',lb[0])]
        if nom!=[fond]: pbl(n,'la ligne de fond doit nommer seulement '+fond+' : '+str(nom))
    # nombres
    na=nombres(texte(a)); tb_=nosp(texte(b))
    for x in sorted(na):
        if nosp(x) not in tb_: pbl(n,'nombre perdu '+repr(x))
    # marques de travail
    corps=re.sub(BANDE,'',b,flags=re.S); corps=re.sub(r'<style.*?</style>','',corps,flags=re.S)
    if re.search(r'class="[^"]*\b(ajout[\w-]*|correction[\w-]*|marque[\w-]*|p23-ajl)\b',corps) or 'data-etiquette' in corps or 'outline:2px dashed' in corps: pbl(n,'marque de travail à l’écran')
    if re.search(r'magasin',texte(b),re.I) or re.search(r'magasin',corps,re.I): pbl(n,'« magasin »')
    # liens
    for p,l in LIENS:
        if p==n and l not in b and html.escape(l) not in b: pbl(n,'libellé de lien absent '+l)
    for ch,l in DEPARTS:
        if ch.endswith('/'+n+'.html') and l not in b and html.escape(l) not in b: pbl(n,'libellé de départ absent '+l)
    # images
    pg=os.path.getmtime(EC+dos+'/'+n+'.html')
    for v in ['clair','sombre']:
        for w in ['1280','390']:
            f=EC+dos+f'/{n}-{v}-{w}.webp'
            if not os.path.exists(f) or os.path.getmtime(f)<pg: pbl(n,'image absente ou plus ancienne : '+os.path.basename(f))
    # contrôles propres à chaque vue
    if sorte=='principale' and 'ferme' not in n and 'non-verifie' not in n and 'huit' not in n:
        if b.count('<section class="cpt-card"')!=1: pbl(n,'une seule carte attendue')
        if 'Avoirs<span class="n">' in b: pbl(n,'onglet Avoirs')
    if n in ('R14.1-case-close','R14.1-huit-cases-fermees','R14.1-cabinet-non-verifie'):
        if b.count('class="ferme"')!=(2 if n=='R14.1-case-close' else 4): pbl(n,'onglets grisés')
        if 'Exporter' in texte(b).split('Corrigé')[-1] and False: pass
    if 'overflow-x:auto' not in sb and '.cpt-tw{overflow-x:auto' not in sb and sorte=='principale' and 'ferme' not in n and 'huit' not in n and 'non-verifie' not in n:
        pass
print('FIN :',pb,'problème' + ('s' if pb>1 else ''))
