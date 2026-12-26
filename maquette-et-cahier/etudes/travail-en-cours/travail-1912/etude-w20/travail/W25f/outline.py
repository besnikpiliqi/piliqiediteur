import sys,re
from html.parser import HTMLParser
VOID={'br','img','input','meta','link','hr','path','circle','rect','line','polyline'}
class P(HTMLParser):
    def __init__(s,maxd):
        super().__init__(convert_charrefs=True); s.d=0; s.maxd=maxd; s.skip=0
    def handle_starttag(s,t,a):
        if t in('svg','style','script'): s.skip+=1; return
        if s.skip: return
        if t in VOID: return
        d=dict(a)
        if s.d<=s.maxd:
            print('  '*s.d+f"<{t} class={d.get('class','')!r} id={d.get('id','')!r}"+(f" data-a={d['data-a']}" if 'data-a' in d else '')+'>')
        s.d+=1
    def handle_endtag(s,t):
        if t in('svg','style','script'): s.skip-=1; return
        if s.skip or t in VOID: return
        s.d-=1
    def handle_data(s,x):
        if s.skip: return
        x=x.strip()
        if x and s.d<=s.maxd+1: print('  '*s.d+'"'+x[:100]+'"')
f=sys.argv[1]; maxd=int(sys.argv[2])
s=open(f,encoding='utf-8').read()
i=s.index('<main'); j=s.index('</main>')
P(maxd).feed(s[i:j+7])
