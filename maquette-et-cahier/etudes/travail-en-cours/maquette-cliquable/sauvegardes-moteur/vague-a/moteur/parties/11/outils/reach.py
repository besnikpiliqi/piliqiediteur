import re,os,sys
S='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/11/sortie'
pages=[f[:-5] for f in os.listdir(S) if f.endswith('.html') and f!='index.html']
G={}
for p in pages:
    t=open(f'{S}/{p}.html').read()
    G[p]=set(m for m in re.findall(r'href="([^"#]+)\.html"',t) if m in pages and m!=p)
def reach(s):
    seen={s};st=[s]
    while st:
        x=st.pop()
        for y in G[x]:
            if y not in seen: seen.add(y);st.append(y)
    return seen
if __name__=='__main__':
    s=sys.argv[1] if len(sys.argv)>1 else 'E11.6-comptabilite-tenue-dans-piliqi'
    r=reach(s); print(len(r)); print(sorted(r))
