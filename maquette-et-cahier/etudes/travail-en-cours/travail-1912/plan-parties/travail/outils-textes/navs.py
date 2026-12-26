import sys,re,html,collections
from multiprocessing import Pool
sys.path.insert(0,'/dev/shm/ed'); import revenues as r
def f(p):
    t=open(r.E+p,encoding='utf-8',errors='replace').read(); b=t[t.find('<body'):]
    if 'Administration de la société' not in b or '<nav aria-label="Menu principal"' not in b: return None
    i=b.index('<nav aria-label="Menu principal"'); n=b[i:b.index('</nav>',i)]
    e=[html.unescape(x) for x in re.findall(r'<span class="nl">([^<]*)|<div class="ng[^"]*">([^<]*)',n) for x in x if x]
    who=re.search(r'(?:Propriétaire|Administrateur|Expert-comptable)[^<]{0,60}',re.sub('<nav.*?</nav>','',b,flags=re.S))
    soc=re.search(r'fi-ten.*?<b>([^<]*)',n,re.S); on=re.findall(r'<button class="ni on"[^>]*>(?:(?!</button>).)*?<span class="nl">([^<]*)',n,re.S)
    return p,(soc[1] if soc else ''),(who[0] if who else ''),tuple(e),tuple(on)
if __name__=='__main__':
    X=[x for x in Pool(8).map(f,sorted(p for p in r.pres if p.startswith('images-') and p not in r.rev),20) if x]
    c=collections.Counter((x[1],x[2],x[3]) for x in X); print(len(X),len(c))
    for (s,w,e),n in c.most_common(14): print(n,s,'|',w,'|',len(e),' · '.join(e)); print('    ex',next(x[0] for x in X if x[1:4]==(s,w,e)))
