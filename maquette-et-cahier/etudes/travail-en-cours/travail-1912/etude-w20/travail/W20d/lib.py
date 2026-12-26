import re, os, json
R='/tmp/claude-0/s/776445562285/scratchpad/'
EC=R+'maquette/maquette-et-cahier/en-cours/'
W=R+'etude-w20/'
TW=W+'travail/W20d/'
LIENS=[]
CREES=[]   # (id, dossier, page, titre, compte, sorte, ce, regles)

def lire(chemin):
    return open(EC+chemin,encoding='utf-8').read()

def ecrire(dossier,nom,s):
    p=EC+dossier+'/'+nom+'.html'
    open(p,'w',encoding='utf-8').write(s)
    return p

def un(s,old,new,n=1):
    c=s.count(old)
    if c!=n:
        raise SystemExit('remplacement : %d occurrence(s) au lieu de %d pour : %s'%(c,n,old[:140]))
    return s.replace(old,new)

def titre(s,t):
    return re.sub(r'<title>.*?</title>','<title>%s · PILIQI</title>'%t,s,count=1,flags=re.S)

def split_aside(s):
    m=re.search(r'<aside[^>]*class="annotation"[^>]*>.*?</aside>',s,re.S)
    return s[:m.start()],m.group(0),s[m.end():]

MAUV={'ajout','ajout-col','ajout-ligne','correction','correction--ligne','correction--bloc','correction--suite'}
def _cls(m):
    orig=m.group(1).split()
    cl=[c for c in orig if c not in MAUV]
    if len(cl)==len(orig): return m.group(0)
    return ('class="%s"'%' '.join(cl)) if cl else ''
def nettoyer(s):
    av,aside,ap=split_aside(s)
    def n(t):
        t=re.sub(r'class="([^"]*)"',_cls,t)
        t=re.sub(r' data-etiquette="[^"]*"','',t)
        t=re.sub(r'<(\w+) +>',r'<\1>',t)
        return t
    # ne touche pas au <head> (CSS) : on ne nettoie que le corps
    i=av.index('<body')
    return av[:i]+n(av[i:])+aside+n(ap)

def bande(s,lis):
    av,aside,ap=split_aside(s)
    m=re.match(r'(<aside[^>]*>.*?<ul class="annotation__liste">)(.*?)(</ul>.*)',aside,re.S)
    assert m, 'bande sans liste'
    return av+m.group(1)+''.join(lis)+m.group(3)+ap

def li_nouveau(titre_, ce, regle):
    return '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).</li>'%(titre_,ce,regle)
def li_ajout(txt):
    return '<li><b>Ajout</b> · %s</li>'%txt

def css_avant_fin(s,css):
    i=s.rindex('</style>',0,s.index('</head>'))
    return s[:i]+css+s[i:]

CSS_MARQUE='.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}'
CSS_MARQUE_N='.marque--nouveau{color:var(--m1-accent-texte)}'
def verifier_marque(s):
    if '.marque{' not in s: s=css_avant_fin(s,CSS_MARQUE)
    if '.marque--nouveau{' not in s: s=css_avant_fin(s,CSS_MARQUE_N)
    return s

def lien(page,libelle,cible):
    LIENS.append({'page':page,'libelle':libelle,'cible':cible})

import sys as _sys
def _nom():
    return os.path.basename(_sys.argv[0]).replace('.py','')
def enregistrer_liens():
    json.dump(LIENS,open(TW+'liens-%s.json'%_nom(),'w',encoding='utf-8'),ensure_ascii=False,indent=1)

def esc(t):
    return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

ICO_DL='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3"/></svg>'
ICO_X='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18 18 6M6 6l12 12"/></svg>'
ICO_OK='<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>'

# ---------- aides de construction (ajoutées) ----------
def bande(s,lis):
    av,aside,ap=split_aside(s)
    m=re.match(r'<aside[^>]*>(.*?<ul class="annotation__liste">)(.*?)(</ul>.*)',aside,re.S)
    assert m, 'bande sans liste'
    return av+'<aside class="annotation" aria-label="Annotation de maquette">'+m.group(1)+''.join(lis)+m.group(3)+ap

ICO_FEN='<svg class="i" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"/></svg>'
ICO_CORBEILLE='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m14.74 9-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 0 1-2.244 2.077H8.084a2.25 2.25 0 0 1-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 0 0-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 0 1 3.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 0 0-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 0 0-7.5 0"/></svg>'
ICO_CLE='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z"/></svg>'

def fenetre(titre_,sous,corps,pied,icone=ICO_FEN,large=False,extra=''):
    cl='fenetre'+(' fenetre--large' if large else '')+((' '+extra) if extra else '')
    return ('<div class="voile voile--centre"><section class="%s" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
            '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2>%s</div>'
            '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div>'
            '<div class="fenetre__corps">%s</div><div class="fenetre__pied">%s</div></section></div>')%(
            cl,icone,titre_,('<p class="fenetre__sous-titre">%s</p>'%sous) if sous else '',ICO_X,corps,pied)

def inserer_fenetre(s,html):
    k='</main></div>'
    i=s.rindex(k)+len(k)
    return s[:i]+html+s[i:]

def retirer_fenetre(s):
    i=s.index('<div class="voile')
    k='</section></div>'
    j=s.rindex(k)+len(k)
    return s[:i]+s[j:]

def retirer_ligne(s,marqueur):
    k=s.index(marqueur)
    i=s.rindex('<tr',0,k)
    j=s.index('</tr>',k)+5
    return s[:i]+s[j:]

def alerte_ok(texte):
    return '<div class="alerte alerte--info" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>'%(ICO_OK,texte)

def apres_pile(s,html):
    k='<div class="pile-m5">'
    assert s.count(k)==1
    return s.replace(k,k+html,1)

def btn_sec(texte,icone=''):
    return '<a class="bouton bouton--secondaire" href="#">%s%s</a>'%(icone,texte)
def btn_pri(texte,icone=''):
    return '<a class="bouton bouton--principal" href="#">%s%s</a>'%(icone,texte)

def enreg(id_,dossier,page,titre_,compte,sorte,ce,regles):
    CREES.append((id_,dossier,page,titre_,compte,sorte,ce,regles))

def enregistrer_crees():
    json.dump(CREES,open(TW+'crees-%s.json'%_nom(),'w',encoding='utf-8'),ensure_ascii=False,indent=1)

def controles(html):
    """liste (libelle) des boutons, liens, cases du fragment (hors <svg>)"""
    h=re.sub(r'<svg.*?</svg>','',html,flags=re.S)
    out=[]
    for m in re.finditer(r'<(a|button)\b([^>]*)>(.*?)</\1>',h,re.S):
        at,inner=m.group(2),m.group(3)
        txt=re.sub(r'<[^>]+>','',inner).strip()
        al=re.search(r'aria-label="([^"]*)"',at)
        lib=txt or (al.group(1) if al else '')
        if lib: out.append(lib)
    for m in re.finditer(r'<input\b([^>]*)>',h):
        at=m.group(1)
        if 'type="checkbox"' in at or 'type="radio"' in at:
            al=re.search(r'aria-label="([^"]*)"',at)
            if al: out.append(al.group(1))
    return out

def un_main(s,old,new,n=1):
    i=s.index('<main')
    return s[:i]+un(s[i:],old,new,n)
