import json, re, sys
R = json.load(open('coquilles.json'))
T = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils/textes.json'))
inv = {}
for l in open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/ecrans-par-partie.tsv').read().split('\n')[1:]:
    if l.strip():
        a = l.split('\t'); inv[a[0]] = a
TERMES = r"(caisse|ticket|\bZ\b|stock|livre de police|chantier|location|hébergement|séjour|\btables?\b|vendeur|vendre|vend |vends|produit|activit|espèces|fond de caisse|revente|restauration|prix de vente|inventaire|fournisseur|comptoir|point de vente|paiement en ligne|e-reporting|occasion|réglages de la caisse)"
def pages(filtre):
    for p, a in inv.items():
        r = R[p]
        if filtre(p, a, r):
            yield p, a, r
def corps(p):
    t = T.get(p.replace('en-cours/', '', 1), '')
    # retire l'annotation (avant le premier 'PILIQI' de la barre) et le menu
    r = R[p]
    return t
if __name__ == '__main__':
    mode = sys.argv[1]
    sel = []
    if mode == 'soc_etab':
        sel = list(pages(lambda p, a, r: r.get('sp') in ('soc', 'etab') and 'Cabinet Exemple' in r.get('who', '')))
    elif mode == 'part':
        sel = list(pages(lambda p, a, r: a[2] in sys.argv[2].split(',') and (r.get('sp') == 'cab' or 'abinet' in r.get('who',''))))
    elif mode == 'page':
        sel = list(pages(lambda p, a, r: any(x in p for x in sys.argv[2].split(','))))
    for p, a, r in sorted(sel):
        t = corps(p)
        # zone hors annotation : après 'Annotation de maquette' bloc ; on garde tout mais on marque
        i = t.find(r.get('h1', '') or '§§§')
        hits = []
        for m in re.finditer(TERMES, t, re.I):
            s = max(0, m.start() - 70); e = min(len(t), m.end() + 70)
            hits.append(t[s:e].replace('\n', ' / '))
        print('=====', p, '|', a[2], '|', r.get('who'), '|', r.get('h1'))
        for h in hits[:int(sys.argv[3]) if len(sys.argv) > 3 else 40]:
            print('   -', h)
