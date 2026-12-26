import csv
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
lignes=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv',encoding='utf-8'),delimiter='\t'))
part={l['id']:l['partie_etude'] for l in lignes}
src={}
def L(f):
    if f not in src:
        src[f]=open(f'/home/user/piliqiediteur/.claude/rules/{f}',encoding='utf-8').read().split('\n')
    return src[f]
def mere(i):
    f,n=i.rsplit(':',1); n=int(n); s=L(f); ligne=s[n-1]
    ind=len(ligne)-len(ligne.lstrip(' '))
    if ind==0 or not ligne.lstrip().startswith(('- ','* ')): return None
    for k in range(n-2,-1,-1):
        if s[k].strip() and len(s[k])-len(s[k].lstrip(' '))<ind:
            return f'{f}:{k+1}'
mine=lambda p: p.startswith(('acces/','editeur/','site-public/','commun:'))
for l in lignes:
    m=mere(l['id'])
    if m is None: continue
    a,b=l['partie_etude'],part.get(m,'?')
    if a!=b and (mine(a) or mine(b)):
        print(l['id'],a,'<- mère',m,b)
