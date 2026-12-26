"""Pages de la société : « Mon expert-comptable » et « Échanges », aucun autre écran du comptable.
python3 -I travail/corrige_comptable.py --essai | --ecrit ; liste des pages dans /dev/shm/ed/changees2.txt"""
import re,sys,glob,os,json,shutil
from collections import Counter
R='/tmp/claude-0/s/776445562285/scratchpad/'; E=R+'maquette/maquette-et-cahier/en-cours/'; O=R+'retires/vague-c/'
ECRIT='--ecrit' in sys.argv; C=Counter()
def lire(p):
    t=open(E+p,encoding='utf-8').read(); i=t.index('<body'); return t[:i],t[i:]
def sub(b,a,z,quoi,n=0):
    b,k=re.subn(a,z,b,count=n,flags=re.S); C[quoi]+=k; return b
def nav(b): i=b.index('<nav aria-label="Menu principal"'); return i,b.index('</nav>',i)+6
ALLUME=r'<button class="ni on"[^>]*>(?:(?!</button>).)*?<span class="nl">([^<]*)'
SVG=r'<svg(?:(?!</svg>).)*?</svg>\s*'
def donneur(entree):
    for p in sorted(glob.glob(E+'images-module-*/*.html')):
        if '/depart-' in p or 'index' in p: continue
        t=open(p,encoding='utf-8',errors='replace').read(); b=t[t.find('<body'):]
        if 'S. Haddad' not in b or 'Administration de la société' not in b or 'Propriétaire · SAS Mobile Express' not in b or '<nav aria-label="Menu principal"' not in b: continue
        i,j=nav(b); n=b[i:j]
        if 'Avec votre cabinet' in n or 'Mon expert-comptable' not in n: continue
        if re.findall(ALLUME,n,re.S)==[entree]: return n,p[len(E):]
    raise SystemExit('aucun menu pour '+entree)
ONGLETS='<div class="filtres" style="margin-bottom:14px">'+''.join(f'<button class="filtre{" filtre--actif" if a else ""}" type="button">{x}<span class="filtre__nombre">{n}</span></button>' for x,n,a in (('Fils',3,0),('Demandes','%d',1),('Questions',1,0),('Vos dépôts',5,0)))+'</div>'
def page(p,b):
    # en-tête « Mon cabinet · … »
    b=sub(b,r'<div class="eyebrow[^"]*">'+SVG+r'Mon cabinet · Cabinet Exemple</div>','',"en-tête")
    if re.search(r'(N15\.3-repondre|N15\.2-signature|F15\.7-089|E15\.2-089)',p):
        n=len(re.findall(r'<section class="card rqc',b)) or 5
        b=sub(b,r'<h1>À faire</h1>','<h1>Échanges</h1>','titre « Échanges »',1)
        i=b.index('<h1>Échanges</h1>'); j=b.index('</header>',i)+9
        if 'class="filtres"' not in b[j:j+40]: b=b[:j]+ONGLETS%n+b[j:]
        if '<nav aria-label="Menu principal"' in b:
            i,j=nav(b); m=b[i:j]
            m=re.sub(r'(<button class="ni) on("[^>]*>(?:(?!</button>).)*?<span class="nl">Tableau de bord)',r'\1\2',m,flags=re.S)
            m,k=re.subn(r'<button class="ni("[^>]*>(?:(?!</button>).)*?<span class="nl">Échanges<)',r'<button class="ni on\1',m,flags=re.S); assert k==1,(p,k); b=b[:i]+m+b[j:]; C['menu « Échanges »']+=1
    if re.search(r'E15\.7-075-administrateur',p): b=sub(b,r'(<h3>'+SVG+r')Mon cabinet(</h3>)',r'\1Échanges\2','carte du tableau de bord')
    # carte du tableau de bord
    b=sub(b,r'(<h3>'+SVG+r')Cabinet comptable(</h3>)',r'\1Mon expert-comptable\2','carte du tableau de bord')
    b=sub(b,r'(<button class="fi-lk u"[^>]*>)Cabinet comptable : ',r'\1','carte du tableau de bord')
    for a,z in (('Prévenir mon cabinet','Prévenir mon expert-comptable'),('Partager avec mon cabinet','Partager avec mon expert-comptable')):
        b=sub(b,a,z,z)
    # relevés importés
    if re.search(r'E10\.7-banque-du-cabinet',p):
        b=sub(b,'Votre compte professionnel, synchronisé chaque jour\\.','Votre compte professionnel : les relevés que vous importez.' if 'aucun' in p or 'non-partagee' in p else 'Relevés importés jusqu’au 02/12/2027.','banque')
        b=sub(b,'Solde au 03/12/2027','Solde au dernier relevé, le 02/12/2027','banque')
    e={'N10.1-fenetre-charges-d-une-case':'Charges','N10.7-ecran-registres-occasions-menu-sh-s-haddad-propr':'Stock et occasions','N26.2-annulation-nomination-responsable-administrateur':'Tableau de bord'}.get(os.path.basename(p)[:-5])
    if e and 'Avec votre cabinet' in b:
        n,d=donneur(e); i,j=nav(b); b=b[:i]+n+b[j:]; C['menu entier']+=1; print('  menu',p,'<-',d)
    return b
ret=sorted(json.load(open('/dev/shm/ed/revenues.json')))+['images-module-10/F10.7-banque-sous-mon-cabinet.html']
import csv; vifs={r['chemin'] for r in csv.DictReader(open(R+'plan-parties/donnees/ecrans-presents.tsv',encoding='utf-8'),delimiter='\t')}; ch=[]
for q in sorted(glob.glob(E+'images-module-*/*.html')):
    p=q[len(E):]
    if '/depart-' in p or p.endswith('index.html') or p in ret or p not in vifs: continue
    t=open(q,encoding='utf-8',errors='replace').read()
    if not re.search('Mon cabinet · Cabinet Exemple|Cabinet comptable</h3>|(?:Prévenir|Partager avec) mon cabinet|Avec votre cabinet|</svg>\\s*Mon cabinet</h3>|synchronisé chaque jour',t): continue
    h,b=lire(p); n=page(p,b); h2=re.sub('(<title>[^<]*)(Prévenir|Partager avec) mon cabinet',r'\1\2 mon expert-comptable',h)
    if n!=b or h2!=h:
        ch.append(p)
        if ECRIT: open(q,'w',encoding='utf-8').write(h2+n)
for k,v in C.items(): print(v,k)
print(len(ch),'pages')
if ECRIT:
    open('/dev/shm/ed/changees2.txt','w').write('\n'.join(ch)+'\n'); n=0
    for p in ret:
        for g in glob.glob(E+p[:-5]+'.html')+glob.glob(E+p[:-5]+'-clair-*.webp')+glob.glob(E+p[:-5]+'-sombre-*.webp'):
            o=O+os.path.relpath(g,E); os.makedirs(os.path.dirname(o),exist_ok=True)
            assert not os.path.exists(o),o; shutil.move(g,o); n+=1
    print(len(ret),'pages retirées,',n,'fichiers')
