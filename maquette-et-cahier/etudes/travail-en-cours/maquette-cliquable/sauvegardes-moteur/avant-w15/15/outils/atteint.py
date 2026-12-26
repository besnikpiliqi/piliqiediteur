import re,os,sys,json,collections
S='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/15/sortie/'
pages=[f[:-5] for f in os.listdir(S) if f.endswith('.html') and f!='index.html']
edges={}
for p in pages:
    h=open(S+p+'.html',encoding='utf-8').read()
    edges[p]=set(m for m in re.findall(r'<a\b[^>]*\bhref="([^"#]+)\.html"',h) if m in pages and m!=p)
start=sys.argv[1] if len(sys.argv)>1 else 'R15.1-echanges-du-dossier'
seen={start}; q=[start]
while q:
    x=q.pop()
    for y in edges[x]:
        if y not in seen: seen.add(y); q.append(y)
print(len(seen),'/',len(pages))
print('NON ATTEINTES:'); 
for p in sorted(set(pages)-seen): print(' ',p)
ent=collections.Counter(y for x in edges for y in edges[x])
print('sans lien entrant:',[p for p in pages if ent[p]==0])
