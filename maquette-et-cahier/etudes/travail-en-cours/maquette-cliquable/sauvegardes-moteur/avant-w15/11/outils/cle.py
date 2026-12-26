import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sys,json
from ctx import contexte, inv
cle=sys.argv[1]; lim=int(sys.argv[2]) if len(sys.argv)>2 else 160; maxp=int(sys.argv[3]) if len(sys.argv)>3 else 99
n=0
for p in inv['pages']:
    idx=[e['i'] for e in p['elements'] if e['cle']==cle and e['decision']['etat']!='decide']
    if not idx: continue
    n+=1
    if n>maxp: break
    c=contexte(p['page'],idx,lim)
    for i,(l,t,a,r) in c.items(): print(p['page'],i,'|',l[:50],'|',a,r,'|',t[:lim])
