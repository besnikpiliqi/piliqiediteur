import sys,re,os
from html.parser import HTMLParser
B='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def path(n):
    m=re.match(r'^[A-Za-z]+(\d+)',n)
    p=B+'images-module-1d/images-module-25-'+n+'.html'
    if os.path.exists(p): return p
    return B+'images-module-25/'+n+'.html'
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.skip=0; s.out=[]; s.stack=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('style','script','svg','head'): s.skip+=1
        if t in('p','div','h1','h2','h3','li','tr','section','header','button','a','summary','article','nav','main','table','dialog') : s.out.append('\n')
        if t=='button' or t=='a': s.out.append('[')
        if t=='img': s.out.append('{img %s}'%a.get('alt',''))
        if a.get('role')=='dialog': s.out.append('\n<<FENETRE>> ')
    def handle_endtag(s,t):
        if t in('style','script','svg','head'): s.skip=max(0,s.skip-1)
        if t=='button' or t=='a': s.out.append(']')
    def handle_data(s,d):
        if not s.skip and d.strip(): s.out.append(re.sub(r'\s+',' ',d))
for n in sys.argv[1:]:
    t=open(path(n)).read()
    ann=os.environ.get('ANN')
    if not ann: t=re.sub(r'<aside[^>]*annotation.*?</aside>','',t,flags=re.S)
    p=P(); p.feed(t)
    txt=''.join(p.out)
    txt=re.sub(r'\n\s*\n+','\n',txt)
    print('=====',n,path(n).split('/')[-2]); print(txt[:int(os.environ.get('MAX','3500'))])
