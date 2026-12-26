import sys,re,glob
sys.path.insert(0,'/dev/shm/ed'); from tva import E,P,R
from multiprocessing import Pool
EMP=glob.glob(R+'ecrans-manquants/**/*.html',recursive=True)
def f(p):
    t=open(p,encoding='utf-8',errors='replace').read(); b=re.sub(r'<svg.*?</svg>','',re.sub(r'<aside class="annotation.*?</aside>','',t[t.find('<body'):],flags=re.S),flags=re.S)
    r=[]
    if 'data-chiffre="tva"' in b: r.append('CARTE')
    for m in re.finditer(r'TVA à payer|crédit de TVA de votre déclaration|Indiquer mon crédit de TVA|chcredgo',b):
        r.append(m[0]+' :: '+re.sub(r'\s+',' ',re.sub('<[^>]*>','|',b[max(0,m.start()-90):m.end()+110])))
    return p,r
if __name__=='__main__':
    X=[x for x in Pool(8).map(f,[E+p for p in P]+EMP,20) if x[1]]
    print('EM fichiers',len(EMP),'| EM avec carte',[p for p,r in X if 'ecrans-manquants' in p and 'CARTE' in r])
    for p,r in X:
        if 'ecrans-manquants' in p: print('EM',p[-80:],r[:2])
    print('--- hors carte')
    seen={}
    for p,r in X:
        if 'ecrans-manquants' in p: continue
        for a in r:
            if a=='CARTE': continue
            k=re.sub(r'\d[\d\s,]*','N',a.split(' :: ')[1])[60:190] if ' :: ' in a else a
            seen.setdefault(k,[]).append(p[len(E):])
    for k,v in sorted(seen.items(),key=lambda x:-len(x[1])): print(len(v),v[0],'|',k)
