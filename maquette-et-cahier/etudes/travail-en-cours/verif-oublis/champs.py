# Champs de chaque bouton qui enregistre : règles -> pages -> libellés ; à comparer aux colonnes des tables
import re,glob,os,html,json,concurrent.futures as cf
R='/home/user/piliqiediteur/.claude/rules/'; S='/tmp/claude-0/s/776445562285/scratchpad/'; EC=S+'maquette/maquette-et-cahier/en-cours/'
from html.parser import HTMLParser
VO={'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr'}
class N:
    __slots__=('t','a','c','p')
    def __init__(s,t,a,p): s.t,s.a,s.p,s.c=t,dict(a),p,[]
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.r=N('r',[],None); s.k=s.r
    def handle_starttag(s,t,a):
        n=N(t,a,s.k); s.k.c.append(n)
        if t not in VO: s.k=n
    def handle_startendtag(s,t,a): s.k.c.append(N(t,a,s.k))
    def handle_endtag(s,t):
        k=s.k
        while k.p and k.t!=t: k=k.p
        if k.p: s.k=k.p
    def handle_data(s,d): s.k.c.append(d)
def txt(n):
    if isinstance(n,str): return n
    if n.t in('option','svg'): return ''
    return ' '.join(txt(c) for c in n.c)
sp=lambda s:re.sub(r'\s+',' ',s).strip()
def walk(n):
    for c in n.c:
        if isinstance(c,N): yield c; yield from walk(c)
def champs(n,ids):
    o=[]
    for e in walk(n):
        if e.t in('input','select','textarea') and e.a.get('type') not in('hidden','submit','button','search'):
            l=e.a.get('aria-label') or ''
            i=e.a.get('id')
            if not l and i in ids: l=ids[i]
            if not l and e.a.get('aria-labelledby'): l=e.a['aria-labelledby'] and ''
            q=e.p; k=0
            while not l and q and k<5:
                if q.t=='label': l=sp(txt(q)); break
                L=[x for x in q.c if isinstance(x,N) and (x.t in('label','legend') or 'label' in (x.a.get('class') or ''))]
                if L: l=sp(txt(L[0]))
                q=q.p; k+=1
            ty='case' if e.a.get('type') in('checkbox','radio') else e.t if e.t!='input' else 'champ'
            l=(l or e.a.get('placeholder') or e.a.get('name') or '?')[:80]
            if (ty,l) not in o: o.append((ty,l))
        elif e.a.get('role') in('switch','checkbox','radio','combobox') : 
            l=(e.a.get('aria-label') or sp(txt(e)) or '?')[:80]
            if ('case',l) not in o: o.append(('case',l))
    return o
def page(f):
    try: s=open(EC+f,encoding='utf-8').read()
    except Exception: return f,None
    s=re.sub(r'<(style|script|svg)\b.*?</\1>','',s,flags=re.S); p=P()
    p.feed(s); ids={e.a['for']:sp(txt(e)) for e in walk(p.r) if e.t=='label' and e.a.get('for')}
    D=[e for e in walk(p.r) if e.a.get('role') in('dialog','alertdialog') or e.a.get('aria-modal')=='true']
    F=[]
    for d in D: F.append(('fenêtre',[sp(txt(b)) for b in walk(d) if b.t in('button','a')],champs(d,ids)))
    M=[e for e in walk(p.r) if e.t=='main' or e.a.get('role')=='main']; m=M[0] if M else p.r
    F.append(('page',[sp(txt(b)) for b in walk(m) if b.t in('button','a')],champs(m,ids)))
    return f,F
if __name__=='__main__':
    P2=[l.rstrip('\n').split('\t') for l in open(S+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8')]; num={r[-1]:(r[0],r[1]) for r in P2}
    L=[]; pg=set()
    for f in sorted(glob.glob(R+'*/*.md')):
        t=open(f,encoding='utf-8').read(); m=re.search(r'## Boutons qui enregistrent\n(.*?)(\n## |\Z)',t,re.S)
        if not m: continue
        b=f[:-3]; ts=t+''.join(open(x,encoding='utf-8').read() for x in glob.glob(b+'.ecrans.md'))
        E={}
        for l in ts.split('\n'):
            q=re.match(r'\| ([A-Z]+[0-9.]+) \| (`.*?`) \|',l)
            if q: E.setdefault(q[1],[]).extend(re.findall(r'`([^`]+)`',q[2]))
        for l in m[1].split('\n'):
            c=[x.strip() for x in l.strip().strip('|').split(' | ')]
            if len(c)<5 or c[0] in('Bouton','---'): continue
            ta=re.findall(r'`([a-z_0-9]+)`',c[3]); co=re.findall(r'[A-Z]+[0-9.]+[a-z]?',c[1]); ps=[p+'.html' for k in co for p in E.get(k,[])]
            L.append(dict(partie=f[len(R):-3],bouton=c[0],ecrans=c[1],fait=c[2],tables=ta,pages=ps)); pg|=set(ps)
    with cf.ProcessPoolExecutor(6) as ex: C=dict(ex.map(page,sorted(pg),chunksize=16))
    for x in L:
        o=[];v=[]
        for p in x['pages']:
            for k,B,F in (C.get(p) or []):
                if x['bouton'] in B:
                    n=[a for a in F if a not in o]; o+=n
                    if p in num and len(v)<3: v.append(' '.join(num[p]))
        x['champs']=[f'{a}: {b}' for a,b in o]; x['vus']=v; x.pop('pages')
    json.dump(L,open(S+'verif-oublis/champs.json','w'),ensure_ascii=False)
    print(len(L),'boutons',len(pg),'pages', sum(1 for x in L if x['champs']),'avec champs', sum(len(x['champs']) for x in L),'champs', sum(1 for x in L if not x['vus']),'boutons sans page trouvée')
