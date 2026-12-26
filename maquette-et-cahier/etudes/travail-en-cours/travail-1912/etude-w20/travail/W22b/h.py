import re,json
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def lire(p): return open(EC+p+'.html',encoding='utf-8').read()
def ecrire(p,s): open(EC+p+'.html','w',encoding='utf-8').write(s)
def rep(s,old,new,n=1):
    assert s.count(old)==n,(s.count(old),old[:120])
    return s.replace(old,new)
def bande_span(s):
    a=s.index('<aside class="annotation"'); b=s.index('</aside>',a)
    return a,b
def li_de(s,cle):
    """(debut,fin) du <li> de la bande qui contient cle (unique)"""
    a,b=bande_span(s)
    seg=s[a:b]
    assert seg.count(cle)==1,(seg.count(cle),cle)
    k=a+seg.index(cle)
    d=s.rfind('<li>',a,k); f=s.index('</li>',k)+5
    return d,f
def repl_li(s,cle,nouveau):
    d,f=li_de(s,cle); return s[:d]+nouveau+s[f:]
def li_en_tete(s,li):
    a=s.index('<ul class="annotation__liste">')+len('<ul class="annotation__liste">')
    return s[:a]+li+s[a:]
def vide_liste(s,li):
    a=s.index('<ul class="annotation__liste">')+len('<ul class="annotation__liste">')
    b=s.index('</ul>',a)
    return s[:a]+li+s[b:]
def sans_marques(s):
    """retire la classe ajout et data-etiquette hors de la bande ; l'élément reste"""
    a,b=bande_span(s)
    b2=b+len('</aside>')
    avant,bande,apres=s[:a],s[a:b2],s[b2:]
    def un(m):
        t=m.group(0)
        cl=re.search(r'class="([^"]*)"',t)
        toks=[x for x in cl.group(1).split() if x not in ('ajout','ajout-col','ajout-ligne','correction') and not x.startswith('correction--')]
        if toks: t=t.replace(cl.group(0),'class="%s"'%' '.join(toks))
        else: t=t.replace(' '+cl.group(0),'')
        t=re.sub(r' data-etiquette="[^"]*"','',t)
        return t
    pat=re.compile(r'<[a-zA-Z][^>]*\bclass="[^"]*\b(?:ajout|ajout-col|ajout-ligne|correction|correction--[a-z]+)\b[^"]*"[^>]*>')
    # ne touche que les balises dont un des jetons exacts est une marque
    def filtre(m):
        t=m.group(0)
        cl=re.search(r'class="([^"]*)"',t).group(1).split()
        if any(x in ('ajout','ajout-col','ajout-ligne','correction') or x.startswith('correction--') for x in cl): return un(m)
        return t
    apres=pat.sub(filtre,apres); avant=pat.sub(filtre,avant)
    return avant+bande+apres
def titre(s,t):
    return re.sub(r'<title>.*?</title>','<title>%s</title>'%t,s,count=1,flags=re.S)
INFO='<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
OK='<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>'

def nouveau_li(titre_court,quoi,regle):
    return '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).</li>'%(titre_court,quoi,regle)
def ajout_li(texte,regle):
    return '<li><b>Ajout</b> · %s (%s).</li>'%(texte,regle)
def avec_css(s,css):
    i=s.rfind('</style>')
    return s[:i]+css+s[i:]
def liens_ajoute(lot,items):
    f='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/%s-liens.json'%lot
    try: d=json.load(open(f,encoding='utf-8'))
    except Exception: d=[]
    for it in items:
        if it not in d: d.append(it)
    json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
