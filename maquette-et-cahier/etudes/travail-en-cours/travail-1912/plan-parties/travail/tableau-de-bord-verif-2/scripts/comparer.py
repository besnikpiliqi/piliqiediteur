import re,sys
def blocs(p):
    t=open(p,encoding='utf-8').read()
    out={}
    for b in re.split(r'^### ',t,flags=re.M)[1:]:
        titre=b.splitlines()[0].strip()
        nodes=re.findall(r'(Seq Scan on \w+|Index Only Scan(?: Backward)? using \w+|Index Scan(?: Backward)? using \w+|Bitmap Index Scan on \w+)',b)
        rows=re.findall(r'\(actual rows=([\d.]+) loops=(\d+)\)',b)
        err=re.findall(r'ERROR:\s+(.*)',b)
        removed=re.findall(r'Rows Removed by (?:Filter|Join Filter|Index Recheck): (\d+)',b)
        buf=re.findall(r'Buffers: shared hit=(\d+)',b)
        tm=re.findall(r'Execution Time: ([\d.]+) ms',b)
        out[titre]=(nodes,rows,err,removed,buf[:1],tm, re.findall(r'^\s*(-?\d+(?:\s*\|\s*[^\n]*)?)\s*$',b,flags=re.M)[:0])
    return out
a=blocs(sys.argv[1]); b=blocs(sys.argv[2])
print('blocs moi',len(a),'correcteur',len(b))
diffplan=0
for k in a:
    if k not in b: print('BLOC ABSENT CHEZ LE CORRECTEUR',k); continue
    na,ra,ea,rma,ba,ta,_=a[k]; nb,rb,eb,rmb,bb,tb,_=b[k]
    if ea!=eb: print('ERREUR DIFF',k,ea,eb)
    if sorted(set(na))!=sorted(set(nb)) or rma!=rmb or ra!=rb:
        diffplan+=1
        print('PLAN DIFF:',k[:90]); print('   moi :',sorted(set(na)),'retirés',rma,'tampons',ba,'temps',ta); print('   corr:',sorted(set(nb)),'retirés',rmb,'tampons',bb,'temps',tb)
print('blocs dont le plan ou les lignes diffèrent:',diffplan)
