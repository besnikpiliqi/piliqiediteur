import json,subprocess,glob,os
R='/tmp/claude-0/s/776445562285/scratchpad/'
EC=R+'maquette/maquette-et-cahier/en-cours/'
out=subprocess.run(['git','-C',R+'maquette','diff','--name-status','28b7ae5c','5f688aff'],capture_output=True,text=True).stdout.splitlines()
ch={}
for l in out:
    p=l.split('\t')
    for f in p[1:]:
        if f.endswith('.html'): ch[f.split('en-cours/')[1]]=p[0]
parts={}; used=set()
for sf in glob.glob(R+'maquette-cliquable/moteur/parties/*/sources.json'):
    nn=sf.split('/')[-2]
    for pg,f in json.load(open(sf)).items():
        rel=f[len(EC):] if f.startswith(EC) else f
        if rel in ch: parts.setdefault(nn,[]).append((pg,ch[rel])); used.add(rel)
for k,v in sorted(parts.items()): print(k,len(v))
rest=[f for f in ch if f not in used]
print(len(ch),len(used),len(rest))
for f in rest: print(ch[f],f) if not f.startswith('site-public') else None
