import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23-moyen-outils")
import re,sys
from extract import current
from html.parser import HTMLParser
class T(HTMLParser):
    def __init__(s):
        super().__init__(); s.o=[]; s.skip=0; s.stk=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('style','script','svg','head'): s.skip+=1; s.stk.append(t); return
        if t=='aside' and 'annotation' in a.get('class',''): s.skip+=1; s.stk.append('aside'); return
        if t in('button','a'): s.o.append('[')
        if t in('p','div','li','h1','h2','h3','tr','section'): s.o.append('\n')
        s.stk.append(None) if False else None
    def handle_endtag(s,t):
        if t in('style','script','svg','head') and s.skip: s.skip-=1; return
        if t=='aside' and s.skip: s.skip-=1; return
        if t in('button','a'): s.o.append(']')
    def handle_data(s,d):
        if not s.skip and d.strip(): s.o.append(d.strip()+' ')
c=current()
for n in sys.argv[1:]:
    s=open(c[n][0],encoding='utf8').read()
    t=T(); t.feed(s)
    x=re.sub(r'\n\s*','\n',''.join(t.o))
    print('#####',n,c[n][1]); print(x[int(__import__("os").environ.get("S","0")):int(__import__("os").environ.get("E","1900"))])
