import re,os,json,html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def lire(chemin):
    return open(EC+chemin,encoding='utf-8').read()
def lite(s):
    """version lisible : sans base64"""
    s=re.sub(r'data:[a-z/+0-9\-]+;base64,[A-Za-z0-9+/=]+','data:XXX',s)
    return s
def corps(s):
    i=s.index('<body')
    return s[i:]
def court(x,n=3000):
    x=re.sub(r'<svg.*?</svg>','<svg/>',x,flags=re.S)
    x=re.sub(r'data:[a-z/+0-9\-]+;base64,[A-Za-z0-9+/=]+','data:XXX',x)
    x=re.sub(r'<style.*?</style>','<style/>',x,flags=re.S)
    return x[:n]
def voile(s):
    i=s.index('<div class="voile')
    return s[i:]

MAUV={'ajout','ajout-col','ajout-ligne','correction','correction--ligne','correction--bloc','correction--suite'}
ASIDE_RE=re.compile(r'<aside[^>]*class="annotation"[^>]*>.*?</aside>',re.S)
def rempl(s,old,new,n=1):
    c=s.count(old)
    assert c==n, 'attendu %d, trouvé %d pour %r'%(n,c,old[:90])
    return s.replace(old,new)
def regsub(s,pat,new,n=1,flags=re.S):
    r=re.compile(pat,flags)
    c=len(r.findall(s))
    assert c==n,'attendu %d, trouvé %d pour %r'%(n,c,pat[:90])
    return r.sub(lambda m:new,s)
def titre(s,t):
    i=s.index('</head>')
    h=regsub(s[:i],r'<title>.*?</title>','<title>%s</title>'%html.escape(t,quote=False))
    return h+s[i:]
def strip_marques(s):
    m=ASIDE_RE.search(s)
    a=m.group(0) if m else ''
    hors=s.replace(a,'\0ASIDE\0') if a else s
    def cl(mm):
        toks=[t for t in mm.group(1).split() if t not in MAUV]
        return 'class="%s"'%' '.join(toks) if toks else ''
    hors=re.sub(r'class="([^"]*)"',cl,hors)
    hors=re.sub(r' data-etiquette="[^"]*"','',hors)
    hors=re.sub(r'<(\w+) >',r'<\1>',hors)
    return hors.replace('\0ASIDE\0',a) if a else hors
def bande(s,items):
    m=ASIDE_RE.search(s); assert m
    a=m.group(0)
    a2=re.sub(r'<ul class="annotation__liste">.*?</ul>','<ul class="annotation__liste">'+''.join('<li>%s</li>'%i for i in items)+'</ul>',a,flags=re.S)
    a2=re.sub(r'^<aside[^>]*>','<aside class="annotation" aria-label="Annotation de maquette">',a2)
    assert a2!=a
    return s.replace(a,a2)
def nouveau(titre_court,quoi,regle):
    return '<b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).'%(titre_court,quoi,regle)
def ajout(txt):
    return '<b>Ajout</b> · '+txt
def css_en_plus(s,css,ident='w20m'):
    return rempl(s,'</head>','<style id="%s">%s</style></head>'%(ident,css))
def marque_css(s):
    # recopie .marque / .marque--nouveau si absentes
    add=''
    if not re.search(r'\.marque\{',s): add+='.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}'
    if not re.search(r'\.marque--nouveau\{',s): add+='.marque--nouveau{color:var(--m1-accent-texte)}'
    return css_en_plus(s,add,'w20m-marque') if add else s
def sans_inert(s):
    s=s.replace(' inert=""','')
    return re.sub(r'(<(?:header|div|nav|main|aside)\b[^>]*?) inert(?=[\s>])',r'\1',s)
def voile_pos(s):
    return s.find('<div class="voile')
def poser_voile(s,v):
    i=voile_pos(s)
    if i<0:
        k=s.rindex('</body>')
        if s[:k].rstrip().endswith('</div>'):
            j=s[:k].rindex('</div>')
            return s[:j]+v+s[j:]
        return rempl(s,'</body>',v+'</body>')
    return s[:i]+v+'</body></html>'
def retirer_voile(s):
    i=voile_pos(s)
    if i<0: return s
    return sans_inert(s[:i]+'</body></html>')
def ecrire(dossier,nom,s):
    p=EC+dossier+'/'+nom+'.html'
    open(p,'w',encoding='utf-8').write(s)
    return p
def svg_de(s,motif_avant,occ=0):
    """premier <svg…</svg> après motif_avant"""
    i=s.index(motif_avant)
    j=s.index('<svg',i); k=s.index('</svg>',j)+6
    return s[j:k]

LIENS=[]
def lien(page,libelle,cible):
    LIENS.append({'page':page,'libelle':libelle,'cible':cible})
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
def sauver_liens(lot='W20m'):
    # fusionne avec les liens déjà écrits par page
    f=W+'lots/%s-liens.json'%lot
    try: ex=json.load(open(f))
    except Exception: ex=[]
    pages={l['page'] for l in LIENS}
    ex=[l for l in ex if l['page'] not in pages]+LIENS
    json.dump(ex,open(f,'w'),ensure_ascii=False,indent=1)
ICO_X='<svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><path d="M6 18 18 6M6 6l12 12"></path></svg>'
def fenetre(titre_,corps,pied,cls='w2',extra_cls=''):
    t=html.escape(titre_,quote=True)
    return ('<div class="voile voile--centre voile--maquette"><div aria-label="%s" aria-modal="true" class="mod fi-mod %s%s" role="dialog">'
        '<div class="mh"><h2>%s</h2><button aria-label="Fermer" class="ib" data-a="mclose" type="button">%s</button></div>'
        '<div class="mb">%s</div><div class="mf">%s</div></div></div>')%(t,cls,(' '+extra_cls) if extra_cls else '',html.escape(titre_,quote=False),ICO_X,corps,pied)
def confirmation(titre_,texte,bouton,danger=True,icone='',corps_plus=''):
    t=html.escape(titre_,quote=True)
    return ('<div class="voile voile--centre voile--maquette"><div aria-label="%s" aria-modal="true" class="mod fi-mod sm conf" role="dialog" style="position: relative;">'
     '<div class="mh"><div style="width:100%%"><div class="cicon%s">%s</div><h2>%s</h2></div><button aria-label="Fermer" class="ib" data-a="mclose" style="position:absolute;right:16px;top:16px" type="button">%s</button></div>'
     '<div class="mb"><div class="fi-form"><p class="fi-desc">%s</p>%s</div></div>'
     '<div class="mf"><button class="fi-btn%s" type="button">%s</button><button class="fi-btn gray" data-a="mclose" type="button">Annuler</button></div></div></div>')%(
     t,' danger' if danger else '',icone,html.escape(titre_,quote=False),ICO_X,texte,corps_plus,' danger' if danger else '',bouton)
ICO_TRASH='<svg aria-hidden="true" class="i" fill="none" height="22" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="22"><path d="m14.74 9-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 0 1-2.244 2.077H8.084a2.25 2.25 0 0 1-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 0 0-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 0 1 3.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 0 0-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 0 0-7.5 0"></path></svg>'
ICO_INFO='<svg aria-hidden="true" class="i" fill="none" height="22" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="22"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"></path></svg>'
ICO_OK='<svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><circle cx="12" cy="12" r="9"></circle><path d="m8 12.5 2.8 2.8L16.2 9.5"></path></svg>'
def flash(titre_,texte=''):
    return ('<div class="flash" role="status"><span class="flash__icone">%s</span><div class="flash__corps"><p class="flash__titre">%s</p>%s</div></div>'
        %(ICO_OK,titre_,('<p class="flash__texte">%s</p>'%texte) if texte else ''))
def flash_dans_main(s,fl):
    return rempl(s,'<main class="main" id="main">','<main class="main" id="main">'+fl)
CSS_LECTURE='''
.w20-lec{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:20px;align-items:start}
@media (max-width:760px){.w20-lec{grid-template-columns:minmax(0,1fr)}}
.w20-feuille{background:#fff;color:#1b1f1d;border-radius:10px;box-shadow:0 0 0 1px var(--ln2),0 8px 22px -14px rgba(0,0,0,.35);padding:22px 22px 18px;font:400 13px/19px var(--f-b);min-width:0}
.w20-feuille h3{margin:0 0 2px;font:700 17px/22px var(--f-d);color:#1b1f1d}
.w20-feuille p{margin:0 0 4px}
.w20-feuille small{color:#4a524e;font-size:12px}
.w20-feuille table{width:100%;border-collapse:collapse;margin:12px 0 8px;font-size:12.5px}
.w20-feuille th{text-align:left;font-weight:600;color:#3b433f;border-bottom:1.5px solid #c9d1cd;padding:5px 6px}
.w20-feuille td{padding:6px;border-bottom:1px solid #e3e8e5;color:#1b1f1d}
.w20-feuille .r{text-align:right;font-variant-numeric:tabular-nums}
.w20-feuille tfoot td{font-weight:700;border-bottom:0}
.w20-feuille .w20-entete{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:12px}
.w20-feuille .w20-pied{margin-top:10px;padding-top:8px;border-top:1px solid #e3e8e5;color:#4a524e;font-size:11.5px}
.w20-det{display:grid;gap:10px;min-width:0}
.w20-det dl{margin:0;display:grid;grid-template-columns:auto minmax(0,1fr);gap:7px 14px;font:400 13.5px/20px var(--f-b)}
.w20-det dt{color:var(--tx3)}
.w20-det dd{margin:0;color:var(--tx);overflow-wrap:anywhere}
.w20-det h3{margin:0;font:650 14px/20px var(--f-b);color:var(--tx)}
.w20-note{margin:0;padding:10px 12px;border-radius:10px;background:var(--m1-dan-fond);color:var(--m1-dan-texte);font:500 13px/19px var(--f-b)}
.w20-meta{margin:0 0 12px;color:var(--tx2);font:400 13px/19px var(--f-b)}
'''
def fr(txt):
    """texte avec espaces ordinaires -> espaces de la maquette (U+202F milliers, U+00A0 avant €)"""
    txt=re.sub(r'(\d) (\d{3})',lambda m:m.group(1)+'\u202f'+m.group(2),txt)
    return txt
_E={e['id']:e for e in json.load(open(W+'lots/W20m.json'))['ecrans']}
def ecran(i): return _E[i]
def nom(i): return _E[i]['page_nouvelle']
def dos(i): return _E[i]['dossier']
def dep(i): return _E[i]['depart']['chemin']
def p10(): pass

def allumer(s,libelle):
    """menu : éteint l'entrée allumée, allume celle de ce libellé"""
    s=re.sub(r'<button class="ni on"','<button class="ni"',s)
    pat=r'(<button class=")ni(" data-a="go"[^>]*>(?:<svg(?:(?!</svg>).)*</svg>)?<span class="nl">%s</span>)'%re.escape(libelle)
    assert len(re.findall(pat,s,re.S))==1,libelle
    return re.sub(pat,r'\1ni on\2',s,flags=re.S)
def remplacer_main(s,inner):
    i=s.index('<main class="main" id="main">')+len('<main class="main" id="main">')
    j=s.index('</main>',i)
    return s[:i]+inner+s[j:]
PAST={'validee':('ok','Validée'),'a_valider':('attention','À valider'),'renvoyee':('danger','Renvoyée au client'),'sans':('neutre','Pièce sans chiffres')}
def page_charges(h1,sous,chiffres,lignes,total,phrase=None,filtre=None):
    """page « Charges » en lecture, famille nouveau-ecran. chiffres: [(libelle,valeur,detail,cls)] ;
    lignes: [(etat,petit,type,date,four,num,saisie,etab,ttc,tvad)] ; total: (texte,ttc,tvad)"""
    ch=''.join('<div class="chiffre%s"><div class="chiffre__texte"><span class="chiffre__libelle">%s</span><span class="chiffre__valeur">%s</span><span class="chiffre__detail">%s</span></div></div>'%((' chiffre--'+c) if c else '',l,v,d) for l,v,d,c in chiffres)
    tr=''
    for (e,petit,ty,dt,four,num,saisie,etab,ttc,tvad) in lignes:
        k,lab=PAST[e]
        tr+=('<tr><td data-l="État"><span class="pastille pastille--%s pastille--petite"><span class="pastille__point"></span>%s</span>%s</td>'
             '<td data-l="Type et date"><span class="apercu__cell"><b>%s</b><br><span class="apercu__raison">Pièce du %s</span></span></td>'
             '<td data-l="Fournisseur et n°"><span class="apercu__cell"><b>%s</b><br><span class="apercu__raison">N° %s</span>%s</span></td>'
             '<td data-l="Établissement">%s</td><td class="num" data-l="TTC"><b>%s</b></td><td class="num" data-l="TVA déductible">%s</td></tr>')%(
             k,lab,('<br><span class="apercu__raison">%s</span>'%petit) if petit else '',ty,dt,four,num,('<br><span class="apercu__raison">%s</span>'%saisie) if saisie else '',etab,ttc,tvad)
    t,ttc,tvad=total
    tr+='<tr><td colspan="4"><b>%s</b></td><td class="num" data-l="TTC"><b>%s</b></td><td class="num" data-l="TVA déductible"><b>%s</b></td></tr>'%(t,ttc,tvad)
    return ('<div class="page-m1 nouveau-ecran"><div class="pile-m5"><header class="entete-page"><div class="entete-page__titres"><div class="entete-page__titre"><h1 class="titre-nu">%s</h1></div>'
      '<p class="entete-page__sous-titre">%s</p></div></header><div class="chiffres">%s</div>'
      '<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Charges de novembre 2027</h2></div>%s'
      '<div class="apercu"><table class="apercu__table"><thead><tr><th>État</th><th>Type et date</th><th>Fournisseur et n°</th><th>Établissement</th><th class="num">TTC</th><th class="num">TVA déductible</th></tr></thead><tbody>%s</tbody></table></div>%s</section></div></div>')%(
      h1,sous,ch,('<p class="phrase-grise" style="margin:4px 0 14px">%s</p>'%filtre) if filtre else '',tr,('<p class="phrase-grise">%s</p>'%phrase) if phrase else '')

def fenetre_nouveau(titre_,sous,corps,pied,large=True):
    m=lire('images-module-07/N7.3-modele-envoi-d-un-avoir.html')
    v=voile(m)
    ico=re.search(r'<span class="fenetre__icone">(.*?)</span>',v,re.S).group(1)
    fer=re.search(r'<button type="button" class="bouton-fermer" aria-label="Fermer">(.*?)</button>',v,re.S).group(1)
    return ('<div class="voile voile--centre"><section class="fenetre%s" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre"><div class="fenetre__tete"><span class="fenetre__icone">%s</span>'
      '<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div><button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div>'
      '<div class="fenetre__corps">%s</div><div class="fenetre__pied">%s</div></section></div>')%(' fenetre--large' if large else '',ico,titre_,sous,fer,corps,pied)

# ---------------------------------------------------------------- aides W20m
def inerter(s):
    """fond d'une fenêtre : en-tête et corps inertes, comme les pages à fenêtre de la maquette"""
    if '<header class="top" inert' not in s:
        s=rempl(s,'<header class="top">','<header class="top" inert>')
    if '<div class="shell" inert' not in s:
        s=rempl(s,'<div class="shell">','<div class="shell" inert>')
    return s
def icone_menu(s,libelle):
    m=re.search(r'<button class="ni[^"]*"[^>]*>(<svg(?:(?!</svg>).)*</svg>)<span class="nl">%s</span>'%re.escape(libelle),s,re.S)
    assert m,libelle
    return m.group(1)
def regles_css(src,motif):
    """rules (sélecteur{…}) de src dont le sélecteur contient motif, y compris dans les @media"""
    st=''.join(re.findall(r'<style[^>]*>(.*?)</style>',src,re.S))
    pat=r'(?<![\w-])([^{}@]*?%s[^{}]*)\{([^{}]*)\}'%motif
    out=[]
    for mm in re.finditer(r'(@media[^{]*)\{((?:[^{}]*\{[^{}]*\})*)\}',st):
        inn=''.join(m.group(1).strip()+'{'+m.group(2)+'}' for m in re.finditer(pat,mm.group(2)))
        if inn: out.append(mm.group(1).strip()+'{'+inn+'}')
    st2=re.sub(r'@media[^{]*\{(?:[^{}]*\{[^{}]*\})*\}','',st)
    top=[m.group(1).strip()+'{'+m.group(2)+'}' for m in re.finditer(pat,st2)]
    return ''.join(top+out)
def css_si_absent(s,src,motifs,ident='w20m-css'):
    add=''
    for mot in motifs:
        if not re.search(r'%s[^{}]*\{'%mot,''.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))):
            add+=regles_css(src,mot)
    return css_en_plus(s,add,ident) if add else s
def tout_le_main(s):
    i=s.index('<main class="main" id="main">')
    j=s.index('</main>',i)
    return s[i:j+7]
def liste(*a): return list(a)
def css_force(s,src,motifs,ident='w20m-css2'):
    add=''.join(regles_css(src,m) for m in motifs)
    return css_en_plus(s,add,ident) if add else s
