import sys,re,html
from html.parser import HTMLParser
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.skip=0; s.out=[]; s.aside=0
    def handle_starttag(s,t,a):
        if t in('style','script','svg'): s.skip+=1
        if t in('p','div','li','tr','h1','h2','h3','button','a','section','aside','label','nav','td','th','option'): s.out.append('\n' if t!='td' and t!='th' else ' | ')
    def handle_endtag(s,t):
        if t in('style','script','svg'): s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
for f in sys.argv[1:]:
    p=P(); p.feed(open(EC+f).read())
    t=''.join(p.out); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    print('########',f,len(open(EC+f).read())); print(t)
