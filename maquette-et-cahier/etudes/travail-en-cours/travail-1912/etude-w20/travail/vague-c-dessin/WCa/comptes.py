import subprocess,re,html
def run(a): return subprocess.run(a,capture_output=True,check=True).stdout.decode()
def t(x): return ' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(svg|style|script|nav)\b.*?</\1>','',x,flags=re.S))).split())
fs=[f for f in run(['git','ls-tree','-r','--name-only','406e1970','--','maquette-et-cahier/en-cours/images-module-15','maquette-et-cahier/en-cours/images-module-1d']).split() if f.endswith('.html') and 'depart-' not in f and ('module-15' in f.split('/')[-1] or 'images-module-15/' in f)]
for f in fs:
    s=t(run(['git','show','406e1970:'+f]))
    if 'Atelier Morel' not in s[:700] or 'J. Morel' not in s[:700]: continue
    hit=re.findall(r'(?:Fils|Demandes|Questions|Vos dépôts|Vos demandes|Ce qui vous est demandé|Demandes de votre comptable|Questions de votre comptable)\s+\d+\b(?!/)',s)
    if hit: print(f.split('/')[-1],hit[:8])
