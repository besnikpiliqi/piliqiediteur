import re, json, html, sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
AV=W+'W24b/avant/'
ICO=json.load(open(W+'W23/icones.json',encoding='utf-8'))
NB='\u202f'; NBSP='\u00a0'
def ico(n,size=16):
    return ICO[n].replace('width="20" height="20"','width="%d" height="%d"'%(size,size))
def resize(svg,size):
    m=re.match(r'<svg[^>]*>',svg)
    tag=re.sub(r'\b(width|height)="\d+"',lambda x:'%s="%d"'%(x.group(1),size),m.group(0))
    return (tag+svg[m.end():]).replace('></path>','/>')
def svg_from(t,start_marker_path,size):
    m=re.search(r'<svg[^>]*>(?:(?!</svg>).)*?<path d="'+re.escape(start_marker_path)+r'.*?</svg>',t,re.S)
    return resize(m.group(0),size)
def eur(c):
    neg=c<0; c=abs(c); e,ct=divmod(c,100)
    s=f'{e:,}'.replace(',',NB)+f',{ct:02d}'+NBSP+'€'
    return ('\u2212'+s) if neg else s
def bulle(texte,label,vers_gauche=False):
    cl='bulle-i bulle-i--vers-la-gauche' if vers_gauche else 'bulle-i'
    return f'<details class="{cl}"><summary class="bulle-i__bouton" aria-label="Explication : {label}">i</summary><div class="bulle-i__texte" role="note"><p>{texte}</p></div></details>'
LI_VUE='<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran d’origine reprise, avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (cabinet-hors-des-etablissements.md l. 23).</li>'
LI_FOND='<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R14.1-journal-ventes refaite ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (cabinet-hors-des-etablissements.md l. 23).</li>'
def ajoute_style(t,css,sid='w24b'):
    assert t.count('</head>')==1
    i=t.index('</head>')
    return t[:i]+f'<style id="{sid}">\n{css}\n</style>'+t[i:]
def met_bande(t,li,remplacements=()):
    k='<ul class="annotation__liste">'
    assert t.count(k)==1
    a=t.index(k)+len(k)
    t=t[:a]+li+t[a:]
    for old,new in remplacements:
        assert t.count(old)==1,old
        t=t.replace(old,new)
    return t
def ecrit(path,t):
    open(path,'w',encoding='utf-8').write(t)
    assert open(path,encoding='utf-8').read()==t

def css_commun():
    base=open(EC+'images-module-14/R14.1-journal-ventes.html',encoding='utf-8').read()
    ja=open(EC+'images-module-14/R14.1-journal-achats.html',encoding='utf-8').read()
    w23b=re.search(r'<style id="w23b">\n(.*?)\n</style>',base,re.S).group(1)
    w24a=re.search(r'<style id="w24a">\n(.*?)\n</style>',ja,re.S).group(1)
    aj=w24a[w24a.index('/* ajouts de W24a */'):]
    m=re.search(r'<style id="w24a2">\n?(.*?)\n?</style>',ja,re.S)
    w24a2=m.group(1) if m else ''
    return w23b+'\n'+aj+'\n'+w24a2
def vue_n141(t):
    """(debut du bloc apres le sélecteur, fin) dans la page N14.1"""
    k=t.rfind('<main')
    a=t.index('<div class="pst"><button type="button" class="b',k)
    return k,a,t.index('</main>')
