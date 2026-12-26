import re,os,json,sys
S='parties/25/sortie/'
pages=[f[:-5] for f in os.listdir(S) if f.endswith('.html') and f!='index.html']
adj={}
for p in pages:
    t=open(S+p+'.html').read()
    adj[p]=set(h[:-5] for h in re.findall(r'href="([^"#]+\.html)"',t) if h[:-5] in pages and h!='index.html')
start=sys.argv[1] if len(sys.argv)>1 else json.load(open('parties/25/decisions.json'))['commencer']
seen={start}; q=[start]
while q:
    x=q.pop()
    for y in adj[x]:
        if y not in seen: seen.add(y); q.append(y)
print(len(seen),'/',len(pages))
un=[p for p in pages if p not in seen]
# groupe par préfixe
import collections
c=collections.defaultdict(list)
for p in un: c[p.split('-')[0]].append(p)
for k,v in sorted(c.items()): print(k,len(v),v[:4])
