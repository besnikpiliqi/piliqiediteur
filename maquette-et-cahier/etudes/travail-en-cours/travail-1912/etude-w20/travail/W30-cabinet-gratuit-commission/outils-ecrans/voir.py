import sys,re
from an import *
def voir(*names,n=1400,zones='v'):
    for name in names:
        m=[f for f in C if name in f]
        if not m: m=[f for f in d if name in f]
        print('=====',name,len(m),m[:3])
        if m:
            for z in zones:
                t=d[m[0]].get(z) or ''
                print('--',z,t[:n].replace('\n',' / '))
