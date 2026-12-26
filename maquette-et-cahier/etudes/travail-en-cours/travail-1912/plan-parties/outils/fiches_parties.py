"""Écrans et boutons de chaque partie : python3 -I outils/fiches_parties.py
Lit donnees/ecrans-par-partie.tsv, donnees/donnees-par-ecran.jsonl (outils/donnees_ecrans.py) et les pages construites de la
maquette cliquable, où chaque geste porte sa marque « data-essai » et sa cible.
Écrit donnees/parties/<espace>/<partie>.ecrans.json : par code d'écran, ses pages, ce qu'elles montrent et leurs boutons, sans
doublon, chacun avec la page où il mène et la partie de cette page ; un bouton dont l'écran d'arrivée montre d'autres données se
relève comme « autre exemple ». Le menu et l'en-tête ne se relèvent pas."""
import collections, csv, glob, json, os, re, shutil, sys
from html.parser import HTMLParser
R = '/tmp/claude-0/s/776445562285/scratchpad/'; P = R + 'plan-parties/'; MOT = R + 'maquette-cliquable/moteur/parties/'
VIDES = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
SORTIE = os.environ.get('PARTIES_OUT', P + 'donnees/parties')
SORTES = {'affichage': 'affiche', 'lien': 'mène à', 'lien-exemple': 'autre exemple', 'lien-partie': 'mène à', 'manque': 'écran à dessiner',
          'hors': 'non relié', 'sans-effet': 'désactivé'}


class Lecteur(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.pile, self.elements, self.capture = [], [], None

    def handle_starttag(self, tag, attrs):
        if self.capture is not None: self.capture[1]['texte'].append(' ')
        a = dict(attrs); cl = (a.get('class') or '').split(); z = None
        if tag == 'nav' and 'side' in cl or tag == 'header' and 'top' in cl: z = 'cadre'
        elif a.get('role') in ('dialog', 'alertdialog') or tag == 'dialog': z = 'fenetre'
        elif tag == 'aside' and 'annotation' in cl or tag == 'details' and 'essai-notes' in cl or tag in ('script', 'style'): z = 'note'
        if 'data-essai' in a and self.capture is None:
            zs = [x for _, x in self.pile if x] + ([z] if z else [])
            el = {'marque': a['data-essai'], 'href': a.get('href') or '', 'aria': a.get('aria-label') or '', 'texte': [],
                  'zone': 'note' if 'note' in zs else 'fenetre' if 'fenetre' in zs else 'cadre' if 'cadre' in zs else 'page'}
            if tag in VIDES: el['texte'].append(a.get('value') or ''); self.elements.append(el)
            else: self.capture = [len(self.pile), el]
        if tag not in VIDES: self.pile.append((tag, z))

    def handle_endtag(self, tag):
        if tag in VIDES: return
        for i in range(len(self.pile) - 1, -1, -1):
            if self.pile[i][0] == tag: del self.pile[i:]; break
        if self.capture is not None and len(self.pile) <= self.capture[0]: self.elements.append(self.capture[1]); self.capture = None

    def handle_data(self, d):
        if self.capture is not None: self.capture[1]['texte'].append(d)


def verse(z, r):
    for i in r.get('intitules', []):
        if i not in z['intitules']: z['intitules'].append(i)
    for t in r.get('tableaux', []): z['tableaux'].setdefault(' | '.join(t.get('colonnes', [])), t)
    for c in r.get('champs', []): z['champs'].setdefault((c.get('libelle') or '', c.get('nom') or ''), {k: v for k, v in c.items() if k != 'valeur'})
    for t in r.get('termes', []):
        if t: z['termes'].setdefault(t[0], t[1] if len(t) > 1 else '')
    for c in r.get('cartes', []):
        if c[:160] not in z['cartes']: z['cartes'].append(c[:160])


vide = lambda: {'intitules': [], 'tableaux': {}, 'champs': {}, 'termes': {}, 'cartes': []}
fige = lambda z: {'intitules': z['intitules'], 'tableaux': list(z['tableaux'].values()), 'champs': list(z['champs'].values()),
                  'termes': [[k, v] for k, v in z['termes'].items()], 'cartes': z['cartes']}
ecrans = list(csv.DictReader(open(P + 'donnees/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
donnees = {}
for l in open(P + 'donnees/donnees-par-ecran.jsonl', encoding='utf-8'):
    d = json.loads(l); donnees[d['chemin']] = d
par_chemin = {e['chemin']: e for e in ecrans}; construite, de_page = {}, {}
for f in sorted(glob.glob(MOT + '*/sources.json')):
    part = os.path.basename(os.path.dirname(f))
    for page, src in json.load(open(f, encoding='utf-8')).items():
        c = 'en-cours/' + src.split('/en-cours/', 1)[-1]; de_page[(part, page)] = c
        if os.path.exists(f'{MOT}{part}/sortie/{page}.html'): construite.setdefault(c, (part, page))
parties = collections.defaultdict(collections.OrderedDict); sans = []; compte = collections.Counter()
for e in ecrans:
    g = parties[e['partie']].setdefault(e['code'], {'code': e['code'], 'galerie': e['titre'], 'pages': [], 'z': vide(), 'f': {}, 'b': {}})
    g['pages'].append({'chemin': e['chemin'], 'titre': e['titre']}); d = donnees.get(e['chemin'])
    if d:
        verse(g['z'], d['page'])
        for f in d.get('fenetres', []): verse(g['f'].setdefault(f.get('titre') or '(fenêtre sans titre)', vide()), f)
    if e['chemin'] not in construite: sans.append(e['chemin']); continue
    part, page = construite[e['chemin']]; lp = Lecteur(); lp.feed(open(f'{MOT}{part}/sortie/{page}.html', encoding='utf-8').read())
    for el in lp.elements:
        if el['zone'] in ('note', 'cadre'): continue
        lib = (re.sub(r'\s+', ' ', ''.join(el['texte'])).strip() or el['aria'].strip() or '(sans libellé)')[:120]
        sorte, cible, pc = SORTES.get(el['marque'], el['marque']), '', ''
        if el['marque'] in ('lien', 'lien-partie'):
            h = el['href'].split('#')[0]; tp, tg = h[3:].split('/', 1) if h.startswith('../') else (part, h)
            t = par_chemin.get(de_page.get((tp, re.sub(r'\.html$', '', tg) or page), ''))
            if t:
                cible, pc = f"{t['code']} · {t['titre']}", t['partie']
                if t['chemin'] == e['chemin']: sorte = 'affiche'
            else: cible, pc = f'{tp}:{tg}', '?'
        k = (re.sub(r'\d[\d\s.,/:]*', '#', lib).lower(), sorte, pc, cible.split(' · ')[0]); compte[sorte] += k not in g['b']
        g['b'].setdefault(k, {'libelle': lib, 'sorte': sorte, 'cible': cible, 'partie_cible': pc, 'zone': el['zone'], 'premiere_page': e['chemin'].split('/', 1)[1]})
if os.path.isdir(SORTIE): shutil.rmtree('/dev/shm/parties-avant', ignore_errors=True); shutil.move(SORTIE, '/dev/shm/parties-avant')
for p, gs in parties.items():
    c = f'{SORTIE}/{p}.ecrans.json'; os.makedirs(os.path.dirname(c), exist_ok=True)
    json.dump({'partie': p, 'ecrans': [{'code': g['code'], 'galerie': g['galerie'], 'pages': g['pages'], 'page': fige(g['z']),
              'fenetres': [dict(titre=t, **fige(z)) for t, z in g['f'].items()], 'boutons': list(g['b'].values())} for g in gs.values()]},
              open(c, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(parties), 'parties,', len(ecrans), 'pages,', len(sans), 'sans page construite', collections.Counter(x.split('/')[1] for x in sans), '\nboutons', dict(compte))
print('cibles inconnues', sum(b['partie_cible'] == '?' for gs in parties.values() for g in gs.values() for b in g['b'].values()))
