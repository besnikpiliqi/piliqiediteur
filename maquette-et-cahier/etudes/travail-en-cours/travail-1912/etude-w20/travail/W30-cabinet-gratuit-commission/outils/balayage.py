import re, glob, json, sys
R='/home/user/piliqiediteur/'
fichiers=[R+'CLAUDE.md', R+'.claude/feuille-de-route.md']+sorted(f for f in glob.glob(R+'.claude/rules/*.md'))
MOTIFS={
 'carte':r"Paiement par lien|neuf fonctions|\b79\b|805,80|page dédiée|abonnement à part|selon son abonnement|tarifs_|fonctions_societe|reglages_abonnement|\bforfait\b",
 'paiement':r"Stripe|paiements? en ligne|liens? de paiement|application_fee|compte de plateforme|5118|ne prend rien|touche jamais l'argent|jamais à l'éditeur|prestataire d'encaissement",
 'factures':r"factures? (et avoirs )?de PILIQI|Abonnements et logiciels",
 'cabinet':r"non liés?|pas sur PILIQI|hors de PILIQI, le signataire|Votre comptable",
 'commission':r"commission|frais de plateforme",
}
out=[]
for f in fichiers:
    rel=f.replace(R,'')
    for n,l in enumerate(open(f,encoding='utf-8'),1):
        th=[k for k,p in MOTIFS.items() if re.search(p,l,re.I if k!='carte' else 0)]
        if th: out.append({'f':rel,'n':n,'themes':th})
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False)
print(len(out))
from collections import Counter
c=Counter(o['f'] for o in out)
for k,v in sorted(c.items()): print(v,k)
