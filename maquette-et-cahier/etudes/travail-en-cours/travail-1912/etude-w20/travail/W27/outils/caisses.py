import json, re, collections
T = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils/textes.json'))
MARQUES = {
 'menu_caisse': r'\nCaisse\n',
 'ma_caisse': r'\nMa caisse\n',
 'les_caisses': r'\nLes caisses\n',
 'ventes_attente': r'Ventes en attente',
 'ouvrir_ma_caisse': r'Ouvrir ma caisse',
 'fermer_ma_caisse': r'Fermer ma caisse',
 'reglages_caisse': r'Réglages de la caisse',
 'ticket_tk': r'TK-[A-Z0-9]{2,5}-20\d\d-\d+',
 'ticket_z': r'Z-[A-Z0-9]{2,5}-20\d\d-\d+',
 'clotures_caisse': r'\nClôtures de caisse\n',
 'caisse_securisee': r'\nCaisse sécurisée\n',
 'je_vends': r'Je vends moi-même ici',
}
def etab(t):
    m = re.search(r'\n([A-ZÀ-Ü][A-ZÀ-Ü\.\' ,\-]{2,40}) · ([A-Z0-9]{2,5})\n', t)
    return (m.group(1).strip() + ' · ' + m.group(2)) if m else None
par_etab = collections.defaultdict(lambda: collections.Counter())
pages = {}
for p, t in T.items():
    if p.endswith('index.html'):
        continue
    e = etab(t)
    marques = [k for k, r in MARQUES.items() if re.search(r, t)]
    pages[p] = {'etab': e, 'marques': marques}
    if e:
        par_etab[e]['pages'] += 1
        for k in marques:
            par_etab[e][k] += 1
json.dump(pages, open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils/marques.json', 'w'), ensure_ascii=False, indent=0)
cles = ['pages'] + list(MARQUES)
print('\t'.join(['etab'] + cles))
for e, c in sorted(par_etab.items(), key=lambda x: -x[1]['pages']):
    print('\t'.join([e] + [str(c[k]) for k in cles]))
# pages sans en-tête d'établissement qui montrent des marques de caisse
sans = collections.Counter()
for p, d in pages.items():
    if d['etab'] is None:
        for k in d['marques']:
            sans[k] += 1
print('SANS EN-TETE', dict(sans))
