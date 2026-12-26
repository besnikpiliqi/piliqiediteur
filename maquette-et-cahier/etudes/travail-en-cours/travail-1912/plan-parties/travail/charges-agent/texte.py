import sys, re
from html.parser import HTMLParser
SKIP={'script','style','svg','head','noscript'}
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0; s.stack=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in SKIP: s.skip+=1; return
        if s.skip: return
        if t in ('button','a'):
            lab=a.get('aria-label') or a.get('title') or ''
            s.out.append(' [%s%s:'%('B' if t=='button' else 'A', ('('+lab+')') if lab else ''))
            s.stack.append(t)
        elif t in ('input','select','textarea'):
            s.out.append(' {%s %s %s}'%(t,a.get('type',''),a.get('aria-label') or a.get('placeholder') or a.get('name') or ''))
        if t in ('p','div','li','tr','h1','h2','h3','h4','section','dialog','header','nav','aside','main','table','label','details','summary'):
            s.out.append('\n')
        if t=='dialog' or (a.get('role')=='dialog'): s.out.append('\n<<FENETRE>> ')
    def handle_endtag(s,t):
        if t in SKIP: s.skip-=1; return
        if s.skip: return
        if t in ('button','a') and s.stack: s.stack.pop(); s.out.append('] ')
        if t in ('td','th'): s.out.append(' | ')
    def handle_data(s,d):
        if s.skip: return
        d=re.sub(r'\s+',' ',d)
        if d.strip(): s.out.append(d)
for f in sys.argv[1:]:
    p=P(); p.feed(open(f,encoding='utf-8').read())
    t=''.join(p.out)
    t=re.sub(r'\n\s*\n+','\n',t)
    print('=====',f.split('/')[-1]); print(t)
