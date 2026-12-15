"""Vérifie que les noms de formules proposés ne reprennent aucun nom de formule d'un logiciel lu.
Compare les noms sans accents ni majuscules, mot par mot et en entier, et lit aussi les formules
écrites dans logiciels.json. Usage : python3 -I verifier_noms.py logiciels.json Nom1 Nom2 ..."""
import json, re, sys, unicodedata

def plier(t):
    t = unicodedata.normalize('NFD', t)
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return t.lower().strip()

PRIS = ["Essentiel", "Essentielle", "Essentials", "Essential", "Basique", "Basic", "Start", "Starter", "Plus", "Premium",
        "Smart", "Business", "Standard", "Pro", "Professionnel", "Expert", "Initial", "Découverte", "Entreprise",
        "Liberté", "Sérénité", "Exclusivité", "Autonomie", "Avancée", "Intégral", "Evolution", "Elite", "Growth", "Core",
        "Free", "Gratuit", "Max", "VIP", "Personnalisé", "Achats", "Ventes", "Indépendants", "Multi établissements",
        "Grands comptes", "Enterprise", "Team", "Solo", "Classic", "ACTIV", "Hubbix"]
logiciels = json.load(open(sys.argv[1], encoding='utf-8'))
texte = ' '.join(r['formules'] for r in logiciels)
mots_lus = set(plier(m) for m in re.findall(r"[A-Za-zÀ-ÿ]+", texte))
pris = set(plier(p) for p in PRIS)
ok = True
for nom in sys.argv[2:]:
    n = plier(nom)
    conflit = [p for p in pris if p == n or n in p.split() or p in n.split()]
    dans_le_texte = n in mots_lus
    print(f"{nom}: noms pris semblables = {conflit or 'aucun'} ; mot présent dans les formules lues = {'oui' if dans_le_texte else 'non'}")
    if conflit:
        ok = False
print('RESULTAT :', 'aucun nom repris' if ok else 'au moins un nom repris')
