import glob, os, re

RULES = '/home/user/piliqiediteur/.claude/rules/'
BASE = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
MIENS = {
    'prix-et-tva.md': ['prix-et-tva.md', 'tva-sur-la-marge.md'],
    'tva-sur-la-marge.md': ['tva-sur-la-marge.md'],
    'prix-et-tva-des-achats.md': ['prix-et-tva-des-achats.md'],
    'achats-et-stock.md': ['achats-et-stock.md'],
    'paiements-et-avoirs.md': ['paiements-et-avoirs.md', 'demandes-repetees.md'],
    'demandes-repetees.md': ['demandes-repetees.md', 'paiements-et-avoirs.md'],
    'catalogue.md': ['catalogue.md'],
    'documents-de-vente.md': ['documents-de-vente.md'],
    'devis.md': ['devis.md'],
    'hebergement-chantiers-location.md': ['hebergement-chantiers-location.md'],
    'territoires-et-ventes-hors-de-france.md': ['territoires-et-ventes-hors-de-france.md'],
}
THEMES = {
    'Prix et TVA des ventes': 'prix-et-tva.md',
    'Prix et TVA des achats': 'prix-et-tva-des-achats.md',
    'Achats et stock': 'achats-et-stock.md',
    'Paiements et avoirs, demandes répétées': 'paiements-et-avoirs.md',
    'Paiements et avoirs': 'paiements-et-avoirs.md',
    'Demandes répétées': 'demandes-repetees.md',
    'Clients, produits, fournisseurs': 'catalogue.md',
    'Documents de vente': 'documents-de-vente.md',
    'Devis': 'devis.md',
    'Hébergement, chantiers et location': 'hebergement-chantiers-location.md',
    'Territoires et ventes hors de France': 'territoires-et-ventes-hors-de-france.md',
    'TVA sur la marge': 'tva-sur-la-marge.md',
}
neuf = {f: open(BASE + 'nouveau/' + f, encoding='utf-8').read() for f in set(sum(MIENS.values(), []))}

sources = {}
for p in sorted(glob.glob(RULES + '*.md')):
    sources['rules/' + os.path.basename(p)] = p
sources['CLAUDE.md'] = '/home/user/piliqiediteur/CLAUDE.md'
for p in sorted(glob.glob(BASE + 'nouveau/*.md')):
    b = os.path.basename(p)
    if b not in neuf:
        sources['nouveau/' + b] = p

re_ligne = re.compile(r'`?(' + '|'.join(re.escape(f) for f in MIENS) + r')`? (?:l\.|lignes?) ?([0-9]+)')
re_ancre = re.compile(r'`?(' + '|'.join(re.escape(f) for f in MIENS) + r')`?, « ([^»]+) »')
re_theme = re.compile(r'« (' + '|'.join(re.escape(t) for t in THEMES) + r') », « ([^»]+) »')


def trouve(fichier, ancre):
    return any(ancre in neuf[g] for g in MIENS[fichier])


for nom, p in sources.items():
    for n, t in enumerate(open(p, encoding='utf-8').read().split('\n'), 1):
        for m in re_ligne.finditer(t):
            print(f'NUMERO  {nom}:{n}: {m.group(0)}')
        for m in re_ancre.finditer(t):
            if not trouve(m.group(1), m.group(2)):
                print(f'ANCRE?  {nom}:{n}: {m.group(1)}, « {m.group(2)} »')
        for m in re_theme.finditer(t):
            f = THEMES[m.group(1)]
            if not trouve(f, m.group(2)):
                print(f'THEME?  {nom}:{n}: « {m.group(1)} », « {m.group(2)} »')
# ancres internes à mes fichiers
for f in neuf:
    for n, t in enumerate(neuf[f].split('\n'), 1):
        for m in re_theme.finditer(t):
            g = THEMES[m.group(1)]
            if not trouve(g, m.group(2)):
                print(f'INTERNE? {f}:{n}: « {m.group(1)} », « {m.group(2)} »')
