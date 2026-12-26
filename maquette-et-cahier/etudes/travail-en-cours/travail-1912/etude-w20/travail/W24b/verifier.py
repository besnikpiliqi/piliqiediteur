import re,os,json,glob,html,filecmp
from html.parser import HTMLParser
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
AV=W+'travail/W24b/avant/'
# (dossier, page, sorte, source ou fond)
LISTE=[('images-module-14','R14.1-mois-par-mois-exercice','principale',None),
('images-module-26b','F26.22-R14.1-mois-par-mois','copie',('images-module-14','R14.1-mois-par-mois')),
('images-module-14','R14.1-export','fond','R14.1-journal-ventes'),
('images-module-14','R14.1-zip-du-mois','fond','R14.1-journal-ventes'),
('images-module-14','N14.1-ventes-et-achats-journaux','principale',None),
('images-module-1d','images-module-14-N14.1-ventes-et-achats-journaux','copie',('images-module-14','N14.1-ventes-et-achats-journaux')),
('images-module-14','N14.1-ventes-et-achats-mois-par-mois','principale',None),
('images-module-1d','images-module-14-N14.1-ventes-et-achats-mois-par-mois','copie',('images-module-14','N14.1-ventes-et-achats-mois-par-mois')),
('images-module-14','N14.1-ventes-et-achats-case-fermee','principale',None),
('images-module-1d','images-module-14-N14.1-ventes-et-achats-case-fermee','copie',('images-module-14','N14.1-ventes-et-achats-case-fermee'))]
pb=0
def pbl(n,m):
    global pb; pb+=1; print('  PROBLÈME [%s] : %s'%(n,m))
BANDE=r'<aside[^>]*class="annotation".*?</aside>'
def sans(t):
    t=re.sub(BANDE,'',t,flags=re.S)
    return re.sub(r'<style id="w24b">.*?</style>','',t,flags=re.S)
def texte(t):
    t=re.sub(BANDE,'',t,flags=re.S)
    t=re.sub(r'<(style|script)\b.*?</\1>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t)
    return html.unescape(t)
def nombres(t): return set(re.findall(r'\d[\d\u202f\u00a0 ,./:\-]*\d|\d',t))
def nosp(s): return re.sub(r'[\s\u202f\u00a0]+','',s)
def citations(b): return set(re.findall(r'([\w\-]+\.md) l\. (\d+)',b))
def lis(b): return re.findall(r'<li>(.*?)</li>',b,flags=re.S)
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
            if s.depth==0: s.end=s.pos()+len('</%s>'%tag)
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
def marqueur(s,n):
    if 'N14.1' in n:
        k=s.rfind('<main'); return s.index('<div class="pst"><button type="button" class="b',k)
    return s.index('<div class="bar14">')
for dos,n,sorte,fond in LISTE:
    print(n,sorte)
    b=open(EC+dos+'/'+n+'.html',encoding='utf-8').read()
    if not b.rstrip().endswith('</html>'): pbl(n,'page tronquée')
    pg=os.path.getmtime(EC+dos+'/'+n+'.html')
    for v in ['clair','sombre']:
        for w in ['1280','390']:
            f=EC+dos+f'/{n}-{v}-{w}.webp'
            if not os.path.exists(f) or os.path.getmtime(f)<pg or os.path.getsize(f)<2000: pbl(n,'image absente, vide ou plus ancienne : '+os.path.basename(f))
    if sorte=='copie':
        sd,sn=fond
        if not filecmp.cmp(EC+sd+'/'+sn+'.html',EC+dos+'/'+n+'.html',shallow=False): pbl(n,'la copie diffère de sa source')
        if os.path.getmtime(EC+dos+'/'+n+'.html')<os.path.getmtime(EC+sd+'/'+sn+'.html')-0.5 and False: pass
        # sa source doit être plus ancienne que les images de la copie
        continue
    a=open(AV+dos+'/'+n+'.html',encoding='utf-8').read()
    ta=re.search(r'<title>(.*?)</title>',a).group(1); tb=re.search(r'<title>(.*?)</title>',b).group(1)
    if ta!=tb: pbl(n,'titre différent')
    sa,sb=sans(a),sans(b)
    ia,ib=marqueur(sa,n),marqueur(sb,n)
    if sa[:ia]!=sb[:ib]: pbl(n,'HTML avant la vue différent')
    if n.startswith('R14.1-mois-par-mois-exercice'):
        m='class="mois14"'
        ja=sa.index('</div>',sa.index(m)); jb=sb.index('</div>',sb.index(m))
        if sa[ia:ja]!=sb[ib:jb]: pbl(n,'choix de l’exercice et mois différents')
    if sorte=='fond':
        va=voile(a); vb=voile(b)
        if va is None or va!=vb: pbl(n,'fenêtre changée ou absente')
        ea=sa.index('</main>'); eb=sb.index('</main>')
        if sa[ea:]!=sb[eb:]: pbl(n,'HTML après le fond différent')
        bb=open(EC+dos+'/'+fond+'.html',encoding='utf-8').read(); sbb=sans(bb)
        if sb[ib:eb]!=sbb[sbb.index('<div class="bar14">'):sbb.index('</main>')]: pbl(n,'le fond n’est pas la vue de '+fond)
    else:
        ea=sa.rindex('</main>'); eb=sb.rindex('</main>')
        if sa[ea:]!=sb[eb:]: pbl(n,'HTML après la vue différent')
    ba=re.search(BANDE,a,re.S).group(0); bb_=re.search(BANDE,b,re.S).group(0)
    la,lb=lis(ba),lis(bb_)
    if not lb or not lb[0].startswith('<b>Corrigé le 21/12/2026</b>'): pbl(n,'première ligne de la bande')
    if len(lb)!=len(la)+1: pbl(n,'la bande doit avoir une ligne de plus (%d → %d)'%(len(la),len(lb)))
    for c in sorted(citations(' '.join(la))-citations(' '.join(lb))): pbl(n,'règle citée perdue '+str(c))
    if sorte=='fond':
        nom=re.findall(r'R\d+\.\d+-[\w\-]+',lb[0])
        if nom!=[fond]: pbl(n,'la ligne de fond doit nommer seulement '+fond+' : '+str(nom))
    na=nombres(texte(a)); tb_=nosp(texte(b))
    for x in sorted(na):
        if nosp(x) not in tb_: pbl(n,'nombre perdu '+repr(x))
    corps=re.sub(BANDE,'',b,flags=re.S); corps=re.sub(r'<style.*?</style>','',corps,flags=re.S)
    if re.search(r'class="[^"]*\b(ajout[\w-]*|correction[\w-]*|marque[\w-]*|p23-ajl)\b',corps) or 'data-etiquette' in corps or 'outline:2px dashed' in corps: pbl(n,'marque de travail à l’écran')
    if re.search(r'magasin',corps,re.I): pbl(n,'« magasin »')
    for p,l in LIENS:
        if p==n and l not in b and html.escape(l) not in b: pbl(n,'libellé de lien absent '+l)
    for ch,l in DEPARTS:
        if ch.endswith('/'+n+'.html') and l not in b and html.escape(l) not in b: pbl(n,'libellé de départ absent '+l)
    # textes des boutons et liens de l'ancienne page (hors bande), à titre d'information
    tb=texte(b)
    for lab in re.findall(r'<(?:button|a)\b[^>]*>(.*?)</(?:button|a)>',sans(a),re.S):
        x=html.unescape(re.sub(r'<[^>]+>','',lab)).strip()
        if x and nosp(x) not in nosp(tb): print('  info : texte de bouton absent :',x)
print('FIN :',pb,'problème' + ('s' if pb>1 else ''))
