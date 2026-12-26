"""Balayage de toute la maquette : pages hors des lots W28 qui montrent encore ce que W28 change."""
import glob, html, json, os, re
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)

def n(s):
    s = (s or '').replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s).strip()

def visible(s):
    t = BANDE.sub(' ', s)
    for tag in ('script', 'style', 'head'):
        t = re.sub(r'<%s\b.*?</%s>' % (tag, tag), ' ', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ' ' + n(html.unescape(t)) + ' '

connus = set()
for l in 'abcd':
    d = json.load(open(W + 'lots/W28%s.json' % l, encoding='utf-8'))
    for p in d['pages_a_corriger']:
        connus.add(p['chemin']); connus.update(p.get('figees', []))
    connus.update(x for x in d.get('en_attente', {}).get('pages', []) if x.endswith('.html'))
    connus.update(r['chemin'] for r in d.get('pages_a_retirer', []))
PARTOUT = [r'honoraires? compl[ée]mentaires?', r'autoris[ée]e? à y vendre']
CABINET = ["Je vends moi-même ici", "Votre vente", "Les caisses", "Postes reconnus", "Nouveau devis", "Fournisseurs", "Achats et dépenses",
           "Caisse sécurisée", "Clôtures de caisse", "Factures et devis", "Réglages de la caisse", "Ouvrir ma caisse"]
res = {'partout': [], 'cabinet': []}
for p in sorted(glob.glob(EC + '**/*.html', recursive=True)):
    c = p[len(EC):]
    if c in connus or '/depart-' in c or c.startswith('depart-'):
        continue
    v = visible(open(p, encoding='utf-8', errors='replace').read())
    for motif in PARTOUT:
        for m in re.finditer(motif, v, re.I):
            res['partout'].append((c, v[max(0, m.start() - 90):m.end() + 60]))
            break
    # page vue dans le panneau ou l'administration de Cabinet Exemple, ou dans l'inscription d'un cabinet
    cab = ('Cabinet Exemple · Lyon' in v and ('CABINET EXEMPLE · ' in v)) or ('Administration de la société' in v and 'Cabinet Exemple' in v and 'Propriétaire · Cabinet Exemple' in v) \
        or re.search(r'inscription[^/]*cabinet|A2-', c, re.I) or 'Cabinet Delmas' in v
    if cab:
        trouves = [x for x in CABINET if x in v]
        if trouves:
            res['cabinet'].append((c, trouves))
json.dump(res, open(W + 'travail/W28/archi/balayage/resultat.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('partout :', len(res['partout']), '· cabinet :', len(res['cabinet']))
