import re,os,sys,json,html as H
R='/tmp/claude-0/s/776445562285/scratchpad/'
EC=R+'maquette/maquette-et-cahier/en-cours/'
W=R+'etude-w20/'
LOT='W20c'
LF=W+'lots/W20c-liens.json'
def lire(p):
    if not p.startswith('/'): p=EC+p
    return open(p,encoding='utf-8').read()
def court(s):
    s=re.sub(r'data:[a-z/+\-0-9]+;base64,[A-Za-z0-9+/=]+','data:…',s)
    s=re.sub(r'<svg.*?</svg>','<svg/>',s,flags=re.S)
    return s
def voir(s,needle,av=300,ap=1500,n=1):
    s=court(s); k=-1
    for _ in range(n): k=s.index(needle,k+1)
    print(s[max(0,k-av):k+ap])
def une(s,old,new):
    assert s.count(old)==1,(s.count(old),old[:100])
    return s.replace(old,new)
ASIDE=re.compile(r'<aside[^>]*class="annotation".*?</aside>',re.S)
MAUV={'ajout','ajout-col','ajout-ligne','correction','correction--ligne','correction--bloc','correction--suite'}
def nettoie(s):
    m=ASIDE.search(s); assert m
    a=m.group(0); hors=s.replace(a,'\0ASIDE\0',1)
    def cl(mm):
        toks=[t for t in mm.group(1).split() if t not in MAUV]
        return 'class="%s"'%' '.join(toks) if toks else ''
    hors=re.sub(r'class="([^"]*)"',cl,hors)
    hors=re.sub(r' data-etiquette="[^"]*"','',hors)
    hors=re.sub(r'<(\w+) >',r'<\1>',hors)
    hors=re.sub(r'<(\w+)  +',r'<\1 ',hors)
    return hors.replace('\0ASIDE\0',a,1)
def titre(s,t):
    i=s.index('</head>')
    h=re.sub(r'<title>.*?</title>','<title>%s · PILIQI</title>'%H.escape(t,quote=False),s[:i],count=1,flags=re.S)
    h=re.sub(r'<meta content="[^"]*" name="description"\s*/?>','<meta content="PILIQI · écran « %s »." name="description"/>'%H.escape(t),h,count=1)
    return h+s[i:]
def bande(s,lis):
    m=ASIDE.search(s); assert m
    a=m.group(0)
    k=a.index('<ul'); 
    a2=a[:k]+'<ul class="annotation__liste">'+''.join('<li>%s</li>'%x for x in lis)+'</ul></aside>'
    a2=re.sub(r'<aside[^>]*>','<aside class="annotation" aria-label="Annotation de maquette">',a2,count=1)
    return s.replace(a,a2,1)
def nouveau(titre,txt,regle): return '<b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).'%(titre,txt,regle)
def ajout(txt): return '<b>Ajout</b> · '+txt
CSSM='.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}'
CSSN='.marque--nouveau{color:var(--m1-accent-texte)}'
def css(s,c):
    k=s.rfind('</style>'); assert k>0
    return s[:k]+c+s[k:]
def marques(s):
    if not re.search(r'\.marque\{',s): s=css(s,CSSM)
    if not re.search(r'\.marque--nouveau\{',s): s=css(s,CSSN)
    return s
def base(chemin,t):
    s=lire(chemin)
    s=titre(s,t); s=nettoie(s); s=marques(s)
    return s
def ecrire(dossier,nom,s):
    p=EC+dossier+'/'+nom+'.html'
    open(p,'w',encoding='utf-8').write(s); return p
def main_de(s):
    a=s.index('<main'); b=s.index('</main>')+7
    return s[a:b]
def remplace_main(s,neuf):
    a=s.index('<main'); b=s.index('</main>')+7
    return s[:a]+neuf+s[b:]
def sans_pop(s):
    """retire le menu du compte ouvert (div#pop) qui suit </main></div>"""
    m=re.search(r'<div class="pop[^"]*" id="pop".*?</div></div></div>(?=</div></body>|</body>)',s,flags=re.S)
    return m
def menu_on(s,libelle):
    m=re.search(r'<nav[^>]*class="side"[^>]*>.*?</nav>',s,flags=re.S)
    nav=m.group(0)
    n2=nav.replace('<button class="ni on"','<button class="ni"').replace(' aria-current="page"','')
    cible='<span class="nl">%s</span>'%libelle
    assert n2.count(cible)==1,(libelle,n2.count(cible))
    k=n2.find(cible); b=n2.rfind('<button class="ni',0,k)
    n2=n2[:b]+n2[b:].replace('<button class="ni"','<button class="ni on"',1)
    return s[:m.start()]+n2+s[m.end():]
def liens(page,*lst):
    try: d=json.load(open(LF))
    except Exception: d=[]
    d=[x for x in d if x['page']!=page]
    for lib,cible in lst: d.append({'page':page,'libelle':lib,'cible':cible})
    json.dump(d,open(LF,'w'),ensure_ascii=False,indent=1)
CAP='cd '+EC+' && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-'+LOT+' '

def bloc(s,debut):
    """renvoie (i,j) : le <div …> qui commence à debut (index) et sa fin, par comptage de <div et </div>"""
    assert s.startswith('<div',debut)
    n=0
    for m in re.finditer(r'<div[\s>]|</div>',s[debut:]):
        n+= 1 if m.group(0).startswith('<div') else -1
        if n==0: return debut, debut+m.end()
    raise ValueError('bloc non fermé')
def retire_pop(s):
    i=s.find('<div class="pop')
    k=s.find('id="pop"')
    if k<0: return s
    i=s.rfind('<div',0,k)
    a,b=bloc(s,i)
    return s[:a]+s[b:]
def retire_voile(s):
    k=s.find('class="ov"')
    if k<0: return s
    i=s.rfind('<div',0,k); a,b=bloc(s,i); return s[:a]+s[b:]

def svg(d,w=20):
    return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'%(w,w,d)
ICO_OK='m4.5 12.75 6 6 9-13.5'
CSS_OK='.alerte--ok{background:var(--m1-ok-fond);color:var(--m1-ok-texte)}'
def ok_alerte(txt,ico=True):
    return '<div class="alerte alerte--ok" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>'%(svg(ICO_OK) if ico else '',txt)

FIX_CONTRASTE=('/*w20c-fixc*/'
 '.fi-btn{background:var(--m1-bouton,var(--p700))}.fi-btn:hover{background:var(--m1-bouton-survol,var(--p800,var(--p700)))}'
 '.fi-btn.gray{background:var(--sf)}.fi-btn.gray:hover{background:var(--g50)}.fi-btn.danger{background:var(--da700)}'
 '.fi-badge.primary{color:var(--p700)}.fi-badge.danger{color:var(--da700)}'
 ':root[data-theme="dark"] .fi-badge.primary{color:var(--p400)}:root[data-theme="dark"] .fi-badge.danger{color:var(--da400)}'
 '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .fi-badge.primary{color:var(--p400)}:root:not([data-theme="light"]) .fi-badge.danger{color:var(--da400)}}'
 '.fi-lk{color:var(--p700)}.fi-lk.danger{color:var(--da700)}.fi-badge.success{color:var(--ok800,var(--ok700,#047857))}.fi-badge.warning{color:var(--wa800)}.fi-badge.info{color:var(--in700)}'
 ':root[data-theme="dark"] .fi-lk{color:var(--p400)}:root[data-theme="dark"] .fi-badge.success{color:var(--ok400,#34D399)}:root[data-theme="dark"] .fi-badge.warning{color:var(--wa400)}:root[data-theme="dark"] .fi-badge.info{color:var(--in400)}'
 '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .fi-lk{color:var(--p400)}:root:not([data-theme="light"]) .fi-badge.success{color:var(--ok400,#34D399)}:root:not([data-theme="light"]) .fi-badge.warning{color:var(--wa400)}:root:not([data-theme="light"]) .fi-badge.info{color:var(--in400)}}')
def fixc(s):
    return css(s,FIX_CONTRASTE) if 'w20c-fixc' not in s else s

def nav_items(s):
    m=re.search(r'<nav[^>]*class="side"[^>]*>.*?</nav>',s,flags=re.S); nav=m.group(0)
    out=[]; grp=''
    for t in re.finditer(r'<div class="ng">(.*?)</div>|<button class="(ni[^"]*)"[^>]*>(.*?)</button>',nav,flags=re.S):
        if t.group(1) is not None: grp=re.sub('<[^>]+>','',t.group(1)).strip(); continue
        cls=t.group(2)
        if 'ni--version' in cls: continue
        l=re.search(r'<span class="nl">(.*?)</span>',t.group(3),flags=re.S)
        if not l: continue
        out.append((grp,re.sub('<[^>]+>','',l.group(1)).strip()))
    return out
def ctx_nom(s):
    m=re.search(r'<button class="fi-ten".*?<b>(.*?)</b>',s,flags=re.S)
    return re.sub('<[^>]+>','',m.group(1)).strip() if m else ''
CSS_PAL='.palres .pr small{color:var(--tx2)}.nd{color:var(--tx2)}'
def palette_html(items):
    b=''.join('<button class="pr%s" data-a="palrun"><b>%s</b><small>%s</small></button>'%(' on' if i==0 else '',H.escape(n,quote=False),H.escape(sm,quote=False)) for i,(n,sm) in enumerate(items))
    return ('<div class="ov" data-a="mclose-bg"><div aria-label="Rechercher, aller à…" aria-modal="true" class="mod pal" role="dialog"><div class="mh"><h2>Rechercher, aller à…</h2>'
     '<button aria-label="Fermer" class="ib" data-a="mclose"><svg aria-hidden="true" class="i" height="18" viewbox="0 0 24 24" width="18"><path d="m6 6 12 12M18 6 6 18"></path></svg></button></div>'
     '<div class="mb"><input autocomplete="off" autofocus="" class="in big" data-i="pal" id="palq" placeholder="Un écran…" value=""/><div class="palres" id="palres">'+b+'</div></div></div></div>')
def pose_ov(s,ov):
    """ajoute l'overlay à la fin de #app (avant </div></body>)"""
    k=s.rindex('</div></body>')
    return s[:k]+ov+s[k:]

_IDX=None
def idx():
    global _IDX
    if _IDX is None: _IDX=json.load(open(W+'travail/W20c/titres.json'))
    return _IDX
def trouve(nom,prefer=(),exclut=('08/',)):
    """cherche une page existante dont le <title> est exactement nom ; renvoie 'partie:page' ou None"""
    c=[]
    for f,t in idx().items():
        t=t.replace(' · PILIQI','').strip()
        if t==nom:
            d,p=f.split('/'); part=d.replace('images-module-',''); p=p[:-5]
            c.append((part,p))
    if not c: return None
    def sc(x):
        part,p=x
        sco=0
        for i,pr in enumerate(prefer):
            if p.startswith(pr) or (part+':'+p).startswith(pr): sco-=100-i
        if any((part+'/').startswith(e) for e in exclut): sco+=50
        if 'telephone' in p or 'vide' in p or 'refus' in p: sco+=20
        return (sco,len(p))
    c.sort(key=sc)
    return c[0][0]+':'+c[0][1]

def nav_retire(s,libelles,groupes=()):
    m=re.search(r'<nav[^>]*class="side"[^>]*>.*?</nav>',s,flags=re.S); nav=m.group(0)
    for l in libelles:
        pat=re.compile(r'<button class="ni[^"]*"[^>]*>(?:(?!</button>).)*?<span class="nl">%s</span></button>'%re.escape(l),re.S)
        assert len(pat.findall(nav))==1,(l,len(pat.findall(nav)))
        nav=pat.sub('',nav,count=1)
    for g in groupes:
        d='<div class="ng">%s</div>'%g; assert nav.count(d)==1,g
        nav=nav.replace(d,'')
    return s[:m.start()]+nav+s[m.end():]

def unx(s,old,new):
    """comme une(), mais les espaces de old valent aussi l'espace insécable et l'espace fine"""
    pat=re.sub(r'\\ | ',lambda m:'[ \u00a0\u202f]',re.escape(old))
    r=re.compile(pat); assert len(r.findall(s))==1,(len(r.findall(s)),old[:80])
    return r.sub(lambda m:new,s,count=1)
