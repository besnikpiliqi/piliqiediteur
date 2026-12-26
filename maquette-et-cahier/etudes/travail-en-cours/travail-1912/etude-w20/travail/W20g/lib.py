import re, json, os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
LOT='W20g'
ECR=json.load(open(W+'lots/W20g.json'))['ecrans']
BYID={e['id']:e for e in ECR}
LIENS=[]   # liens du lot (liste plate, reconstruite)
import os
_FL=W+'travail/W20g/liens-par-page.json'; _FZ=W+'travail/W20g/lisez-par-page.json'
_LP=json.load(open(_FL,encoding='utf-8')) if os.path.exists(_FL) else {}
_ZP=json.load(open(_FZ,encoding='utf-8')) if os.path.exists(_FZ) else {}
_vus=set()

def lire(chemin):
    return open(EC+chemin,encoding='utf-8').read()

def ecrire(dossier,nom,s):
    open(EC+dossier+'/'+nom+'.html','w',encoding='utf-8').write(s)

def sub1(s,old,new):
    n=s.count(old)
    assert n==1,('sub1: %d occurrences de %r'%(n,old[:90]))
    return s.replace(old,new)

def sub_re(s,pat,new,flags=re.S,count=1):
    r,n=re.subn(pat,new,s,count=0,flags=flags)
    assert n==count,('sub_re: %d (attendu %d) pour %r'%(n,count,pat[:90]))
    return r

def titre(s,t):
    return sub_re(s,r'<title>.*?</title>','<title>'+t+' · PILIQI</title>')

def nettoyer_marques(s):
    """enlève les marques de travail à l'écran (hors bande)"""
    m=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
    a,b=s[:m.start()],s[m.end():]
    def nett(t):
        t=re.sub(r'\sdata-etiquette="[^"]*"','',t)
        def cl(mm):
            cls=[c for c in mm.group(1).split() if c not in ('ajout','ajout-col','ajout-ligne','correction','correction--ligne','correction--bloc','correction--suite')]
            return 'class="%s"'%' '.join(cls) if cls else ''
        t=re.sub(r'class="([^"]*)"',cl,t)
        t=re.sub(r'<span style="outline:2px dashed[^"]*">(.*?)</span>',r'\1',t,flags=re.S)
        t=re.sub(r'\soutline:2px dashed[^";]*;?','',t)
        t=t.replace(' style=""','')
        return t
    return nett(a)+s[m.start():m.end()]+nett(b)

def bande(s,lis):
    m=re.search(r'(<aside class="annotation"[^>]*>.*?<ul class="annotation__liste">)(.*?)(</ul></aside>)',s,re.S)
    assert m
    corps=''.join(lis)
    return s[:m.start()]+m.group(1)+corps+m.group(3)+s[m.end():]

def nouveau(titre_,texte,regle):
    return '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).</li>'%(titre_,texte,regle)
def ajout(texte,regle=None):
    return '<li><b>Ajout</b> · %s%s.</li>'%(texte,(' ('+regle+')') if regle else '')

CSS_MARQUE='.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}'
CSS_MARQUE_N='.marque--nouveau{color:var(--m1-accent-texte)}'
def css_marque(s):
    add=''
    if '.marque{' not in s: add+=CSS_MARQUE
    if '.marque--nouveau{' not in s: add+=CSS_MARQUE_N
    if add:
        i=s.rfind('</style>',0,s.find('</head>'))
        s=s[:i]+add+s[i:]
    return s

def menu_on(s,libelle):
    """allume l'entrée de menu (texte nl) et éteint l'ancienne, dans <nav class="side">"""
    m=re.search(r'<nav[^>]*class="side"[^>]*>.*?</nav>',s,re.S)
    nav=m.group(0)
    nav2=re.sub(r'class="ni on"','class="ni"',nav)
    nav2=nav2.replace('class="ni on ','class="ni ')
    # trouver le bouton
    pat=re.compile(r'<button class="ni( [^"]*)?"([^>]*)>((?:(?!</button>).)*?<span class="nl">%s</span>.*?)</button>'%re.escape(libelle),re.S)
    mm=pat.search(nav2)
    assert mm,'menu_on: entrée absente '+libelle
    new='<button class="ni on%s"%s>%s</button>'%(mm.group(1) or '',mm.group(2),mm.group(3))
    nav2=nav2[:mm.start()]+new+nav2[mm.end():]
    return s[:m.start()]+nav2+s[m.end():]

def main_inner(s,nouveau_html):
    """remplace le contenu de <main class="main" id="main">...</main>"""
    m=re.search(r'(<main class="main" id="main">)(.*?)(</main>)',s,re.S)
    assert m
    return s[:m.start(2)]+nouveau_html+s[m.end(2):]

def get_main(s):
    m=re.search(r'<main class="main" id="main">(.*?)</main>',s,re.S)
    return m.group(1)

def sans_fenetre(s):
    i=s.find('<div class="voile')
    if i<0: return s
    return s[:i]+'</div></body></html>'

def avec_fenetre(s,voile):
    s=sans_fenetre(s)
    assert s.endswith('</div></body></html>'),repr(s[-60:])
    s=s[:-len('</div></body></html>')]+voile+'</div></body></html>'
    s=s.replace('<div class="shell">','<div class="shell" inert>').replace('<div class="shell" inert="">','<div class="shell" inert>')
    return s

def sans_inert(s):
    return s.replace('<div class="shell" inert="">','<div class="shell">').replace('<div class="shell" inert>','<div class="shell">')

OK_SVG='<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.8 2.8L16.2 9.5"/></svg>'
def alerte_ok(texte):
    return '<div class="alerte alerte--ok" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>'%(OK_SVG,texte)

def ico(path,size=22):
    return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'%(size,size,path)
X_PATH='M6 18 18 6M6 6l12 12'
P={
 'corbeille':'m14.74 9-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 0 1-2.244 2.077H8.084a2.25 2.25 0 0 1-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 0 0-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 0 1 3.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 0 0-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 0 0-7.5 0',
 'pause':'M15.75 5.25v13.5m-7.5-13.5v13.5',
 'lecture':'M5.25 5.653c0-.856.917-1.398 1.667-.986l11.54 6.347a1.125 1.125 0 0 1 0 1.972l-11.54 6.347a1.125 1.125 0 0 1-1.667-.986V5.653Z',
 'retour':'M9 15 3 9m0 0 6-6M3 9h12a6 6 0 0 1 0 12h-3',
 'avion':'M6 12 3.269 3.125A59.769 59.769 0 0 1 21.485 12 59.768 59.768 0 0 1 3.27 20.875L5.999 12Zm0 0h7.5',
 'crayon':'m16.862 4.487 1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L10.582 16.07a4.5 4.5 0 0 1-1.897 1.13l-2.685.8.8-2.685a4.5 4.5 0 0 1 1.13-1.897l8.932-8.931Zm0 0L19.5 7.125M18 14v4.75A2.25 2.25 0 0 1 15.75 21H5.25A2.25 2.25 0 0 1 3 18.75V8.25A2.25 2.25 0 0 1 5.25 6H10',
 'cle':'M15.75 5.25a3 3 0 0 1 3 3m3 0a6 6 0 0 1-7.029 5.912c-.563-.097-1.159.026-1.563.43L10.5 17.25H8.25v2.25H6v2.25H2.25v-2.818c0-.597.237-1.17.659-1.591l6.499-6.499c.404-.404.527-1 .43-1.563A6 6 0 1 1 21.75 8.25Z',
 'calendrier':'M6.75 3v2.25M17.25 3v2.25M3 18.75V7.5a2.25 2.25 0 0 1 2.25-2.25h13.5A2.25 2.25 0 0 1 21 7.5v11.25m-18 0A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75m-18 0v-7.5A2.25 2.25 0 0 1 5.25 9h13.5A2.25 2.25 0 0 1 21 11.25v7.5',
 'coche':'m4.5 12.75 6 6 9-13.5',
 'cadenas':'M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z',
}
def fenetre(titre_,sous,icone,corps,bouton,bouton_ico=None,tonalite='',danger=False,largeur=None,role='dialog',pied_extra=''):
    ic_cls='fenetre__icone'+(' fenetre__icone--'+tonalite if tonalite else '')
    stl=' style="width:min(%s,100%%)"'%largeur if largeur else ''
    bico=ico(P[bouton_ico],18) if bouton_ico else ''
    bcls='bouton bouton--danger' if danger else 'bouton bouton--principal'
    return ('<div class="voile voile--centre"><section class="fenetre"%s role="%s" aria-modal="true" aria-labelledby="titre-fenetre">'
     '<div class="fenetre__tete"><span class="%s">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div>'
     '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div>'
     '<div class="fenetre__corps">%s</div>'
     '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="%s" href="#">%s%s</a></div></section></div>')%(
       stl,role,ic_cls,ico(P[icone]),titre_,sous,ico(X_PATH,20),corps,bcls,bico,bouton)

def champ_code(valeur='482 917',aide='Confirmez avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe.'):
    return ('<div class="confirmation">'+ico(P['cadenas'],20)+'<div class="confirmation__corps"><div class="champ"><label class="champ__libelle" for="confirmation">Code de votre application d’authentification</label>'
      '<input class="champ__saisie champ__saisie--chiffres" id="confirmation" name="confirmation" type="text" value="%s" inputmode="numeric" placeholder="000 000" aria-describedby="confirmation-aide">'
      '<p class="champ__aide" id="confirmation-aide">%s</p></div></div></div>')%(valeur,aide)

def lien(page,libelle,cible):
    if page not in _vus:
        _vus.add(page); _LP[page]=[]
    _LP[page].append({'page':page,'libelle':libelle,'cible':cible})
    json.dump(_LP,open(_FL,'w',encoding='utf-8'),ensure_ascii=False)

def sauver_liens():
    LIENS=[x for v in _LP.values() for x in v]
    json.dump(LIENS,open(W+'lots/%s-liens.json'%LOT,'w'),ensure_ascii=False,indent=1)

LISEZ=[]  # lignes du LISEZMOI
def lz(id_,dossier,page,titre_,compte,sorte,montre,regles):
    _ZP[page]=[id_,dossier,page,titre_,compte,sorte,montre,regles]
    json.dump(_ZP,open(_FZ,'w',encoding='utf-8'),ensure_ascii=False)

def finir(s):
    s=nettoyer_marques(s)
    return s

RULES='/home/user/piliqiediteur/.claude/rules/'
_cache={}
def num(fichier,fragment):
    """numéro de ligne (1-based) de la première ligne du fichier de règles contenant le fragment"""
    if fichier not in _cache: _cache[fichier]=open(RULES+fichier,encoding='utf-8').read().split('\n')
    for i,l in enumerate(_cache[fichier],1):
        if fragment in l: return i
    raise AssertionError('règle introuvable %s : %s'%(fichier,fragment))
def R(fichier,*fragments):
    """« fichier l. a et l. b » pour des fragments de lignes"""
    ns=[num(fichier,f) for f in fragments]
    if len(ns)==1: return '%s l. %d'%(fichier,ns[0])
    return '%s l. %s et l. %d'%(fichier,', l. '.join(str(n) for n in ns[:-1]),ns[-1])

def net_str(t):
    """nettoyer_marques pour un morceau de HTML sans bande"""
    t=re.sub(r'\sdata-etiquette="[^"]*"','',t)
    def cl(mm):
        cls=[c for c in mm.group(1).split() if c not in ('ajout','ajout-col','ajout-ligne','correction','correction--ligne','correction--bloc','correction--suite')]
        return 'class="%s"'%' '.join(cls) if cls else ''
    t=re.sub(r'class="([^"]*)"',cl,t)
    t=re.sub(r'<span style="outline:2px dashed[^"]*">(.*?)</span>',r'\1',t,flags=re.S)
    return t

def texte(h):
    return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',h)).strip()

DOSSIER_CIBLE={'0427':'13:N13.4-comptabilite-assistant-brouillard','0512':'13:N13.4-comptabilite-lien-insuffisant','0388':'16:R16.1-synthese-client-non-lie',
 '0633':'13:N13.4-comptabilite-tenue-par-le-cabinet-banque','0641':'14:R14.1-ticket-ouvert','0655':'14:R14.1-suivi-des-pieces','0702':'13:N13.2-dossier-sans-signataire-membre','0731':'13:R13.3-dossier-lien-termine'}
MOTEUR='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'
def dec_source(partie,page):
    """décisions de la maquette cliquable pour les éléments d'une page existante : libellé -> [cibles]"""
    d=json.load(open(MOTEUR+partie+'/decisions.json',encoding='utf-8'))['elements']
    r={}
    for x in d:
        if x.get('page')!=page: continue
        t=x['decision']
        if t=='page': c=partie+':'+x['cible']
        elif t=='hors': c=x.get('cible_hors')
        elif t=='affichage': c='affichage'
        else: c=None
        if c: r.setdefault(x['libelle'].strip(),[]).append(c)
    return r
def liens_main(page,main,dossier_cible=None,echanges='15:R15.1-echanges-consultation',autres=None,source=None,tolere=False):
    """liens de tous les boutons du contenu principal d'une page nouvelle (page = nom de la page)"""
    dc=dict(DOSSIER_CIBLE); dc.update(dossier_cible or {})
    autres=autres or {}
    dsrc=dec_source(*source) if source else {}
    pat=re.compile(r'class="code13">(\d{4})<|<a class="(?:bouton|lien-discret|lien)[^"]*" href="#">(.*?)</a>|<button class="filtre[^"]*">([^<]*)<span class="filtre__nombre">|<button class="filtre[^"]*">([^<]*)</button>|<input type="search"[^>]*aria-label="([^"]*)"|<summary[^>]*aria-label="([^"]*)"|<button type="button" class="interrupteur"[^>]*aria-label="([^"]*)"|<span class="select13[^"]*"[^>]*><span>(Établissement de facturation : tous)</span>',re.S)
    code=None; vus=[]
    for m in pat.finditer(main):
        if m.group(1): code=m.group(1); continue
        if m.group(2) is not None:
            lib=texte(m.group(2))
            if lib in autres: c=autres[lib]
            elif lib=='Ouvrir les échanges': c=echanges
            elif lib in ('Ouvrir','Ouvrir le dossier') and code in dc:
                c=dc[code]
            elif lib in dsrc: c=dsrc[lib][0]
            elif tolere: print('  (sans lien noté) %s : %s'%(page[:40],lib)); continue
            else: raise AssertionError('bouton sans cible : '+lib)
            vus.append((lib,c)); continue
        for g in (3,4,5,6,7,8):
            if m.group(g):
                vus.append((texte(m.group(g)),'affichage')); break
    for lib,c in vus: lien(page,lib,c)
    return vus
