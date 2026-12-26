import os,re,glob
R='/home/user/piliqiediteur'; C='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/8-reprise-du-code-existant'
pat=re.compile(r"PermissionRegistry::(deVente|duProprietaire)\(|function (deVente|duProprietaire)\b|duProprietaire\(\)|ne (vend|vendant) (jamais|pas\b)|qui ne vend|sauf celui de vendre|ProprietaireSansVente|proprietaire_ne_(vend|regularise|peut)|[Pp]ropriétaire[^.]{0,60}ne (vend|vendant)|ne vend (jamais|pas)[^.]{0,60}propriétaire|GardesDeLaVente::MESSAGE")
exclu=re.compile(r"(magasin|établissement|territoire|société|elle|il) ne vend|ne vend pas encore|unité ne vend")
rows={}
for f in glob.glob(C+'/*.md'):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        m=re.match(r"\| `([^`]+)` \| (\w+) \| (L\d+) \|",l)
        if m:
            lots=re.findall(r"· (L\d+) : ([^·|]{0,90})",l)
            rows[m.group(1)]=(os.path.basename(f),i,m.group(2),lots)
out=[]
for root in ('app','tests','database','resources'):
    for d,_,fs in os.walk(R+'/'+root):
        for n in sorted(fs):
            p=os.path.join(d,n); rel=p[len(R)+1:]
            try: t=open(p,encoding='utf-8').read().split('\n')
            except Exception: continue
            hits=[i for i,l in enumerate(t,1) if pat.search(l) and not exclu.search(l)]
            if not hits: continue
            r=rows.get(rel)
            out.append((rel,hits,r))
for rel,hits,r in sorted(out):
    if r:
        f,i,dispo,lots=r
        dern=lots[-1] if lots else ('','')
        print(f"{rel} | l.{','.join(map(str,hits[:6]))}{'…' if len(hits)>6 else ''} | {f}:{i} {dispo} {dern[0]} | {dern[1][:60]}")
    else: print(f"{rel} | l.{','.join(map(str,hits[:6]))} | SANS LIGNE")
print(len(out))
