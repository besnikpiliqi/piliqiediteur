import json, sys, os
base='/home/user/piliqiediteur'
props=json.load(open(sys.argv[1]))
files={}
def path(f):
    return os.path.join(base,'CLAUDE.md') if f=='CLAUDE.md' else os.path.join(base,'.claude/rules',f)
for f in set(p['fichier'] for p in props):
    files[f]=open(path(f),encoding='utf-8').read()
res={f:files[f].split('\n') for f in files}
for i,p in enumerate(props):
    f=p['fichier']; L=res[f]
    if p['ligne']!='fin':
        n=p['ligne']
        actual=L[n-1]
        ok = actual==p['ancien']
        cnt=files[f].count(p['ancien'])
        print(i,f,n,'MATCH' if ok else 'NOMATCH','count',cnt, 'newline_in_new', '\n' in p['nouveau'])
        if not ok:
            print('  actual:',actual[:150]); print('  ancien:',p['ancien'][:150])
# apply
out={f:list(res[f]) for f in res}
for p in props:
    f=p['fichier']
    if p['ligne']!='fin':
        out[f][p['ligne']-1]=p['nouveau']
for p in props:
    f=p['fichier']
    if p['ligne']=='fin':
        # strip trailing empty
        while out[f] and out[f][-1]=='': out[f].pop()
        out[f].append(p['nouveau'])
for f in out:
    txt='\n'.join(out[f])+'\n'
    print(f, 'before', len(files[f]), 'after', len(txt), 'lines', len(res[f]), '->', len(out[f]))
