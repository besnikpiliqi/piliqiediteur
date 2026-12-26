"""Range les pages acceptées dans la maquette et ajoute les entrées qui y mènent. Sans argument : essai ; --ecrit : écrit. Se rejoue sans doubler."""
import re,html,sys,os
R='/tmp/claude-0/s/776445562285/scratchpad/'; EC=R+'maquette/maquette-et-cahier/en-cours/'; D1=EC+'images-module-1d/'; W='--ecrit' in sys.argv
lire=lambda p:open(p,encoding='utf-8').read(); touche=[]
def ecrit(p,s,av=None):
    if s==av: return
    touche.append(p.replace(EC,''))
    if W: open(p,'w',encoding='utf-8').write(s)
# 1. pages neuves
S=R+'sans-comptable/images-module-11-N11.'; G=R+'graphiques/images-module-11-E11.1-graphiques-'
NEUVES=[S+x+'.html' for x in ('21-declaration-2035-a-preparer','21-declaration-2035-preparee','22-pieces-de-la-comptabilite','23-modeles-d-ecritures','23-ecriture-depuis-un-modele','24-regles-de-banque','25-editions')]+[G+x+'.html' for x in ('detail-d-un-mois','ecart-et-tendance','par-annee','par-trimestre')]
for p in NEUVES:
    s=lire(p)
    if 'N11.22' in p:
        n=s.count('Justificatif déposé'); s=s.replace('Justificatif déposé','Facture électronique reçue, pas encore importée'); print('N11.22 : justificatifs remplacés',n)
    d=D1+os.path.basename(p); ecrit(d,s,lire(d) if os.path.exists(d) else None)
# 2. six fenêtres
V=R+'v27/essai/'; F={'N18.7':'18','E21.2':'21','N26.21':'26'}
for f in sorted(os.listdir(V)):
    d=D1+'images-module-%s-%s'%(F[f.split('-')[0]],f); s=lire(V+f); ecrit(d,s,lire(d) if os.path.exists(d) else None)
# 3. menus et boutons
TROMBONE='<path stroke-linecap="round" stroke-linejoin="round" d="m18.4 12.7-7.7 7.7a4.5 4.5 0 0 1-6.4-6.4l10.4-10.4a3 3 0 1 1 4.3 4.3L8.6 18.3a1.5 1.5 0 0 1-2.1-2.1l7.8-7.8"/>'
SANS=('N11.1-tenue-par-mon-cabinet','N11.1-lien-termine','N11.1-tenue-hors-de-piliqi','N11.2-autre-tenue')
compte={}
def plus(k): compte[k]=compte.get(k,0)+1
for l in open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'):
    x=l.rstrip('\n').split('\t')
    if x[0]!='societe' or 'depart-' in x[7]: continue
    p=EC+x[7]; s=av=lire(p); i=s.find('<nav',s.find('<body'))
    if i<0: continue
    j=s.index('</nav>',i); n=s[i:j]; b=s.find('<main',i); tete=re.sub(r'<svg.*?</svg>','',s[s.index('<body'):b],flags=re.S)
    prop=re.search(r'Propriétaire · (SAS Mobile Express|EI Studio Marchal|Cabinet Exemple)',tete); fich=os.path.basename(p)
    if prop and not any(k in fich for k in SANS) and '>Écritures<' in n and '>Pièces<' not in n:
        m=None
        for m in re.finditer(r'<(button|a)\b[^>]*class="ni[^"]*"[^>]*>(?:(?!</\1>).)*?>Écritures</span>(?:(?!</\1>).)*?</\1>',n,re.S): pass
        if not m: print('menu non lu',p); continue
        t=m.group(0); t=re.sub(r'(<svg[^>]*>).*?(</svg>)',lambda q:q.group(1)+TROMBONE+q.group(2),t,count=1,flags=re.S).replace('>Écritures<','>Pièces<').replace(' aria-current="page"','').replace('class="ni on"','class="ni"')
        t=re.sub(r' (id|data-[a-z-]+)="[^"]*"','',t); n=n[:m.start()]+t+n[m.start():]; s=s[:i]+n+s[j:]; plus('menu')
    k=s.find('<main'); c=s[k:]
    if prop and re.match(r'(images-module-11-)?N11\.2-|N11\.17-page-ecritures',fich) and '>Saisir une écriture<' in c and 'Depuis un modèle' not in c:
        a='>Saisir une écriture</a>'; assert c.count(a)>=1,fich
        c=c.replace(a,a+'<a class="bouton bouton--secondaire" href="#">Depuis un modèle</a><a class="bouton bouton--secondaire" href="#">Modèles d’écritures</a>',1); plus('modèles')
    if re.match(r'(images-module-11-)?N11\.(5|12)-(balance|fenetre)|N11\.17-page-balance',fich) and '>Éditions<' not in c:
        h=c.index('</header>')+9; c=c[:h]+'<div class="filtres" style="margin-bottom:14px"><button class="filtre filtre--actif">Balance</button><button class="filtre">Éditions</button></div>'+c[h:]; plus('éditions')
    if prop and re.match(r'(images-module-11-)?N11\.7-',fich) and '>Importer un relevé</a>' in c and 'Règles d’affectation' not in c:
        a='>Importer un relevé</a>'; c=c.replace(a,a+'<a class="bouton bouton--secondaire" href="#">Règles d’affectation</a>',1); plus('règles')
    if fich.startswith('N11.17-page-cloture-exercice'):
        for a,r in (('Comptes annuels arrêtés','Déclaration 2035 préparée'),('Bilan, compte de résultat et annexe.','Recettes, dépenses et bénéfice.')):
            if a in c: c=c.replace(a,r); plus('étape 5')
    s=s[:k]+c; ecrit(p,s,av)
print(compte,len(touche),'pages'); open('/dev/shm/touche-29.txt','w').write('\n'.join(touche)+'\n')
