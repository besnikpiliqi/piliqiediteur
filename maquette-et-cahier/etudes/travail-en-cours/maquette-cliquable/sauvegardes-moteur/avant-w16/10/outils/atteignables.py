import re,os,json,sys
D=os.path.dirname(os.path.abspath(__file__))+'/..'
S=D+'/sortie'
pages=[f[:-5] for f in os.listdir(S) if f.endswith('.html') and f!='index.html']
G={}
for p in pages:
    t=open(f'{S}/{p}.html').read()
    G[p]=set(h[:-5] for h in re.findall(r'href="([^"#]+\.html)"',t) if h!='index.html')&set(pages)
start=json.load(open(D+'/decisions.json'))['commencer']
seen={start};q=[start]
while q:
    a=q.pop()
    for b in sorted(G[a]):
        if b not in seen: seen.add(b);q.append(b)
print(len(seen),'/',len(pages))
if len(sys.argv)>1:
    for p in pages:
        if p not in seen: print(' -',p)
else:
    print(sorted(seen))
