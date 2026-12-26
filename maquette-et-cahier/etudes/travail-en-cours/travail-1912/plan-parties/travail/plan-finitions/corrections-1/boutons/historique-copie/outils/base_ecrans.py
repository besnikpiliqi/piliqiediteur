"""Ensemble des écrans de en-cours : copies, versions, lien avec la maquette cliquable."""
import json, glob, os, re, collections

ICI = os.path.dirname(os.path.abspath(__file__))
MOT = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties'
EN = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
COPIES = {'1b', '1c', '1d', '26b', '26c'}


def charger():
    pages = json.load(open(os.path.join(ICI, 'pages.json'), encoding='utf-8'))
    pages = [p for p in pages if p['sorte'] in ('ecran', 'copie-dossier')]
    # moteur
    rec = {}
    src = {}
    retirees = {}
    for f in sorted(glob.glob(os.path.join(MOT, '*', 'inventaire.json'))):
        part = os.path.basename(os.path.dirname(f))
        d = json.load(open(f, encoding='utf-8'))
        for p in d['pages']:
            rec[(part, p['page'])] = p
        for r in d.get('pages_retirees') or []:
            nom = r if isinstance(r, str) else (r.get('page') or r.get('nom') or str(r))
            retirees[(part, nom)] = True
        s = json.load(open(os.path.join(os.path.dirname(f), 'sources.json'), encoding='utf-8'))
        for page, chemin in s.items():
            c = chemin.split('/en-cours/', 1)[-1]
            src.setdefault('en-cours/' + c, []).append((part, page))
    return pages, rec, src, retirees


def nom_sans_prefixe(n):
    m = re.match(r'^images-module-([0-9a-z\-]+?)-([A-Z].*)$', n)
    if m:
        return m.group(2), m.group(1)
    m = re.match(r'^images-remises-p1-p2-([A-Z].*)$', n)
    if m:
        return m.group(1), None
    return None, None


def code_de(n):
    s, _ = nom_sans_prefixe(n)
    if s:
        n = s
    m = re.match(r'^(REF-\d+|[A-Z]{1,3}\d+[a-z]?(?:\.\d+[a-z]?)?)(?=-|$)', n)
    if m:
        return m.group(1)
    m = re.match(r'^([A-Z][A-Za-z]*\d*[a-z]?(?:\.\d+[a-z]?)?)', n)
    return m.group(1) if m else n.split('-')[0]


def classer(pages):
    """Rend (ecrans, rattaches) : ecrans = liste de pages comptées ;
    rattaches = {chemin de l'écran: [(chemin de la copie, sorte)]}."""
    par_nom = collections.defaultdict(list)
    for p in pages:
        if p['dossier'] not in COPIES:
            par_nom[p['page']].append(p)
    rattaches = collections.defaultdict(list)
    ecrans = []
    marque = {}
    # doublons de nom hors dossiers de copies : 2d prime sur 2c, sinon le premier
    for nom, l in par_nom.items():
        if len(l) > 1:
            l2 = sorted(l, key=lambda q: (0 if q['dossier'] == '2d' else 1, q['dossier']))
            for q in l2[1:]:
                marque[q['chemin']] = ('copie (même nom)', l2[0]['chemin'])
    # versions -v2 : rattachées à l'original de même nom sans -v2
    for p in pages:
        if p['dossier'] in COPIES or p['chemin'] in marque:
            continue
        if p['page'].endswith('-v2'):
            base = p['page'][:-3]
            cand = [q for q in par_nom.get(base, []) if q['chemin'] != p['chemin']]
            if cand:
                marque[p['chemin']] = ('version v2', cand[0]['chemin'])
    for p in pages:
        if p['dossier'] in COPIES:
            s, fold = nom_sans_prefixe(p['page'])
            hit = None
            if fold and s:
                c = [q for q in par_nom.get(s, []) if q['dossier'] == fold]
                if c:
                    hit = c[0]
            if not hit:
                s2 = s or p['page']
                c = par_nom.get(s2, [])
                if c:
                    hit = c[0]
            if not hit and not s:
                m = re.match(r'^([A-Z][A-Za-z]*[0-9][0-9a-z\.]*)-(.*)$', p['page'])
                if m and par_nom.get(m.group(2)):
                    hit = par_nom[m.group(2)][0]
            if hit:
                marque[p['chemin']] = ('copie (dossier %s)' % p['dossier'], hit['chemin'])
    for p in pages:
        if p['chemin'] in marque:
            sorte, cible = marque[p['chemin']]
            # suivre une chaîne éventuelle
            while cible in marque:
                cible = marque[cible][1]
            rattaches[cible].append((p['chemin'], sorte))
        else:
            ecrans.append(p)
    return ecrans, rattaches


if __name__ == '__main__':
    pages, rec, src, retirees = charger()
    ecrans, ratt = classer(pages)
    print('pages', len(pages), 'écrans', len(ecrans), 'rattachées', sum(len(v) for v in ratt.values()))
    c = collections.Counter(p['dossier'] for p in ecrans)
    print(sorted(c.items()))
    sans = [p for p in ecrans if p['dossier'] in COPIES]
    print('sans original dans un dossier de copies', len(sans))
    # couverture moteur
    hors = []
    for p in ecrans:
        r = src.get(p['chemin'])
        if not r:
            s, fold = nom_sans_prefixe(p['page'])
            r = [(p['dossier'], p['page'])] if (p['dossier'], p['page']) in rec else None
        if not r:
            hors.append(p)
    print('hors galerie', len(hors), 'dont retirées', sum(1 for p in hors if (p['dossier'], p['page']) in retirees))
    print('exemple retirees', list(retirees)[:5])
    for p in hors[:60]:
        print('  ', p['chemin'][8:90], '|', p['titre'][:50])
    codes = collections.Counter(code_de(p['page']) for p in ecrans)
    print('codes distincts', len(codes))
