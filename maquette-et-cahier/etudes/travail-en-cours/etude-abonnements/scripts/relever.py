"""Relève les pages de en-cours/ (hors depart-*) dont l'écran parle de l'abonnement, d'une formule ou d'un prix de PILIQI.
Usage : python3 -I relever.py > ../o-releve.txt"""
import os, re, sys, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
import lire as L
EC = L.EC
MOTS = [
    ('formule', re.compile(r'\b(Légère|formules?|Formules?)\b')),
    ('etendue', re.compile(r'\bÉtendue\b')),
    ('complete', re.compile(r'\b(Complète)\b')),
    ('prix49', re.compile(r'49,00 €|49 € HT|58,80 €|53,17 €')),
    ('abonnement', re.compile(r'[Aa]bonnement')),
    ('facturespiliqi', re.compile(r'Factures? de PILIQI|K7Q2XD9M4PTH8WRC|avoir de PILIQI', re.I)),
    ('parmois', re.compile(r'par établissement (ouvert )?et par mois')),
    ('prixfictif', re.compile(r'Prix fictif')),
]
res = []
for d, _, fs in os.walk(EC):
    for f in fs:
        if not f.endswith('.html') or f.startswith('depart-') or f == 'index.html':
            continue
        rel = os.path.relpath(os.path.join(d, f), EC)
        if rel.startswith('essai-factures-recues/'):
            continue
        t = L.ecran(L.lire(rel))
        hits = {k: len(rx.findall(t)) for k, rx in MOTS}
        if any(hits.values()):
            res.append((rel, hits))
res.sort()
json.dump(res, open('/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/releve.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
for rel, h in res:
    print(rel, ' '.join('%s=%d' % (k, v) for k, v in h.items() if v))
