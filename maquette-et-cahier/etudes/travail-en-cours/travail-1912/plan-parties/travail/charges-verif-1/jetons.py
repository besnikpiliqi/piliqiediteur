import re, sys, glob, os
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
A=f'{P}/travail/charges-correction-2/avant-origine'
S=f'{P}/sortie/societe'
noms=['charges.md','charges.ecrans.md','charges.ecrans-2.md','charges.donnees.md','charges.donnees-2.md','charges.donnees-3.md','charges.donnees-4.md']
def lire(d):
    t=''
    for n in noms:
        f=f'{d}/{n}'
        if os.path.exists(f):
            x=open(f,encoding='utf-8').read()
            if x.startswith('---'):
                x=x.split('\n---',1)[1]
            t+='\n'+x
    return t
av, ap = lire(A), lire(S)
ap_all = ap + open(f'{S}/charges.tables-proposees.json',encoding='utf-8').read() + open(f'{S}/charges.noms.tsv',encoding='utf-8').read()
def norm(s): return re.sub(r'\s+',' ',s.strip())
pats={
 'backtick': r'`([^`\n]+)`',
 'guillemets': r'«\s*([^»\n]+?)\s*»',
 'citation': r'([a-z0-9-]+\.md:\d+)',
 'ecran': r'\b([A-Z][0-9]{1,2}[a-z]?\.[0-9]{1,2}[a-z]?)\b',
 'lot': r'\b(L\d{2,3})\b',
 'essai': r'\b([A-Z]{1,2}\d{1,3}[a-z]?)\b',
}
for k,p in pats.items():
    sa=set(norm(x) for x in re.findall(p,av))
    sb=set(norm(x) for x in re.findall(p,ap_all))
    manq=sorted(sa-sb)
    print(f'== {k}: avant {len(sa)}, apres {len(sb)}, disparus {len(manq)}')
    for m in manq: print('   -', m)
