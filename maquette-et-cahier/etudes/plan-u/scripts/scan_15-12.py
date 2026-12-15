"""Relevé des pages touchées par les décisions de l'éditeur du 15/12/2026 : API et webhooks, connecteurs, lecture automatique
des pièces, Stripe (prestataire, moyens). Écrit etude-u/scan-15-12.json : {sorte: {page: [extraits]}} pour les pages suivies,
les pages « pas un écran » (galeries) et les copies identiques (rangées sous leur source)."""
import json, re, html, collections
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
PS = json.load(open(R + 'controles/pages-suivies.json', encoding='utf-8'))
def ecran(p):
    t = open(EC + p, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).replace(' ', ' ').replace(' ', ' ')
MOTIFS = {
    'api': re.compile(r'\bAPI\b|[Ww]ebhooks?|[Jj]etons? (?:de l.API|d.API|API)|appels? (?:de l.API|API)'),
    'connecteurs': re.compile(r'(?i)\bOCR\b|lecture automatique|lues? automatiquement|lus automatiquement|reconnaissance automatique|connecteurs?\b|\bZapier\b|\bMake\b(?= )'),
    'stripe': re.compile(r'Prestataire de paiement \(fictif\)|\bPayPal\b|[Pp]aiement depuis (?:la|sa|votre) banque|[Pp]ayer depuis (?:sa|votre|ma) banque|[Vv]irement (?:instantané|depuis la banque)|\bprestataire\b'),
}
out = {k: collections.defaultdict(list) for k in MOTIFS}
pages = [(x['page'], 'suivie') for x in PS['suivies']] + [(x['page'], 'galerie') for x in PS['ecartees'] if x['raison'] == 'pas un écran']
for p, sorte in pages:
    if p.startswith('site-public/'):
        continue
    try:
        e = ecran(p)
    except FileNotFoundError:
        continue
    for k, rx in MOTIFS.items():
        for m in rx.finditer(e):
            out[k][p].append(e[max(0, m.start() - 70):m.end() + 70])
json.dump({k: dict(v) for k, v in out.items()}, open(R + 'etude-u/scan-15-12.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, v in out.items():
    print(k, len(v), 'pages')
