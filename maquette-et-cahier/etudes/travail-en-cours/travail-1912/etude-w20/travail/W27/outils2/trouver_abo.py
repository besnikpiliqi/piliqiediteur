import json,re,collections,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils2')
from corps import corps, T
r=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils2/inv.json'))
pat=re.compile(r'[Éé]tablissements? en plus|Comptes en plus|Factures en plus|Formule (Simple|Essentielle|Étendue|Complète)|HT par mois|Votre abonnement commence',re.I)
res=collections.defaultdict(list)
for p,v in r.items():
    s=corps(p)
    if pat.search(s):
        res[v['partie']].append(p)
tot=0
for k,l in sorted(res.items()):
    print(k,len(l)); tot+=len(l)
    for p in sorted(l): print('   ',p)
print(tot)
json.dump(res,open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils2/pages_abo.json','w'),ensure_ascii=False,indent=0)
