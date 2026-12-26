import re,glob,sys,os
from multiprocessing import Pool
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
PATS=[re.compile(p) for p in sys.argv[1:]]
def f(p):
    s=open(p,encoding='utf-8').read(); i=s.find('<body'); s=s[i if i>0 else 0:]
    out=[]
    for m in re.finditer(r'<(button|a)\b[^>]{0,2000}>(.{0,1500}?)</\1>',s,re.S):
        t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group(2))).strip().replace('’',"'")
        for q in PATS:
            if q.search(t): out.append(t[:90])
    return p[len(E):],sorted(set(out))
if __name__=='__main__':
    fs=[p for p in glob.glob(E+'images-module-*/*.html') if '/depart-' not in p]
    with Pool(8) as P:
        d={}
        for p,o in P.imap_unordered(f,fs,40):
            for t in o: d.setdefault(t,[]).append(p)
    for t,l in sorted(d.items(),key=lambda x:-len(x[1])): print(len(l),'|',t,'|',' ; '.join(sorted(l)[:3])[:260])
