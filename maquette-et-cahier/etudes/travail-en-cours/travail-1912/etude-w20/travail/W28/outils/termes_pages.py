import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corps import corps
TERMES = ['caisse','Caisse','ticket','Ticket','stock','Stock','livre de police','Revente','Restauration','Hébergement','Chantiers','Location','Objets d’occasion','vendre','Vendre','vente','Vente','Panier','comptoir','Nouveau devis','devis','Devis','titres-restaurant','chèques-vacances','fidélité','Produits','Z ']
for p in sys.argv[1:]:
    b, a = corps(p)
    hits = {}
    for t in TERMES:
        n = b.count(t)
        if n: hits[t] = n
    print(p.split('/')[-1], hits)
    for t in ['caisse','Caisse','ticket','stock','Stock','comptoir','Nouveau devis','vend','Vend','Panier','Revente','titres-restaurant']:
        for m in re.finditer(re.escape(t), b):
            s = b[max(0,m.start()-90):m.end()+90].replace('\n',' / ')
            print('    ·', s)
            break
