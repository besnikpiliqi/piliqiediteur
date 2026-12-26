# Relevé des pages de la maquette où Claire D. (ou un membre) est dans l'administration de Cabinet Exemple
# ou dans le panneau d'un établissement de Cabinet Exemple (pas l'espace du cabinet).
import html, json, os, re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
OUT = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28/archi/releve/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
def vis(s):
    t = BANDE.sub(' ', s)
    for tag in ('script', 'style', 'head'):
        t = re.sub(r'<%s\b.*?</%s>' % (tag, tag), ' ', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', '\n', t)
    t = html.unescape(t).replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ')
    return [x.strip() for x in t.split('\n') if x.strip()]
res = []
for d in sorted(os.listdir(EC)):
    if not os.path.isdir(EC + d) or not (d.startswith('images-module') or d == 'site-public'):
        continue
    for f in sorted(os.listdir(EC + d)):
        if not f.endswith('.html') or f.startswith('index'):
            continue
        s = open(EC + d + '/' + f, encoding='utf-8', errors='replace').read()
        L = vis(s)
        tete = ' | '.join(L[:14])
        espace = None
        if 'Administration de la société' in tete and 'Cabinet Exemple' in tete:
            espace = 'admin'
        elif 'Établissement' in tete and re.search(r'Cabinet Exemple · Lyon (2e|7e)', tete):
            espace = 'panneau'
        if espace:
            txt = '\n'.join(L)
            res.append({'chemin': d + '/' + f, 'espace': espace, 'tete': tete[:220],
                        'caisse': [w for w in ('Caisse', 'Les caisses', 'Réglages de la caisse', 'Clôtures de caisse', 'Caisse sécurisée', 'Produits', 'Devis', 'Postes reconnus', 'Factures et devis', 'Fournisseurs', 'Achats et dépenses') if w in L]})
json.dump(res, open(OUT + 'pages-cabinet.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(Counter(r['espace'] for r in res))
for r in res:
    print(r['espace'], r['chemin'], r['caisse'])
