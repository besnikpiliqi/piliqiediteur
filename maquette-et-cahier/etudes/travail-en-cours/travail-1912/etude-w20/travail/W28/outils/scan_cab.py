import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corps import corps
R = json.load(open('coquilles.json'))
inv = {}
for l in open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/ecrans-par-partie.tsv').read().split('\n')[1:]:
    if l.strip():
        a = l.split('\t'); inv[a[0]] = a
TER = r"(caisse|ticket|stock|livre de police|chantier|location|hébergement|séjour|\btables?\b|vendeur|vendre|vend\b|vends|produit|activit|espèces|revente|restauration|prix de vente|inventaire|fournisseur|comptoir|poste reconnu|postes reconnus|devis|e-reporting|Je vends)"
parts = sys.argv[2].split(',')
out = open(sys.argv[1], 'w')
for p, a in sorted(inv.items(), key=lambda kv: (kv[1][2], kv[0])):
    r = R[p]
    if a[2] in parts and (r.get('sp') == 'cab' or 'abinet' in r.get('who', '') or sys.argv[3:] == ['tout']):
        b, an = corps(p)
        hits = []
        for m in re.finditer(TER, b, re.I):
            s = max(0, m.start() - 80); e = min(len(b), m.end() + 80)
            hits.append(b[s:e].replace('\n', ' / '))
        out.write(f"===== {p} | {a[2]} | {r.get('who')} | {r.get('h1')} | hits={len(hits)}\n")
        for h in hits[:25]:
            out.write('   - ' + h + '\n')
out.close()
