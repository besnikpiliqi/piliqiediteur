"""Outils de l'étude V : lecture des pages de la maquette (dossier de travail), écran sans la bande, attributs, bande,
pages suivies (copie de controles/pages.py lancée dans etude-v/controles), lot du plan U de chaque page, façon du plan V.

Rien n'est écrit hors de etude-v/. Lancer avec python3 -I.
"""
import collections
import html
import json
import os
import re

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
V = R + 'etude-v/'
MU_DOSSIERS = {'images-module-1', 'images-module-2', 'images-module-2b', 'images-module-2c', 'images-module-2d', 'images-remises-p1-p2'}
LOTS_EN_COURS = ['U24', 'U25', 'U26', 'U27']


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ').replace(' ', ' ')).strip()


def toutes_les_pages(galeries=True):
    """Toutes les pages .html de EC qui comptent (ni depart-*, ni essai-factures-recues/, ni site-public/, ni __pycache__)."""
    out = []
    for dp, dn, fn in os.walk(EC):
        for f in fn:
            if not f.endswith('.html'):
                continue
            rel = os.path.relpath(os.path.join(dp, f), EC)
            if f.startswith('depart-') or rel.startswith('essai-factures-recues/') or rel.startswith('site-public/') or '__pycache__' in rel:
                continue
            if not galeries and f == 'index.html':
                continue
            out.append(rel)
    return sorted(out)


_CACHE = {}


def brut(rel):
    if rel not in _CACHE:
        with open(EC + rel, encoding='utf-8', errors='replace') as f:
            _CACHE[rel] = f.read()
    return _CACHE[rel]


ASIDE = re.compile(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', re.S)


def sans_bande(t):
    return ASIDE.sub(' ', t)


def ecran(rel):
    """Texte de l'écran : page sans sa bande, sans scripts, styles, icônes ni titre."""
    t = sans_bande(brut(rel))
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ns(html.unescape(t))


def attributs(rel):
    """Textes des attributs lus ou dits (title, aria-label, alt, placeholder, content de la description), hors bande."""
    t = sans_bande(brut(rel))
    out = []
    for m in re.finditer(r'\b(title|aria-label|alt|placeholder|data-tip|data-i|value)="([^"]*)"', t):
        out.append((m.group(1), ns(html.unescape(m.group(2)))))
    for m in re.finditer(r'<title>(.*?)</title>', t, re.S):
        out.append(('<title>', ns(html.unescape(m.group(1)))))
    for m in re.finditer(r'<meta name="description" content="([^"]*)"', t):
        out.append(('description', ns(html.unescape(m.group(1)))))
    return out


def bande_li(rel):
    """Lignes (<li>) de la bande, texte."""
    m = ASIDE.search(brut(rel))
    if not m:
        return []
    return [ns(html.unescape(re.sub(r'<[^>]+>', ' ', x))) for x in re.findall(r'<li>(.*?)</li>', m.group(0), re.S)]


def cherche(rx, pages=None, ou=('ecran', 'attributs'), flags=0):
    """{page: [extraits]} des pages où l'expression régulière paraît à l'écran ou dans les attributs."""
    r = re.compile(rx, flags)
    res = collections.OrderedDict()
    for p in pages or toutes_les_pages():
        hits = []
        if 'ecran' in ou:
            e = ecran(p)
            for m in r.finditer(e):
                hits.append(('écran', e[max(0, m.start() - 70):m.end() + 70]))
        if 'attributs' in ou:
            for k, val in attributs(p):
                if r.search(val):
                    hits.append((k, val[:220]))
        if 'bande' in ou:
            for l in bande_li(p):
                if r.search(l):
                    hits.append(('bande', l[:300]))
        if hits:
            res[p] = hits
    return res


# ------------------------------------------------------------------ pages suivies, copies, lots du plan U
PS = json.load(open(V + 'controles/pages-suivies.json', encoding='utf-8'))
SUIV = {x['page']: x for x in PS['suivies']}
ECART = {x['page']: x for x in PS['ecartees']}
COPIES = {g['source']: g['copies'] for g in PS['groupes_de_copies']}
SOURCE_DE = {c: s for s, cs in COPIES.items() for c in cs}
PLANU = json.load(open(R + 'etude-u/plan.json', encoding='utf-8'))
LOT_U = {x['page']: k for k, xs in PLANU['lots'].items() for x in xs}
ENTREE_U = {x['page']: x for k, xs in PLANU['lots'].items() for x in xs}


def statut(rel):
    if rel in SUIV:
        return 'suivie'
    e = ECART.get(rel)
    if e:
        return e['raison'] + (' → ' + e.get('se_controle_par', '') if e.get('se_controle_par') else '')
    return 'hors liste'


def a_revoir(rel):
    """Vrai si la page est dans un lot U encore en dessin (U24 à U28) : « à revérifier après U28 »."""
    return LOT_U.get(rel) in LOTS_EN_COURS


def origine_part(rel):
    m = re.match(r'images-module-1d/(images-remises-p1-p2|images-(?:module|remises)-[0-9a-z]+(?:-exemples)?)-(.*)$', rel)
    return (m.group(1) + '/' + m.group(2)) if m else None


def est_mu(rel):
    d, b = rel.split('/', 1)
    sp = (SUIV.get(rel) or {}).get('espace') or ((ECART.get(rel) or {}).get('espace'))
    return (re.match(r'E\d', b) is not None or d in MU_DOSSIERS) and sp != 'Espace du cabinet'


def espace(rel):
    x = SUIV.get(rel)
    if x:
        return x.get('espace')
    s = SOURCE_DE.get(rel)
    if s and s in SUIV:
        return SUIV[s].get('espace')
    return None


def cible(rel):
    """(page du plan, façon, texte de la façon, page d'origine) d'une page qui change, comme le plan U (faire_plan.py, cible)."""
    d, b = rel.split('/', 1)
    if b == 'index.html':
        return rel, 'galerie', 'galerie (index.html du dossier), corrigée à sa place, sans image', None
    if d == 'images-module-1d':
        return rel, 'part', 'page à part existante de 1d : corriger à sa place ; la page d’origine ne change pas ; quatre images recapturées', None
    if d == 'images-module-1c':
        return rel, 'claude', 'page de 1c (corrigée par Claude) : corriger à sa place, quatre images recapturées', None
    if est_mu(rel):
        pa = 'images-module-1d/%s-%s' % (d, b)
        if os.path.exists(EC + pa):
            return pa, 'part', 'page à part existante de 1d : corriger à sa place ; la page d’origine ne change pas ; quatre images recapturées', None
        return pa, 'part', ('page à part à créer dans 1d depuis %s (écran de la maquette unique gardé tel quel, nouveau-piliqi.md l. 35) : '
                            'la recopier, première ligne de bande « Correction proposée », puis les lignes de sa bande telles quelles, puis les '
                            'nouvelles ; la page d’origine ne change pas ; quatre images' % rel), rel
    if espace(rel) == 'Espace du cabinet':
        return rel, 'cabinet', 'à sa place (écran de l’espace du cabinet, modernisé à sa place), quatre images recapturées', None
    return rel, 'claude', 'à sa place (page de Claude), quatre images recapturées', None


def ecran_html(rel):
    t = brut(rel)
    t = re.sub(r'<style\b.*?</style>', '', t, flags=re.S | re.I)
    t = re.sub(r'<script\b.*?</script>', '', t, flags=re.S | re.I)
    t = ASIDE.sub('', t)
    t = re.sub(r'<title>.*?</title>', '', t, flags=re.S)
    t = re.sub(r'<meta name="description"[^>]*>', '', t)
    return ns(t)


def copies_de(rel):
    """Copies identiques (écran) d'une page, d'après les groupes de pages-suivies.json."""
    return list(COPIES.get(rel, []))


def bande_differente(copie, source):
    return bande_li(copie) != bande_li(source)
