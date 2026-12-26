"""Partie de chaque écran présent : python3 -I outils/ecrans_parties.py (après ecrans_presents.py)
Dans l'ordre : decoupage/ecrans-choisis.json (choix à la main), le relevé (donnees/ecrans-par-partie-releve.tsv), la partie la
plus fréquente des écrans du même code. Écrit donnees/ecrans-des-parties.tsv : partie, code, nom, chemin, titre, comment."""
import collections, csv, html, json, os, re, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'; P = R + 'plan-parties/'; M = R + 'maquette/maquette-et-cahier/en-cours/'
lire = lambda f: list(csv.DictReader(open(P + 'donnees/' + f, encoding='utf-8'), delimiter='\t'))
FUSION = {"societe/bonjour": "cabinet/accueil", "cabinet/nouveau-dossier": "cabinet/inviter-le-client", "cabinet/bilan-d-ouverture": "societe/tenue-de-l-exercice", "societe/vue-d-ensemble": "societe/cabinet-comptable", "societe/comptabilite": "societe/tenue-de-l-exercice"}
rel = {r['chemin'].replace('en-cours/', '')[:-5]: FUSION.get(r["partie"], r["partie"]) for r in lire("ecrans-par-partie-releve.tsv")}
choix = json.load(open(P + 'decoupage/ecrans-choisis.json', encoding='utf-8'))
CODE = r'(?:^|[/-])([A-Z]{1,3}\d+(?:\.\d+)?[a-z]?)(?=-)'
freq = collections.defaultdict(collections.Counter)
for k, p in rel.items():
    if p != 'retirée':
        for c in re.findall(CODE, k.split('/')[-1]): freq[c][p] += 1
parties = set(json.load(open(P + 'donnees/parties.json', encoding='utf-8'))['parties'])
sortie, sans, servis = [], [], set()
for r in lire('ecrans-presents.tsv'):
    k = r['dossier'] + '/' + r['nom']; n = re.sub(r'-v2$', '', r['nom']); codes = re.findall(CODE, n)
    p = next((v for m, v in choix.items() if k == m or (m.endswith('*') and k.startswith(m[:-1]))), None); q = 'choix'
    if p: servis |= {m for m in choix if k == m or (m.endswith('*') and k.startswith(m[:-1]))}
    if not p:
        p = rel.get(k) or rel.get(r['chemin'][:-5]); q = 'relevé'
        if p == 'retirée': p = None
    if not p:
        p = next((freq[c].most_common(1)[0][0] for c in reversed(codes) if freq.get(c)), None); q = 'même code'
    if not p or p not in parties: sans.append((k, p)); continue
    t = re.search(r'<title>(.*?)</title>', open(M + r['chemin'], encoding='utf-8').read(200000), re.S)
    sortie.append((p, codes[-1] if codes else r['nom'].split('-')[0], r['nom'], r['chemin'], html.unescape(re.sub(r'\s+', ' ', t[1]).strip()) if t else '', q))
sortie.sort()
w = csv.writer(open(P + 'donnees/ecrans-des-parties.tsv', 'w', encoding='utf-8', newline=''), delimiter='\t', lineterminator='\n')
w.writerow(['partie', 'code', 'nom', 'chemin', 'titre', 'comment']); w.writerows(sortie)
print(len(sortie), 'écrans rangés,', collections.Counter(x[5] for x in sortie), '; sans partie', len(sans), sans[:60]); print('choix sans écran', sorted(set(choix) - servis))
c = collections.Counter(x[0] for x in sortie)
print('peu ou pas d’écran :', {p: c[p] for p in sorted(parties) if c[p] < 4 and (c[p] or not p.startswith('commun/'))})
