import subprocess,re,html
def run(a): return subprocess.run(a,capture_output=True,check=True).stdout.decode()
def t(x): return ' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(svg|style|script|nav)\b.*?</\1>','',x,flags=re.S))).split())
fs=[f for f in run(['git','ls-tree','-r','--name-only','406e1970','--','maquette-et-cahier/en-cours/images-module-15','maquette-et-cahier/en-cours/images-module-1d']).split() if f.endswith('.html') and 'depart-' not in f and 'module-15' in f]
seen={}
for f in fs:
    s=t(run(['git','show','406e1970:'+f]))
    if 'Atelier Morel' not in s[:600] or 'J. Morel' not in s[:600]: continue
    hit=re.findall(r'(?:Fils|Demandes|Questions|Vos dépôts|Vos demandes|Demandes de documents|Questions du dossier)\s*\(?\d+\)?',s)
    if hit: seen.setdefault(tuple(hit[:8]),[]).append(f.split('/')[-1])
for k,v in seen.items(): print(k,len(v),v[:4])
