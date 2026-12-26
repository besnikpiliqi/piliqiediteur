import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils')
from charger import *
import re,collections
pats={
 'formule':r'\bformules?\b', 'Essentielle':r'\bEssentielle\b','Etendue':r"\b(l'|L')Étendue\b|\bÉtendue ·|formule Étendue",
 'Complete_formule':r"(la|La|formule|à la|de la) Complète\b|Complète ·|\bComplète (à|—|:|\()",
 'Simple_formule':r"(la|La|formule) Simple\b|Simple · 13|Simple, 13",
 'Legere_Standard':r'\bLégère\b|formule Standard',
 'Changer':r'Changer votre formule','Cequil':r"Ce qu'il vous faut",'Cette_fonction':r'Cette fonction est dans la formule','Passer':r'Passer à la Complète|Passer à l\'(Essentielle|Étendue)','Hors':r'Hors de votre formule',
 'abonnement':r'\babonnements?\b|\bAbonnements?\b','FactPiliqi':r'[Ff]actures? de PILIQI|[Aa]voirs? de PILIQI','prix_form':r'\b(13|25|45|79) € HT|\b(13|25|45|79),00 € HT','opt':r'\b20 € HT|\b5 € HT|0,20 € HT|0,30 € HT','devis500':r'500 factures|sur devis|Demander un devis','forfait':r'\bforfait\b','annee':r"à l'année",'compris':r'[Cc]ompris(e|es)? dans (votre|la) formule|dans chaque formule','caisse_incl':r'Autant de caisses|[Cc]aisse sécurisée (comprise|incluse)','espaceCab':r'Espace du cabinet','cabinet_compl':r'(lien avec un cabinet|cabinet).{0,60}Complète',
}
cnt=collections.defaultdict(list); cnta=collections.defaultdict(list)
for p in pages():
    v=norm(p['v']+'\n'+p['c']); a=norm(p['a'])
    for k,r in pats.items():
        if re.search(r,v): cnt[k].append(p['f'])
        elif re.search(r,a): cnta[k].append(p['f'])
for k in pats: print(k,len(cnt[k]),'annot_seul',len(cnta[k]))
json.dump({'vis':cnt,'ann':cnta},open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils/hits.json','w'))
all_=set().union(*cnt.values()); print(len(all_))
dirs=collections.Counter(f.split('/')[1] for f in all_); print(sorted(dirs.items()))
