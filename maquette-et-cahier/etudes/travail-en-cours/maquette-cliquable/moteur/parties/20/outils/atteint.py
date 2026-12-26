import json,sys,re,os
p=sys.argv[1]
R='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/%s/'%p
d=json.load(open(R+'decisions.json'))
inv=json.load(open(R+'inventaire.json'))
pages=[x['page'] for x in inv['pages']]
adj={x:set() for x in pages}
for f in pages:
    h=open(R+'sortie/'+f+'.html').read()
    for m in re.finditer(r'href="([^"#]+)\.html"',h):
        t=m.group(1)
        if t in adj and t!=f and 'index' not in t: adj[f].add(t)
start=d['commencer']
seen={start}; st=[start]
while st:
    x=st.pop()
    for y in adj[x]:
        if y not in seen: seen.add(y); st.append(y)
print(len(seen),'/',len(pages))
for x in pages:
    if x not in seen: print('  NON',x[:90], '<-', [y[:25] for y in pages if x in adj[y]][:3])
