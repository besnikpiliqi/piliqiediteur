import json, re, os, sys, glob as G
base='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
fichiers=[os.path.join(base,'decoupage',f) for f in ('societe.json','autres.json')]
fichiers.append(sys.argv[1])
for f in glob_list if False else []: pass
pats=[]
def expand(p):
    m=re.search(r'\{([^{}]*)\}',p)
    if not m: return [p]
    out=[]
    for alt in m.group(1).split(','):
        out+=expand(p[:m.start()]+alt+p[m.end():])
    return out
def to_re(p):
    r=''; i=0
    while i<len(p):
        if p.startswith('**/',i): r+='(?:.*/)?'; i+=3
        elif p.startswith('**',i): r+='.*'; i+=2
        elif p[i]=='*': r+='[^/]*'; i+=1
        elif p[i]=='?': r+='[^/]'; i+=1
        else: r+=re.escape(p[i]); i+=1
    return re.compile('^'+r+'$')
others=[f for f in G.glob(base+'/decoupage/*.json') if not f.endswith('etablissement.json')]
for f in others+[sys.argv[1]]:
    d=json.load(open(f,encoding='utf-8'))
    for key in ('parties','communs_proposes'):
        for p in d.get(key,[]) or []:
            for c in p.get('paths',[]) or []:
                for e in expand(c): pats.append((p['id'],to_re(e),c))
root='/home/user/piliqiediteur'
doms=sys.argv[2:] or ['Facturation','CaisseSecurisee','Catalogue','Achats','Stock','PaiementEnLigne','Occasion','Ventes','Devis','Caisse','TableauDeBord','Contacts','Recherche']
for D in doms:
    for dp,_,fs in os.walk(f'{root}/app/Domain/{D}'):
        for fn in fs:
            rel=os.path.relpath(os.path.join(dp,fn),root)
            hits=[pid for pid,rx,c in pats if rx.match(rel)]
            if not hits: print('ORPHELIN',rel)
