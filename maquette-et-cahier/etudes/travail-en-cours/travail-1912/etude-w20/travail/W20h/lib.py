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
        cs=[c for c in m.group(1).split() if not (c.startswith('ajout') or c.startswith('correction'))]
        return 'class="%s"'%' '.join(cs) if cs else ''
    def tag(m):
        t=m.group(0)
        t=re.sub(r'class="([^"]*)"',cl,t)
        t=re.sub(r'\s*data-etiquette="[^"]*"','',t)
        return t.replace('<div >','<div>').replace('<div  ','<div ').replace(' >','>')
    ap=re.sub(r'<[a-zA-Z][^<>]*(?:class="[^"]*(?:ajout|correction)[^"]*"|data-etiquette)[^<>]*>',tag,ap)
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
LF=W+'lots/W20h-liens.json'
def liens(page,*lst):
    try: d=json.load(open(LF))
    except Exception: d=[]
    d=[x for x in d if x['page']!=page]
    for lib,cible in lst: d.append({'page':page,'libelle':lib,'cible':cible})
    json.dump(d,open(LF,'w'),ensure_ascii=False,indent=1)
def papier(s):
    if 'w20-papier' in s: return s
    return ajoute_css(s,open(W+'travail/W20h/papier.css',encoding='utf-8').read())
def marques(s):
    if '.marque--nouveau{' not in s: s=ajoute_css(s,CSSM)
    elif '.marque{' not in s: s=ajoute_css(s,'.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}')
    return s
EC_CAP='cd '+EC+' && timeout 900 bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W20h '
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
def vue(s,a=0,n=6000):
    i=s.find('<main'); b=s[i:]
    b=re.sub(r'<svg.*?</svg>','<svg/>',b,flags=re.S)
    return b[a:a+n]
def nav_txt(s):
    m=re.search(r'<nav[^>]*class="side"[^>]*>.*?</nav>',s,flags=re.S)
    return re.findall(r'<(?:button|a) class="(ni[^"]*)"[^>]*>.*?<span class="nl">(.*?)</span>|<div class="ng">(.*?)</div>',m.group(0),flags=re.S)
def texte(h):
    h=re.sub(r'<svg.*?</svg>','',h,flags=re.S)
    h=re.sub(r'<(button|a)[^>]*>',lambda m:'[',h)
    h=re.sub(r'</(button|a)>',']',h)
    h=re.sub(r'</(p|li|h1|h2|h3|h4|div|section|tr|header)>','\n',h)
    h=re.sub(r'<[^>]+>',' ',h)
    h=H.unescape(h)
    return re.sub(r'[ \t]+',' ',re.sub(r'\n\s*\n+','\n',h))
def en_tete(s):
    m=re.search(r'<header class="top">.*?</header>',s,flags=re.S).group(0)
    return re.findall(r'title="([^"]*)"',m)[:1], re.findall(r'<span class="bctx">(.*?)</span>',m)
def fenetre_de(s):
    i=s.find('<section class="fenetre')
    assert i>=0
    j=s.find('</section>',i)+10
    return s[i:j]
def lg(fichier,motif,n=0):
    """numéro de ligne (1-based) de la n-ième ligne du fichier de règles qui contient motif"""
    L=open('/home/user/piliqiediteur/.claude/rules/'+fichier,encoding='utf-8').read().split('\n')
    r=[i+1 for i,l in enumerate(L) if motif in l]
    assert r,(fichier,motif)
    return r[n]
FLASH_ICO='m4.5 12.75 6 6 9-13.5'
def flash(titre,texte=''):
    t='<p class="flash__texte">%s</p>'%texte if texte else ''
    return ('<div class="flash" role="status"><span class="flash__icone">'+svg(FLASH_ICO,18)+'</span><div class="flash__corps"><p class="flash__titre">%s</p>%s</div></div>'%(titre,t))
def fin(s,bande_lis):
    s=nettoie(s); s=marques(s); s=bande(s,bande_lis); return s
def retire_bouton(h,libelle,tous=False):
    """retire un <button> ou <a> dont le texte (hors svg) est libelle"""
    pat=re.compile(r'<(button|a)\b[^>]*>(?:(?!</\1>).)*?</\1>',re.S)
    n=0
    def f(m):
        nonlocal n
        t=re.sub(r'<svg.*?</svg>','',m.group(0),flags=re.S); t=re.sub(r'<[^>]+>','',t).strip()
        if H.unescape(t)==libelle and (tous or n==0):
            n+=1; return ''
        return m.group(0)
    h2=pat.sub(f,h)
    assert n>=1,('bouton absent',libelle)
    return h2
def vide_acts(h):
    return re.sub(r'<div class="acts">\s*</div>','',h)
ICO_DOC='M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z'
def fen_tete(icone,titre,sous):
    return ('<div class="fenetre__tete"><span class="fenetre__icone">'+svg(icone,22)+'</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div>'
      '<button type="button" class="bouton-fermer" aria-label="Fermer">'%(titre,sous)+svg(ICO_X,20)+'</button></div>')
def fen_lecture(icone,titre,sous,papier_html):
    return ('<section class="fenetre fenetre--large w20-lecture" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'+fen_tete(icone,titre,sous)+
      '<div class="fenetre__corps">'+papier_html+'</div><div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Fermer</a></div></section>')
def fen_form(titre,sous,corps,annuler,principal,icone=ICO_DOC,large=False,ico_prin=ICO_OK,style=''):
    cl='fenetre fenetre--large' if large else 'fenetre'
    return ('<section class="%s"%s role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'%(cl,(' style="%s"'%style if style else ''))+fen_tete(icone,titre,sous)+
      '<div class="fenetre__corps" style="display:grid;gap:14px">'+corps+'</div><div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">%s</a><a class="bouton bouton--principal" href="#">'%annuler+svg(ico_prin,18)+principal+'</a></div></section>')
def champ(libelle,valeur,aide='',ident=None,tag='input'):
    ident=ident or 'c'+str(abs(hash(libelle))%100000)
    a='<p class="champ__aide">%s</p>'%aide if aide else ''
    if tag=='textarea':
        c='<textarea class="champ__saisie" id="%s" rows="4">%s</textarea>'%(ident,valeur)
    else:
        c='<input class="champ__saisie" id="%s" type="text" value="%s">'%(ident,valeur)
    return '<div class="champ"><label class="champ__libelle" for="%s">%s</label>%s%s</div>'%(ident,libelle,c,a)

def add_flash(s,html):
    a='<main class="main" id="main">'
    assert s.count(a)==1
    k=s.find(a)+len(a)
    if s[k:k+len('<div class="page-m1')]=='<div class="page-m1':
        k=s.find('>',k)+1
    return s[:k]+html+s[k:]
def sel_et_remplace(s,old,new):
    return une(s,old,new)
