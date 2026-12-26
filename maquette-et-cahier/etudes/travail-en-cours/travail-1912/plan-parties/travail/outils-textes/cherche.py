import re,sys,os,glob
from concurrent.futures import ProcessPoolExecutor
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
def corps(t):
    i=t.find('<body'); return (i if i>=0 else 0)
def f(a):
    p,rx=a; t=open(p,encoding='utf8').read(); b=t[corps(t):]
    out=[]
    for r in rx:
        for m in re.finditer(r,b): out.append((os.path.relpath(p,EC),r,b[max(0,m.start()-int(os.environ.get('AV','60'))):m.end()+int(os.environ.get('AP','60'))].replace('\n',' ')))
    return out
if __name__=='__main__':
    rx=sys.argv[1:]
    P=[p for p in glob.glob(EC+'/**/*.html',recursive=True) if '/retires/' not in p and '/retirees/' not in p and '/depart-' not in p]
    with ProcessPoolExecutor(8) as e: res=[y for x in e.map(f,[(p,rx) for p in P],chunksize=40) for y in x]
    from collections import Counter
    c=Counter((r,) for _,r,_ in res); print(len(P),dict(c))
    if os.environ.get('N')!='0':
        vus={}
        for p,r,x in res:
            vus.setdefault((r,x),[]).append(p)
        for (r,x),ps in sorted(vus.items(),key=lambda z:-len(z[1]))[:int(os.environ.get('N','30'))]:
            print(len(ps),ps[0],'|',x)
