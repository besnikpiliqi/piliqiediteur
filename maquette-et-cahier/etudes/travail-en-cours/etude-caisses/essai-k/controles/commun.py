"""Outils communs des contrôles de la maquette (« zéro erreur »).

Lecture des pages : du dossier de travail (par défaut) ou d'un commit (`--commit 4f55a495`), lu par
`git cat-file --batch`, sans rien extraire sur le disque. Chaque page est réduite (styles, polices, SVG ôtés),
analysée en un petit arbre, puis résumée en une « vue » : en-tête, compte, menu, texte de l'écran (bande
`aside.annotation` ôtée), tableaux, pastilles, tuiles, compteurs, pieds de liste, piles d'avatars.
Les vues sont gardées en cache (`cache/vues-<clé>.json.gz`), par empreinte du contenu de chaque page.
"""
import gzip
import hashlib
import html as H
import json
import os
import re
import subprocess
import sys
from html.parser import HTMLParser

ICI = os.path.dirname(os.path.abspath(__file__))
R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/essai-k/depot'  # essai : dépôt de l'essai, hors de la maquette
PREF = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + PREF
CACHE = os.path.join(ICI, 'cache')
VERSION_VUE = 10

VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'wbr', 'col', 'area', 'base', 'embed', 'param', 'track'}
SKIP = {'script', 'style', 'svg', 'template', 'noscript'}


# ---------------------------------------------------------------- arguments
def commit_demande(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    for i, a in enumerate(argv):
        if a == '--commit' and i + 1 < len(argv):
            return argv[i + 1]
        if a.startswith('--commit='):
            return a.split('=', 1)[1]
    return None


# ---------------------------------------------------------------- liste des pages
def exclue_d_office(rel):
    """Fichiers qui ne comptent pas (consignes) : depart-*, essai-factures-recues/, __pycache__, site-public/."""
    b = rel.split('/')[-1]
    return (b.startswith('depart-') or rel.startswith('essai-factures-recues/') or '__pycache__' in rel
            or rel.startswith('site-public/'))


def lister(commit=None):
    """Chemins relatifs à EC de toutes les pages .html qui comptent."""
    if commit:
        out = subprocess.run(['git', '-C', DEPOT, 'ls-tree', '-r', '--name-only', commit, PREF],
                             capture_output=True, text=True, check=True).stdout.split('\n')
        rels = [f[len(PREF):] for f in out if f.endswith('.html')]
    else:
        rels = []
        for dp, dn, fn in os.walk(EC):
            for f in fn:
                if f.endswith('.html'):
                    rels.append(os.path.relpath(os.path.join(dp, f), EC))
    return sorted(r for r in rels if not exclue_d_office(r))


def blobs(commit):
    """Empreinte git de chaque fichier d'un commit (pour les copies identiques et le cache)."""
    out = subprocess.run(['git', '-C', DEPOT, 'ls-tree', '-r', commit, PREF], capture_output=True, text=True, check=True).stdout
    b = {}
    for l in out.split('\n'):
        if not l.strip():
            continue
        meta, f = l.split('\t', 1)
        b[f[len(PREF):]] = meta.split()[2]
    return b


def lire_fichiers(rels, commit=None):
    """Contenu brut (str) de chaque page."""
    out = {}
    if commit:
        pr = subprocess.Popen(['git', '-C', DEPOT, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        for rel in rels:
            pr.stdin.write(('%s:%s%s\n' % (commit, PREF, rel)).encode())
            pr.stdin.flush()
            hdr = pr.stdout.readline().decode()
            if hdr.endswith('missing\n'):
                continue
            n = int(hdr.split()[2])
            data = pr.stdout.read(n)
            pr.stdout.read(1)
            out[rel] = data.decode('utf-8', errors='replace')
        pr.stdin.close()
        pr.wait()
    else:
        for rel in rels:
            with open(EC + rel, encoding='utf-8', errors='replace') as f:
                out[rel] = f.read()
    return out


def lire_texte_depot(chemin, commit=None):
    """Un fichier texte du dépôt (chemin depuis la racine du dépôt), du commit ou du dossier de travail."""
    if commit:
        return subprocess.run(['git', '-C', DEPOT, 'show', '%s:%s' % (commit, chemin)], capture_output=True, text=True, check=True).stdout
    with open(os.path.join(DEPOT, chemin), encoding='utf-8') as f:
        return f.read()


def lister_depot(motif, commit=None):
    """Fichiers du dépôt (chemins depuis la racine) dont le chemin suit l'expression régulière."""
    rx = re.compile(motif)
    if commit:
        out = subprocess.run(['git', '-C', DEPOT, 'ls-tree', '-r', '--name-only', commit], capture_output=True, text=True, check=True).stdout.split('\n')
        return sorted(f for f in out if f and rx.search(f))
    res = []
    for dp, dn, fn in os.walk(DEPOT):
        if '/.git' in dp:
            continue
        for f in fn:
            p = os.path.relpath(os.path.join(dp, f), DEPOT)
            if rx.search(p):
                res.append(p)
    return sorted(res)


# ---------------------------------------------------------------- réduction et arbre
def reduire(txt):
    t = re.sub(r'<style\b.*?</style>', '', txt, flags=re.S | re.I)
    t = re.sub(r'<script\b.*?</script>', '', t, flags=re.S | re.I)
    t = re.sub(r'<svg\b.*?</svg>', '<svg></svg>', t, flags=re.S | re.I)
    t = re.sub(r'url\(data:[^)]*\)', 'url()', t)
    t = re.sub(r'src="data:[^"]*"', 'src=""', t)
    return t


def ns(s):
    """Espaces normalisés : U+00A0, U+202F, U+2009 ramenés à l'espace, suites d'espaces réduites."""
    s = s.replace(' ', ' ').replace(' ', ' ').replace(' ', ' ').replace(' ', ' ')
    return re.sub(r'\s+', ' ', s)


class Noeud:
    __slots__ = ('tag', 'attrs', 'enfants', 'parent')

    def __init__(self, tag, attrs, parent):
        self.tag = tag
        self.attrs = attrs
        self.enfants = []
        self.parent = parent

    def cls(self):
        return (self.attrs.get('class') or '').split()

    def a(self, k, d=None):
        return self.attrs.get(k, d)


class Arbre(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.racine = Noeud('#doc', {}, None)
        self.cur = self.racine
        self.titre = ''
        self.dans_titre = False

    def handle_starttag(self, tag, attrs):
        a = {k: (v if v is not None else '') for k, v in attrs}
        n = Noeud(tag, a, self.cur)
        self.cur.enfants.append(n)
        if tag == 'title':
            self.dans_titre = True
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        a = {k: (v if v is not None else '') for k, v in attrs}
        self.cur.enfants.append(Noeud(tag, a, self.cur))

    def handle_endtag(self, tag):
        if tag == 'title':
            self.dans_titre = False
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, d):
        if self.dans_titre:
            self.titre += d
        self.cur.enfants.append(d)


def arbre(txt):
    p = Arbre()
    p.feed(reduire(txt))
    p.close()
    return p.racine, ns(p.titre).strip()


def cache_visuel(n):
    """Élément qui ne se voit pas à l'écran : attribut hidden, display:none, texte réservé aux lecteurs d'écran,
    option non choisie d'une liste déroulante, contenu d'un <details> fermé (hors son <summary>)."""
    if n.tag in SKIP:
        return True
    p = n.parent
    if p is not None and p.tag == 'details' and 'open' not in p.attrs and n.tag != 'summary':
        return True
    if 'hidden' in n.attrs and n.tag != 'input':
        return True
    st = (n.attrs.get('style') or '').replace(' ', '').lower()
    if 'display:none' in st or 'visibility:hidden' in st:
        return True
    c = n.cls()
    if 'sr' in c or 'sr-only' in c or 'visually-hidden' in c or 'sr_only' in c:
        return True
    if n.tag == 'option' and 'selected' not in n.attrs:
        return True
    if n.tag == 'datalist':
        return True
    return False


def texte(n, sans=None, saisies=True):
    """Texte visible d'un nœud (sans les éléments cachés ; `sans` : fonction qui écarte d'autres nœuds ; `saisies=False` : sans la
    valeur des champs de saisie, ni le texte d'une zone de saisie)."""
    out = []

    def rec(x):
        for e in x.enfants:
            if isinstance(e, str):
                out.append(e)
            else:
                if cache_visuel(e) or (sans is not None and sans(e)):
                    continue
                if e.tag == 'input':
                    out.append(' ' + (valeur_entree(e) if saisies else '') + ' ')
                    continue
                if e.tag in ('textarea', 'select') and not saisies:
                    out.append(' ')
                    continue
                if e.tag in ('br', 'td', 'th', 'li', 'p', 'div', 'tr', 'h1', 'h2', 'h3', 'h4', 'section', 'button', 'label', 'kbd'):
                    out.append(' ')
                rec(e)
                if e.tag in ('td', 'th', 'li', 'p', 'div', 'tr', 'h1', 'h2', 'h3', 'h4', 'section', 'button', 'label', 'span', 'b', 'small', 'kbd', 'summary'):
                    out.append(' ')
    if isinstance(n, Noeud):
        rec(n)
    return ns(''.join(out)).strip()


def valeur_entree(e):
    """Valeur visible d'un champ de saisie (jamais le texte indicatif ni un champ caché, une case ou un rond)."""
    t = (e.attrs.get('type') or 'text').lower()
    if t in ('hidden', 'checkbox', 'radio', 'submit', 'button', 'reset', 'image', 'file', 'password', 'range', 'color'):
        return ''
    return ns(e.attrs.get('value') or '')


def texte_serre(n, sans=None):
    """Texte sans espace ajouté entre les éléments en ligne (pour lire un montant coupé en <b>…</b>)."""
    out = []

    def rec(x):
        for e in x.enfants:
            if isinstance(e, str):
                out.append(e)
            else:
                if cache_visuel(e) or (sans is not None and sans(e)):
                    continue
                if e.tag == 'input':
                    out.append(' ' + (valeur_entree(e) if saisies else '') + ' ')
                    continue
                if e.tag in ('textarea', 'select') and not saisies:
                    out.append(' ')
                    continue
                if e.tag in ('br', 'td', 'th', 'li', 'p', 'div', 'tr', 'h1', 'h2', 'h3', 'h4', 'section', 'button', 'label', 'kbd'):
                    out.append(' ')
                rec(e)
                if e.tag in ('td', 'th', 'li', 'p', 'div', 'tr', 'h1', 'h2', 'h3', 'h4', 'section', 'button', 'label', 'kbd'):
                    out.append(' ')
    rec(n)
    return ns(''.join(out)).strip()


def parcours(n):
    pile = [n]
    while pile:
        x = pile.pop()
        if isinstance(x, Noeud):
            yield x
            for e in reversed(x.enfants):
                if isinstance(e, Noeud):
                    pile.append(e)


def est_bande(n):
    return n.tag == 'aside' and 'annotation' in n.cls()


def dans_bande(n):
    while n is not None:
        if isinstance(n, Noeud) and est_bande(n):
            return True
        n = n.parent
    return False


def visible(n):
    while n is not None:
        if isinstance(n, Noeud) and (cache_visuel(n) or est_bande(n)):
            return False
        n = n.parent
    return True


def trouver(n, pred):
    return [x for x in parcours(n) if pred(x) and visible(x)]


# ---------------------------------------------------------------- vue d'une page
PASTILLE_CLS = re.compile(r'^(fi-badge|chip|cx-tag|badge|pill|pastille|db-pill|p\d+-chip|p\d+-tag|cab13-etat|ecran__etat|lp-etat-l|pg-tag|lx-st|etat-securite__nom|puce|statut|etat|[a-z0-9-]+__etat)$')
# Marques de la maquette, pastilles de tri ou de filtre, étiquettes de type : ce ne sont pas des états.
PAS_UN_ETAT = re.compile(r'^(chip--ajout|chip--nouveau|chip--correction|chip--q|ajout-pill|chip-tri|marque|marque--ajout)$')
# Famille de couleur de chaque modificateur (une seule table pour tous les dessins).
COULEURS = [
    ('vert', r'^(ok|success|succes|valid|green|vert|pastille--ok|p\d+-chip--ok|cab13-etat--ok|db-pill-vert|ecran__etat--ok|lp-etat--ok)$'),
    ('orange', r'^(warn|warning|attention|att|orange|amber|yellow|jaune|pastille--attention|p\d+-chip--att|cab13-etat--att|ecran__etat--att)$'),
    ('rouge', r'^(bad|danger|err|error|ko|red|rouge|pastille--danger|p\d+-chip--ko|cab13-etat--dan|ecran__etat--ko|dan)$'),
    ('bleu', r'^(info|primary|blue|bleu|pastille--info|p\d+-chip--info|ecran__etat--info)$'),
    ('accent', r'^(accent|pastille--accent|violet|purple)$'),
    ('gris', r'^(gray|grey|neutral|neutre|muted|gris|pastille--neutre|p\d+-chip--n|ecran__etat--neutre|off)$'),
]
COULEURS = [(f, re.compile(r)) for f, r in COULEURS]


def couleur_noeud(n):
    """Couleur d'une pastille ; None quand la couleur vient d'un modificateur propre au dessin (« x__case--validee »)."""
    f = couleur(n.cls())
    if f == 'défaut' and any(k.endswith('__etat') for k in n.cls()):
        for y in parcours(n):
            if y is not n and any('--' in k for k in y.cls()):
                return None
    return f


def couleur(cls):
    """Famille de couleur d'une pastille d'après ses classes (« défaut » sans modificateur de couleur)."""
    toks = cls.split() if isinstance(cls, str) else cls
    for f, rx in COULEURS:
        if any(rx.match(t) for t in toks):
            return f
    return 'défaut'


def est_pastille(n):
    c = n.cls()
    if not any(PASTILLE_CLS.match(k) for k in c):
        return False
    if any(PAS_UN_ETAT.match(k) for k in c):
        return False
    if n.attrs.get('data-etiquette'):
        return False
    return True


def en_tete_colonne(x):
    """Titre de la colonne d'un élément placé dans une cellule de tableau (attribut data-l, sinon <thead>)."""
    td = x
    while td is not None and td.tag not in ('td', 'th'):
        td = td.parent
    if td is None:
        return ''
    if td.attrs.get('data-l'):
        return ns(td.attrs['data-l']).strip()
    tr = td.parent
    if tr is None:
        return ''
    cells = [c for c in tr.enfants if isinstance(c, Noeud) and c.tag in ('td', 'th')]
    try:
        i = cells.index(td)
    except ValueError:
        return ''
    t = tr
    while t is not None and t.tag != 'table':
        t = t.parent
    if t is None:
        return ''
    for th in parcours(t):
        if th.tag == 'thead':
            for r in parcours(th):
                if r.tag == 'tr':
                    hc = [c for c in r.enfants if isinstance(c, Noeud) and c.tag in ('td', 'th')]
                    if i < len(hc):
                        return texte(hc[i]).replace('↕', '').strip()
            break
    return ''


AVATAR_CLS = re.compile(r'^(av|av\d+|av-[a-z0-9]+|avatar|cx-av|ava|tav)$')


TOUS = re.compile(r'^(Tous|Toutes|Tout)(\s+\d+)?$', re.I)


def barre_de_filtres(x):
    """Vrai si la pastille est dans une barre de filtres : son parent direct réunit au moins deux pastilles, dont une « Tous »,
    « Toutes » ou « Tout » (avec ou sans nombre). Ces pastilles choisissent ce qu'une liste montre : ce ne sont pas des états."""
    p = x.parent
    if p is None:
        return False
    soeurs = [e for e in p.enfants if isinstance(e, Noeud) and est_pastille(e)]
    if len(soeurs) < 2:
        return False
    return any(TOUS.match(texte(e)) for e in soeurs)


def est_avatar(n):
    return any(AVATAR_CLS.match(k) for k in n.cls())


def vue(txt):
    rac, titre = arbre(txt)
    v = {'v': VERSION_VUE, 'titre': titre}
    body = next((x for x in parcours(rac) if x.tag == 'body'), rac)
    v['sp'] = body.a('data-sp', '')
    ann = [x for x in parcours(rac) if est_bande(x)]
    v['bande'] = [texte(li) for a in ann for li in parcours(a) if li.tag == 'li']
    if not v['bande']:
        v['bande'] = [texte(a) for a in ann]
    sans_bande = est_bande
    v['ecran'] = texte(body, sans=sans_bande)
    v['ecran_sans_saisie'] = texte(body, sans=sans_bande, saisies=False)
    top = [x for x in parcours(rac) if x.tag == 'header' and 'top' in x.cls() and not dans_bande(x)]
    v['entete'] = texte(top[0]) if top else ''
    bctx = [x for x in parcours(rac) if 'bctx' in x.cls() and not dans_bande(x)]
    v['espace'] = texte(bctx[0]) if bctx else ''
    who = [x for x in parcours(rac) if x.tag in ('button', 'div', 'a') and 'who' in x.cls() and not dans_bande(x)]
    if who:
        w = who[0]
        av = [x for x in parcours(w) if 'av' in x.cls()]
        b = [x for x in parcours(w) if x.tag == 'b']
        sm = [x for x in parcours(w) if x.tag == 'small']
        v['compte'] = {'initiales': texte(av[0]) if av else '', 'titre': ns(av[0].a('title', '')) if av else '',
                       'nom': texte(b[0]) if b else '', 'role': texte(sm[0]) if sm else ''}
    else:
        v['compte'] = None
    nav = [x for x in parcours(rac) if x.tag == 'nav' and 'side' in (x.a('class', '') + ' ' + x.a('id', '')).split() and not dans_bande(x)]
    if nav:
        nv = nav[0]
        ten = [x for x in parcours(nv) if 'fi-ten' in x.cls()]
        if ten:
            tb = [x for x in parcours(ten[0]) if x.tag == 'b']
            ts = [x for x in parcours(ten[0]) if x.tag == 'small']
            tv = [x for x in parcours(ten[0]) if 'tav' in x.cls()]
            v['tenant'] = {'nom': texte(tb[0]) if tb else '', 'sous': texte(ts[0]) if ts else '', 'tav': texte(tv[0]) if tv else ''}
        else:
            v['tenant'] = None
        items = []
        for x in parcours(nv):
            if 'ni' in x.cls() and x.tag in ('button', 'a', 'div'):
                nl = [y for y in parcours(x) if 'nl' in y.cls()]
                items.append({'l': texte(nl[0]) if nl else texte(x), 'on': 'on' in x.cls() or x.a('aria-current') == 'page', 'r': x.a('data-r', '')})
        v['menu'] = items
        v['menu_texte'] = texte(nv)
    else:
        v['tenant'] = None
        v['menu'] = []
        v['menu_texte'] = ''
    main = [x for x in parcours(rac) if x.tag == 'main' and not dans_bande(x)]
    zone = main[0] if main else body
    v['main'] = texte(zone, sans=sans_bande)
    hs = [x for x in parcours(zone) if x.tag in ('h1',) and visible(x)]
    v['h1'] = [texte(h) for h in hs]
    # tableaux
    tabs = []
    for t in parcours(zone):
        if t.tag != 'table' or not visible(t):
            continue
        tete, lignes, pied = [], [], []
        for tr in parcours(t):
            if tr.tag != 'tr' or not visible(tr):
                continue
            # tr d'un tableau imbriqué : ignoré ici (il a son propre tableau)
            p = tr.parent
            while p is not None and p.tag != 'table':
                p = p.parent
            if p is not t:
                continue
            cells = [c for c in tr.enfants if isinstance(c, Noeud) and c.tag in ('td', 'th')]
            if not cells:
                continue
            ct = [texte(c) for c in cells]
            chips = []
            for c in cells:
                for x in parcours(c):
                    if est_pastille(x) and visible(x):
                        tx = texte(x)
                        if tx:
                            chips.append([tx, ' '.join(x.cls()), couleur_noeud(x)])
            sect = tr.parent.tag if tr.parent is not None else ''
            entree = {'c': ct, 'cls': ' '.join(tr.cls()), 'p': chips, 'th': all(c.tag == 'th' for c in cells),
                      'dl': [c.a('data-l', '') for c in cells]}
            if sect == 'thead' or (entree['th'] and not lignes and not tete):
                tete.append(ct)
            elif sect == 'tfoot':
                pied.append(entree)
            else:
                lignes.append(entree)
        cap = [x for x in t.enfants if isinstance(x, Noeud) and x.tag == 'caption']
        # titre du bloc qui entoure le tableau (section, carte) pour le contexte
        ctx = ''
        p = t.parent
        for _ in range(6):
            if p is None:
                break
            hh = [x for x in p.enfants if isinstance(x, Noeud) and x.tag in ('h2', 'h3', 'h4', 'header')]
            if hh:
                ctx = texte(hh[0])[:120]
                break
            p = p.parent
        cols = [x.replace('↕', '').strip() for x in tete[-1]] if tete else []
        if not cols and lignes:
            cols = [ns(x).strip() for x in lignes[0]['dl']]
        tabs.append({'tete': tete, 'cols': cols, 'lignes': lignes, 'pied': pied, 'legende': texte(cap[0]) if cap else '', 'ctx': ctx,
                     'cls': ' '.join(t.cls())})
    v['tableaux'] = tabs
    # pastilles (hors tableaux compris), avec le texte de leur ligne ou de leur bloc
    chips = []
    for x in parcours(zone):
        c = x.cls()
        if not est_pastille(x):
            continue
        if not visible(x):
            continue
        tx = texte(x)
        if not tx or len(tx) > 60:
            continue
        p = x.parent
        ctx = ''
        for _ in range(5):
            if p is None:
                break
            if p.tag in ('tr', 'li') or any(k in ('row', 'ligne', 'item', 'card', 'carte', 'fi-card', 'cx-card') for k in p.cls()):
                ctx = texte(p)[:200]
                break
            p = p.parent
        chips.append({'t': tx, 'c': ' '.join(c), 'coul': couleur_noeud(x), 'ctx': ctx, 'tete': en_tete_colonne(x), 'filtre': barre_de_filtres(x)})
    v['pastilles'] = chips
    # tuiles (clé, valeur, sous-texte)
    tuiles = []
    for x in parcours(zone):
        c = x.cls()
        if not any(re.match(r'^(cx-tile|tile|kpi|fi-kpi|stat|cx-kpi|tuile|card-kpi)$', k) for k in c) or not visible(x):
            continue
        k = [y for y in parcours(x) if y is not x and ({'k', 'kl', 'lbl', 'label', 'kpi-l', 't'} & set(y.cls()))]
        vv = [y for y in parcours(x) if y is not x and ({'v', 'kv', 'val', 'value', 'kpi-v', 'n'} & set(y.cls()))]
        s = [y for y in parcours(x) if y is not x and ({'s', 'ks', 'sub', 'kpi-s', 'd'} & set(y.cls()))]
        tuiles.append({'k': texte(k[0]) if k else '', 'v': texte_serre(vv[0]) if vv else '', 's': texte(s[0]) if s else '',
                       't': texte(x), 'on': 'on' in c or x.a('aria-pressed') == 'true'})
    v['tuiles'] = tuiles
    # paires libellé et valeur (fiches) : dt et dd d'une liste de définitions, ou enfants .k/.v (.lbl/.val, .l/.r) d'une ligne
    paires = []
    for x in parcours(zone):
        if not visible(x) or dans_bande(x):
            continue
        if x.tag == 'dl':
            enf = [y for y in x.enfants if isinstance(y, Noeud) and visible(y)]
            dts = []
            for y in enf:
                if y.tag == 'div':
                    a = [z for z in y.enfants if isinstance(z, Noeud) and z.tag == 'dt']
                    b = [z for z in y.enfants if isinstance(z, Noeud) and z.tag == 'dd']
                    if a and b:
                        paires.append([texte(a[0]), texte(b[0])])
                elif y.tag == 'dt':
                    dts.append(texte(y))
                elif y.tag == 'dd' and dts:
                    paires.append([dts[-1], texte(y)])
            continue
        enf = [y for y in x.enfants if isinstance(y, Noeud) and visible(y)]
        if len(enf) == 2:
            c0, c1 = set(enf[0].cls()), set(enf[1].cls())
            if (c0 & {'k', 'lbl', 'label', 'cle', 'kv-k'}) and (c1 & {'v', 'val', 'value', 'valeur', 'kv-v'}):
                paires.append([texte(enf[0]), texte(enf[1])])
    v['paires'] = paires
    # compteurs d'onglets ou de filtres : bouton (ou lien, onglet) qui porte un nombre dans un élément à part
    comp = []
    for x in parcours(zone):
        if x.tag not in ('button', 'a', 'li', 'div', 'span') or not visible(x):
            continue
        role = x.a('role', '')
        c = x.cls()
        est_onglet = x.tag in ('button', 'a') or role == 'tab' or any(k in ('tab', 'onglet', 'seg', 'fi-tab', 'cx-tab') for k in c)
        if not est_onglet:
            continue
        nums = [y for y in x.enfants if isinstance(y, Noeud) and visible(y) and (set(y.cls()) & {'n', 'cnt', 'count', 'badge', 'nb', 'num', 'fi-tab-n', 'tab-n', 'cx-n', 'pill', 'compte', 'ct'})]
        if not nums:
            continue
        nt = texte(nums[0])
        if not re.fullmatch(r'\d[\d ]*', nt):
            continue
        lab = texte(x, sans=lambda y: y is nums[0])
        comp.append({'l': lab, 'n': int(nt.replace(' ', '')), 'on': 'on' in c or x.a('aria-pressed') == 'true' or x.a('aria-selected') == 'true' or x.a('aria-current') in ('page', 'true')})
    v['compteurs'] = comp
    # pieds de liste et paginations
    pieds = []
    for m in re.finditer(r'((?:Affichage|Lignes?|Résultats?|Éléments?|Écritures?|Documents?)?\s*(?:de\s+)?\d[\d ]*\s*(?:à|–|-)\s*\d[\d ]*\s+sur\s+\d[\d ]*(?:\s+[a-zéèêûôàç’\']+){0,3})', v['main']):
        pieds.append(ns(m.group(1)).strip())
    v['pieds'] = pieds
    # piles d'avatars : éléments .av (ou .avatar) voisins dans un même parent
    piles = []
    vus = set()
    for x in parcours(zone):
        if not est_avatar(x) or not visible(x):
            continue
        p = x.parent
        if p is None or id(p) in vus:
            continue
        freres = [y for y in p.enfants if isinstance(y, Noeud) and est_avatar(y) and visible(y)]
        if len(freres) >= 2:
            vus.add(id(p))
            ctx = ''
            q = p.parent
            for _ in range(4):
                if q is None:
                    break
                ctx = texte(q)[:200]
                if len(ctx) > 20:
                    break
                q = q.parent
            piles.append({'ini': [texte(y) for y in freres], 'titres': [ns(y.a('title', '') or y.a('aria-label', '')) for y in freres], 'ctx': ctx,
                          'pcls': ' '.join(p.cls())})
    v['piles'] = piles
    # avatars seuls avec un nom à côté (initiales + nom)
    duos = []
    for x in parcours(zone):
        if not est_avatar(x) or not visible(x):
            continue
        ini = texte(x)
        if not re.fullmatch(r'[A-ZÀ-Ý]{1,3}', ini):
            continue
        p = x.parent
        voisin = texte(p, sans=lambda y: y is x)[:80] if p is not None else ''
        duos.append({'ini': ini, 'titre': ns(x.a('title', '') or x.a('aria-label', '')), 'voisin': voisin, 'cls': ' '.join(x.cls())})
    v['avatars'] = duos
    return v


# ---------------------------------------------------------------- vues de toutes les pages, en cache
def _analyse_un(args):
    rel, txt = args
    try:
        return rel, vue(txt)
    except Exception as e:  # une page illisible est signalée, jamais tue
        return rel, {'v': VERSION_VUE, 'erreur': repr(e)}


def vues(commit=None, rels=None, quiet=False):
    """{rel: vue} pour toutes les pages (ou `rels`), avec un cache par empreinte du contenu."""
    os.makedirs(CACHE, exist_ok=True)
    rels = lister(commit) if rels is None else rels
    if commit:
        b = blobs(commit)
        cles = {r: b[r] for r in rels if r in b}
        contenus = None
    else:
        contenus = lire_fichiers(rels)
        cles = {r: hashlib.sha1(contenus[r].encode('utf-8', errors='replace')).hexdigest() for r in rels}
    fcache = os.path.join(CACHE, 'vues.json.gz')
    memo = {}
    if os.path.exists(fcache):
        try:
            with gzip.open(fcache, 'rt', encoding='utf-8') as f:
                memo = json.load(f)
        except Exception:
            memo = {}
    a_faire = [r for r in rels if cles.get(r) not in memo or memo[cles[r]].get('v') != VERSION_VUE]
    if a_faire:
        if contenus is None:
            contenus = lire_fichiers(a_faire, commit)
        travaux = [(r, contenus[r]) for r in a_faire if r in contenus]
        if not quiet:
            print('analyse de %d pages…' % len(travaux), file=sys.stderr)
        try:
            from multiprocessing import Pool
            with Pool(4) as p:
                res = p.map(_analyse_un, travaux, chunksize=16)
        except Exception:
            res = [_analyse_un(t) for t in travaux]
        for r, vv in res:
            memo[cles[r]] = vv
        with gzip.open(fcache, 'wt', encoding='utf-8') as f:
            json.dump(memo, f, ensure_ascii=False)
    return {r: memo[cles[r]] for r in rels if cles.get(r) in memo}


def cles_contenu(commit=None, rels=None):
    """Empreinte de contenu de chaque page (blob git pour un commit, sha1 sinon)."""
    rels = lister(commit) if rels is None else rels
    if commit:
        b = blobs(commit)
        return {r: b[r] for r in rels if r in b}
    c = lire_fichiers(rels)
    return {r: hashlib.sha1(c[r].encode('utf-8', errors='replace')).hexdigest() for r in rels}


def ecran_html(txt):
    """HTML de l'écran seul : bande ôtée, réduit, espaces normalisés (pour comparer deux pages)."""
    t = reduire(txt)
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', '', t, flags=re.S)
    t = re.sub(r'<title>.*?</title>', '', t, flags=re.S)
    t = re.sub(r'<meta name="description"[^>]*>', '', t)
    return ns(t).strip()


# ---------------------------------------------------------------- montants, dates
MONTANT = re.compile(r'(?<![\d,])([−–-]\s?)?(\d{1,3}(?:[ ]\d{3})*|\d+),(\d{2})(?!\d)\s?€')


def centimes(s):
    """« 1 234,56 € » ou « −12,00 » → centimes (int), ou None."""
    s = ns(s).strip().replace('€', '').strip()
    m = re.fullmatch(r'([+−–-]\s?)?(\d{1,3}(?:[ ]\d{3})*|\d+),(\d{2})', s)
    if not m:
        return None
    v = int(m.group(2).replace(' ', '')) * 100 + int(m.group(3))
    return -v if m.group(1) and m.group(1).strip() in '−–-' else v


def montants(s):
    out = []
    for m in MONTANT.finditer(ns(s)):
        v = int(m.group(2).replace(' ', '')) * 100 + int(m.group(3))
        out.append(-v if m.group(1) else v)
    return out


def euros(c):
    if c is None:
        return '—'
    s = '%d' % abs(c // 100 if c >= 0 else -((-c) // 100))
    g = ''
    while len(s) > 3:
        g = ' ' + s[-3:] + g
        s = s[:-3]
    return ('−' if c < 0 else '') + s + g + ',%02d €' % (abs(c) % 100)


DATE = re.compile(r'(?<![\d/])(\d{1,2})/(\d{2})/(\d{4})(?![\d/])')


# ---------------------------------------------------------------- résultats
def erreur(page, texte_ecran, attendu, source, **autres):
    e = {'page': page, 'ecran': texte_ecran, 'attendu': attendu, 'source': source}
    e.update(autres)
    return e


def ecrire_json(chemin, obj):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def lire_json(chemin, defaut=None):
    if not os.path.exists(chemin):
        return defaut
    with open(chemin, encoding='utf-8') as f:
        return json.load(f)


def pages_suivies(commit=None):
    """Liste des pages suivies (pages-suivies.json, écrite par pages.py pour ce commit ou ce dossier)."""
    d = lire_json(os.path.join(ICI, 'pages-suivies.json'))
    if d is None:
        raise SystemExit('pages-suivies.json manque : lancer d’abord python3 -I pages.py')
    return d


def exceptions():
    return lire_json(os.path.join(ICI, 'exceptions.json'), {'exceptions': []})['exceptions']


def excepte(sorte, err):
    """Vrai si une exception justifiée (citée) couvre l'erreur : même sorte, page (motif) et texte (motif)."""
    for x in exceptions():
        if x.get('sorte') not in (sorte, '*'):
            continue
        if x.get('page') and not re.search(x['page'], err['page']):
            continue
        if x.get('ecran') and not re.search(x['ecran'], err.get('ecran', '')):
            continue
        return x
    return None


def finir(sorte, erreurs, notes=None, commit=None):
    """Applique les exceptions, écrit le résultat de la sorte (stdout JSON si --sortie absent)."""
    gardees, couvertes = [], []
    for e in erreurs:
        x = excepte(sorte, e)
        if x:
            e = dict(e)
            e['exception'] = x.get('id')
            couvertes.append(e)
        else:
            gardees.append(e)
    res = {'sorte': sorte, 'commit': commit, 'erreurs': gardees, 'nombre': len(gardees), 'couvertes_par_exception': couvertes,
           'notes': notes or []}
    sortie = None
    for i, a in enumerate(sys.argv):
        if a == '--sortie' and i + 1 < len(sys.argv):
            sortie = sys.argv[i + 1]
    if sortie:
        ecrire_json(sortie, res)
    else:
        print(json.dumps({'sorte': sorte, 'nombre': len(gardees), 'couvertes': len(couvertes)}, ensure_ascii=False))
        for e in gardees[:30]:
            print(' -', e['page'], '|', e['ecran'][:160], '| attendu :', str(e['attendu'])[:160], '|', e['source'][:120])
    return res


# ---------------------------------------------------------------- chargement commun des contrôles
SITE_PUBLIC = 'site-public/'


def pages_du_site_public(commit=None):
    """Pages HTML de EC/site-public/ (contrôlées à part, jamais suivies ni corrigées par un lot de la maquette)."""
    if commit:
        return sorted(r[len(PREF):] for r in lister_depot(r'^' + re.escape(PREF + SITE_PUBLIC) + r'[^/]+\.html$', commit))
    d = os.path.join(EC, SITE_PUBLIC)
    return sorted(SITE_PUBLIC + f for f in os.listdir(d) if f.endswith('.html')) if os.path.isdir(d) else []


def charger():
    """(commit, pages suivies {page: entrée}, vues {page: vue}, registre) pour un contrôle. Avec --site-public : les pages de
    EC/site-public/ à la place des pages suivies (partie « site public »)."""
    commit = commit_demande()
    if '--site-public' in sys.argv:
        sp = pages_du_site_public(commit)
        suivies = {r: {'page': r, 'partie': 'site public'} for r in sp}
        V = vues(commit, sp, quiet=True)
        reg = lire_json(os.path.join(ICI, 'registre.json'))
        return commit, suivies, V, reg
    ps = pages_suivies(commit)
    if commit and ps.get('commit') not in (commit, None) and not str(ps.get('commit')).startswith(commit[:7]):
        raise SystemExit('pages-suivies.json est d’un autre commit (%s) : relancer pages.py --commit %s' % (ps.get('commit'), commit))
    suivies = {x['page']: x for x in ps['suivies']}
    V = vues(commit, sorted(suivies), quiet=True)
    reg = lire_json(os.path.join(ICI, 'registre.json'))
    if reg is None:
        raise SystemExit('registre.json manque : lancer d’abord python3 -I registre.py')
    return commit, suivies, V, reg


def sans_accents(s):
    import unicodedata
    return ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')


def date_valeur(s):
    """« 03/12/2027 » → (2027, 12, 3), ou None."""
    m = re.fullmatch(r'(\d{1,2})/(\d{2})/(\d{4})', s.strip())
    return (int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else None


def extrait(t, debut, fin, marge=60):
    t = ns(t)
    return t[max(0, debut - marge):fin + marge].strip()
