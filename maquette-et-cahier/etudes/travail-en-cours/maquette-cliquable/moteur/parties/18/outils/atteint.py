import re,os
S=os.path.join(os.path.dirname(__file__),'..','sortie')
pages=[f[:-5] for f in os.listdir(S) if f.endswith('.html') and f!='index.html']
links={}
for n in pages:
    t=open(os.path.join(S,n+'.html'),encoding='utf8').read()
    links[n]=set(re.findall(r'href="([^"#]+)\.html"',t))&set(pages)-{n}
def reach(s):
    seen={s};st=[s]
    while st:
        x=st.pop()
        for y in links[x]:
            if y not in seen: seen.add(y);st.append(y)
    return seen
best=sorted(((len(reach(n)),n) for n in pages),reverse=True)[:6]
print(best)
import sys
s=sys.argv[1] if len(sys.argv)>1 else best[0][1]
r=reach(s)
print(s,len(r))
print('non atteints:')
for n in pages:
    if n not in r: print('  ',n)
