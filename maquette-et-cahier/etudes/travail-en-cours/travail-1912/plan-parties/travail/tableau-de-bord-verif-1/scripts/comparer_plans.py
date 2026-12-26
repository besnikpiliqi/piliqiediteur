import re,sys
V='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-verif-1/essai.sortie.txt'
C='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-correction-2/essai.sortie.txt'
def blocs(f):
    t=open(f,encoding='utf-8').read()
    d={}
    for b in re.split(r'^### ',t,flags=re.M)[1:]:
        titre=b.split('\n')[0].strip()
        code=titre.split()[0]
        noeuds=re.findall(r'((?:Parallel )?(?:Seq Scan|Index Only Scan(?: Backward)?|Index Scan(?: Backward)?|Bitmap Index Scan|Bitmap Heap Scan)(?: using| on) \w+(?: on \w+)?)[^\n]*?\(actual (?:time=[\d.]+\.\.[\d.]+ )?rows=([\d.]+) loops=(\d+)\)',b)
        err=re.findall(r'ERROR:.*',b)
        d[code]=(titre,[(n,r,l) for n,r,l in noeuds],err)
    return d
v=blocs(V); c=blocs(C)
print('blocs',len(v),len(c), 'mêmes codes' if list(v)==list(c) else 'CODES DIFFÉRENTS')
diff=0
for k in c:
    if k not in v: print('ABSENT',k); diff+=1; continue
    if c[k][0]!=v[k][0]: print('TITRE',k)
    nc=[(n,r) for n,r,l in c[k][1]]; nv=[(n,r) for n,r,l in v[k][1]]
    if [n for n,_ in nc]!=[n for n,_ in nv]:
        diff+=1; print('NOEUDS DIFF',k,'\n  corr:',nc,'\n  verif:',nv)
    elif nc!=nv:
        print('LIGNES DIFF',k,[(a,b) for a,b in zip(nc,nv) if a!=b])
    if c[k][2]!=v[k][2]: print('ERREURS DIFF',k,c[k][2],v[k][2])
print('différences de nœuds :',diff)
if len(sys.argv)>1:
    for k in v: print(k, '|', v[k][0][:90], '|', '; '.join(f'{n} ({r}x{l})' for n,r,l in v[k][1]), '|', v[k][2])
