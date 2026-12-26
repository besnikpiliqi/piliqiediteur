"""Fait vitrine/ (le site à plat, une seule adresse) et vérifie chaque lien et chaque ancre. python3 -I src/liens.py"""
import re,os,sys,shutil,glob
D=os.path.dirname(os.path.dirname(os.path.abspath(sys.argv[0])))+'/'; S=D+'site/'; V=D+'vitrine/'; EC=D+'../maquette/maquette-et-cahier/en-cours/'
if os.path.isdir(V): shutil.rmtree(V)
os.makedirs(V)
for d in ('images','polices'): shutil.copytree(S+d,V+d)
shutil.copy(S+'favicon.svg',V); pages=sorted(os.path.basename(p) for p in glob.glob(S+'*.html'))
for p in pages:
    s=open(S+p,encoding='utf-8').read()
    s=s.replace('../images-module-1d/images-module-25-','').replace('../images-module-2b/','').replace('../images-module-2/','').replace('SP1-accueil.html','index.html')
    if p=='SP1-accueil.html': s=s.replace('</title>','</title>\n<meta name="claude:search" content="Site public de PILIQI, logiciel français de facturation, caisse, TVA et comptabilité : accueil, fonctions, métiers, facture électronique, caisse sécurisée, abonnements, cabinets, aide et pages légales. Fond indigo, touches jaunes, titres larges.">',1)
    open(V+('index.html' if p=='SP1-accueil.html' else p),'w',encoding='utf-8').write(s)
for d,f in (('images-module-2/','A2-inscription-siren.html'),('images-module-2b/','C1-connexion-v2.html')): shutil.copy(EC+d+f,V)
shutil.copy(EC+'images-module-1d/images-module-25-E25.5-aide-et-contact-formulaire.html',V+'E25.5-aide-et-contact-formulaire.html')
for f in ('A2-inscription-siren.html','C1-connexion-v2.html','E25.5-aide-et-contact-formulaire.html'):
    t=open(V+f,encoding='utf-8').read()
    t=re.sub(r'((?:href|src)=")\.\./(?:site-public|images-module-2b|images-module-2)/',r'\1',t).replace('"SP1-accueil.html','"index.html'); open(V+f,'w',encoding='utf-8').write(t)
ids={}; mal=[]; n=0
for p in os.listdir(V):
    if p.endswith('.html'): ids[p]=set(re.findall(r'\sid="([^"]+)"',open(V+p,encoding='utf-8').read()))
for p in ids:
    s=open(V+p,encoding='utf-8').read()
    for h in re.findall(r'(?:href|src|srcset)="([^"]+)"',s):
        n+=1
        if h.startswith(('https:','data:')): continue
        f,_,a=h.partition('#'); f=f or p
        if not os.path.exists(V+f): mal.append((p,h,'fichier absent'))
        elif a and f.endswith('.html') and a not in ids[f]: mal.append((p,h,'ancre absente'))
    if '[[' in s: mal.append((p,'raccourci','resté'))
print(len(ids),'pages',n,'liens',len(mal),'faux'); [print(x) for x in sorted(set(mal))]
print('taille',sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(V) for f in fs)//1024,'Ko')
vus=set().union(*[set(re.findall(r'src(?:set)?="images/([^"]+)"',open(V+p,encoding='utf-8').read())) for p in ids]); print('images jamais montrées',sorted(set(os.listdir(V+'images'))-vus))
