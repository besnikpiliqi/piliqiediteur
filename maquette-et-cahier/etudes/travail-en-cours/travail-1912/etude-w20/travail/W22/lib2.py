import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from lib import *
import html as _h
M='methodes-du-cabinet.md'; EQ='equipe-du-cabinet.md'
REGISTRE=W+'travail/W22/registre.json'
def registre_ajoute(d):
    try: r=json.load(open(REGISTRE,encoding='utf-8'))
    except Exception: r={}
    r[d['page']]=d
    json.dump(r,open(REGISTRE,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
def ico(path,w=18):
    return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'%(w,w,path)
CHECK=ico('m4.5 12.75 6 6 9-13.5')
PLUS=ico('M12 4.5v15m7.5-7.5h-15')
INFO=ico('M12 11v5.25M12 7.75h.01M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z',20)
OKI=ico('m4.5 12.75 6 6 9-13.5',20)
WARN=ico('M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z',20)
CHEV_D=ico('m8.25 4.5 7.5 7.5-7.5 7.5',16)
def past(c,t): return '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span>'%(c,t)
def alerte(kind,texte,role=None):
    ic={'ok':OKI,'danger':WARN,'attention':WARN,'info':INFO}[kind]
    return '<div class="alerte alerte--%s" role="%s">%s<div class="alerte__texte"><p>%s</p></div></div>'%(kind,role or ('status' if kind in('ok','info') else 'alert'),ic,texte)
def btn(t,kind='secondaire',petit=False,icone='',href='#',attr=''):
    return '<a class="bouton bouton--%s%s" href="%s"%s>%s%s</a>'%(kind,' bouton--petit' if petit else '',href,attr,icone,t)
def mono(t): return '<span class="mono13">%s</span>'%t
def cell(lib,contenu,droite=False):
    return '<div data-l="%s" role="cell"%s>%s</div>'%(lib,' class="tab13__droite"' if droite else '',contenu)
def table(cols,tetes,lignes,aria,classe='tab13 tab15'):
    h=''.join('<span role="columnheader">%s</span>'%t for t in tetes)
    return '<div class="%s" style="--cols:%s" role="table" aria-label="%s"><div class="tab13__tete" role="row">%s</div>%s</div>'%(classe,cols,aria,h,''.join(lignes))
def ligne(cells,grise=False):
    return '<div class="tab13__ligne%s" role="row">%s</div>'%(' tab13__ligne--grise' if grise else '',''.join(cells))
def carte(titre,corps,tete_extra=''):
    return '<section class="carte"><div class="carte__tete"><h2 class="carte__titre">%s</h2>%s</div>%s</section>'%(titre,tete_extra,corps)
def champ(lib,idf,val='',aide='',type_='text',ph='',erreur=False,lecture=False,largeur=''):
    aide_=('<p class="champ__aide">%s</p>'%aide) if aide else ''
    return '<div class="champ"%s><label class="champ__libelle" for="%s">%s</label><input class="champ__saisie%s" id="%s" name="%s" type="%s" value="%s"%s autocomplete="off"%s>%s</div>'%(
      (' style="%s"'%largeur) if largeur else '',idf,lib,' champ__saisie--erreur' if erreur else '',idf,idf,type_,_h.escape(val,quote=True),(' placeholder="%s"'%ph) if ph else '',' readonly' if lecture else '',aide_)
def select(lib,idf,options,sel,aide=''):
    o=''.join('<option%s>%s</option>'%(' selected' if x==sel else '',x) for x in options)
    return '<div class="champ"><label class="champ__libelle" for="%s">%s</label><select class="champ__saisie" id="%s" name="%s">%s</select>%s</div>'%(idf,lib,idf,idf,o,('<p class="champ__aide">%s</p>'%aide) if aide else '')
def texte(lib,idf,val='',aide='',rows=4,ph=''):
    return '<div class="champ"><label class="champ__libelle" for="%s">%s</label><textarea class="champ__saisie m22-texte" id="%s" name="%s" rows="%d"%s>%s</textarea>%s</div>'%(idf,lib,idf,idf,rows,(' placeholder="%s"'%ph) if ph else '',_h.escape(val),('<p class="champ__aide">%s</p>'%aide) if aide else '')
def case(idf,txt,coche,petit=''):
    return '<label class="case13" for="%s"><input type="checkbox" id="%s" name="%s"%s><span>%s%s</span></label>'%(idf,idf,idf,' checked' if coche else '',txt,('<small>%s</small>'%petit) if petit else '')
CSS22='''
.m22-texte{min-height:96px;height:auto;padding:10px 12px;resize:vertical;line-height:21px}
.m22-grille2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 18px}
@media (max-width:640px){.m22-grille2{grid-template-columns:minmax(0,1fr)}}
.m22-pile{display:grid;gap:14px;min-width:0}
.m22-barre{display:flex;flex-wrap:wrap;align-items:center;gap:10px 12px;justify-content:space-between}
.m22-barre--fin{justify-content:flex-end}
.m22-vide{margin:0;padding:22px 16px;text-align:center;font-size:14.5px;line-height:22px;color:var(--tx2);border-radius:12px;background:var(--m1-fond-doux)}
.m22-gestes{display:flex;flex-wrap:wrap;gap:6px;justify-content:flex-end}
.m22-ligne{display:grid;grid-template-columns:minmax(0,1.4fr) 100px minmax(0,1.3fr) 250px auto;gap:8px 10px;align-items:start;padding:10px 12px;border-radius:12px;background:var(--m1-fond-doux)}
.m22-ligne .champ{gap:4px}
.m22-ligne .champ__libelle{font-size:12px;color:var(--tx2)}
.m22-ligne__fin{display:flex;align-items:flex-end;height:100%;padding-top:20px}
@media (max-width:640px){.m22-ligne{grid-template-columns:minmax(0,1fr)}.m22-ligne__fin{padding-top:0}}
.m22-total{display:flex;flex-wrap:wrap;gap:8px 22px;padding:10px 14px;border-radius:12px;background:var(--m1-fond-doux);font-size:14px;line-height:20px;color:var(--tx)}
.m22-total b{font-weight:650;font-variant-numeric:tabular-nums}
.m22-lecture{display:grid;gap:8px;padding:14px 16px;border-radius:14px;background:var(--m1-fond-doux)}
.m22-lecture h3{margin:0;font-size:14px;line-height:20px;font-weight:650;color:var(--tx)}
.m22-lecture ul{margin:0;padding-left:18px;display:grid;gap:3px;font-size:13.5px;line-height:19px;color:var(--tx2)}
.m22-rub{display:grid;gap:6px}
.m22-rub__tete{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 12px;align-items:baseline}
.m22-rub__compteur{font-size:12.5px;line-height:17px;color:var(--tx2);font-variant-numeric:tabular-nums}
.m22-fil{font-size:13px;line-height:19px;color:var(--tx2)}
.m22-sep{height:1px;background:var(--m1-trait);border:0;margin:2px 0}
.m22-bulle{display:inline-flex;gap:6px;align-items:center;font-size:12.5px;line-height:17px;color:var(--tx2);margin-top:6px}
.m22-num{font-variant-numeric:tabular-nums;white-space:nowrap}
.m22-nombre{text-align:right;font-variant-numeric:tabular-nums}
'''
def set_desc(s,d):
    return re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="%s">'%_h.escape(d,quote=True),s,count=1)
# fenêtre
_f=lire('images-module-16/N16.7-fenetre-designer-compte-plan-standard'); _jf=_f.rfind('</style>')
_k=_f.index('<span class="fenetre__icone">',_jf); ICONE=_f[_k:_f.index('</span>',_k)+7]
_k=_f.index('<button aria-label="Fermer"',_jf); FERMER=_f[_k:_f.index('</button>',_k)+9]
def fen(titre,sous,corps,pied,grande=False):
    if grande:
        return ('<div class="voile voile--centre voile--grande"><section class="fenetre fenetre--grande" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre"><div class="fenetre__tete">'+ICONE+'<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div>'%(titre,sous)+FERMER+'</div><div class="fenetre__corps">'+corps+'</div><div class="fenetre__pied">'+pied+'</div></section></div>')
    return ('<div class="voile voile--centre"><section class="fenetre fenetre--large" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre"><div class="fenetre__tete">'+ICONE+'<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div>'%(titre,sous)+FERMER+'</div><div class="fenetre__corps">'+corps+'</div><div class="fenetre__pied">'+pied+'</div></section></div>')
def pied(principal,icone=CHECK,secondaire='Annuler'):
    return btn(secondaire,'secondaire')+btn(principal,'principal',icone=icone)
def avec_fenetre(s,f):
    j=s.rfind('</style>'); a=s.index('</main></div>',j)+len('</main></div>')
    return s[:a]+f+s[a:]
def haute(s):
    return s.replace('</head>','<style>@media (max-width:640px){main.main{max-height:7000px;overflow:hidden}}</style></head>',1)
def finalise(s,titre_,lis,css=''):
    s=avec_css(s,CSS22+css)
    s=titre(s,titre_)
    s=sans_marques(s)
    s=vide_liste(s,''.join(lis))
    return s
def nouv(titre_court,quoi,regle): return nouveau_li(titre_court,quoi,regle)
def ajt(texte,regle): return ajout_li(texte,regle)
def donnees(t): return '<li><b>Données fixes</b> · %s.</li>'%t
def ecrit(dossier,nom,s,info):
    ecrire(dossier+nom,s)
    info=dict(info); info['page']=nom; info['dossier']=dossier.rstrip('/')
    registre_ajoute(info)
# ---- page cabinet (famille N16.7)
BASE16='images-module-16/N16.7-plan-standard-du-cabinet'
def cab_page(actif,contenu,avant_onglets=''):
    s=lire(BASE16)
    j=s.rfind('</style>')
    a=s.index('<main class="main" id="main">',j); b=s.index('</main>',a)+7
    main0=s[a:b]; entete=main0[:main0.index('</header>')+len('</header>')]
    new=avant_onglets+entete+onglets6(actif)+contenu+'</div></main>'
    if avant_onglets:
        new=main0[:main0.index('<div class="page-m1">')+len('<div class="page-m1">')]+avant_onglets+main0[main0.index('<header class="entete-page">'):main0.index('</header>')+len('</header>')]+onglets6(actif)+contenu+'</div></main>'
    return s[:a]+new+s[b:]
