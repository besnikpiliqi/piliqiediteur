"""Cherche, à l'écran (hors bande), les types de charge de PILIQI suivis ou précédés d'un compte 6xxx."""
import sys, re, os, json
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
TYPES = ["Matières premières et fournitures", "Autres approvisionnements", "Sous-traitance", "Fournitures", "Électricité", "Gaz", "Eau", "Carburant", "Loyer", "Location de matériel", "Location d’un véhicule de tourisme", "Entretien et réparations", "Entretien d’un véhicule de tourisme", "Assurances", "Formation", "Honoraires", "Publicité", "Cadeaux", "Transport de marchandises", "Repas et réceptions", "Transport de personnes", "Indemnités kilométriques", "Hébergement", "Téléphone et internet", "Frais bancaires", "Autres", "Impôts et taxes", "Abonnements et logiciels", "Véhicule de tourisme"]
def ecran(p):
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', '', t, flags=re.S)
    t = re.sub(r'<(svg|script|style)\b.*?</\1>', '', t, flags=re.S)
    x = re.sub(r'<[^>]+>', ' | ', t)
    return re.sub(r'(\s*\|\s*)+', ' | ', x)
res = {}
for racine, ds, fs in os.walk(EC):
    for f in fs:
        if not f.endswith('.html') or f.startswith('depart-'):
            continue
        p = os.path.join(racine, f)
        x = ecran(p)
        for m in re.finditer(r'\b(6\d{2,5}|28\d{2,3})\b', x):
            ctx = x[max(0, m.start() - 90):m.end() + 90]
            for ty in TYPES:
                if ty in ctx:
                    res.setdefault(os.path.relpath(p, EC), set()).add(re.sub(r'\s+', ' ', ctx))
                    break
for p in sorted(res):
    print('==', p, len(res[p]))
    for c in sorted(res[p])[:4]:
        print('   ', c[:200])
