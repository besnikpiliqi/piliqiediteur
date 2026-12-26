import re,os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
pats=['SIREN libéré','SIREN est libéré','n’a pas été saisi dans les 30 jours','rendu en entier','le jour où vous saisissez le code','il commence à la saisie du code','faute de code','Sans code au bout','commence à la saisie du code','Sans code le']
out={}
for d,_,fs in os.walk(EC):
    if 'essai-factures' in d: continue
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(d,f); s=open(p,encoding='utf-8',errors='ignore').read()
        if 'data:font' in s: s=re.sub(r'url\(data:[^)]*\)','url()',s)
        t=re.sub(r'<(style|script)[\s\S]*?</\1>','',s) if len(s)<3e6 else s
        for q in pats:
            for m in re.finditer(q,t):
                c=re.sub(r'<[^>]*>','|',t[max(0,m.start()-160):m.end()+170]); c=re.sub(r'\s+',' ',c)
                out.setdefault(c[100:260],[]).append(p[len(EC):])
for k,v in sorted(out.items(),key=lambda x:-len(x[1])): print(len(v),k,'\n     ',v[:3])
