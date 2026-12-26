import subprocess,re,html
def run(a): return subprocess.run(a,capture_output=True,check=True).stdout.decode()
fs=[f for f in run(['git','grep','-l','-F','Recettes et dépenses','406e1970','--','maquette-et-cahier/en-cours/*.html']).split() if 'depart-' not in f]
seen={}
for f in fs:
    s=run(['git','show',f])
    i=s.find('Recettes et dépenses')
    for m in re.finditer(r'<(nav|div)\b[^>]*class="[^"]*(?:ong|tabs)[^"]*"[^>]*>.*?</\1>',s,re.S):
        t=[' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<svg.*?</svg>','',b,flags=re.S))).split()) for b in re.findall(r'<(?:a|button)\b.*?</(?:a|button)>',m[0],re.S)]
        if 'Fiche' in t and 'Échanges' in t: seen.setdefault(' · '.join(t),[]).append(f.split('en-cours/')[1])
for k,v in seen.items(): print(len(v),k,v[:3])
