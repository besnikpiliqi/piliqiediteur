import json,glob,os,subprocess,collections
R='/tmp/claude-0/s/776445562285/scratchpad'
EC=R+'/maquette/maquette-et-cahier/en-cours/'
out=subprocess.run(['git','-C',R+'/maquette','diff','--name-status','9e5a6807','28b7ae5c','--','maquette-et-cahier/en-cours'],capture_output=True,text=True).stdout.split('\n')
M={};
for l in out:
    if not l: continue
    st,p=l.split('\t')[0],l.split('\t')[-1]
    if p.endswith('.html'): M[p[len('maquette-et-cahier/en-cours/'):]]=st
touch=collections.defaultdict(list); vus=set()
for f in glob.glob(R+'/maquette-cliquable/moteur/parties/*/sources.json'):
    nn=f.split('/')[-2]
    for pg,src in json.load(open(f)).items():
        rel=os.path.realpath(src)
        base=os.path.realpath(EC)+'/'
        if rel.startswith(base): rel=rel[len(base):]
        if rel in M:
            touch[nn].append((pg,rel,M[rel])); vus.add(rel)
for nn in sorted(touch):
    print(nn,len(touch[nn]),collections.Counter(x[2] for x in touch[nn]))
print('parts',len(touch),'pages',sum(map(len,touch.values())))
print('sources non servies parmi changees:')
for r,s in sorted(M.items()):
    if r not in vus and not r.endswith('index.html'): print(' ',s,r)
print([r for r in M if r.endswith('index.html')])
