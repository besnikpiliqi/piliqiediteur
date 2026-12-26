import sys,re
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.skip=0; s.out=[]
    def handle_starttag(s,t,a):
        if t in('style','script','svg'): s.skip+=1
        if t in('tr','li','p','div','h1','h2','h3','aside','section','button','nav','main','table'): s.out.append('\n')
        if t in('td','th'): s.out.append(' | ')
    def handle_endtag(s,t):
        if t in('style','script','svg'): s.skip-=1
    def handle_data(s,d):
        if not s.skip and d.strip(): s.out.append(d.strip()+' ')
p=P(); p.feed(open(sys.argv[1]).read())
t=''.join(p.out)
print(re.sub(r'\n\s*(\n)+','\n',t))
