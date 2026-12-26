"""Contrôle « contraste » (15/12/2026, plan V, QM101) : les couleurs de la palette que chaque page déclare dans son style donnent
le contraste AA du WCAG 2.1, en clair et en sombre, pour chaque paire que la page montre.

Usage : python3 -I c-contraste.py [--commit <sha>] [--sortie resultats/<nom>/contraste.json]
        python3 -I c-contraste.py --fichiers <page.html> [<page.html> …] [--sortie …]   (pages hors de EC : essai de la passe P)

Pages lues : pages suivies (pages-suivies.json), galeries ôtées. Une copie identique se contrôle par sa source.
Pour chaque page, le contrôle lit ses <style> dans l'ordre (la bande `aside.annotation` n'a pas de paire de la palette), puis les
déclarations de la palette, en clair (aucun attribut data-theme, préférence claire) et en sombre (préférence sombre du système :
règles « @media (prefers-color-scheme:dark) » et « :root:not([data-theme="light"]) », comme les captures), à 1 280 px.
Les variables (« --p600 », « --ok50 », « --sf »…) se résolvent comme le navigateur : déclarées sur :root ou html, puis sur
body[data-sp="…"] de la page (couleur du panneau), héritées ; la déclaration qui gagne est celle de plus forte spécificité, puis la
dernière. Les fonds transparents se composent sur la surface où l'élément est posé (carte : --sf, posée sur --bg).

Paires (seulement celles que l'écran montre, bande ôtée) :
 - pastille : texte de « .fi-badge » (et de chacune de ses variantes : success, warning, danger, info, primary, gray, ctr) sur son
   fond, posé sur la carte ;
 - bouton : texte de « .fi-btn » (et de ses variantes) sur son fond ; texte blanc posé sur la couleur du panneau : page en cours de
   la barre de pages (« .cx-pg button.on »), filtre choisi du livre de police (« .lpfl-b.on »), avatars (« .fi-ten .tav »,
   « .fi-wel .av », « .db-hi .av ») et logo (« .brand .logo ») ;
 - lien : « .fi-lk » (et ses variantes) sur le fond de la page et sur la carte (le plus bas des deux) ;
 - filtre : nombre d'un filtre (« .fc span », avec son opacité) sur le fond du filtre, choisi (« .fc.on ») ou non ;
 - parcourir : « Parcourir » d'un champ de fichier (« .fi-file b ») sur le fond du champ.
Erreur : une paire sous 4,5:1, ou sous 3:1 pour un grand texte (24 px, ou 18,66 px en gras), dans un mode (une erreur par page,
paire et mode). Un élément désactivé (attribut disabled, aria-disabled="true") ne compte pas, comme dans les captures.
« :where(…) » vise ce que vise l'un de ses composés, avec une spécificité nulle (passe C du plan V, 19/12/2026).
Ne sont pas lues : les règles propres à un contexte (« .ajout .fi-badge », « #ecran .fi-badge », « .p26-feuille … ») et les états
de survol ; une couleur que le contrôle ne sait pas lire (color-mix, dégradé) est notée, jamais comptée.
Règle : ecrans.md l. 64 (contraste AA : 4,5:1 pour le texte, 3:1 pour les grands textes) et l. 65 (niveau AA du WCAG 2.1).
"""
import hashlib
import html as H
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import outils_v as o

SRC = 'ecrans.md l. 64 (contraste AA : 4,5:1 pour le texte, 3:1 pour les grands textes) ; ecrans.md l. 65 (niveau AA du WCAG 2.1) ; QM101'
LARGEUR = 1280
MODES = ('clair', 'sombre')

# ---------------------------------------------------------------- couleurs
NOMMEES = {'white': (255, 255, 255, 1.0), 'black': (0, 0, 0, 1.0), 'transparent': (0, 0, 0, 0.0)}


def couleur(v):
    """(r, g, b, a) d'une couleur CSS résolue, ou None."""
    if v is None:
        return None
    v = v.strip().lower()
    if v in NOMMEES:
        return NOMMEES[v]
    m = re.fullmatch(r'#([0-9a-f]{3,8})', v)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            h = ''.join(ch * 2 for ch in h)
        if len(h) not in (6, 8):
            return None
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
    m = re.fullmatch(r'rgba?\(([^)]*)\)', v)
    if m:
        p = [x for x in re.split(r'[\s,/]+', m.group(1).strip()) if x]
        if len(p) < 3:
            return None
        try:
            rgb = [float(x[:-1]) * 2.55 if x.endswith('%') else float(x) for x in p[:3]]
            a = 1.0
            if len(p) > 3:
                a = float(p[3][:-1]) / 100 if p[3].endswith('%') else float(p[3])
        except ValueError:
            return None
        return (rgb[0], rgb[1], rgb[2], a)
    return None


def sur(f, b):
    """Couleur f (avec son alpha) posée sur la couleur opaque b."""
    a = f[3]
    return (f[0] * a + b[0] * (1 - a), f[1] * a + b[1] * (1 - a), f[2] * a + b[2] * (1 - a), 1.0)


def lum(x):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(x[0]) + 0.7152 * f(x[1]) + 0.0722 * f(x[2])


def rapport(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def hexa(x):
    return '#%02X%02X%02X' % tuple(int(round(v)) for v in x[:3])


# ---------------------------------------------------------------- feuille de style
def media_vaut(cond, mode):
    cond = cond.strip().lower()
    for alt in cond.split(','):
        ok = True
        for part in re.split(r'\band\b', alt):
            part = part.strip()
            if not part or part in ('screen', 'all', 'only screen'):
                continue
            if part in ('print', 'not all'):
                ok = False
                break
            m = re.fullmatch(r'\(\s*([a-z-]+)\s*:\s*([^)]+?)\s*\)', part)
            if not m:
                ok = False
                break
            k, v = m.group(1), m.group(2)
            if k == 'prefers-color-scheme':
                ok = (v == 'dark') == (mode == 'sombre')
            elif k in ('max-width', 'min-width'):
                n = re.match(r'([\d.]+)px', v)
                if not n:
                    ok = False
                else:
                    ok = LARGEUR <= float(n.group(1)) if k == 'max-width' else LARGEUR >= float(n.group(1))
            elif k in ('hover', 'any-hover'):
                ok = v == 'hover'
            elif k in ('pointer', 'any-pointer'):
                ok = v == 'fine'
            elif k == 'prefers-reduced-motion':
                ok = v == 'no-preference'
            else:
                ok = False
            if not ok:
                break
        if ok:
            return True
    return False


def regles(css):
    """[(sélecteur, {propriété: (valeur, important)}, conditions de media)] dans l'ordre du style."""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out = []

    def bloc(i, conds):
        n = len(css)
        while i < n:
            j = css.find('{', i)
            k = css.find('}', i)
            if k != -1 and (j == -1 or k < j):
                return k + 1
            if j == -1:
                return n
            pre = css[i:j].strip()
            if pre.startswith('@'):
                if ';' in pre:  # @import ou @charset suivis d'une règle
                    pre = pre[pre.rfind(';') + 1:].strip()
            if pre.startswith('@media'):
                i = bloc(j + 1, conds + [pre[6:].strip()])
                continue
            if pre.startswith('@supports') or pre.startswith('@layer'):
                i = bloc(j + 1, conds)
                continue
            if pre.startswith('@'):
                prof, x = 1, j + 1
                while x < n and prof:
                    if css[x] == '{':
                        prof += 1
                    elif css[x] == '}':
                        prof -= 1
                    x += 1
                i = x
                continue
            k = css.find('}', j)
            if k == -1:
                return n
            corps = css[j + 1:k]
            decl = {}
            for d in corps.split(';'):
                if ':' not in d:
                    continue
                p, v = d.split(':', 1)
                p = p.strip().lower()
                v = v.strip()
                imp = v.endswith('!important')
                if imp:
                    v = v[:-10].strip()
                if p and (not imp or True):
                    if p in decl and decl[p][1] and not imp:
                        continue
                    decl[p] = (v, imp)
            out.append((pre, decl, tuple(conds)))
            i = k + 1
        return n

    bloc(0, [])
    return out


# ---------------------------------------------------------------- sélecteurs
COMPOSE = re.compile(r'(\*|[a-zA-Z][a-zA-Z0-9-]*)?((?:[.#][\w-]+|\[[^\]]*\]|::?[\w-]+(?:\((?:[^()]|\([^()]*\))*\))?)*)')


def separer(sel):
    """Sélecteur → [(combinateur, compose)] de gauche à droite ; None si un combinateur « + » ou « ~ »."""
    parts, cur, prof, comb = [], '', 0, ' '
    i = 0
    s = sel.strip()
    while i < len(s):
        ch = s[i]
        if ch in '([':
            prof += 1
        elif ch in ')]':
            prof -= 1
        if prof == 0 and ch in ' >+~':
            if cur:
                parts.append((comb, cur))
                cur = ''
                comb = ' '
            if ch in '>+~':
                comb = ch
            i += 1
            continue
        cur += ch
        i += 1
    if cur:
        parts.append((comb, cur))
    if any(cb in '+~' for cb, _ in parts):
        return None
    return parts


def lire_compose(txt):
    m = COMPOSE.fullmatch(txt)
    if not m:
        return None
    tag = (m.group(1) or '').lower()
    reste = m.group(2) or ''
    cls, ids, attrs, pseudos = [], [], [], []
    for x in re.findall(r'\.[\w-]+|#[\w-]+|\[[^\]]*\]|::?[\w-]+(?:\((?:[^()]|\([^()]*\))*\))?', reste):
        if x[0] == '.':
            cls.append(x[1:])
        elif x[0] == '#':
            ids.append(x[1:])
        elif x[0] == '[':
            attrs.append(x)
        else:
            pseudos.append(x)
    return {'tag': '' if tag == '*' else tag, 'cls': cls, 'ids': ids, 'attrs': attrs, 'pseudos': pseudos}


def specificite(sel):
    """(a, b, c) du WCAG/CSS : identifiants ; classes, attributs et pseudo-classes (« :not(X) » compte X) ; balises."""
    parts = separer(sel) or []
    a = b = cc = 0
    for _, t in parts:
        x = lire_compose(t)
        if x is None:
            continue
        a += len(x['ids'])
        b += len(x['cls']) + len(x['attrs'])
        cc += 1 if x['tag'] else 0
        for ps in x['pseudos']:
            if ps.startswith('::'):
                cc += 1
                continue
            m = re.fullmatch(r':(?:not|is)\((.*)\)', ps)
            if m:
                ia, ib, ic = specificite(m.group(1))
                a, b, cc = a + ia, b + ib, cc + ic
            elif not ps.startswith(':where('):
                b += 1
    return (a, b, cc)


def attr_vaut(attr, el):
    m = re.fullmatch(r'\[\s*([\w-]+)\s*(?:([~|^$*]?=)\s*"?([^"\]]*)"?\s*)?\]', attr)
    if not m:
        return False
    nom, op, val = m.group(1), m.group(2), m.group(3)
    have = el['attrs'].get(nom)
    if op is None:
        return have is not None
    if have is None:
        return False
    if op == '=':
        return have == val
    if op == '~=':
        return val in have.split()
    return False


def pseudo_vaut(ps, el):
    if ps == ':root':
        return el['tag'] == 'html'
    # « :where(A, B…) » : vrai si l'un des composés A, B… vise l'élément (spécificité 0 : voir specificite()) ; un sélecteur de
    # la liste à combinateur ne se lit pas et ne vise rien, comme une pseudo-classe inconnue
    m = re.fullmatch(r':where\((.*)\)', ps)
    if m:
        for alt in separer_liste(m.group(1)):
            x = lire_compose(alt.strip())
            if x is not None and compose_vaut(x, el):
                return True
        return False
    m = re.fullmatch(r':not\((.*)\)', ps)
    if m:
        inner = m.group(1).strip()
        x = lire_compose(inner)
        if x is None or x['pseudos']:
            return False
        return not compose_vaut(x, el)
    return False


def compose_vaut(x, el):
    if x['tag'] and x['tag'] != el['tag']:
        return False
    if x['ids']:
        return False
    if any(k not in el['cls'] for k in x['cls']):
        return False
    if any(not attr_vaut(a, el) for a in x['attrs']):
        return False
    if any(not pseudo_vaut(p, el) for p in x['pseudos']):
        return False
    return True


def analyser_selecteur(sel):
    """[(combinateur, composé)] analysé une fois, ou None si le sélecteur ne peut viser aucun élément lu ici."""
    parts = separer(sel)
    if not parts:
        return None
    comps = []
    for cb, t in parts:
        x = lire_compose(t)
        if x is None:
            return None
        comps.append((cb, x))
    return comps


def selecteur_vaut(comps, chaine):
    """chaine : [élément visé, parents…, body, html] ; chaque élément {tag, cls, attrs}."""
    if not compose_vaut(comps[-1][1], chaine[0]):
        return False
    pos = 0
    for k in range(len(comps) - 2, -1, -1):
        cb_suivant = comps[k + 1][0]
        x = comps[k][1]
        if cb_suivant == '>':
            pos += 1
            if pos >= len(chaine) or not compose_vaut(x, chaine[pos]):
                return False
        else:
            q = pos + 1
            while q < len(chaine) and not compose_vaut(x, chaine[q]):
                q += 1
            if q >= len(chaine):
                return False
            pos = q
    return True


def separer_liste(sel):
    out, cur, prof = [], '', 0
    for ch in sel:
        if ch in '([':
            prof += 1
        elif ch in ')]':
            prof -= 1
        if ch == ',' and prof == 0:
            out.append(cur.strip())
            cur = ''
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


# ---------------------------------------------------------------- cascade
_MEDIA = {}


def media_cache(cond, mode):
    k = (cond, mode)
    if k not in _MEDIA:
        _MEDIA[k] = media_vaut(cond, mode)
    return _MEDIA[k]


class Feuille:
    def __init__(self, css, sp):
        self.sp = sp
        self.html = {'tag': 'html', 'cls': set(), 'attrs': {'lang': 'fr'}}
        self.body = {'tag': 'body', 'cls': set(), 'attrs': {'data-sp': sp} if sp else {}}
        self._memo = {}
        self.index = {}
        for ordre, (sel, decl, conds) in enumerate(regles(css)):
            items = list(decl.items())
            for s in separer_liste(sel):
                comps = analyser_selecteur(s)
                if comps is None:
                    continue
                der = comps[-1][1]
                cle = ('.' + der['cls'][0]) if der['cls'] else (der['tag'] or '*')
                self.index.setdefault(cle, []).append((comps, specificite(s), ordre, items, conds))

    def gagnantes(self, chaine, mode):
        """{propriété: valeur} déclarées sur chaine[0] (cascade : important, spécificité, ordre)."""
        el = chaine[0]
        cands = list(self.index.get('*', ())) + list(self.index.get(el['tag'], ()))
        for k in el['cls']:
            cands += self.index.get('.' + k, ())
        meilleur = {}
        for comps, sp, ordre, items, conds in cands:
            if conds and not all(media_cache(cd, mode) for cd in conds):
                continue
            if not selecteur_vaut(comps, chaine):
                continue
            for p, (v, imp) in items:
                cle = (imp, sp, ordre)
                if p not in meilleur or cle >= meilleur[p][0]:
                    meilleur[p] = (cle, v)
        return {p: v for p, (_, v) in meilleur.items()}

    def calcule(self, cible, mode):
        """Valeurs calculées (variables résolues) de chaque élément de la chaine [html, body, parents…, élément]."""
        elems = [self.html, self.body] + cible
        niveaux = []
        vars_ = {}
        for i in range(len(elems)):
            cle = (repr(elems[:i + 1]), mode)
            if cle in self._memo:
                niveaux.append(self._memo[cle])
                vars_ = self._memo[cle]['vars']
                continue
            chaine = list(reversed(elems[:i + 1]))
            g = self.gagnantes(chaine, mode)
            v = dict(vars_)
            for p, val in g.items():
                if p.startswith('--'):
                    v[p] = val
            for p in list(v):
                if p in g:
                    v[p] = resoudre(v[p], v, set([p]))
            props = {p: resoudre(val, v, set()) for p, val in g.items() if not p.startswith('--')}
            niv = {'vars': v, 'props': props}
            self._memo[cle] = niv
            niveaux.append(niv)
            vars_ = v
        return niveaux


def resoudre(val, v, vus):
    for _ in range(12):
        m = re.search(r'var\(\s*(--[\w-]+)\s*(?:,\s*((?:[^()]|\([^()]*\))*))?\)', val)
        if not m:
            return val
        nom = m.group(1)
        if nom in vus:
            return val
        rep = v.get(nom)
        if rep is None:
            rep = (m.group(2) or '').strip()
        val = val[:m.start()] + rep + val[m.end():]
    return val


def prop(niveaux, p, herite=False):
    """Valeur d'une propriété sur l'élément visé (dernier niveau) ; héritée des parents si herite."""
    for k in range(len(niveaux) - 1, -1, -1):
        val = niveaux[k]['props'].get(p)
        if val is not None and val not in ('inherit',):
            return val
        if not herite:
            return None
    return None


def fond_du(niveau):
    """Couleur de fond déclarée par un niveau (background-color, sinon la couleur de background), None si aucune ou transparente,
    « illisible » si dégradé, image ou valeur que le contrôle ne lit pas."""
    for p in ('background-color', 'background'):
        val = niveau['props'].get(p)
        if not val:
            continue
        val = val.strip()
        if 'gradient' in val or 'url(' in val or 'color-mix' in val:
            return 'illisible'
        m = re.match(r'rgba?\([^)]*\)|#[0-9a-fA-F]{3,8}\b|[a-zA-Z]+', val)
        jeton = m.group(0) if m else val
        if jeton.lower() in ('none', 'transparent', 'inherit', 'initial', 'unset', 'revert'):
            return None
        col = couleur(jeton)
        return col if col is not None else 'illisible'
    return None


def surfaces(niveaux):
    """(fond de la page, carte) opaques, d'après --bg et --sf de body."""
    v = niveaux[1]['vars']
    blanc = (255, 255, 255, 1.0)
    bg = couleur(resoudre(v.get('--bg', '#FFFFFF'), v, set())) or blanc
    bg = sur(bg, blanc) if bg[3] < 1 else bg
    sf = couleur(resoudre(v.get('--sf', '#FFFFFF'), v, set())) or bg
    sf = sur(sf, bg) if sf[3] < 1 else sf
    return bg, sf


def taille_poids(niveaux):
    taille, poids = 14.0, 400
    for k in range(len(niveaux)):
        pr = niveaux[k]['props']
        f = pr.get('font')
        if f:
            m = re.search(r'([\d.]+)px', f)
            if m:
                taille = float(m.group(1))
            w = re.match(r'\s*(\d{3}|bold|normal)\b', f)
            poids = 700 if (w and w.group(1) == 'bold') else int(w.group(1)) if (w and w.group(1).isdigit()) else 400
        if pr.get('font-size'):
            m = re.match(r'([\d.]+)px', pr['font-size'])
            if m:
                taille = float(m.group(1))
        if pr.get('font-weight'):
            w = pr['font-weight'].strip()
            poids = 700 if w == 'bold' else int(w) if w.isdigit() else poids
    return taille, poids


def mesure(feuille, cible, mode, sur_page=False):
    """(rapport, texte, fond, grand) d'un élément visé, ou (None, raison) si une couleur ne se lit pas."""
    niv = feuille.calcule(cible, mode)
    bg, sf = surfaces(niv)
    col = prop(niv, 'color', herite=True)
    fg = couleur(col)
    if fg is None:
        return None, 'couleur du texte illisible : %s' % col
    op = niv[-1]['props'].get('opacity')
    try:
        op = float(op) if op else 1.0
    except ValueError:
        op = 1.0
    fonds = [bg, sf] if sur_page else [sf]
    res = []
    for base in fonds:
        b = base
        couches = []
        for k in range(len(niv) - 1, 1, -1):
            f = fond_du(niv[k])
            if f == 'illisible':
                return None, 'fond illisible'
            if f is not None:
                couches.append(f)
                if f[3] >= 1:
                    break
        for f in reversed(couches):
            b = sur(f, b)
        t = sur((fg[0], fg[1], fg[2], fg[3] * op), b)
        res.append((rapport(t, b), t, b))
    r, t, b = min(res, key=lambda x: x[0])
    taille, poids = taille_poids(niv)
    grand = taille >= 24 or (taille >= 18.66 and poids >= 700)
    return (r, t, b, grand), None


# ---------------------------------------------------------------- paires que montre une page
CLASSE = re.compile(r'<([a-zA-Z][\w-]*)\b([^>]*?)\bclass="([^"]*)"([^>]*)>')


def elements(ecran_html):
    out = []
    for m in CLASSE.finditer(ecran_html):
        attrs = m.group(2) + ' ' + m.group(4)
        dis = re.search(r'(?<![\w-])disabled(?![\w-])|aria-disabled="true"', attrs) is not None
        out.append((m.group(1).lower(), frozenset(m.group(3).split()), dis, m.start(), m.end()))
    return out


def paires(page_html):
    """[(genre, libellé, cible, sur_page)] : cible = [parents…, élément visé], chaque élément {tag, cls, attrs}."""
    t = o.sans_bande(page_html)
    t = re.sub(r'<(script|style|svg|template)\b.*?</\1>', ' ', t, flags=re.S | re.I)
    els = elements(t)
    vues, out = set(), []

    def ajoute(genre, lib, cible, sur_page=False):
        k = (genre, lib)
        if k not in vues:
            vues.add(k)
            out.append((genre, lib, cible, sur_page))

    def el(tag, cls):
        return {'tag': tag, 'cls': set(cls), 'attrs': {}}

    toutes = set()
    for tag, cls, dis, d, f in els:
        toutes |= cls
        if dis:
            continue
        if 'fi-badge' in cls:
            ajoute('pastille', '.' + '.'.join(sorted(cls & {'fi-badge', 'success', 'warning', 'danger', 'info', 'primary', 'gray', 'ctr'}, key=lambda x: (x != 'fi-badge', x))),
                   [el('span', cls & {'fi-badge', 'success', 'warning', 'danger', 'info', 'primary', 'gray', 'ctr'})])
        if 'fi-btn' in cls:
            garde = cls & {'fi-btn', 'success', 'warning', 'danger', 'info', 'primary', 'gray', 'ctr'}
            ajoute('bouton', '.' + '.'.join(sorted(garde, key=lambda x: (x != 'fi-btn', x))), [el('button', garde)])
        if 'fi-lk' in cls:
            garde = cls & {'fi-lk', 'success', 'warning', 'danger', 'gray'}
            ajoute('lien', '.' + '.'.join(sorted(garde, key=lambda x: (x != 'fi-lk', x))), [el('a', garde)], True)
        if 'lpfl-b' in cls and 'on' in cls:
            ajoute('blanc sur la couleur', '.lpfl-b.on', [el('button', {'lpfl-b', 'on'})])
        if 'fc' in cls:
            fin = t.find('</' + tag, f)
            if fin != -1 and re.search(r'<span\b', t[f:fin]):
                etat = cls & {'fc', 'on'}
                ajoute('filtre', '.fc%s span' % ('.on' if 'on' in etat else ''), [el(tag, etat), el('span', set())])
        if 'fi-file' in cls:
            fin = t.find('</' + tag, f)
            if fin != -1 and re.search(r'<b\b', t[f:fin]):
                ajoute('parcourir', '.fi-file b', [el(tag, {'fi-file'}), el('b', set())])
        if 'cx-pg' in cls:
            seg = t[f:f + 4000]
            if re.search(r'<button\b[^>]*class="[^"]*\bon\b', seg):
                ajoute('blanc sur la couleur', '.cx-pg button.on', [el(tag, {'cx-pg'}), el('button', {'on'})])
    for cont, enf, lib, tag in (('fi-ten', 'tav', '.fi-ten .tav', 'span'), ('fi-wel', 'av', '.fi-wel .av', 'span'),
                                ('db-hi', 'av', '.db-hi .av', 'span'), ('brand', 'logo', '.brand .logo', 'span')):
        if cont in toutes and enf in toutes:
            ajoute('blanc sur la couleur', lib, [el('div', {cont}), el(tag, {enf})])
    return out


# ---------------------------------------------------------------- page
STYLE = re.compile(r'<style\b[^>]*>(.*?)</style>', re.S | re.I)
CACHE_F = {}


def feuille_de(page_html):
    css = '\n'.join(STYLE.findall(page_html))
    m = re.search(r'<body\b[^>]*\bdata-sp="([^"]*)"', page_html)
    sp = m.group(1) if m else ''
    cle = (hashlib.sha1(css.encode('utf-8', 'replace')).hexdigest(), sp)
    if cle not in CACHE_F:
        CACHE_F[cle] = Feuille(css, sp)
    return CACHE_F[cle]


def controle_page(page, txt, err, notes_illisibles, compte):
    f = feuille_de(txt)
    for genre, lib, cible, sur_page in paires(txt):
        for mode in MODES:
            compte['paires'] += 1
            r, pourquoi = mesure(f, cible, mode, sur_page)
            if r is None:
                notes_illisibles.append('%s · %s %s (%s) : %s' % (page, genre, lib, mode, pourquoi))
                continue
            ratio, fg, bg, grand = r
            seuil = 3.0 if grand else 4.5
            if ratio < seuil - 1e-9:
                err.append(c.erreur(page, '%s « %s » en %s : texte %s sur %s : %s:1' % (genre, lib, mode, hexa(fg), hexa(bg), ('%.2f' % ratio).replace('.', ',')),
                                    'au moins %s:1 (%s)' % ('3' if grand else '4,5', 'grand texte' if grand else 'texte'), SRC,
                                    genre=genre, paire=lib, mode=mode, rapport=round(ratio, 2)))


def main():
    commit = c.commit_demande()
    err, illisibles = [], []
    compte = {'pages': 0, 'paires': 0}
    if '--fichiers' in sys.argv:
        i = sys.argv.index('--fichiers')
        fichiers = []
        for a in sys.argv[i + 1:]:
            if a.startswith('--'):
                break
            fichiers.append(a)
        for chemin in fichiers:
            with open(chemin, encoding='utf-8', errors='replace') as fh:
                txt = fh.read()
            compte['pages'] += 1
            controle_page(chemin, txt, err, illisibles, compte)
    else:
        for page in sorted(x['page'] for x in c.pages_suivies()['suivies']):
            if page.endswith('/index.html'):
                continue
            try:
                txt = o.brut(page)
            except OSError:
                continue
            compte['pages'] += 1
            controle_page(page, txt, err, illisibles, compte)
    notes = ['%d pages lues, %d paires mesurées (paire × mode), %d feuilles de style distinctes' % (compte['pages'], compte['paires'], len(CACHE_F))]
    if illisibles:
        notes.append('%d paires non mesurées (couleur illisible), par exemple : %s' % (len(illisibles), ' | '.join(illisibles[:5])))
    c.finir('contraste', err, notes, commit)


if __name__ == '__main__':
    main()
