import re,json
from an import *
exec(open('couv.py').read().split("R=re.compile")[0].replace('print(','(lambda *a:None)('))
R=re.compile(r'paiement par lien|formule Complète|Paiement en ligne|lien de paiement|Stripe|commission',re.I)
for f in reste:
    t=d[f]
    print('##',f.replace('images-module-','m'),'|',t['t'][:80])
    for z in 'vcam':
        L=[t.get(z,'')[max(0,m.start()-90):m.end()+90].replace('\n',' / ') for m in list(R.finditer(t.get(z,'')))[:2]]
        for x in L[:1 if z=='m' else 2]:
            if z!='m': print('  ',z,x)
