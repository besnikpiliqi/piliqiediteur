import re,os,sys,json,html as H
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
def lire(p):
    if not p.startswith('/'): p=EC+p
    return open(p,encoding='utf-8').read()
def nouvelle(chemin,titre):
    s=lire(chemin)
    s=re.sub(r'<title>.*?</title>','<title>%s · PILIQI</title>'%H.escape(titre,quote=False),s,count=1,flags=re.S)
    s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="%s">'%H.escape(titre),s,count=1)
    return s
def aside_i(s):
    m=re.search(r'<aside[^>]*class="annotation"',s)
    assert m, 'pas de bande'
    return m.start()
def nettoie(s):
    i=aside_i(s); j=s.find('</aside>',i)+8
    av,an,ap=s[:i],s[i:j],s[j:]
    def cl(m):
        cs=[c for c in m.group(1).split() if not (c.startswith('ajout') or c.startswith('correction') or re.fullmatch(r'[a-z]+\d+-ajl?',c) or c.endswith('--ajout'))]
        return 'class="%s"'%' '.join(cs) if cs else ''
    def tag(m):
        t=m.group(0)
        t=re.sub(r'class="([^"]*)"',cl,t)
        t=re.sub(r'\s*data-etiquette="[^"]*"','',t)
        return t.replace('<div >','<div>').replace('<div  ','<div ').replace(' >','>')
    ap=re.sub(r'<[a-zA-Z][^<>]*(?:class="[^"]*(?:ajout|correction|\b[a-z]+\d+-ajl?\b|--ajout)[^"]*"|data-etiquette)[^<>]*>',tag,ap)
    return av+an+ap
def bande(s,lis):
    i=aside_i(s); j=s.find('</aside>',i)
    a=s[i:j]
    k=a.find('<ul class="annotation__liste">')
    a=a[:k]+'<ul class="annotation__liste">'+''.join('<li>%s</li>'%x for x in lis)+'</ul>'
    a=re.sub(r'^<aside[^>]*>','<aside class="annotation" aria-label="Annotation de maquette">',a)
    return s[:i]+a+s[j:]
CSSM='.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}.marque--nouveau{color:var(--m1-accent-texte)}'
def ajoute_css(s,css):
    k=s.rfind('</style>')
    return s[:k]+css+s[k:]
def nouveau(titre,txt): return '<b class="marque marque--nouveau">Nouvel écran</b> · %s : %s'%(titre,txt)
def ecrire(dossier,nom,s):
    p=EC+dossier+'/'+nom+'.html'
    open(p,'w',encoding='utf-8').write(s); return p
def une(s,old,new):
    assert s.count(old)==1,(s.count(old),old[:80])
    return s.replace(old,new)
def svg(d,w=18):
    return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'%(w,w,d)
ICO_X='M6 18 18 6M6 6l12 12'
ICO_PAPIER='M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z'
ICO_CLIP='m18.375 12.739-7.693 7.693a4.5 4.5 0 0 1-6.364-6.364l10.94-10.94A3 3 0 1 1 19.5 7.372L8.552 18.32m.009-.01-.01.01m5.699-9.941-7.81 7.81a1.5 1.5 0 0 0 2.112 2.13'
ICO_AVION='M6 12 3.269 3.125A59.769 59.769 0 0 1 21.485 12 59.768 59.768 0 0 1 3.27 20.875L5.999 12Zm0 0h7.5'
ICO_OK='m4.5 12.75 6 6 9-13.5'
def regles(s,*cles,n=260):
    css=s[:s.rfind('</style>')]
    out=[]
    for r in css.split('}'):
        for k in cles:
            if k in r:
                out.append(k+' | '+r.strip().replace('\n',' ')[-n:]+'}'); break
    return out
def empile(s,voile):
    """voile = contenu de <div class="voile voile--centre">…</div> (la fenêtre) ; pose la fenêtre au-dessus de la page, comme N15.3-repondre."""
    assert s.count('<div id="app">')==1
    s=s.replace('<div id="app">','<div id="app"><div class="pile-m"><div class="pile-m__page" inert>',1)
    k=s.rfind('</main>')
    j=s.find('</div>',k)+6   # ferme .shell
    return s[:j]+'</div><div class="pile-m__voile modal-m"><div class="voile voile--centre">'+voile+'</div></div></div>'+s[j:]
LF=W+'lots/W20n-liens.json'
def liens(page,*lst):
    try: d=json.load(open(LF))
    except Exception: d=[]
    d=[x for x in d if x['page']!=page]
    for lib,cible in lst: d.append({'page':page,'libelle':lib,'cible':cible})
    json.dump(d,open(LF,'w'),ensure_ascii=False,indent=1)
def papier(s):
    if 'w20-papier' in s: return s
    return ajoute_css(s,open(W+'travail/W20n/papier.css',encoding='utf-8').read())
def marques(s):
    if '.marque--nouveau{' not in s: s=ajoute_css(s,CSSM)
    elif '.marque{' not in s: s=ajoute_css(s,'.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}')
    return s
EC_CAP='cd '+EC+' && timeout 900 bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W20n '
def menu_on(s,libelle):
    m=re.search(r'<nav[^>]*class="side"[^>]*>.*?</nav>',s,flags=re.S)
    nav=m.group(0)
    n2=nav.replace('<button class="ni on"','<button class="ni"').replace(' aria-current="page"','')
    cible='<span class="nl">%s</span>'%libelle
    assert n2.count(cible)==1,(libelle,n2.count(cible))
    k=n2.find(cible); b=n2.rfind('<button class="ni',0,k)
    n2=n2[:b]+n2[b:].replace('<button class="ni"','<button class="ni on"',1)
    return s[:m.start()]+n2+s[m.end():]
def main_de(s):
    a=s.find('<main'); b=s.find('</main>')+7
    return s[a:b]
def remplace_main(s,neuf):
    a=s.find('<main'); b=s.find('</main>')+7
    return s[:a]+neuf+s[b:]

def bloc(s,debut):
    """renvoie (i,j) : l'élément ouvert à `debut` (texte exact du début de balise), fin équilibrée des <div>/<section>…"""
    i=s.find(debut); assert i>=0 and s.count(debut)==1,(s.count(debut),debut[:60])
    m=re.match(r'<([a-z0-9]+)',s[i:]); t=m.group(1)
    d=0
    for mm in re.finditer(r'<(/?)'+t+r'\b[^>]*>',s[i:]):
        d+= -1 if mm.group(1) else 1
        if d==0: return i,i+mm.end()
    raise Exception('bloc non fermé')
def retire_bloc(s,debut):
    i,j=bloc(s,debut); return s[:i]+s[j:]
def remplace_bloc(s,debut,neuf):
    i,j=bloc(s,debut); return s[:i]+neuf+s[j:]
def bloc_txt(s,debut):
    i,j=bloc(s,debut); return s[i:j]
def pastille(cls,txt): return '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span>'%(cls,txt)
def titre(s,t):
    return re.sub(r'<title>.*?</title>','<title>%s · PILIQI</title>'%H.escape(t,quote=False),s,count=1,flags=re.S)
def sans_fenetre(s):
    return retire_bloc(s,'<div class="modal-fige">')
def marques(s):
    if '.marque--nouveau{' not in s: s=ajoute_css(s,CSSM)
    elif '.marque{' not in s: s=ajoute_css(s,'.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}')
    return s
def haute(s):
    return s.replace('</head>','<style>@media (max-width:640px){main.main{max-height:7000px;overflow:hidden}}</style></head>',1)

ICO_CERCLE_OK='M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z'
def flash(t,txt):
    return '<div class="flash" role="status"><span class="flash__icone">'+svg(ICO_CERCLE_OK,20)+'</span><div class="flash__corps"><p class="flash__titre">'+t+'</p><p class="flash__texte">'+txt+'</p></div></div>'
def pose_flash(s,t,txt):
    k=s.find('<main class="main" id="main">'); assert k>=0
    k+=len('<main class="main" id="main">')
    return s[:k]+flash(t,txt)+s[k:]
def attrs_ok(s,cond,msg): assert cond,msg

def fenetre_votre(titre_h2,sous,corps,pied,large=False):
    return ('<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre%s" role="dialog">'%(' fenetre--large' if large else '')
      +'<div class="fenetre__tete"><span class="fenetre__icone"></span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">'+titre_h2+'</h2><p class="fenetre__sous-titre">'+sous+'</p></div><button aria-label="Fermer" class="bouton-fermer" type="button"></button></div>'
      +'<div class="fenetre__corps">'+corps+'</div><div class="fenetre__pied">'+pied+'</div></section></div>')
def pose_voile(s,v):
    k=s.rfind('</div></body>'); assert k>0
    return s[:k]+v+s[k:]

def re_une(s,pat,repl,flags=re.S):
    ms=list(re.finditer(pat,s,flags)); assert len(ms)==1,(len(ms),pat[:80])
    m=ms[0]; return s[:m.start()]+repl+s[m.end():]
ICO_REFRESH='M16.023 9.348h4.992v-.001M2.985 19.644v-4.992m0 0h4.992m-4.993 0 3.181 3.183a8.25 8.25 0 0 0 13.803-3.7M4.031 9.865a8.25 8.25 0 0 1 13.803-3.7l3.181 3.182m0-4.991v4.99'
def btn_sec(txt,ico=None,href='#'):
    return '<a class="bouton bouton--secondaire" href="%s">%s%s</a>'%(href,svg(ico,18) if ico else '',txt)

def empile12(s,ov):
    """fenêtre de la partie 12/20 : <div class="ov">…</div> posée dans pile-m__voile modal-m."""
    if '<div class="pile-m__voile modal-m">' in s:
        i,j=bloc(s,'<div class="pile-m__voile modal-m">')
        return s[:i]+'<div class="pile-m__voile modal-m">'+ov+'</div>'+s[j:]
    assert s.count('<div id="app">')==1
    s=s.replace('<div id="app">','<div id="app"><div class="pile-m"><div class="pile-m__page" inert>',1)
    t='</main></div></div></body>'
    assert s.count(t)==1,s.count(t)
    return s.replace(t,'</main></div></div><div class="pile-m__voile modal-m">'+ov+'</div></div></div></body>',1)
def sans_pile(s):
    i,j=bloc(s,'<div class="pile-m__voile modal-m">'); s=s[:i]+s[j:]
    d='<div class="pile-m"><div class="pile-m__page" inert>'
    assert s.count(d)==1; s=s.replace(d,'',1)
    t='</main></div></div></div></div></body>'
    assert s.count(t)==1,s.count(t)
    return s.replace(t,'</main></div></div></body>',1)
def fen12(titre,corps,pied,aria=None,wide=False):
    return ('<div class="ov"><div class="mod%s" role="dialog" aria-modal="true" aria-label="%s"><div class="mh"><h2>%s</h2><button class="ib" aria-label="Fermer">%s</button></div><div class="mb">%s</div><div class="mf">%s</div></div></div>'
            %(' wide' if wide else '',aria or titre,titre,svg('m6 6 12 12M18 6 6 18',18),corps,pied))

def pre_nettoie(s):
    s=s.replace('class="ajout ajout--inline" data-etiquette="Ajout"','style="display:inline-block"')
    s=s.replace('class="ajout ajout--groupe" data-etiquette="Ajout"','style="display:contents"')
    return s
_nettoie0=nettoie
def nettoie(s):
    return _nettoie0(pre_nettoie(s))

def pose_flash_apres(s,ancre,t,txt):
    k=s.find(ancre); assert k>=0 and s.count(ancre)==1,ancre
    k+=len(ancre)
    return s[:k]+flash(t,txt)+s[k:]
