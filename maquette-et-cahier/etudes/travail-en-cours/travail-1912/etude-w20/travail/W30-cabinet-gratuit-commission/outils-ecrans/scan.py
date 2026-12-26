import re,collections
from charge import *
d=charge()
P={'lien':r'paiements? (par|à un) liens?|liens? de paiement|paiement en ligne|paiements en ligne|payer en ligne|paye[rz]? par (ce |le )?lien',
'stripe':r'stripe',
'commission':r'commission',
'gratuit':r'gratuit',
'vc':r'votre comptable',
'offrecab':r'abonnement (du|de votre) cabinet|offre cabinet',
'carte':r'neuf fonctions|\b79(,00)? ?€',
'formule':r'\b(la|formule) (Complète|Étendue|Essentielle|Simple)\b|quatre formules'}
C={k:re.compile(v,re.I) for k,v in P.items()}
cnt=collections.Counter(); files=collections.defaultdict(set)
for f,r in d.items():
    for k,rx in C.items():
        z=''.join(z for z in 'vcaxshmp' if r.get(z) and rx.search(r[z]))
        if z:
            cnt[(k,'v' if 'v' in z else 'cx' if ('c' in z or 'x' in z or 's' in z) else 'a' if 'a' in z else 'menu')]+=1
            files[k].add(f)
for k in sorted(cnt): print(k,cnt[k])
for k in P:
    cur=[f for f in files[k] if f not in anciennes]
    print(k,len(files[k]),len(cur))
