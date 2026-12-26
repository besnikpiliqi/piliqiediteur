# Recense, dans toutes les pages de EC, celles qui montrent la barre d'onglets du dossier, et l'onglet allumé
import os,re,json,sys,collections
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
res=collections.defaultdict(list)
for d in sorted(os.listdir(EC)):
    if not d.startswith('images-module'): continue
    for f in sorted(os.listdir(os.path.join(EC,d))):
        if not f.endswith('.html') or f.startswith('depart-') or f=='index.html': continue
        s=open(os.path.join(EC,d,f),encoding='utf-8',errors='replace').read()
        m=re.search(r'<button class="filtre">Synthèse</button>|<button class="filtre filtre--actif">Synthèse</button>',s)
        if not m: continue
        seg=s[m.start()-200:m.start()+2500]
        a=re.search(r'filtre--actif"[^>]*>([^<]+)<',seg)
        t=re.search(r'<title>(.*?)</title>',s)
        res[a.group(1) if a else '?'].append(f'{d}/{f}')
json.dump(res,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
for k,v in res.items(): print(k,len(v))
