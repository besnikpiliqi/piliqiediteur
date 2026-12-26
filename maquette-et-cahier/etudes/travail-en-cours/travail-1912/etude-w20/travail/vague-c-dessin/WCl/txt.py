import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.skip=0; s.out=[]
    def handle_starttag(s,t,a):
        if t in('style','script','svg'): s.skip+=1
        d=dict(a)
        c=d.get('class')
        if t in('div','main','aside','nav','section','table','tr','ul','header','dialog','h1','h2','h3','button','a') and not s.skip:
            s.out.append('\n' if t not in('button','a') else ' ')
            if c: s.out.append('{%s} '%c)
    def handle_endtag(s,t):
        if t in('style','script','svg'): s.skip-=1
        if t in('td','th'): s.out.append(' | ')
    def handle_data(s,d):
        if not s.skip and d.strip(): s.out.append(d.strip()+' ')
for f in sys.argv[1:]:
    p=P(); p.feed(open(f).read())
    print('=====',f); print(re.sub(r'\n\s*\n+','\n',''.join(p.out)))
