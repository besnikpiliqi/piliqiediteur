"""Prépare les données de la page « Règles par partie » à partir de l'étude des parties.

Entrées (lecture seule) : historique/parties/proposition.md, ecrans-par-partie.tsv,
boutons-par-ecran.tsv, regles-par-partie.tsv.
Sorties : page-parties/meta.json (petit, mis dans la page) et page-parties/parties.json
(écrans et boutons de chaque partie, lu par la page à la demande).

Option a du point 1 appliquée : la vue « Suivi des pièces » de « Ventes et achats »
(pages R14.1 dont le titre dit « Suivi des pièces » ou une question au client) rejoint
la partie « Suivi des pièces » avec l'onglet « Pièces ».
"""
import csv, json, os, re, collections

R = '/tmp/claude-0/s/776445562285/scratchpad/'
P = R + 'historique/parties/'
ICI = R + 'page-parties/'

def tsv(nom):
    with open(P + nom, encoding='utf-8') as h:
        lignes = list(csv.DictReader(h, delimiter='\t', quoting=csv.QUOTE_NONE))
    return [l for l in lignes if l and not (list(l.values())[0] or '').startswith('# ')]

# ---------- parties : tableaux de la proposition ----------
prop = open(P + 'proposition.md', encoding='utf-8').read()
ESPACES = [
    ('acces', 'Inscription et connexion'),
    ('etablissement', 'Panneau d’un établissement'),
    ('societe', 'Espace de la société'),
    ('cabinet', 'Espace du cabinet'),
    ('editeur', 'Espace de l’éditeur'),
    ('site-public', 'Site public'),
]
parties = collections.OrderedDict()
for l in prop.split('\n'):
    m = re.match(r'^\| (.+?) \| `([a-z-]+)/([a-z0-9-]+)\.md` \| (.*?) \| (.*?) \| (\d+) / (\d+) \| ([\d  ]+) \| (\d+) \((\d+)\) \|$', l)
    if not m:
        continue
    nom, esp, fic = m.group(1), m.group(2), m.group(3)
    parties[esp + '/' + fic] = {'id': esp + '/' + fic, 'espace': esp, 'nom': nom, 'sources': m.group(5)}
assert len(parties) == 106, len(parties)

COMMUNS = collections.OrderedDict()
for l in prop.split('\n'):
    m = re.match(r'^\| `commun/([a-z0-9-]+)\.md` \| (.+?) \| (.*?) \| (.*?) \| ([\d  ]+) \|$', l)
    if m:
        COMMUNS[m.group(1)] = {'texte': m.group(2), 'sources': m.group(4)}
assert len(COMMUNS) == 13, len(COMMUNS)
# Noms gardés pour les fichiers communs que cite CLAUDE.md (décision de Claude) ; ils restent à la racine des règles.
NOM_COMMUN = {
    'isolation': 'isolation-et-lectures', 'organisation': 'organisation-du-travail',
    'developpement-et-securite': 'developpement', 'ecrans-et-gestes': 'ecrans',
    'emails-audit-et-fichiers': 'emails-audit-fichiers', 'conservation': 'conservation-et-effacements',
}

# Option a du point 1
SUIVI = 'cabinet/suivi-des-pieces'
parties[SUIVI]['nom'] = 'Suivi des pièces (vue « Suivi des pièces » et onglet « Pièces »)'
parties['cabinet/ventes-et-achats']['nom'] = 'Ventes et achats (journaux, mois par mois), Stock et occasions'

def vers_suivi(e):
    t = (e['titre'] or '')
    return e['partie proposée'] == 'cabinet/ventes-et-achats' and e['code'] == 'R14.1' and (
        t.startswith('Suivi des pièces') or 'suivi des pièces' in t or 'question' in t.lower())

# ---------- écrans ----------
E = tsv('ecrans-par-partie.tsv')
def net(titre):
    return re.sub(r'\s*·\s*PILIQI$', '', (titre or '').strip())

page_partie = {}          # clé code · titre -> partie
page_groupe = {}          # clé code · titre -> écran de la galerie
ecrans = collections.defaultdict(lambda: collections.OrderedDict())   # partie -> écran -> [titres]
nom_groupe = collections.defaultdict(dict)                            # partie -> écran -> titre principal
n_pages = collections.Counter()
for e in E:
    p = e['partie proposée'] or ''
    if not e['code'] or p.startswith('aucune') or p.startswith('lignes') or p.startswith('codes'):
        continue
    if vers_suivi(e):
        p = SUIVI
    gr = e['écran de la galerie'] or e['code']
    cle = e['code'] + ' · ' + (e['titre'] or '')
    page_partie[cle] = p
    page_groupe[cle] = gr
    ecrans[p].setdefault(gr, [])
    if net(e['titre']) not in ecrans[p][gr]:
        ecrans[p][gr].append(net(e['titre']))
    if e['code'] == gr:
        anc = nom_groupe[p].get(gr)
        if anc is None or len(net(e['titre'])) < len(anc):
            nom_groupe[p][gr] = net(e['titre'])
    n_pages[p] += 1

# ---------- boutons ----------
B = tsv('boutons-par-ecran.tsv')
def propre(lib):
    lib = re.sub(r'\s+', ' ', lib or '').strip()
    m = re.match(r'^(.*[^\d\s])(\d{1,4})$', lib)
    if m and not re.search(r'\d$', m.group(1)) and len(m.group(1)) > 1:
        lib = m.group(1) + ' (' + m.group(2) + ')'
    return lib

DESC = {
    'geste d’affichage': 'change l’affichage sur place',
    'autre exemple du même écran': 'montre un autre exemple du même écran',
    'autre état du même écran (onglet, filtre, fenêtre)': 'change l’onglet, le filtre ou ouvre une fenêtre sur place',
    'fenêtre ouverte sur place': 'ouvre une fenêtre sur place',
    'ferme la fenêtre': 'ferme la fenêtre',
    'même page': 'reste sur la même page',
    'sans effet (désactivé dans le dessin)': 'désactivé dans ce dessin',
    'dessiné dans une autre partie, non relié': 'écran dessiné ailleurs, pas encore relié',
    'écran à dessiner': 'écran à dessiner',
}
NOMS = {k: v['nom'] for k, v in parties.items()}
for k in COMMUNS:
    NOMS['commun/' + k] = 'Fichier commun « ' + NOM_COMMUN.get(k, k) + ' »'

btn = collections.defaultdict(lambda: collections.defaultdict(lambda: {'s': collections.OrderedDict(), 'm': collections.OrderedDict(), 'h': collections.OrderedDict()}))
n_btn = collections.Counter(); n_ailleurs = collections.Counter()
for b in B:
    ecr = b['écran'] or ''
    if ecr.startswith('('):
        continue
    p = page_partie.get(ecr) or b['partie de l’écran'] or ''
    code = page_groupe.get(ecr) or ecr.split(' · ')[0]
    if p not in ecrans or code not in ecrans[p]:
        continue
    lib = propre(b['libellé du bouton'])
    if not lib:
        continue
    g = btn[p][code]
    so = b['sorte']
    if so == 'mène à':
        cible = b['cible'] or ''
        cp = page_partie.get(cible) or b['partie de la cible'] or ''
        if vers_suivi({'partie proposée': cp, 'code': cible.split(' · ')[0], 'titre': cible.split(' · ', 1)[-1]}):
            cp = SUIVI
        d = g['m'].setdefault(lib, collections.OrderedDict())
        cc = cible.split(' · ')[0]
        titre = net(cible.split(' · ', 1)[1]) if ' · ' in cible else ''
        d.setdefault(cc, [titre, cp if cp != p else ''])
    elif so == 'affiche':
        g['s'].setdefault(lib, DESC.get(b['précision'] or '', 'change l’affichage sur place'))
    elif so == 'hors':
        g['h'].setdefault(lib, DESC.get(b['précision'] or '', 'pas encore relié'))

donnees = {}
for p, codes in ecrans.items():
    liste = []
    for code, titres in codes.items():
        g = btn[p].get(code, {'s': {}, 'm': {}, 'h': {}})
        m = [[lib, [[cc, t[0], t[1]] for cc, t in cibles.items()]] for lib, cibles in g['m'].items()]
        s = [[lib, d] for lib, d in g['s'].items() if lib not in g['m']]
        h = [[lib, d] for lib, d in g['h'].items() if lib not in g['m'] and lib not in g['s']]
        n_btn[p] += len(m) + len(s) + len(h)
        n_ailleurs[p] += sum(1 for x in m if any(c[2] for c in x[1]))
        principal = nom_groupe[p].get(code) or sorted(titres, key=len)[0]
        estcode = bool(re.match(r'^[A-Z]{1,3}\d', code))
        autres = [x for x in sorted(titres, key=len) if x != principal]
        liste.append({'c': code if estcode else '', 'n': principal if estcode else code, 't': ([principal] + autres)[:12], 'nt': len(titres), 's': s, 'm': m, 'h': h})
    donnees[p] = liste

# ---------- fichiers actuels -> nouveaux fichiers ----------
RG = tsv('regles-par-partie.tsv')
dest = collections.defaultdict(collections.Counter)
for r in RG:
    if not (r['ligne'] or '').isdigit():
        continue
    p = r['partie proposée']
    if p == 'en-tête':
        continue
    if p.startswith('commun:'):
        p = 'commun/' + p.split(':', 1)[1]
    if r['fichier'].startswith('cabinet-hors-des-etablissements') and p == 'cabinet/ventes-et-achats' and 23 <= int(r['ligne']) <= 35:
        p = SUIVI
    dest[r['fichier']][p] += 1
CIBLE_COMMUN = {'commun/' + k: NOM_COMMUN.get(k, k) for k in COMMUNS}
correspondance = []
for f in sorted(dest):
    correspondance.append([f, [[CIBLE_COMMUN.get(p, p), NOMS.get(p, p), n] for p, n in dest[f].most_common()]])

meta = {
    'espaces': [[k, n] for k, n in ESPACES],
    'parties': [{'id': k, 'e': v['espace'], 'n': v['nom'], 'ne': len(ecrans.get(k, {})), 'np': n_pages[k], 'nb': n_btn[k], 'na': n_ailleurs[k]} for k, v in parties.items()],
    'communs': [[NOM_COMMUN.get(k, k), v['texte']] for k, v in COMMUNS.items()],
    'correspondance': correspondance,
    'noms': NOMS,
}
json.dump(meta, open(ICI + 'meta.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(donnees, open(ICI + 'parties.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('parties', len(meta['parties']), 'avec écrans', sum(1 for x in meta['parties'] if x['ne']))
print('écrans (codes)', sum(x['ne'] for x in meta['parties']), 'pages', sum(x['np'] for x in meta['parties']), 'boutons', sum(x['nb'] for x in meta['parties']))
print('communs avec écrans', [k for k in donnees if k.startswith('commun/')])
print('taille meta', os.path.getsize(ICI + 'meta.json'), 'parties.json', os.path.getsize(ICI + 'parties.json'))
print('fichiers actuels', len(correspondance))
print('suivi', meta['parties'][[x['id'] for x in meta['parties']].index(SUIVI)])
