import re,json,glob,unicodedata
exec(open('scan.py').read().split('strong=')[0])
pat=re.compile(r"(?i:abonnement)|\b(13|25|45|79) ?€|20 € HT|5 € HT|0,20 € HT|0,30 € HT|(?i:\bforfait\b)|(?i:comptes? compris)|(?i:factures? comprises)|(?i:établissement compris)|(?i:comptes? en plus)|(?i:établissements? en plus)|(?i:factures? en plus)|(?i:hors de votre)|(?i:hors de l'offre)|(?i:caisses? (à volonté|illimitée|en plus|comprise|incluse))|(?i:autant de caisses)|(?i:caisses? sans limite)|(?i:sans limite)")
hits=json.load(open('hits.json'))
seen={(h[0],h[1]) for h in hits}
out=[]
for f in files:
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        l=unicodedata.normalize('NFC',l.rstrip('\n'))
        if (f,i) in seen: continue
        ms=list(pat.finditer(l))
        if ms: out.append((f,i,l,[(m.start(),m.group()) for m in ms]))
json.dump(out,open('hits2.json','w'),ensure_ascii=False)
from collections import Counter
for f,n in Counter(o[0] for o in out).most_common(): print(n,f.replace(R+'/','').replace(M+'/','c/'))
print(len(out))
