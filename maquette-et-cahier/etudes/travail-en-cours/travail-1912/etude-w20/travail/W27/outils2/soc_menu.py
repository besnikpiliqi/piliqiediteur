import json,sys,collections,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils2')
from corps import corps
r=json.load(open('inv.json'))
noms=['Mobile Express','Maison Ferrand','Troc Multimédia','Lebrun Mobile','Hôtel des Tilleuls','Atelier Morel','Logistique Rivage','Brasserie du Quai','Boulangerie des Quais','Cabinet Exemple','Studio Marchal']
res=collections.defaultdict(list)
for p,v in r.items():
    if v['partie']=='retirée' or v.get('etab') or 'les_caisses' not in v['m']: continue
    s=corps(p)[:600]
    soc=next((n for n in noms if n.lower() in s.lower()),'(autre)')
    res[soc].append(p)
out={k:sorted(v) for k,v in res.items()}
json.dump(out,open('soc_menu.json','w'),ensure_ascii=False,indent=0)
for k,v in sorted(out.items(),key=lambda x:-len(x[1])): print(k,len(v),v[:3])
