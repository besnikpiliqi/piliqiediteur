import re,collections,sys
from charge import *
d=charge()
def run(rx,zones='vcxs',mx=200,width=170):
    rx=re.compile(rx,re.I)
    c=collections.defaultdict(list)
    for f,r in d.items():
        if f in anciennes: continue
        seen=set()
        for z in zones:
            for line in (r.get(z) or '').split('\n'):
                if rx.search(line):
                    m=rx.search(line); k=line[max(0,m.start()-width//2):m.end()+width//2]
                    k=re.sub(r'\d[\d  ]*,\d\d|\d\d/\d\d/\d{4}','N',k)
                    if k not in seen: seen.add(k); c[(z,k)].append(f)
    print(len(c),'extraits')
    for (z,k),fs in sorted(c.items(),key=lambda x:-len(x[1]))[:mx]:
        print(len(fs),z,'|',k,'| ex:',fs[0].replace('images-module-','m'))
