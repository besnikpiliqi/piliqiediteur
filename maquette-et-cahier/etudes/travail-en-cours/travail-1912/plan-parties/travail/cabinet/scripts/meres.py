import csv, sys
from collections import Counter, defaultdict
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
r=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv',encoding='utf-8'),delimiter='\t'))
part={x['id']:x['partie_etude'] for x in r}
src={}
def L(f):
    if f not in src: src[f]=open(f'/home/user/piliqiediteur/.claude/rules/{f}',encoding='utf-8').read().split('\n')
    return src[f]
def ind(t): return len(t)-len(t.lstrip(' '))
viol=[]; tot=0
for x in r:
    f,n=x['id'].rsplit(':',1); n=int(n); s=L(f); t=s[n-1]
    if ind(t)==0 or not t.lstrip().startswith(('- ','* ')): continue
    for k in range(n-2,-1,-1):
        if s[k].strip() and ind(s[k])<ind(t):
            m=f'{f}:{k+1}'
            if part.get(m)!=part[x['id']]: viol.append((x['id'],part[x['id']],m,part.get(m)))
            break
print('violations totales', len(viol))
cab=[v for v in viol if v[1].startswith('cabinet/') or (v[3] or '').startswith('cabinet/')]
print('touchant le cabinet', len(cab))
for v in cab: print(*v, sep='\t')
