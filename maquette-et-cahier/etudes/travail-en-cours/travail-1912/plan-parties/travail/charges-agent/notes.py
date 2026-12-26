import json, re, sys, subprocess
from html.parser import HTMLParser
M='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/'
d=json.load(open('donnees/parties/societe/charges.ecrans.json'))
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.skip=0; s.cur=None; s.notes=[]; s.depth=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in ('script','style','svg','head'): s.skip+=1; return
        cls=a.get('class') or ''
        if s.cur is not None: s.depth+=1
        elif re.search(r'annot|maquette-note|note-maquette|ajout',cls) : s.cur=[]; s.depth=1
    def handle_endtag(s,t):
        if t in ('script','style','svg','head'): s.skip-=1; return
        if s.cur is not None:
            s.depth-=1
            if s.depth<=0:
                txt=re.sub(r'\s+',' ',''.join(s.cur)).strip()
                if txt: s.notes.append(txt)
                s.cur=None
    def handle_data(s,x):
        if s.skip: return
        if s.cur is not None: s.cur.append(x)
seen=set()
for e in d['ecrans']:
    if sys.argv[1:] and e['code'] not in sys.argv[1:]: continue
    print('##',e['code'])
    for p in e['pages']:
        try: h=open(M+p['chemin'],encoding='utf-8').read()
        except Exception as ex: print('  ERR',p['chemin']); continue
        pp=P(); pp.feed(h)
        for n in pp.notes:
            k=n[:200]
            if k in seen: continue
            seen.add(k)
            print('  -',p['chemin'].split('/')[-1][:60],':',n[:700])
