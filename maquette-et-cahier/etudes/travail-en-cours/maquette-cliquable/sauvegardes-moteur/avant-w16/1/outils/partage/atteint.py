import re,sys,os,json
n=sys.argv[1]
d=f'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/{n}/sortie/'
dec=json.load(open(f'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/{n}/decisions.json'))
pages=[f[:-5] for f in os.listdir(d) if f.endswith('.html') and f!='index.html']
links={p:set(re.findall(r'href="([^"#]+)\.html"',open(d+p+'.html',encoding='utf-8').read())) for p in pages}
seen={dec['commencer']};st=[dec['commencer']]
while st:
    p=st.pop()
    for q in links.get(p,()):
        if q in links and q not in seen: seen.add(q);st.append(q)
print('non atteintes:',sorted(set(pages)-seen))
