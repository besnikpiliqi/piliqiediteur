import sys,re; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils')
from charger import *
PAT=re.compile(r"(?i:formules?\b)|\bEssentielle\b|\bÉtendue\b|\bComplète\b|[Aa]bonnement |[Vv]otre abonnement|factures? de PILIQI|avoirs? de PILIQI|€ HT par (mois|établissement)|factures en plus|comptes en plus|Mon forfait|votre forfait|ce qui lui sert|sur devis")
FAUX=re.compile(r"Formule d'arrondi|Formule du barème|arrondi par la formule|Formule chambre|formule garde ses composants|Formule à prix unique|Composants de la formule|Part de la formule|comme une formule|Abonnements et logiciels|Abonnement du logiciel|Abonnement au logiciel|sur les abonnements de|Abonnement, (octobre|novembre)|Abonnement téléphone|Abonnements \(caisse|Abonnement de maintenance|Entretien|Formule de l'établissement : euro|Étendue du mandat|Abonnement du 09/10")
res={}
for p in pages():
    if p['f'].endswith('/index.html'): continue
    L=[]
    for z in 'vc':
        for line in norm(p[z]).split('\n'):
            if PAT.search(line) and not FAUX.search(line) and line.strip() not in ('Abonnement',):
                L.append(line)
    if L: res[p['f']]=L
