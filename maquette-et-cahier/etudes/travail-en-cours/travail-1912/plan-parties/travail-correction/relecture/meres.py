import csv, json, glob, os, sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
R='/home/user/piliqiediteur/.claude/rules'
part={r['id']:r['partie'] for r in csv.DictReader(open(f'{P}/donnees/regles-par-partie.tsv'),delimiter='\t')}
parties={}
for f in glob.glob(f'{P}/decoupage/*.json'):
    d=json.load(open(f))
    for p in d['parties']: parties[p['id']]=p
    for c in d.get('communs_proposes',[]):
        cid=c['id'] if c['id'].startswith('commun/') else 'commun/'+c['id'].split(':')[-1]
        parties[cid]=dict(c,id=cid,_commun=True)
meres=set(json.load(open(f'{P}/decoupage/autres.json'))['meres_titres'])
src={}
def L(f):
    if f not in src: src[f]=open(f'{R}/{f}').read().split('\n')
    return src[f]
out={}
for i,pid in part.items():
    f,n=i.rsplit(':',1); n=int(n); s=L(f)
    if n>len(s): continue
    l=s[n-1]; ind=len(l)-len(l.lstrip(' '))
    if ind==0 or not l.lstrip().startswith(('- ','* ')): continue
    for k in range(n-2,-1,-1):
        if s[k].strip() and len(s[k])-len(s[k].lstrip(' '))<ind:
            m=f'{f}:{k+1}'
            if part.get(m)!=pid:
                out.setdefault(m,[]).append((i,pid))
            break
for m in sorted(out):
    pm=part.get(m)
    print(f'== {m} [{pm}] {"(titre listé)" if m in meres else "NON LISTÉE"}')
    for i,pid in out[m]:
        lit = pm.startswith('commun/') and pm in parties.get(pid,{}).get('communs',[])
        print(f'   {i} -> {pid} {"lit la mère par commun" if lit else ""}')
