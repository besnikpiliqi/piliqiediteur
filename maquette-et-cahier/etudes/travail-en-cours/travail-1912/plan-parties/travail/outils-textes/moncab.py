import re,glob,os,html
from multiprocessing import Pool
from collections import Counter,defaultdict
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def f(p):
    t=open(p,encoding='utf-8',errors='replace').read(); ti=re.search(r'<title>([^<]*)',t[:200000]); b=t[t.find('<body'):]
    b=re.sub(r'<svg[^>]*>.*?</svg>|<script.*?</script>|<style.*?</style>','',b,flags=re.S); b=re.sub(r'<aside class="annotation.*?</aside>','',b,flags=re.S)
    x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','¦',b))); x=re.sub('(¦ ?)+','¦',x)
    return p[len(E):],(ti[1] if ti else ''),[x[max(0,m.start()-40):m.end()+30] for m in re.finditer('(?i)mon cabinet|miroir',x)]
if __name__=='__main__':
    ps=[p for p in glob.glob(E+'images-module-*/*.html') if not os.path.basename(p).startswith(('depart-','index'))]
    c=Counter(); d=defaultdict(set); ti=[]
    for p,t,l in Pool(8).map(f,ps,20):
        if 'Mon cabinet' in t: ti.append(p)
        for x in l: c[x]+=1; d[x].add(p)
    print(len(c),'contextes ;',len({q for s in d.values() for q in s}),'pages ; titres',len(ti))
    for x,n in c.most_common(45): print(n,x,'|',sorted(d[x])[0])
    open('/dev/shm/ed/moncab-pages.txt','w').write('\n'.join(sorted({q for s in d.values() for q in s})|set(ti)) if False else '\n'.join(sorted({q for s in d.values() for q in s}|set(ti))))
