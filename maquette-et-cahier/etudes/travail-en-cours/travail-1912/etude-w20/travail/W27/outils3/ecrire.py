import json,os,sys
B='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/'
sys.path.insert(0,B+'outils3')
from donnees import existants,nouveaux,fictifs
inv=json.load(open(B+'outils2/inv.json')); soc=json.load(open(B+'outils2/soc_menu.json'))
RAC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def ok(p): return p in inv or os.path.exists(RAC+p)
pre=('V1-premieres-etapes','V2-verification-attente','V2-verification-courrier-impossible','VS1-verification-administrateur-attente','E24.8-','N24.11-premieres-etapes')
import re
sys.path.insert(0,B+'outils2')
from corps import corps
bulle=sorted(p for p in inv if inv[p]['partie']!='retirée' and 'et une caisse personnelle' in corps(p) and not inv[p].get('etab','') or (inv[p]['partie']!='retirée' and 'et une caisse personnelle' in corps(p) and 'CABINET' not in (inv[p].get('etab') or '')))
bulle=sorted(set(p for p in bulle if 'et une caisse personnelle' in corps(p) and 'CABINET' not in (inv[p].get('etab') or '') and 'panneau-du-cabinet' not in p))
cab=sorted([p for p,v in inv.items() if v['partie']!='retirée' and v.get('etab') and 'CABINET EXEMPLE' in v['etab']]+soc['Cabinet Exemple'])
for d in existants:
    if d['page'].startswith('Lot : « Les caisses » retiré'):
        d['pages']=soc['Hôtel des Tilleuls']+soc['Logistique Rivage']+[p for p in soc['Brasserie du Quai'] if p.split('/')[-1].startswith(pre)]
    if d['page'].startswith('Lot : bulle'): d['pages']=bulle
    if d['page'].startswith('Lot : écrans du cabinet'): d['pages']=cab
for n in nouveaux:
    n['regle']=n['regle'].replace('« Autorisations 12 sur 40 » : sans','le nombre « [n] sur [N] » de chaque compte se compte sans')
manque=[]
for d in existants:
    for p in d.get('pages') or ([d['page']] if not d['page'].startswith('Lot') else []):
        if not ok(p): manque.append(p)
for n in nouveaux:
    for p in re.findall(r'[\w\-./]+\.html',n['depart']+' '+n['modele']):
        q=p if '/' in p else None
        if q and not ok(q): manque.append('modèle '+q)
        if not q and not any(k.endswith('/'+p) for k in inv): manque.append('modèle '+p)
print('pages introuvables :',manque)
for d in existants:
    if d.get('pages'): d['nombre']=len(d['pages'])
json.dump({'existants':existants,'nouveaux':nouveaux,'fictifs':fictifs},open(B+'etude-ecrans.json','w'),ensure_ascii=False,indent=1)
seules=[d for d in existants if not d.get('pages')]; lots=[d for d in existants if d.get('pages')]
uniq=set(); uniq_sans_cab=set()
for d in existants:
    ps=d.get('pages') or [d['page']]
    uniq|=set(ps)
    if not d['page'].startswith('Lot : écrans du cabinet'): uniq_sans_cab|=set(ps)
doubles=[p for p in uniq_sans_cab if sum(p in (d.get('pages') or [d['page']]) for d in existants)>1]
print('entrées',len(existants),'seules',len(seules),'lots',len(lots),'pages uniques',len(uniq),'sans le cabinet',len(uniq_sans_cab),'nouveaux',len(nouveaux),'fictifs',len(fictifs))
print('pages dans deux entrées :',sorted(x.split('/')[-1] for x in doubles))
for d in lots: print(' ',len(d['pages']),d['page'])
print('panneaux avec caisse',sum(f['pages_qui_montrent_une_caisse'] for f in fictifs if not f['societe'].startswith('Cabinet')))
