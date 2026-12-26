"""Relevé de lecture seule des pages de la vague A : menu, lignes de bande et passages du texte visible que W29 touche.
Écrit vague-a-outils/exploration.json. Lancer : python3 -I explorer.py"""
import csv, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voir import EC, visible, nav, bande, sans_nav, n
V = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/'
rows = [x for x in csv.DictReader(open(V + 'recouvrements.tsv', encoding='utf-8'), delimiter='\t') if x['vague'] == 'A']
rel = {}
for x in csv.DictReader(open(V + 'w29-releve/releve-recale.tsv', encoding='utf-8'), delimiter='\t'):
    rel.setdefault(x['chemin'], []).append(x)
CLES = [r'moi-même', r'Étape \d sur \d', r'Votre vente', r'sauf celui de vendre', r'sauf celles de vente', r'se décoche', r'ne vendez pas',
        r'Nouvelle facture', r'Nouveau paiement', r'Fermer ma caisse', r'Z de caisse', r'Ensuite :', r'vend\b', r'vendre', r'caisse personnelle']
out = []
for x in rows:
    vari = [v.strip() for v in x['variantes_a_corriger'].split(';') if v.strip()]
    fig = [v.strip() for v in x['variantes_figees'].split(';') if v.strip()]
    for role, p in [('vivante', x['page_vivante'])] + [('variante', v) for v in vari]:
        s = open(EC + p, encoding='utf-8', errors='replace').read()
        t = visible(sans_nav(s))
        hits = {}
        for k in CLES:
            hits[k] = [t[max(0, m.start() - 90):m.end() + 110] for m in re.finditer(k, t)][:6]
        b = bande(s)
        out.append({'vivante': x['page_vivante'], 'role': role, 'chemin': p, 'lots': x['lots'], 'figees': fig if role == 'vivante' else [],
                    'nav': nav(s), 'bande_w29': [l for l in b if re.search(r'Caisse|moi-même|vend|Vendeurs', l)], 'nb_bande': len(b),
                    'hits': {k: v for k, v in hits.items() if v}, 'releve': [(r['nature'], r['changement']) for r in rel.get(p, [])],
                    'compte': x['compte_qui_regarde'], 'menus_touches': x['menus_touches'], 'changement': x['changement_de_chaque_lot']})
json.dump(out, open(V + 'vague-a-outils/exploration.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'pages')
