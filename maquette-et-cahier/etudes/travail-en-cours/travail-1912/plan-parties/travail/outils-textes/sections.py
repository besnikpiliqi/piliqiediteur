import re,glob,os,collections,sys
A='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/plan/'; N='/dev/shm/ed/plan-neuf/'; ECRIT='--ecrit' in sys.argv
def coupe(t):
    p=re.split(r'(?m)^(?=## |<!-- RÈGLES -->)',t); d=collections.OrderedDict(); d['TÊTE']=p[0]
    for x in p[1:]: d[x.split('\n')[0]]=x
    return d
diff=collections.Counter(); ex=collections.defaultdict(list)
for f in sorted(glob.glob(N+'*/*.md')):
    r=f[len(N):]; a=coupe(open(A+r,encoding='utf-8').read()); n=coupe(open(f,encoding='utf-8').read())
    for k in set(a)|set(n):
        if a.get(k)!=n.get(k): diff[k]+=1; ex[k].append(r[:-3])
    if ECRIT:
        for k in list(a):
            if k in ('TÊTE','## Écrans','## Boutons qui l’ouvrent','## Tables','## Lot','## Fichiers communs','<!-- RÈGLES -->') and k in n: a[k]=n[k]
        kb='## Boutons qui enregistrent'
        if kb in a and kb in n:
            m={}
            for l in n[kb].split('\n'):
                c=l.split(' | ')
                if l.startswith('| ') and len(c)>=5: m.setdefault(c[0],[]).append(c[1])
            o=[]
            for l in a[kb].split('\n'):
                c=l.split(' | ')
                if l.startswith('| ') and len(c)>=5 and len(m.get(c[0],[]))==1 and a[kb].count('\n'+c[0]+' | ')==1: c[1]=m[c[0]][0]
                o.append(' | '.join(c))
            a[kb]='\n'.join(o)
        open(A+r,'w',encoding='utf-8').write(''.join(a.values()))
for k,v in diff.most_common(): print(v,k,ex[k][:14])
