import sys,re,html
from html.parser import HTMLParser
base='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.o=[]; s.skip=0; s.n=0
    def handle_starttag(s,t,a):
        if t in('style','script','svg'): s.skip+=1
        d=dict(a)
        if t in ('button','a') or d.get('role') in('button','tab','menuitem') or 'data-a' in d:
            s.o.append(f'[{s.n}:'); s.n+=1
        if t in ('div','p','li','tr','h1','h2','h3','section','header','nav','dialog'): s.o.append('\n')
    def handle_endtag(s,t):
        if t in('style','script','svg'): s.skip-=1
    def handle_data(s,d):
        if not s.skip and d.strip(): s.o.append(d.strip()+' ')
pg=sys.argv[1]
import os
for dd in ('images-module-1d/images-module-%s-%s.html','images-module-%s/%s.html'):
    pass
mod=sys.argv[2]
f=base+f'images-module-1d/images-module-{mod}-{pg}.html'
if not os.path.exists(f): f=base+f'images-module-{mod}/{pg}.html'
p=P(); p.feed(open(f).read())
t=''.join(p.o)
print(re.sub(r'\n\s*\n+','\n',t)[:int(sys.argv[3]) if len(sys.argv)>3 else 4000])
