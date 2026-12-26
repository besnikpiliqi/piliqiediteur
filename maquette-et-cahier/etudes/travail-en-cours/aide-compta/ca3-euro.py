import re,glob,sys,os
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
inv={}
for l in open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if len(c)>7 and c[1].isdigit(): inv.setdefault(c[7],[]).append(c[0][:4]+c[1])
S='(?:[ \u00a0\u202f]|&nbsp;)'
f=lambda y:f'{y:,}'.replace(',','\u202f')+'\u00a0€'
out=[]
for p in sorted(glob.glob(E+'images-module-*/*.html')):
    if os.path.basename(p).startswith('depart') or p[len(E):] not in inv: continue
    s=open(p,encoding='utf-8').read()
    if '28</td>' not in s or 'nette due' not in s: continue
    P=re.split(r'(<style[\s\S]*?</style>|<script[\s\S]*?</script>)',s); V=[]
    def tab(m):
        t=m.group(0)
        if not re.search(r'>28</td>',t): return t
        def r(k): return f((int(re.sub(r'\D','',k.group(1)))+50)//100)
        u=''.join(re.sub(r'(?<=class="num">)(\d[\d \u00a0\u202f]*,\d\d)'+S+'€',r,l) for l in re.split(r'(?=<tr)',t))
        g={}
        for l in re.split(r'(?=<tr)',u):
            a=re.search(r'>(\w\w)</td>',l); n=re.findall(r'class="num">([^<]*)</td>',l)
            if a and n:
                d=re.sub(r'\D','',n[-1]); g[a.group(1)]=int(d) if d and ',' not in n[-1] else n[-1]
        V.append(g)
        try: d=g['16']-g['23']
        except Exception: return u
        if d>=0 and g.get('28')!=d and u!=t:
            L=re.split(r'(?=<tr)',u)
            for i,l in enumerate(L):
                a=re.search(r'>(28|32)</td>',l)
                if a: L[i]=l.replace(f(g[a.group(1)]),f(d))
            u=''.join(L); g['28']=g['32']=d
        return u
    for i in range(0,len(P),2): P[i]=re.sub(r'<table[\s\S]*?</table>',tab,P[i])
    n=''.join(P); r=p[len(E):]
    ok=[(g.get('16'),g.get('23'),g.get('28'),g.get('32'),g.get('19'),g.get('20'),g.get('22')) for g in V]
    ch=n!=s
    for g in V:
        try:
            d=g['16']-g['23']
            bad = (g.get('28')!=d and d>=0)
        except Exception as e: bad=str(e)
        if ch or bad: out.append((inv.get(r,['hors']),ch,bad,ok,r[-60:]))
    if ch: open('/tmp/claude-0/s/776445562285/scratchpad/aide-compta/ecrans.txt','a').write('\n'+r) if '--ecrit' in sys.argv else 0
    if ch and '--ecrit' in sys.argv: open(p,'w',encoding='utf-8').write(n)
for o in out: print(*o)
