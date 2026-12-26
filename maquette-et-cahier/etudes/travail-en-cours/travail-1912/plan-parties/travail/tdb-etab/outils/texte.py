import sys, re, html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in ('script','style','svg'): s.skip+=1
        if t in ('br','p','div','li','tr','h1','h2','h3','h4','button','a','section','header'): s.out.append('\n')
        if t in ('button','a'):
            d=dict(a); s.out.append('[%s%s%s]'%(t, ' href='+d['href'] if d.get('href') and not d['href'].startswith('#') else '', ' aria='+d['aria-label'] if d.get('aria-label') else ''))
    def handle_endtag(s,t):
        if t in ('script','style','svg'): s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
for f in sys.argv[1:]:
    p=P(); p.feed(open(f,encoding='utf-8').read())
    t=''.join(p.out)
    t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    print('#####',f.split('/')[-1]); print(t)
