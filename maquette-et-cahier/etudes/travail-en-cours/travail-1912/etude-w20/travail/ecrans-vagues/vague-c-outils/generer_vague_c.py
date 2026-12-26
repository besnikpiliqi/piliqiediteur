# Écrit vague-c-table.tsv et contrôle tout ; usage : python3 -I generer_vague_c.py ; code 1 tant qu'il reste une erreur
import re, os, sys, csv, collections, glob
SC='/tmp/claude-0/s/776445562285/scratchpad/'; SO=SC+'etude-w20/travail/ecrans-vagues/'; ICI=SO+'vague-c-outils/'
EC=SC+'maquette/maquette-et-cahier/en-cours/'; RG='/home/user/piliqiediteur/.claude/rules/'
exec(open(SC+'vcg.py',encoding='utf8').read())
exec(open(ICI+'lignes_a.py',encoding='utf8').read()); exec(open(ICI+'lignes_b.py',encoding='utf8').read())
err=[]
def abr(p): return p.replace('images-remises-p1-p2','m-remises').replace('images-module-','m').replace('.html','')
AB={abr(p):p for p in VIV if not p.endswith('index.html')}
def trouve(k):
    if k[0]=='=': return [AB[k[1:]]] if k[1:] in AB else []
    if '*' in k:
        rx=re.compile('^'+'.*'.join(re.escape(x) for x in k.split('*'))); return [AB[a] for a in sorted(AB) if rx.match(a)]
    return [AB[a] for a in sorted(AB) if a.startswith(k)]
C169L=[p for n,p in re.findall(r'(?m)^\[(\d+)\] (\S+)',open(SC+'vc-liste.txt',encoding='utf8').read())]; assert len(C169L)==169
regles={}
for k,(f,n,m) in R.items():
    t=open(RG+f,encoding='utf8').read().replace('\u00a0',' ').split('\n')
    if n>len(t) or m not in t[n-1]: err.append('règle %s %s l.%d sans « %s » ; trouvé %s'%(k,f,n,m,[i+1 for i,x in enumerate(t) if m in x][:6]))
    regles[k]='%s:%d'%(f,n)
def compte(p):
    i=o.get(p); return re.sub(r'\s*\|\s*(\|\s*)?',', ',i['who']).strip(', ') if i and i['who'] else 'Visiteur ou destinataire, hors connexion'
corr={}
for x in L:
    if x[1]=='corriger':
        t=trouve(x[2])
        if not t: err.append('introuvable : %s %s'%(x[0],x[2]))
        if '*' not in x[2] and len(t)>1: err.append('ambigu : %s %s -> %s'%(x[0],x[2],[abr(z) for z in t][:4]))
        for z in t:
            if z in corr: err.append('deux fois : '+abr(z))
            corr[z]=x[0]
rows,pris,cibles,departs=[],{},[],[]
for lot,sorte,k,quoi,rg,cpt in L:
    rr=' ; '.join(regles[z] for z in rg)
    if sorte=='nouvelle':
        p='images-module-1d/'+k+'.html'
        if os.path.exists(EC+p): err.append('nouvelle déjà là '+p)
        dp=trouve({**DEP,**DEP2}[k.split('-')[0]])
        if len(dp)!=1: err.append('page de départ : %s %s'%(k,[abr(z) for z in dp][:4]))
        rows.append([p,lot,sorte,'','',quoi+(' Partir de %s.'%dp[0] if dp else ''),rr,cpt]); pris[p]=lot; departs.append((k,dp[0] if dp else '')); continue
    t=trouve(k)
    if sorte=='retirer':
        if '*' in k: t=[z for z in t if z not in corr]
        a_,b_=quoi.rsplit('@',1); c0=trouve(b_)
        if len(c0)!=1: err.append('cible : %s -> %s'%(b_,[abr(z) for z in c0][:4])); continue
        quoi=a_+c0[0]+'.'; cibles.append((k,c0[0]))
        if not t: err.append('introuvable : %s %s'%(lot,k))
        if '*' not in k and len(t)>1: err.append('ambigu (retirer) : %s -> %s'%(k,[abr(z) for z in t][:5]))
    for z in t:
        if z in pris: err.append('page dans deux lignes : %s (%s, %s)'%(abr(z),pris[z],lot)); continue
        pris[z]=lot; va,vf=VIV[z]; rows.append([z,lot,sorte,' '.join(va),' '.join(vf),quoi,rr,cpt or compte(z)])
ret={r[0] for r in rows if r[2]=='retirer'}
for k,c0 in cibles:
    if c0 in ret: err.append('cible retirée : %s -> %s'%(k,abr(c0)))
for k,c0 in departs:
    if c0 in ret: err.append('départ retiré : %s -> %s'%(k,c0))
GARDE=[z for z in VIV if re.search('R18.1-onglets-(sans-mission|proprietaire|lien-termine-paie|role-sans-acces-paie-0633-ines)',z)]
print('W26a gardées :',[abr(z) for z in GARDE])
for z in GARDE:
    if z in ret: err.append('page à garder retirée : '+z)
noms={os.path.basename(r[0])[:-5] for r in rows}|{os.path.basename(v)[:-5] for r in rows for v in (r[3]+' '+r[4]).split()}
for f in sorted(glob.glob(EC+'images-*/index.html')):
    hh=open(f,encoding='utf8').read(); g=f[len(EC):]; cit=set(re.findall(r'[A-Za-z0-9][\w.\-]+?(?=\.html|\.png|--|-clair|-sombre|")',hh))
    n=len([x for x in noms if x+'.html' in hh or x in cit])
    if n: rows.append([g,'WCm' if len([1 for r in rows if r[2]=='index'])<13 else 'WCn','index','','','Ôter les vignettes des pages retirées, refaire celles des pages corrigées (%d page(s) de la vague C citée(s)), ajouter les écrans nouveaux du module ; « Mon cabinet », « Cabinet comptable », « Nouveau dossier » et « dossier non lié » deviennent les mots des règles.'%n,regles['ref'],'Éditeur (planche des écrans)']); pris[g]=rows[-1][1]
sans={}
for k,v in SANS.items():
    t=trouve(k)
    if len(t)!=1: err.append('sans changement ambigu '+k+str(t))
    for z in t: sans[z]=v
for p in C169L:
    if (p in pris)==(p in sans): err.append('vague C oubliée ou en double : '+abr(p))
fic=collections.defaultdict(set)
for r in rows:
    if r[2]!='nouvelle' and not os.path.exists(EC+r[0]): err.append('n’existe pas : '+r[0])
    if os.path.basename(r[0]).startswith('depart-'): err.append('page depart- : '+r[0])
    for v in (r[3]+' '+r[4]).split():
        if not os.path.exists(EC+v): err.append('variante absente : '+v)
    for v in [r[0]]+r[3].split()+r[4].split(): fic[v].add(r[1])
for v,z in fic.items():
    if len(z)>1: err.append('fichier commun à deux lots : %s %s'%(v,z))
rows.sort(key=lambda r:(r[1],['corriger','index','nouvelle','retirer'].index(r[2])))
with open(SO+'vague-c-table.tsv','w',encoding='utf8') as f:
    f.write('page_vivante\tlot\tsorte\tvariantes_a_corriger\tvariantes_figees\tquoi_faire\tregle\tcompte_qui_regarde\n')
    for r in rows:
        assert not any('\t' in x or '\n' in x for x in r),r
        f.write('\t'.join(r)+'\n')
BBp={r['page_vivante'] for r in csv.DictReader(open(SO+'vague-b-table.tsv',encoding='utf8'),delimiter='\t')}
tot=collections.Counter()
for lot in sorted({r[1] for r in rows}):
    x=[r for r in rows if r[1]==lot]; n=collections.Counter(r[2] for r in x); dd=[r for r in x if r[2]!='retirer']
    va=sum(len(r[3].split()) for r in dd); vf=sum(len(r[4].split()) for r in dd)
    print('| %s | %d | %d | %d | %d | %d | %d |'%(lot,n['corriger'],n['index'],va,vf,n['nouvelle'],n['retirer'])); tot.update(n); tot['va']+=va; tot['vf']+=vf
    if not 12<=len(dd)<=25: err.append('taille du lot %s : %d'%(lot,len(dd)))
print(dict(tot),'lignes',len(rows))
sr={r[0]:r[2] for r in rows}
print('reprises de vague B :',[(abr(r[0]),r[2]) for r in rows if r[0] in BBp])
print('les 169 :',collections.Counter(sr.get(p,'sans changement') for p in C169L))
DEC=[p for p in VIV if o.get(p) and 'xpert-comptable' in (o[p]['who'] or '')]
print('déclaré :',len(DEC),collections.Counter(sr.get(p,'aucune ligne') for p in DEC),[abr(p) for p in DEC if p not in pris])
SM=[p for p in VIV if o.get(p) and o[p]['sp'] in ('soc','etab') and re.search('Mon cabinet|Cabinet comptable',o[p]['on'] or '')]
print('société sous « Mon cabinet » :',len(SM),collections.Counter(sr.get(p,'aucune ligne') for p in SM),[abr(p) for p in SM if p not in pris])
md=open(SO+'vague-c.md',encoding='utf8').read()
tous=[f[len(EC):] for f in glob.glob(EC+'**/*.html',recursive=True)]
for z in set(re.findall(r'`((?:images-module-[\w-]+/)?[A-Z]+\d+[\w.]*-[\w.\-]+?)(?:\.html)?`',md)):
    if not any(z in t for t in tous): err.append('vague-c.md cite une page absente : '+z)
for f,n in set(re.findall(r'`([\w\-]+\.md):(\d+)`',md)):
    if not os.path.exists(RG+f) or int(n)>len(open(RG+f,encoding='utf8').read().split('\n')): err.append('vague-c.md cite une règle absente : %s:%s'%(f,n))
if len(md)>15000: err.append('vague-c.md trop long : %d'%len(md))
print('ERREURS',len(err)); print('\n'.join(err)); sys.exit(1 if err else 0)
