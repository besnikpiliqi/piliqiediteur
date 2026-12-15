"""Relevé dans les bandes (et, pour les connecteurs et la lecture automatique, aussi dans les écrans) des pages suivies :
API et webhooks, Q22.1, Q23.1, PayPal, paiement depuis la banque, prestataire fictif ; connecteurs, import de pièces,
lecture automatique. Écrit etude-u/scan-bandes-15-12.json : {sorte: {page: [extraits]}}."""
import json, re, html, collections
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
PS = json.load(open(R + 'etude-u/pages-suivies-U0.json', encoding='utf-8'))


def ns(t):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).replace(' ', ' ').replace(' ', ' ')


def parts(p):
    t = open(EC + p, encoding='utf-8', errors='replace').read()
    m = re.search(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>(.*?)</aside>', t, flags=re.S)
    b = ns(m.group(1)) if m else ''
    e = re.sub(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
    e = ns(re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', e, flags=re.S))
    return e, b


BANDE = {
    'api': re.compile(r'\bAPI\b|[Ww]ebhooks?|Q22\.\d'),
    'q23': re.compile(r'Q23\.1\b[^.;]{0,40}attente|en attente de l.éditeur[^.;]{0,80}prestataire de paiement'),
    'moyens': re.compile(r'PayPal|depuis (?:leur|sa|votre|la) banque|[Pp]aiement depuis la banque'),
    'fictif': re.compile(r'[Pp]restataire de paiement \(fictif\)|prestataire fictif|prestataire-fictif'),
}
TOUT = {
    'connecteurs': re.compile(r'(?i)\bOCR\b|lecture automatique|lu(?:e|s|es)? automatiquement|reconna(?:issance|ît) automatique|'
                              r'connecteurs?\b(?! de charge)|\bZapier\b|synchronis\w+ avec|lit la pièce|lire la pièce|extrai(?:t|re|te) (?:les|le|la) (?:montant|donnée|ligne|total)|'
                              r'import(?:er|e|ée)? (?:un|une|le|la|les|vos|votre) (?:pdf|reçu|ticket|justificatif|photo|pièce)s?\b(?! de caisse)|photo du (?:reçu|ticket|justificatif)'),
}
out = {k: collections.defaultdict(list) for k in list(BANDE) + list(TOUT)}
pages = [x['page'] for x in PS['suivies']] + [x['page'] for x in PS['ecartees'] if x['raison'] == 'pas un écran']
for p in pages:
    if p.startswith('site-public/'):
        continue
    try:
        e, b = parts(p)
    except FileNotFoundError:
        continue
    for k, rx in BANDE.items():
        for m in rx.finditer(b):
            out[k][p].append('BANDE: ' + b[max(0, m.start() - 90):m.end() + 90])
    for k, rx in TOUT.items():
        for src, t in (('ECRAN', e), ('BANDE', b)):
            for m in rx.finditer(t):
                out[k][p].append(src + ': ' + t[max(0, m.start() - 90):m.end() + 90])
json.dump({k: dict(v) for k, v in out.items()}, open(R + 'etude-u/scan-bandes-15-12.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k, v in out.items():
    print(k, len(v), 'pages')
