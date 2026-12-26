import sys, re, html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in ('script','style','svg','noscript'): s.skip+=1
        if t in ('p','div','li','h1','h2','h3','h4','br','tr','section'): s.out.append('\n')
    def handle_endtag(s,t):
        if t in ('script','style','svg','noscript') and s.skip: s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
p=P(); p.feed(open(sys.argv[1],encoding='utf-8',errors='replace').read())
t=''.join(p.out)
t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
lines=[]; prev=None
for l in t.split('\n'):
    l=l.strip()
    if l and l!=prev: lines.append(l)
    prev=l
print('\n'.join(lines))
