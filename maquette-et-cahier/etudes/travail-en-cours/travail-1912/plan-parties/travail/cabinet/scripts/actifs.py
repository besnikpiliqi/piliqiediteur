import csv, re, html, sys, json
BASE = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/'
TSV = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties/ecrans-par-partie.tsv'
OUT = sys.argv[1]
rows = list(csv.DictReader(open(TSV, encoding='utf-8'), delimiter='\t'))
res = []
for x in rows:
    if not x['partie proposée'].startswith('cabinet/'):
        continue
    p = BASE + x['chemin']
    try:
        t = open(p, encoding='utf-8').read()
    except FileNotFoundError:
        res.append({'chemin': x['chemin'], 'ancienne': x['partie proposée'], 'menu': '?absent', 'onglet': '', 'h1': ''})
        continue
    m = re.search(r'<button class="ni on">.*?<span class="nl">(.*?)</span>', t, re.S)
    menu = html.unescape(re.sub('<[^>]+>', '', m.group(1))) if m else ''
    onglet = ''
    for fm in re.finditer(r'<div class="filtres">(.*?)</div>', t, re.S):
        bloc = fm.group(1)
        if 'Synthèse' in bloc and 'Fiche' in bloc:
            a = re.search(r'filtre--actif">(.*?)</button>', bloc, re.S)
            if a:
                onglet = html.unescape(re.sub('<[^>]+>', '', a.group(1)))
            else:
                onglet = '(barre sans actif)'
            break
    h = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
    h1 = html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', h.group(1)))).strip() if h else ''
    res.append({'chemin': x['chemin'], 'ancienne': x['partie proposée'], 'code': x['code'], 'titre': x['titre'], 'menu': menu, 'onglet': onglet, 'h1': h1[:80]})
json.dump(res, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for r in res:
    print(r['ancienne'][8:], '|', r['chemin'].replace('en-cours/images-module-', '')[:70], '| M:', r['menu'], '| O:', r['onglet'], '| H:', r['h1'][:50])
