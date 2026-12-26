import re, json, sys, html as H
from html.parser import HTMLParser
J=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/parties/etablissement/tableau-de-bord.ecrans.json'))
BASE='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/'
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack=[]; s.items=[]; s.skip=0
    def handle_starttag(s,t,a):
        d=dict(a)
        if t in ('script','style'): s.skip+=1
        inter = t in ('button','a','select') or 'data-a' in d or d.get('role')=='button'
        if inter:
            s.stack.append([t,d,[]])
        elif s.stack and t not in ('br','img','input','path','svg','span','b','i','strong','em','small','div','p','circle','rect','line','g','use','polyline','option'):
            pass
    def handle_endtag(s,t):
        if t in ('script','style'): s.skip-=1
        if s.stack and s.stack[-1][0]==t:
            tg,d,txt=s.stack.pop()
            lab=re.sub(r'\s+',' ',''.join(txt)).strip()
            s.items.append((tg,d.get('class',''),d.get('data-a',''),d.get('aria-label',''),lab))
            if s.stack: s.stack[-1][2].extend(txt)
    def handle_data(s,x):
        if not s.skip and s.stack: s.stack[-1][2].append(x)
NAV={'ni','ni on','fi-ten','ib ham','ib bell','who','srch'}
for e in J['ecrans']:
    labs=set(b['libelle'].replace(' ','') for b in e['boutons'])
    for p in e['pages']:
        f=BASE+p['chemin']
        s=open(f,encoding='utf-8').read(); s=s[s.find('<body'):]
        pp=P(); pp.feed(s)
        extra=[]
        for tg,cl,da,ar,lab in pp.items:
            if cl in NAV or da in ('nav','notifs','umenu','palette','go') and cl in NAV: continue
            if da=='go' and 'ni' in cl.split(): continue
            L=(lab or ar or '(sans libellé)').replace(' ','')
            if L not in labs and not any(L.startswith(x) or x.startswith(L[:25]) for x in labs if x):
                extra.append(f'{tg}.{cl}[{da}] {ar!r} {lab[:70]!r}')
        if extra:
            print('==',e['code'],p['chemin'].split('/')[-1]); print('   '+'\n   '.join(sorted(set(extra))[:40]))
