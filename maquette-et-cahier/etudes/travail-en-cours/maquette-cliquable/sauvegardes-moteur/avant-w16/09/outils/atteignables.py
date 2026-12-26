import re,os,sys,json,collections
part=sys.argv[1]; dep=sys.argv[2]
d='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/%s/sortie'%part
pages=[f[:-5] for f in os.listdir(d) if f.endswith('.html') and f!='index.html']
g={}
for p in pages:
    h=open(d+'/'+p+'.html',encoding='utf8').read()
    g[p]=set(x[:-5] for x in re.findall(r'href="([^"#]+\.html)"',h) if x[:-5] in g or True)
seen={dep}; q=[dep]
while q:
    x=q.pop()
    for y in g.get(x,()):
        if y in g and y not in seen: seen.add(y); q.append(y)
print(len(seen),'/',len(pages))
for p in pages:
    if p not in seen: print('NON',p)
