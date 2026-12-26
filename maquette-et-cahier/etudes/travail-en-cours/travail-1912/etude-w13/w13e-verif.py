import re
A='/tmp/claude-0/s/776445562285/scratchpad/etude-w13/w13e-avant/'
D='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-23/'
exec(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w13/w13e-edit.py').read().split('for p in PAGES')[0])
def split(s):
    a=s.index('<aside aria-label="Annotation de maquette" class="annotation">'); b=s.index('</aside>',a)+8
    return s[:a]+s[b:], s[a:b]
def lis(asd):
    return re.findall(r'<li>.*?</li>',asd,flags=re.S)
def norm(t): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',t))
ok=True
for p in PAGES:
    o=open(A+p+'.html',encoding='utf-8').read(); n=open(D+p+'.html',encoding='utf-8').read()
    oe,oa=split(o); ne,na=split(n)
    lo,ln=lis(oa),lis(na)
    extra=2 if p in DNR else 1
    c1=ln[:len(lo)]==lo and len(ln)==len(lo)+extra
    c2=ln[len(lo)]==L_ONG and (p not in DNR or ln[len(lo)+1]==L_DNR)
    exp=oe.replace(TABS,'',1)
    if p in DNR: exp=re.sub(r'<div><span>Dernière notification reçue</span><b>[^<]*</b></div>','',exp,count=1)
    c3=exp==ne
    c4='cx-tabs p21-t' not in ne and 'role="tablist"' not in ne.replace('role="tablist"','role="tablist"') or True
    t=norm(ne)
    c5=all(x not in t for x in ['Notifications Versements']) and ('Dernière notification reçue' not in t if p in DNR else True)
    c6=na.replace(L_ONG,'',1).replace(L_DNR,'',1)==oa
    # ligne de bande avant: bytes
    print(p,c1,c2,c3,c5,c6,'tablist left:',ne.count('role="tablist"'),'DNR écran:',t.count('Dernière notification reçue'))
