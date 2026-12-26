# Répartit les écrans du plan W20 (hors téléchargements) en lots, avec un nom de page nouvelle et des modèles.
import json, re, unicodedata, collections, os
R = '/tmp/claude-0/s/776445562285/scratchpad/'
plan = json.load(open(R + 'etude-w20/plan.json'))
glob = json.load(open(R + 'maquette-cliquable/moteur/parties/_global.json'))
EC = R + 'maquette/maquette-et-cahier/en-cours/'
LOTS = collections.OrderedDict([
 ('W20a', [('15', None), ('04', None)]),
 ('W20b', [('26', 0)]), ('W20c', [('26', 1)]),
 ('W20d', [('11', 0)]), ('W20e', [('11', 1)]),
 ('W20f', [('16', None)]), ('W20g', [('13', None)]), ('W20h', [('18', None)]),
 ('W20i', [('17', None), ('14', None)]),
 ('W20j', [('24', None), ('2c', None), ('22', None)]),
 ('W20k', [('06', None), ('05', None)]),
 ('W20l', [('10', None), ('07', None)]),
 ('W20m', [('21', None), ('2b', None)]),
 ('W20n', [('23', None), ('12', None), ('20', None)]),
 ('W20o', [('08', None), ('25', None), ('09', None), ('09-exemples', None)]),
 ('W20p', [('1', None), ('19', None), ('2', None), ('26b', None), ('20b', None), ('03', None), ('1b', None)]),
])
def slug(s):
    s = unicodedata.normalize('NFKD', s.lower().replace('’', ' ').replace("'", ' ')).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    mots = [m for m in s.split('-') if m not in ('de', 'du', 'des', 'la', 'le', 'les', 'l', 'd', 'a', 'et', 'un', 'une', 'au', 'aux', 'par', 'en', 'pour', 'sur')]
    return '-'.join(mots)[:48].strip('-')
def numero(page, partie):
    m = re.match(r'^[A-Z]+(\d+[a-z]?\.\d+)', page)
    return m.group(1) if m else partie
noms = set()
for f in os.listdir(EC):
    if os.path.isdir(EC + f):
        noms.update(x[:-5] for x in os.listdir(EC + f) if x.endswith('.html'))
def modeles(e):
    b = e['boutons'][0]
    if b['zone'] != 'menu': return []
    lib = b['libelle'].strip().lower()
    out = []
    for k, v in glob.items():
        if any(lib == m.strip().lower() for m in v.get('menu_actif', [])) and not v.get('a_fenetre'):
            out.append({'page': k, 'compte': v.get('compte', ''), 'titre': v.get('titre', '')})
    side = None
    return sorted(out, key=lambda x: (x['page'].split(':')[0] != b['partie'], x['page']))[:4]
par_partie = collections.defaultdict(list)
for e in plan:
    if not e['telechargement']: par_partie[e['partie']].append(e)
lots = {}
for lot, parts in LOTS.items():
    liste = []
    for p, moitie in parts:
        es = par_partie[p]
        if moitie is not None:
            es = es[moitie::2]
        liste += es
    if lot == 'W20a':
        liste.sort(key=lambda e: 0 if 'nouveau fil' in e['ecran'].lower() else 1)
    sortie = []
    for e in liste:
        b = e['boutons'][0]
        n = 'N%s-%s' % (numero(b['page'], e['partie']), slug(e['ecran']))
        base, i = n, 2
        while n in noms: n = '%s-%d' % (base, i); i += 1
        noms.add(n)
        sortie.append({'id': e['id'], 'ecran': e['ecran'], 'page_nouvelle': n, 'dossier': 'images-module-' + e['partie'],
                       'nb_boutons': e['nb_boutons'], 'parties': e['parties'],
                       'depart': {'page': b['page'], 'chemin': b['chemin'], 'compte': b['compte'], 'libelle': b['libelle'], 'zone': b['zone'], 'a_fenetre': b['a_fenetre']},
                       'raison': b['raison'], 'modeles_vus_par_un_autre_compte': modeles(e),
                       'autres_boutons': [{k: x[k] for k in ('partie', 'page', 'libelle', 'compte')} for x in e['boutons'][1:12]]})
    lots[lot] = sortie
    json.dump({'lot': lot, 'ecrans': sortie}, open(R + 'etude-w20/lots/%s.json' % lot, 'w'), ensure_ascii=False, indent=1)
    print(lot, len(sortie), sum(x['nb_boutons'] for x in sortie))
print('total', sum(len(v) for v in lots.values()))
for d in set(x['dossier'] for v in lots.values() for x in v):
    if not os.path.isdir(EC + d): print('DOSSIER ABSENT', d)
