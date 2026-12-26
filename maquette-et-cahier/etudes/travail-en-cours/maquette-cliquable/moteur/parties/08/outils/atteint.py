import re,os,sys,json
S=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'sortie')
pages=[f[:-5] for f in os.listdir(S) if f.endswith('.html') and f!='index.html']
adj={}
for p in pages:
    s=open(os.path.join(S,p+'.html'),encoding='utf8').read()
    s=re.sub(r'<details.*?</details>','',s,flags=re.S)
    adj[p]=set(h[:-5] for h in re.findall(r'href="([^"#]+\.html)"',s) if h[:-5] in adj or h[:-5] in pages)
def reach(a):
    seen={a};st=[a]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y);st.append(y)
    return seen
best=sorted(((len(reach(p)),p) for p in pages),reverse=True)[:8]
print(best)
if len(sys.argv)>1:
    r=reach(sys.argv[1]);print(len(r));print(sorted(set(pages)-r))
