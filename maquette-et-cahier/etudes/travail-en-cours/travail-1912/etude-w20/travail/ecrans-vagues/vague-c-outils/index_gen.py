"""Pages d'index des images : une par dossier images-module-*, faite de ses pages et de rien d'autre.
usage : python3 -I index_gen.py <dossier de sortie, « place » pour écrire à leur place>"""
import csv,glob,html,os,re,sys
from multiprocessing import Pool
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'); import commun
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
CSS=''':root{--f:#f7f8fc;--c:#fff;--t:#14163a;--d:#565a7d;--b:#dfe2f0;--a:#4f46e5}
@media(prefers-color-scheme:dark){:root{--f:#0e1024;--c:#171a33;--t:#eceefb;--d:#a5a9cc;--b:#2b2f52;--a:#a5b4fc}}
*{box-sizing:border-box}body{margin:0;background:var(--f);color:var(--t);font:16px/1.55 system-ui,sans-serif}
main{max-width:1240px;margin:0 auto;padding:32px max(4vw,16px)}h1{font-size:32px;line-height:1.2;margin:0 0 4px}
.chapeau,.fichier,figcaption{color:var(--d)}.fichier{font-size:13px;overflow-wrap:anywhere}.groupe{font-size:22px;margin:48px 0 12px}
a{color:var(--a)}nav ul{columns:3 280px;padding:0;margin:20px 0 0;list-style:none;font-size:14px}nav li{break-inside:avoid;margin:0 0 6px}
.ecran{background:var(--c);border:1px solid var(--b);border-radius:14px;padding:20px;margin:0 0 20px;scroll-margin-top:16px;content-visibility:auto;contain-intrinsic-size:auto 640px}
.ecran__tete{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline}h3{font-size:18px;margin:0}
.ecran p{margin:6px 0 14px}.grille{display:grid;grid-template-columns:3fr 1fr;gap:16px;align-items:start}figure{margin:0;min-width:0}
figcaption{font-size:13px;margin-bottom:4px}img{display:block;width:100%;height:auto;border:1px solid var(--b);border-radius:8px}
.cadre{max-height:560px;overflow:auto;border-radius:8px}details{margin-top:14px}summary{cursor:pointer;color:var(--a)}details .grille{margin-top:12px}
@media(max-width:640px){.grille{grid-template-columns:1fr}}'''
PRIMES=('clair-1280','clair-390','sombre-1280','sombre-390')
def lire(p):
    t=open(p,encoding='utf-8',errors='ignore').read(); n=os.path.basename(p)[:-5]
    m=re.search(r'<title>(.*?)</title>',t,re.S); ti=re.sub(r'\s+',' ',html.unescape(m[1])).strip() if m else n
    ti=re.sub(r'\s*[·|—-]\s*(PILIQI|Piliqi)\s*$','',ti) or n
    a=re.search(r'class="annotation__liste"[^>]*>\s*<li[^>]*>(.*?)</li>',t,re.S); ph=''
    if a:
        ph=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',a[1]))).strip()
        ph=re.sub(r'\s*\((?:[^()]*\.md[^()]*)\)','',ph).replace(' .','.').strip()
    return n,ti,ph,[v for v in PRIMES if os.path.exists(p[:-5]+'-'+v+'.webp')]
HIST=re.compile(r"inchang|ajout|retir|remplac|désormais|chang|ancien|tel qu|accepté|proposé|remarque|\\bQ\\w*\\d|choix [a-d]\\b|corrig|redessin|maquette|\\(v\\d\\)|\\bv\\d\\b|même page|reste de|mon cabinet|cabinet comptable|nouveau dossier|formule|\\bR\\d|\\bAPI\\b|webhook|\\blot\\b|\\bpartie \\d|revue|directement dans",re.I)
TABLE={r['page_vivante'].removesuffix('.html'):r['sorte'] for r in csv.DictReader(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-c-table.tsv',encoding='utf-8'),delimiter='\t')}
H1={'1':'Module 1 · écrans de la société','1c':'Menus selon les autorisations','2b':'Module 2b · inscription, connexion et conditions générales','2c':'Module 2c · comptes, postes et appareils','2d':'Vérification du cabinet','11':'Partie 11 · tableaux de bord, téléchargements par période et comptabilité de la société','15':'Partie 15 · échanges entre le comptable et la société','20b':'Partie 20 (suite) · zones de dépôt et pièces','22':'Partie 22 · contrôles, livre de police et données personnelles','26b':'Partie 26 (suite)','26c':'Partie 26 (fin)'}
def faire(d):
    mod=os.path.basename(d); nn=mod[len('images-module-'):]
    if nn=='1d' or not os.path.exists(d+'/index.html'): return None
    old=open(d+'/index.html',encoding='utf-8').read(); G,L=commun.galerie(nn); e=html.escape
    # la page en vigueur : celle de images-module-1d si elle existe, sinon celle du dossier
    def source(n):
        for q in (E+'images-module-1d/'+mod+'-'+n,d+'/'+n):
            if os.path.exists(q+'.html'): return q
    L=[x for x in L if source(x['page'])]
    C=re.compile(r'\s+—\s+[A-ZÀ-Ý«].*$|\s:\s.*$')
    for g in G:
        g['titre']=re.sub(r'\s*\((?:\d+[^()]*|lot [^()]*)\)$','',C.sub('',g['titre'])).strip()
        g['titre']=g['titre'].replace('« Mon cabinet »','« Mon expert-comptable »').replace('Cabinet comptable','Mon expert-comptable').replace('Corrections proposées','Écrans').replace('Ajouts','Autres écrans')
    h1=re.search(r'<h1[^>]*>(.*?)</h1>',old,re.S); h1=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',h1[1]))).strip() if h1 else 'Écrans du module '+nn; h1=H1.get(nn,h1)
    img=lambda rel,v,ti:f'<figure><figcaption>{"Clair" if "clair" in v else "Sombre"} · {v.split("-")[1]} px</figcaption><div class="cadre"><img loading="lazy" src="{e(rel)}-{v}.webp" alt="{e(ti)}, {v.replace("-",", ")} px"></div></figure>'
    som=[]; corps=[]; g0=None; sans=0
    for x in L:
        n,ti,ph,V=lire(source(x['page'])+'.html'); q=source(x['page']); rel=os.path.relpath(q,d); n=x['page']; s=TABLE.get(mod+'/'+n) or TABLE.get('images-module-1d/'+mod+'-'+n)
        if x['titre'] and s!='corriger' and not HIST.search(x['titre']): ti=x['titre']
        if not ph and s!='corriger' and not HIST.search(x['desc']): ph=x['desc']
        if HIST.search(ph) and s!='corriger': ph=''
        sans+=not ph
        if x['groupe'] is not None and x['groupe']!=g0:
            g0=x['groupe']; g=G[g0]; b='h3' if g['id'].startswith('sec-') else 'h2'; corps.append(f'<{b} class="groupe" id="{e(g["id"])}">{e(g["titre"])}</{b}>'); som.append(f'<li><a href="#{e(g["id"])}">{e(g["titre"])}</a></li>')
        cl=''.join(img(rel,v,ti) for v in V if v.startswith('clair')); so=''.join(img(rel,v,ti) for v in V if v.startswith('sombre'))
        corps.append(f'<section class="ecran" id="{e(n)}"><div class="ecran__tete"><h3>{e(ti)}</h3><span class="fichier">{e(n)}</span></div>'
          f'<p>{e(ph)+" " if ph else ""}<a href="{e(rel)}.html">Ouvrir la page</a></p>'+(f'<div class="grille">{cl}</div>' if cl else '')+(f'<details><summary>En sombre</summary><div class="grille">{so}</div></details>' if so else '')+'</section>')
    s=(f'<!doctype html>\n<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(h1)}</title>\n<style>{CSS}</style></head>\n<body><main><h1>{e(h1)}</h1>\n'
       f'<p class="chapeau">{len(L)} écrans, avec des données fictives fixes.</p>\n<nav aria-label="Sommaire"><ul>'+'\n'.join(som)+'</ul></nav>\n'+'\n'.join(corps)+'\n</main></body></html>\n')
    o=(d if sys.argv[1]=='place' else os.path.join(sys.argv[1],mod)); os.makedirs(o,exist_ok=True); open(o+'/index.html','w',encoding='utf-8').write(s)
    return mod,len(L),len(som),sans,h1,[g['titre'] for g in G if HIST.search(g['titre'])]
if __name__=='__main__':
    with Pool(8) as P: R=[r for r in P.map(faire,sorted(glob.glob(E+'images-module-*')),chunksize=1) if r]
    print(sum(r[1] for r in R),'pages,',len(R),'index ; sans phrase',sum(r[3] for r in R))
    for r in R: print(r[0],r[1],'écrans,',r[2],'groupes ·',r[4],*(['· à relire :']+r[5] if r[5] else []))
