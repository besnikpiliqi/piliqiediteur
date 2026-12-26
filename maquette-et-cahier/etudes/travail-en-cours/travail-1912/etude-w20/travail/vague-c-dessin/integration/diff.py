import csv, json, os, sys, re
R='/tmp/claude-0/s/776445562285/scratchpad/'
M=R+'maquette-cliquable/moteur/'
EC=R+'maquette/maquette-et-cahier/en-cours/'
sys.path.insert(0,M)
import commun
rows=list(csv.DictReader(open(R+'etude-w20/travail/ecrans-vagues/vague-c-table.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
parts=[p for p in open(M+'../parties-finies.txt').read().split()]
tot={'old':0,'new':0}
res={}
for nn in parts:
    old=json.load(open(M+'parties/%s/sources.json'%nn))
    try:
        g,pg=commun.galerie(nn); src,manque=commun.sources(nn,pg)
    except SystemExit as e:
        print(nn,e); continue
    o=set(old); n=set(src)
    tot['old']+=len(o); tot['new']+=len(n)
    res[nn]={'partis':sorted(o-n),'nouveaux':sorted(n-o),'manque':manque,'old':{k:old[k] for k in old}, 'src':{k:v[1] for k,v in src.items()}}
    if o!=n or manque: print(nn,len(o),'->',len(n),'partis',len(o-n),'nouveaux',len(n-o),'manquants',len(manque))
print(tot, len(parts))
json.dump(res,open('diff.json','w'),ensure_ascii=False)
print(json.dumps(list(res['13']['old'].items())[:2],ensure_ascii=False))

# chaque « Ouvrir la page » de l'index contre la source que le moteur prend
from bs4 import BeautifulSoup
ec=[]
for nn in parts:
    if nn=='roles': continue
    d=commun.dossier_partie(nn)
    s=BeautifulSoup(open(d+'/index.html',encoding='utf-8').read(),'html.parser')
    for el in s.find_all(['section','article']):
        if 'ecran' not in (el.get('class') or []) or not el.get('id'): continue
        h=[a.get('href') for a in el.find_all('a') if 'Ouvrir' in a.get_text()]
        if not h: ec.append((nn,el['id'],'sans lien',None)); continue
        cible=os.path.normpath(os.path.join(d,h[0]))
        pris=res[nn]['src'].get(el['id'])
        if pris!=cible: ec.append((nn,el['id'],cible.replace(EC,''),(pris or '').replace(EC,'')))
print('écarts index/source :',len(ec))
for x in ec[:40]: print('  ',x)
for nn in parts:
    if res.get(nn) and (res[nn]['nouveaux'] or res[nn]['manque']): print(nn,'nouveaux',res[nn]['nouveaux'],'manquants',res[nn]['manque'])
print('roles partis', res['roles']['partis'], res['roles']['old'])
json.dump(ec,open('ecarts-index.json','w'),ensure_ascii=False)
