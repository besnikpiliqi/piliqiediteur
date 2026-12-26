"""Fonctions communes du moteur de maquette cliquable (inventaire, construction, vérification).

Principe : les trois scripts numérotent les éléments cliquables d'une page de la même façon
(`extraire`), donc `(page, index)` désigne toujours le même élément.
Tout est en lecture seule sur la maquette ; le moteur n'écrit que dans son propre dossier.
"""
import json
import os
import re
import sys
from bs4 import BeautifulSoup

BASE = os.environ.get(
    'MAQUETTE_BASE',
    '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours')
RACINE = os.path.dirname(os.path.abspath(__file__))
PARTIES = os.path.join(RACINE, 'parties')

# Gestes d'affichage : le résultat reste sur la page (règle 5)
DATA_A_AFFICHAGE = {
    'dbfilt', 'bulle', 'lxt', 'lxcols', 'lxtri', 'lxpage', 'grdesc', 'grmonte', 'grretire',
    'nav', 'navclose', 'mclose-bg',
}
LABELS_AFFICHAGE = re.compile(
    r'^(copier( le lien| le code| l’adresse)?|afficher|masquer|voir plus|voir moins|plus|moins|'
    r'tout (afficher|replier|déplier|développer)|replier|déplier|développer|colonnes|trier|'
    r'précédent|suivant|page \d+|\d+|[↑↓↕▲▼⌃⌄‹›«»<>]+)$', re.I)
LABELS_FERMER = re.compile(
    r'^(fermer( la fenêtre)?|annuler|×|✕|✖|x|non|ne pas continuer|plus tard|pas maintenant|'
    r'fermer sans [a-zé ]+)$', re.I)
LABELS_RETOUR = re.compile(r'^(←\s*)?(retour|précédent)\b', re.I)


# ------------------------------------------------------------------ textes
def norm(s):
    return re.sub(r'\s+', ' ', (s or '')).strip()


ROLES_DE_COMPTE = ('propriétaire du cabinet', 'membre du cabinet', 'expert-comptable', 'responsable de l', 'administrateur',
                   'propriétaire', 'vendeur', 'comptable', 'caissier', 'gérant', 'opérateur', 'éditeur')


def role_et_personne(compte):
    """(rôle, personne) d'un libellé de compte (`.who`) : « SH S. Haddad Propriétaire · SAS Mobile Express » ->
    ('propriétaire', 'sh s. haddad'). Rôle inconnu : le libellé entier ; libellé vide : ('', '')."""
    c = norm(compte).lower()
    if not c:
        return '', ''
    # « MJ M. Joseph Responsable · Lyon · Les Halles » : le responsable de l'établissement nommé sans « de l'établissement »
    c = re.sub(r'\bresponsable ·', 'responsable de l’établissement ·', c)
    meilleur = None
    for r in ROLES_DE_COMPTE:
        k = c.find(r)
        if k >= 0 and (meilleur is None or k < meilleur[1]):
            meilleur = (r, k)
    if meilleur is None:
        return c, c
    return meilleur[0], c[:meilleur[1]].strip()


def meme_compte(a, b):
    """Deux libellés de compte désignent le même compte : même libellé, ou même personne et même rôle
    (« Administrateur de tous les établissements » et « Administrateur · SAS … » de la même personne)."""
    if norm(a) == norm(b):
        return True
    ra, pa = role_et_personne(a)
    rb, pb = role_et_personne(b)
    return bool(pa) and ra == rb and pa == pb


ROLES_DE_CABINET = ('propriétaire du cabinet', 'membre du cabinet', 'expert-comptable')


def famille_du_compte(compte):
    """« cabinet » pour un compte d'un cabinet, « societe » pour tout autre compte connu, '' pour un compte inconnu."""
    r = role_et_personne(compte)[0]
    if not r:
        return ''
    return 'cabinet' if r in ROLES_DE_CABINET else 'societe'


def passage_entre_espaces(a, b):
    """La propriétaire d'un cabinet qui passe de l'espace du cabinet à l'espace de la société de son cabinet, ou l'inverse
    (« CD Claire D. Propriétaire du cabinet » ↔ « CD Claire D. Propriétaire · Cabinet Exemple ») : la même personne, la même
    session (ecrans.md, « Passage d'un espace à l'autre ») ; vaut pour un lien de contenu, jamais pour une entrée de menu."""
    ra, pa = role_et_personne(a)
    rb, pb = role_et_personne(b)
    return bool(pa) and pa == pb and {ra, rb} == {'propriétaire du cabinet', 'propriétaire'}


def sorte_du_compte(compte):
    """Sorte de compte d'un libellé (`.who`) : rôle de role_et_personne, « observateur », « editeur » (comptes de
    l'éditeur), ou '' (inconnu ou vide)."""
    low = norm(compte).lower()
    if not low:
        return ''
    if 'éditeur' in low or 'opérateur' in low:
        return 'editeur'
    if 'observat' in low:
        return 'observateur'
    r = role_et_personne(compte)[0]
    return r if r in ROLES_DE_COMPTE else ''


def menu_autre_exemple(compte_source, compte_cible):
    """Entrée de menu ou d'en-tête vers la page d'un autre compte de la même sorte (W25, 21/12/2026) : permise et marquée
    « Autre exemple », comme le repli de relier.py entre parties ; jamais entre l'éditeur et un autre compte, ni entre
    cabinet et société."""
    if not norm(compte_source) or not norm(compte_cible) or meme_compte(compte_source, compte_cible):
        return False
    a, b = sorte_du_compte(compte_source), sorte_du_compte(compte_cible)
    return bool(a) and a == b and famille_du_compte(compte_source) == famille_du_compte(compte_cible)


def autre_exemple(compte_source, compte_cible):
    """Lien de contenu vers le même écran dessiné pour un autre compte d'exemple (autre société, ou autre compte de la société) :
    deux comptes connus, différents, du même côté (tous deux d'une société, ou tous deux d'un cabinet).
    Retourne True (autre exemple, permis et marqué), False (même compte, passage d'un espace à l'autre de la même personne,
    ou compte inconnu) ou None (cabinet ↔ société : refusé)."""
    if not norm(compte_source) or not norm(compte_cible) or meme_compte(compte_source, compte_cible) \
            or passage_entre_espaces(compte_source, compte_cible):
        return False
    if famille_du_compte(compte_source) != famille_du_compte(compte_cible):
        return None
    return True


def cle_label(s):
    """Libellé ramené à une clé de regroupement : minuscules, sans chiffres de compteur."""
    s = norm(s).lower()
    s = re.sub(r'\d[\d\s\u202f\u00a0.,:/€%]*', '', s)
    return norm(s)


def nom_partie_ok(nn):
    return bool(re.fullmatch(r'[0-9A-Za-z][0-9A-Za-z-]*', nn))


# ------------------------------------------------------------------ chemins
# Partie virtuelle « roles » (20/12/2026) : les pages de référence des menus (REF-*) de images-module-1d, une par sorte
# de compte ; sa galerie est parties/roles/galerie.html, écrite ici, hors de la maquette.
PARTIE_ROLES = 'roles'


def dossier_partie(nn):
    if nn == PARTIE_ROLES:
        return os.path.join(BASE, 'images-module-1d')
    return os.path.join(BASE, 'images-module-%s' % nn)


def dossier_sortie(nn):
    return os.path.join(PARTIES, nn)


def lire_fichier(chemin):
    with open(chemin, encoding='utf8') as f:
        return f.read()


def ecrire_json(chemin, obj):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, 'w', encoding='utf8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, sort_keys=False)
        f.write('\n')


def lire_json(chemin, defaut=None):
    if not os.path.exists(chemin):
        return defaut
    with open(chemin, encoding='utf8') as f:
        return json.load(f)


# ------------------------------------------------------------------ galerie et pages courantes
def galerie(nn):
    """Pages que la galerie de la partie liste, dans l'ordre, avec leurs groupes (écrans).

    Retourne (groupes, pages) :
      groupes : liste de dicts {id, titre, code}
      pages   : liste de dicts {page, titre, desc, etiquette, groupe}  (groupe = index dans `groupes`)
    """
    chemin = (os.path.join(PARTIES, PARTIE_ROLES, 'galerie.html') if nn == PARTIE_ROLES
              else os.path.join(dossier_partie(nn), 'index.html'))
    if not os.path.exists(chemin):
        raise SystemExit('Partie %s : pas de galerie %s' % (nn, chemin))
    soup = BeautifulSoup(lire_fichier(chemin), 'html.parser')
    groupes, pages = [], []
    avec_sec = bool(soup.select('h3[id^="sec-"]'))
    for el in soup.find_all(['h2', 'h3', 'section', 'article']):
        if el.name in ('h2', 'h3'):
            if avec_sec and el.name == 'h2':
                continue
            if any((p.get('class') or []) and 'ecran' in p.get('class') for p in el.parents if hasattr(p, 'get')):
                continue
            hid = el.get('id') or ''
            if el.name == 'h3' and not hid.startswith('sec-'):
                continue
            titre = norm(el.get_text(' '))
            if not titre or any(g['titre'] == titre for g in groupes):
                continue
            m = re.match(r'^(\S+) · ', titre)
            groupes.append({'id': hid or ('g%d' % len(groupes)), 'titre': titre,
                            'code': m.group(1) if m else (hid[4:] if hid else titre)})
        elif 'ecran' in (el.get('class') or []) and el.get('id'):
            h = el.find(['h3', 'h2'])
            p = el.find('p')
            et = el.find('span', class_='etiquette')
            desc = ''
            if p:
                for a in p.find_all('a'):
                    a.extract()
                desc = norm(p.get_text(' '))
            pages.append({
                'page': el['id'],
                'titre': norm(h.get_text(' ')) if h else el['id'],
                'desc': desc,
                'etiquette': norm(et.get_text(' ')) if et else '',
                'groupe': len(groupes) - 1 if groupes else None,
            })
    ajouter_pages_a_part(nn, pages)
    return groupes, pages


def parties_des_dossiers():
    """Noms des parties qui ont un dossier images-module-NN, du plus long au plus court (09-exemples avant 09)."""
    noms = [d[len('images-module-'):] for d in os.listdir(BASE)
            if d.startswith('images-module-') and d != 'images-module-1d' and os.path.isdir(os.path.join(BASE, d))]
    return sorted(noms, key=len, reverse=True)


def pages_a_part_seules(nn):
    """Pages de images-module-1d propres à la partie nn (préfixe exact) qui n'ont pas d'originale dans images-module-nn."""
    d1 = os.path.join(BASE, 'images-module-1d')
    if nn == PARTIE_ROLES or not os.path.isdir(d1):
        return []
    parties = parties_des_dossiers()
    out = []
    for f in sorted(os.listdir(d1)):
        if not (f.startswith('images-module-') and f.endswith('.html')):
            continue
        reste = f[len('images-module-'):-5]
        partie = next((p for p in parties if reste.startswith(p + '-')), None)
        if partie != nn:
            continue
        page = reste[len(nn) + 1:]
        if page.startswith('depart-') or os.path.exists(os.path.join(dossier_partie(nn), page + '.html')):
            continue
        out.append((page, os.path.join(d1, f)))
    return out


def ajouter_pages_a_part(nn, pages):
    """Ajoute à la liste de la galerie les pages à part de images-module-1d sans originale (lot W16, 20/12/2026) :
    chacune se place juste après la page de la galerie du même écran dont le nom a le plus long début commun,
    dans son groupe ; sans page du même écran, en fin de liste. Titre : le <title> de la page ; description :
    le premier point de la bande « Annotation de maquette »."""
    connues = {p['page'] for p in pages}
    for page, chemin in pages_a_part_seules(nn):
        if page in connues:
            continue
        soup = BeautifulSoup(lire_fichier(chemin), 'html.parser')
        t = soup.find('title')
        titre = norm(t.get_text(' ')) if t else page
        li = soup.select_one('.annotation li')
        desc = norm(li.get_text(' ')) if li else ''
        code = code_de_page(page)
        rang, meilleur = None, -1
        for k, p in enumerate(pages):
            if code_de_page(p['page']) != code:
                continue
            commun_ = len(os.path.commonprefix([p['page'], page]))
            if commun_ >= meilleur:
                rang, meilleur = k, commun_
        entree = {'page': page, 'titre': titre, 'desc': desc, 'etiquette': 'Page à part',
                  'groupe': pages[rang]['groupe'] if rang is not None else (pages[-1]['groupe'] if pages else None)}
        if rang is None:
            pages.append(entree)
        else:
            pages.insert(rang + 1, entree)
        connues.add(page)


def code_de_page(nom):
    m = re.match(r'^([A-Za-z]+\d+(?:\.\d+)?)', nom)
    return m.group(1) if m else nom


def sources(nn, pages):
    """page -> (origine, chemin). La page à part de images-module-1d remplace l'originale."""
    d1 = os.path.join(BASE, 'images-module-1d')
    out = {}
    manque = []
    for p in pages:
        n = p['page']
        a = os.path.join(d1, 'images-module-%s-%s.html' % (nn, n))
        b = os.path.join(dossier_partie(nn), n + '.html')
        if os.path.exists(a):
            out[n] = ('1d', a)
        elif os.path.exists(b):
            out[n] = ('originale', b)
        else:
            manque.append(n)
    return out, manque


def pages_retirees(nn, pages):
    """Pages du dossier que la galerie ne liste plus (règle 1)."""
    listees = {p['page'] for p in pages}
    res = []
    if nn == PARTIE_ROLES:
        return res
    d = dossier_partie(nn)
    for f in sorted(os.listdir(d)):
        if f.endswith('.html') and f != 'index.html' and not f.startswith('depart-') and f[:-5] not in listees:
            res.append(f[:-5])
    return res


# ------------------------------------------------------------------ lecture d'une page
def corps_seul(texte):
    """Le <head> des pages pèse 500 ko de polices : pour l'inventaire on ne lit que le <body>."""
    i = texte.find('<body')
    return texte[i:] if i >= 0 else texte


def en_classe(el, nom):
    return nom in (el.get('class') or [])


def zone_de(el):
    """note | menu | entete | fenetre | contenu"""
    fenetre = False
    for p in el.parents:
        c = p.get('class') or []
        if p.name == 'aside' and 'annotation' in c:
            return 'note'
        if p.name == 'nav' and 'side' in c:
            return 'menu'
        if p.name == 'header' and 'top' in c:
            return 'entete'
        if p.get('role') == 'dialog' or p.get('aria-modal') == 'true':
            fenetre = True
    return 'fenetre' if fenetre else 'contenu'


def est_cliquable(el):
    n = el.name
    if n in ('a', 'button', 'summary'):
        return True
    if el.get('role') in ('tab', 'menuitem', 'switch', 'button', 'link', 'menuitemradio', 'menuitemcheckbox'):
        return True
    if n == 'div' and el.get('data-a'):
        return True
    if n == 'input' and el.get('type') in ('submit', 'button', 'reset', 'image'):
        return True
    if el.has_attr('onclick'):
        return True
    return False


def libelle(el):
    t = norm(el.get_text(' '))
    if t:
        return t
    return norm(el.get('aria-label') or el.get('title') or el.get('value') or '')


CLASSE_ACTIVE = re.compile(r'(^|[-_])(on|actif|active|selected|current|courant)$', re.I)


def est_actif(el):
    if any(CLASSE_ACTIVE.search(c) for c in (el.get('class') or [])):
        return True
    if el.get('aria-selected') == 'true' or el.get('aria-pressed') == 'true':
        return True
    c = el.get('aria-current')
    return bool(c) and c != 'false'


def est_desactive(el):
    return el.has_attr('disabled') or el.get('aria-disabled') == 'true'


def extraire(soup):
    """Éléments cliquables de la page, dans l'ordre du document.

    Retourne une liste de dicts ; la clé 'el' porte la balise (à retirer avant d'écrire un JSON)."""
    res = []
    corps = soup.body or soup
    for el in corps.find_all(True):
        if not est_cliquable(el):
            continue
        z = zone_de(el)
        h = el.get('href')
        d = {
            'index': len(res),
            'el': el,
            'zone': z,
            'balise': el.name,
            'classes': list(el.get('class') or []),
            'libelle': libelle(el),
            'aria': norm(el.get('aria-label') or ''),
            'data_a': el.get('data-a'),
            'data_r': el.get('data-r'),
            'href': h,
            'role': el.get('role'),
            'desactive': est_desactive(el),
            'actif': est_actif(el),
            'fenetre': z == 'fenetre',
        }
        res.append(d)
    # groupes de choix (onglets, filtres, segments) : frères cliquables de même balise, un seul actif
    par_parent = {}
    for d in res:
        if d['zone'] in ('note', 'menu'):
            continue
        par_parent.setdefault(id(d['el'].parent), []).append(d)
    for lst in par_parent.values():
        if len(lst) < 2:
            continue
        actifs = [d for d in lst if d['actif']]
        if len(actifs) != 1:
            continue
        cl = {tuple(d['classes'][:1]) + (d['balise'], d['role']) for d in lst}
        if len(cl) != 1:
            # même rôle d'onglet ou mêmes classes de tête exigés
            if not all(d['role'] == 'tab' for d in lst):
                continue
        labels = tuple(d['libelle'] for d in lst)
        for d in lst:
            d['groupe_choix'] = labels
    return res


def info_page(soup, elements):
    """Renseignements de page utiles aux règles : espace, compte, entrée de menu active, fenêtre."""
    corps = soup.body
    sp = corps.get('data-sp') if corps else None
    who = soup.select_one('.who')
    compte = norm(who.get_text(' ')) if who else ''
    on_labels, on_routes = [], []
    for d in elements:
        if d['zone'] == 'menu' and d['actif'] and 'ni' in d['classes']:
            on_labels.append(d['libelle'])
            if d['data_r']:
                on_routes.append(d['data_r'])
    fenetres = soup.select('[role="dialog"],[aria-modal="true"]')
    t = soup.find('title')
    return {
        'sp': sp,
        'compte': compte,
        'menu_actif': on_labels,
        'routes_actives': on_routes,
        'a_fenetre': bool(fenetres),
        'titre_html': norm(t.get_text()) if t else '',
    }


def texte_du_fond(soup):
    """Texte visible de la page sans la bande de notes, sans les fenêtres ouvertes ni les scripts/styles.

    Sert à retrouver « la page sous la fenêtre » (règle 4). Ne modifie pas `soup`."""
    from bs4 import NavigableString, Tag, Comment
    morceaux = []

    def marche(n):
        for c in n.children:
            if isinstance(c, Comment):
                continue
            if isinstance(c, NavigableString):
                morceaux.append(str(c))
            elif isinstance(c, Tag):
                if c.name in ('script', 'style', 'template', 'noscript'):
                    continue
                cl = c.get('class') or []
                if c.name == 'aside' and 'annotation' in cl:
                    continue
                if c.get('role') == 'dialog' or c.get('aria-modal') == 'true':
                    continue
                marche(c)
    marche(soup.body if soup.body else soup)
    return norm(' '.join(morceaux))


def mots(texte):
    return re.findall(r'\w+', texte.lower())


def empreinte(texte, n=3):
    m = mots(texte)
    if len(m) < n:
        return set(m)
    return {tuple(m[i:i + n]) for i in range(len(m) - n + 1)}


def jaccard(a, b):
    if not a and not b:
        return 1.0
    u = len(a | b)
    return len(a & b) / u if u else 0.0


# ------------------------------------------------------------------ href
def resoudre_href(href, nn, courantes):
    """Classe un href existant : ('page', nom) | ('retiree', nom) | ('autre-partie', 'MM:nom')
    | ('ancre',) | ('externe',) | ('vide',) | ('inconnu', href)"""
    h = (href or '').strip()
    if h in ('', '#'):
        return ('vide',)
    if h.startswith('#'):
        return ('ancre',)
    if re.match(r'^(https?:)?//|^mailto:|^tel:', h):
        return ('externe',)
    h = re.split(r'[?#]', h)[0]
    base = os.path.basename(h)
    if not base.endswith('.html'):
        return ('inconnu', href)
    nom = base[:-5]
    chem = h.replace('\\', '/')
    m = re.search(r'images-module-1d/images-module-([0-9A-Za-z-]+?)-([A-Za-z]+\d[\w.\-]*)\.html$', chem)
    if m and nom == m.group(2):
        part = m.group(1)
    else:
        m2 = re.search(r'images-module-([0-9A-Za-z-]+)/[^/]+\.html$', chem)
        part = m2.group(1) if m2 else nn
        if part == '1d':
            part = nn
        # un nom préfixé « images-module-NN-xxx » hors du dossier 1d
        m3 = re.match(r'^images-module-([0-9A-Za-z-]+?)-([A-Za-z]+\d[\w.\-]*)$', nom)
        if m3:
            part, nom = m3.group(1), m3.group(2)
    if part == nn:
        return ('page', nom) if nom in courantes else ('retiree', nom)
    return ('autre-partie', '%s:%s' % (part, nom))
