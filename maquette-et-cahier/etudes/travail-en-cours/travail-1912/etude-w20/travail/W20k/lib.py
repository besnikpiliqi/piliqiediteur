import re, os, json
R='/tmp/claude-0/s/776445562285/scratchpad/'
EC=R+'maquette/maquette-et-cahier/en-cours/'
W=R+'etude-w20/'
TW=W+'travail/W20k/'
LF=W+'lots/W20k-liens.json'
CF=TW+'crees.json'
CPT_HP='HP H. Perrin Responsable de l’établissement Montreuil · Croix-de-Chavaux'
CPT_SH='SH S. Haddad Propriétaire · SAS Mobile Express'

def lire(chemin):
    if not chemin.startswith('/'): chemin=EC+chemin
    return open(chemin,encoding='utf-8').read()
def ecrire(dossier,nom,s):
    p=EC+dossier+'/'+nom+'.html'
    open(p,'w',encoding='utf-8').write(s); return p
def un(s,old,new,n=1):
    c=s.count(old)
    if c!=n: raise SystemExit('remplacement : %d occurrence(s) au lieu de %d pour : %s'%(c,n,old[:160]))
    return s.replace(old,new)
def titre(s,t):
    s=re.sub(r'<title>.*?</title>','<title>%s · PILIQI</title>'%t,s,count=1,flags=re.S)
    return s
def split_aside(s):
    m=re.search(r'<aside[^>]*class="annotation"[^>]*>.*?</aside>',s,re.S)
    assert m,'pas de bande'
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
    i=av.index('<body')
    return av[:i]+n(av[i:])+aside+n(ap)
def bande(s,lis):
    av,aside,ap=split_aside(s)
    m=re.match(r'<aside[^>]*>(.*?<ul class="annotation__liste">)(.*?)(</ul>.*)',aside,re.S)
    assert m,'bande sans liste'
    return av+'<aside class="annotation" aria-label="Annotation de maquette">'+m.group(1)+''.join(lis)+m.group(3)+ap
def li_nouveau(t,ce,regle):
    return '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).</li>'%(t,ce,regle)
def li_ajout(txt):
    return '<li><b>Ajout</b> · %s</li>'%txt
def css_avant_fin(s,css):
    i=s.rindex('</style>',0,s.index('</head>'))
    return s[:i]+css+s[i:]
CSS_MARQUE='.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}'
CSS_MARQUE_N='.marque--nouveau{color:var(--m1-accent-texte)}'
def marques(s):
    if '.marque{' not in s: s=css_avant_fin(s,CSS_MARQUE)
    if '.marque--nouveau{' not in s: s=css_avant_fin(s,CSS_MARQUE_N)
    return s
CSSP=open(TW+'css-papier.txt',encoding='utf-8').read().replace('/* w20-papier-css */','')
def papier(s):
    if 'w20-papier{' not in s: s=css_avant_fin(s,CSSP)
    return s
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def svg(d,w=18):
    return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'%(w,w,d)
D_X='M6 18 18 6M6 6l12 12'
D_PAPIER='M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z'
D_OK='m4.5 12.75 6 6 9-13.5'
ICO_FEN=svg(D_PAPIER,22); ICO_X=svg(D_X,18); ICO_OK=svg(D_OK,20)

def fenetre(titre_,sous,corps,pied,icone=ICO_FEN,large=False,extra=''):
    cl='fenetre'+(' fenetre--large' if large else '')+((' '+extra) if extra else '')
    return ('<div class="voile voile--centre"><section class="%s" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
            '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2>%s</div>'
            '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div>'
            '<div class="fenetre__corps">%s</div><div class="fenetre__pied">%s</div></section></div>')%(
            cl,icone,titre_,('<p class="fenetre__sous-titre">%s</p>'%sous) if sous else '',svg(D_X,20),corps,pied)
def btn_sec(t,ico=''): return '<a class="bouton bouton--secondaire" href="#">%s%s</a>'%(ico,t)
def btn_pri(t,ico=''): return '<a class="bouton bouton--principal" href="#">%s%s</a>'%(ico,t)
def inerte(s):
    s=s.replace('<header class="top">','<header class="top" inert="">',1)
    s=s.replace('<div class="shell">','<div class="shell" inert="">',1)
    return s
def inserer_fenetre(s,html):
    k='</main></div>'
    i=s.rindex(k)+len(k)
    return inerte(s[:i]+html+s[i:])
def retirer_fenetre(s):
    i=s.index('<div class="voile')
    k='</section></div>'
    j=s.rindex(k)+len(k)
    return s[:i]+s[j:]
def remplacer_fenetre(s,html):
    i=s.index('<div class="voile')
    k='</section></div>'
    j=s.rindex(k)+len(k)
    return s[:i]+html+s[j:]
def main_de(s):
    a=s.find('<main'); b=s.find('</main>')+7
    return s[a:b]
def remplace_main(s,neuf):
    a=s.find('<main'); b=s.find('</main>')+7
    return s[:a]+neuf+s[b:]
def menu_on(s,libelle):
    m=re.search(r'<nav[^>]*class="side"[^>]*>.*?</nav>',s,flags=re.S)
    nav=m.group(0)
    n2=nav.replace('<button class="ni on"','<button class="ni"').replace(' aria-current="page"','')
    cible='<span class="nl">%s</span>'%libelle
    assert n2.count(cible)==1,(libelle,n2.count(cible))
    k=n2.find(cible); b=n2.rfind('<button class="ni',0,k)
    n2=n2[:b]+n2[b:].replace('<button class="ni"','<button class="ni on"',1)
    return s[:m.start()]+n2+s[m.end():]
def css_du_modele(s,modele):
    """ajoute à s les blocs <style> du modèle (hors les trois premiers, feuilles communes) qui n'y sont pas déjà"""
    bl_s=set(b.strip() for b in re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
    for i,b in enumerate(re.findall(r'<style[^>]*>(.*?)</style>',modele,re.S)):
        if i>=3 and b.strip() not in bl_s:
            s=css_avant_fin(s,'\n/* w20k : feuille de la page modèle */\n'+b)
    return s
def liens(page,*lst):
    try: d=json.load(open(LF,encoding='utf-8'))
    except Exception: d=[]
    d=[x for x in d if x['page']!=page]
    for lib,cible in lst: d.append({'page':page,'libelle':lib,'cible':cible})
    json.dump(d,open(LF,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
def enreg(id_,dossier,page,titre_,compte,sorte,ce,regles):
    try: d=json.load(open(CF,encoding='utf-8'))
    except Exception: d=[]
    d=[x for x in d if x[2]!=page]
    d.append([id_,dossier,page,titre_,compte,sorte,ce,regles])
    json.dump(d,open(CF,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
def controles(html):
    h=re.sub(r'<svg.*?</svg>','',html,flags=re.S)
    out=[]
    for m in re.finditer(r'<(a|button)\b([^>]*)>(.*?)</\1>',h,re.S):
        at,inner=m.group(2),m.group(3)
        txt=re.sub(r'<[^>]+>','',inner).strip()
        al=re.search(r'aria-label="([^"]*)"',at)
        lib=txt or (al.group(1) if al else '')
        if lib: out.append(re.sub(r'\s+',' ',lib))
    return out
def fiche_base(depart,t):
    s=nettoyer(lire(depart))
    s=titre(s,t); s=marques(s)
    return s
