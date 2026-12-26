import json,re,pickle
from an import *
lignes=pickle.load(open('lignes.pkl','rb'))[0]
rel=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/releve-ecrans.json',encoding='utf-8'))
def norm(p):
    p=p.split('en-cours/')[-1]
    if p.startswith('images-module-') and not p.startswith('images-module-1d/'):
        mod,nom=p.split('/',1); c='images-module-1d/%s-%s'%(mod,nom)
        if c in d: return c
    return p
fam={x['fonction']:x['chemins'] for x in rel['familles_par_fonction']}
k=[x for x in fam if 'Paiement' in x]
print(k, type(fam[k[0]]), str(fam[k[0]])[:200])
L=fam[k[0]]
s=set()
for x in L: s.add(norm(x['chemin'] if isinstance(x,dict) else x))
reste=sorted(s-set(lignes))
print('famille lien',len(s),'hors TSV',len(reste))
for f in reste: print('  F',f.replace('images-module-','m'), '' if f in d else '(absent)', '' if f in C else '(pas courant)')
R=re.compile(r'paiement par lien|formule Complète|quatre formules|neuf fonctions|commissions? à Stripe|ne touche jamais l.argent|Ajoutez un moyen de paiement à votre abonnement',re.I)
s2={f for f in C if any(R.search(d[f].get(z,'')) for z in 'vca')}
reste2=sorted(s2-set(lignes)-set(reste))
print('motifs',len(s2),'hors TSV',len(reste2))
for f in reste2:
    m=[z+':'+d[f][z][max(0,mm.start()-60):mm.end()+40].replace('\n',' / ') for z in 'vca' for mm in [R.search(d[f].get(z,''))] if mm]
    print('  R',f.replace('images-module-','m'),'|',m[0][:170])
e=[x for x in rel['ecrans'] if re.search('abonn|cabinet|éditeur|public|site',json.dumps(x,ensure_ascii=False),re.I)]
s3={norm(x['chemin']) for x in e}-set(lignes)-set(reste)-set(reste2)
print('ecrans carte hors TSV',len(s3))
for f in sorted(s3):
    x=[x for x in e if norm(x['chemin'])==f][0]
    print('  E',f.replace('images-module-','m'),'|',x.get('famille','')[:30],'|',x.get('changement','')[:110])
