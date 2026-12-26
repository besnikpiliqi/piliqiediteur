import re,pickle
from an import *
lignes=pickle.load(open('lignes.pkl','rb'))[0]
sel=[f for f,v in lignes.items() if v[0]=='a' and re.search(r'N24\.1-abonnement|N24\.13|N24\.6|E24\.1-verif|EM24\.16|N13\.5',f)]
sel+=[f for f in C if re.search(r'EM24\.15-email-formule|N25\.16-facture|N11-conditions|N2b-apercu-pdf-version-cond|SP9-commencer',f)]
for f in sel:
    v=d[f]['v']
    soc=sorted(set(re.findall(r'(?:SAS|SARL|EI|EURL) (?:Mobile Express|Atelier [A-Z]\w+|Brasserie du Quai|Boulangerie des Quais|Studio Marchal|Hôtel des Tilleuls|Logistique Rivage|Maison Ferrand|[A-Z]\w+(?: [A-Z]\w+)?)',v)))[:3]
    L=[l for l in v.split('\n') if re.search(r'Paiement par lien|Plafond|Formule|formule|Total|€ HT|à l’année|annuel',l)]
    print('##',f.replace('images-module-','m'),soc)
    print('   ',' | '.join(L)[:520])
