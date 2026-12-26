import re,os,sys,collections
S='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/14/sortie/'
G={}
for f in os.listdir(S):
    if f.endswith('.html') and f!='index.html':
        s=open(S+f).read()
        s=s.split('<details',1)[0] if False else s
        G[f[:-5]]=set(re.findall(r'href="([^"#]+)\.html"',s))-{f[:-5],'index'}
def reach(a):
    seen={a};q=[a]
    while q:
        x=q.pop()
        for y in G.get(x,()):
            if y in G and y not in seen: seen.add(y);q.append(y)
    return seen
best=sorted(((len(reach(p)),p) for p in G),reverse=True)[:8]
print(best)
st=sys.argv[1] if len(sys.argv)>1 else 'N14.3-bonjour-expert-comptable'
r=reach(st); print(st,len(r)); print(sorted(set(G)-r))
