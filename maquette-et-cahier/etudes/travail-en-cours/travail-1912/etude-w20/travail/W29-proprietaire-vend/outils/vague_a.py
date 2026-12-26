"""Vague A : changements sûrs et mécaniques des pages des lots W29a à W29j (le propriétaire vend d'office), entrée par entrée.

  python3 -I vague_a.py --essai --lot W29d      n'écrit rien : liste, entrée par entrée, ce qui changerait et ce qui reste
  python3 -I vague_a.py --essai --tout            à la main (même chose pour tous les lots de la vague A, W27i compris)
  python3 -I vague_a.py --lot W29d                écrit les pages du lot dans la maquette, chacune après sa copie « avant »
  python3 -I vague_a.py --dans DIR --tout         écrit dans DIR (pages dans DIR/ec/<chemin>, copies « avant » dans
                                                  DIR/<copies_avant du lot>) : essai superposé de la porte
                                                  (--superpose DIR/ec --avant DIR/)

Changements faits (seulement quand l'entrée les décrit exactement, et seulement sur les pages de son lot) :
  - menu : « Caisse » en tête du groupe « Ventes » de chaque menu principal, quand menu_cible est menu_avant plus « Caisse »
    juste après « #Ventes ». L'entrée « Caisse » se fait sur le modèle de la première entrée du groupe dans le même menu
    (même balisage, même code d'établissement, sans « on »), avec le libellé, la cible (« t » : « caisse ») et l'icône de
    l'entrée « Caisse » du modèle de l'entrée (images-module-1d/REF-8-menu-responsable-panneau-de-montreuil.html). Un
    établissement en lecture seule garde ses entrées comme elles sont : « Caisse » s'y ajoute comme toute autre (Q28) ;
  - frise de l'inscription de 6 à 5 étapes (W29a, W29b) : l'étape « Votre vente » s'ôte, « Confirmation » devient 5,
    « Étape N sur 6 » devient « Étape N sur 5 » (« 6 sur 6 » devient « 5 sur 5 »), la barre courte perd un trait, et le
    style de la page passe de 6 à 5 colonnes (temps « Votre demande » sur 3 étapes, « Après votre e-mail » sur 2) ;
  - raccourcis du tableau de bord : « Caisse » et « Nouvelle facture » avant « Nouveau devis », ou « Caisse » avant
    « Nouvelle facture », copiés du modèle de l'entrée (images-module-1d/images-module-07-E7.9-a-faire-rendre-ce-qui-a-ete-recu.html)
    avec le code d'établissement de la page ;
  - marques de travail héritées, sur les pages que l'outil écrit : hors de la bande, les classes que la porte refuse
    (ajout, ajout-col, ajout-ligne, correction, correction--ligne, correction--bloc, correction--suite) s'ôtent de leur
    attribut class, avec ceux des modificateurs du même attribut (ajout--…, correction--…) dont le style ne faisait que
    la place du cadre (retrait, marge non nulle) sans que l'affichage de l'élément change une fois ôtés (pas de
    « display », ou « display:block » sur une balise de bloc, ou parent en grille ou en flex) ; les autres modificateurs
    restent, et la page garde sa mise en page ; l'attribut s'ôte s'il reste vide ; les data-etiquette de travail
    (« Ajout », « Correction proposée », « Nouvel écran », « Nouveau », « Changé », « Retiré ») s'ôtent ; l'élément
    reste, seule la marque part
    (consignes-w20.md l. 47 ; règles d'écran : aucune marque de travail à l'écran), sauf un <div> qui ne porte que la
    marque et enveloppe des <li> au milieu d'une liste : il s'ôte et ses <li> reviennent dans la liste ;
  - bande : seulement quand tout ce que l'entrée demande est fait par l'outil (la ligne « Changé » dit alors exactement
    ce qui a changé) et que la page a déjà sa bande : les lignes que l'entrée ôte en entier s'ôtent, puis chaque ligne
    « Changé » proposée s'ajoute à la fin de la liste de la bande, jamais recopiée d'une ligne déjà là.
Tout le reste (texte, cartes, blocs, bande à créer, lignes de bande à récrire, attributs, index, W27i, citations de la
bande vers une ligne qui n'existe plus) reste à la main et se liste dans l'essai.

Ne touche jamais une variante figée (champ figees, exclus), un fichier depart-*, ni une page hors du lot demandé. La copie
« avant » est celle qu'attend verif/porte-lot-w29.py (etude-w20/<copies_avant du lot>/<chemin, / remplacé par __>), écrite
octet pour octet juste avant la page, jamais écrasée ; une page qui a déjà sa copie « avant » se recalcule depuis elle et
ne s'écrit que si elle est encore égale à sa copie (sinon : changée à la main, rien n'est écrit). Chaque page écrite est
relue avec les fonctions de la porte (menus, « Caisse » en tête de « Ventes », textes à ôter et à faire apparaître,
marques de travail). Mode d'emploi : etude-w20/consignes-w29.md, « L'outil de la vague A ».
"""
import ast
import html
import html.parser
import json
import os
import re
import shutil
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
PORTE = W + 'verif/porte-lot-w29.py'
LOTS = ['W29' + x for x in 'abcdefghij'] + ['W27i']
MODELE_MENU = 'images-module-1d/REF-8-menu-responsable-panneau-de-montreuil.html'
MODELE_RAC = 'images-module-1d/images-module-07-E7.9-a-faire-rendre-ce-qui-a-ete-recu.html'

MENU = "Menu : ajouter l'entrée « Caisse » en tête du groupe « Ventes », juste avant « "
LECTURE = "L'établissement est en lecture seule : « Caisse » s'ajoute au menu comme toute autre entrée, sans autre changement de la page"
FRISE = "Frise de l'inscription : ôter l'étape « Votre vente » ; « Confirmation » devient l'étape 5 ;"
RAC2 = ("Raccourcis du tableau de bord : ajouter « Caisse » et « Nouvelle facture » avant « Nouveau devis » et « Facture d'achat », "
        "comme au tableau de bord d'un responsable (modèle " + MODELE_RAC + ").")
RAC1 = "Raccourcis : ajouter « Caisse » avant « Nouvelle facture ». Bande : la ligne qui disait que le propriétaire ne voit pas « Caisse » s'efface."
BANDE_LIGNE = "Bande : la ligne entière « Retiré · « Caisse » … » s'efface"


# ---------------------------------------------------------------------------------------------- fonctions de la porte
def fonctions_de_la_porte():
    """Mêmes fonctions que la porte (lues dans son source, sans la lancer) : n, visible, tx, menus, lignes_bande…"""
    arbre = ast.parse(open(PORTE, encoding='utf-8').read())
    noms = {'n', 'visible', 'tx', 'menus', 'lignes_bande', 'texte_bande', 'html_entier', 'caisse_en_tete', 'regles_de'}
    garde = [x for x in arbre.body if isinstance(x, (ast.Import, ast.ImportFrom))
             or (isinstance(x, ast.FunctionDef) and x.name in noms)
             or (isinstance(x, ast.Assign) and any(isinstance(t, ast.Name) and t.id in ('BANDE', 'NAV', 'CASE', 'MARQ', 'MAUV', 'REGLES', 'EN_COURS_MD')
                                                   for t in x.targets))]
    ns = {}
    exec(compile(ast.Module(body=garde, type_ignores=[]), PORTE, 'exec'), ns)
    manque = (noms | {'BANDE', 'NAV', 'CASE', 'MARQ', 'MAUV', 'REGLES', 'EN_COURS_MD'}) - set(ns)
    if manque:
        raise SystemExit('fonctions de la porte introuvables : %s' % ', '.join(sorted(manque)))
    return ns


P = fonctions_de_la_porte()


def lire_texte(f):
    b = open(f, 'rb').read()
    s = b.decode('utf-8')
    if s.encode('utf-8') != b:
        raise ValueError('%s : relecture non fidèle' % f)
    return s


def une_fois(motif, s, quoi, flags=0):
    m = list(re.finditer(motif, s, flags))
    if len(m) != 1:
        raise Refus('%s trouvé %d fois' % (quoi, len(m)))
    return m[0]


class Refus(Exception):
    pass


# ---------------------------------------------------------------------------------------------- menu
GROUPE_VENTES = r'<div class="ng"[^>]*>Ventes</div>'
BOUTON_NI = re.compile(r'<button class="ni(?: on)?"[^>]*>.*?</button>', re.S)


def caisse_du_modele():
    s = lire_texte(EC + MODELE_MENU)
    i = s.find('class="nl">Caisse</span>')
    b = s[s.rfind('<button', 0, i):s.find('</button>', i) + len('</button>')]
    icone = re.findall(r'<path d="([^"]+)"', b)
    if len(icone) != 1:
        raise SystemExit('modèle du menu : icône de « Caisse » introuvable')
    return icone[0]


ICONE_CAISSE = caisse_du_modele()


def bouton_caisse(premier):
    """L'entrée « Caisse » sur le modèle de la première entrée du groupe « Ventes » du même menu."""
    b = premier.replace('<button class="ni on"', '<button class="ni"', 1)
    if len(re.findall(r'<span class="nl"[^>]*>', b)) != 1 or len(re.findall(r'<path d="[^"]*"', b)) != 1:
        raise Refus('première entrée de « Ventes » de forme inattendue')
    b = re.sub(r'(<span class="nl"[^>]*>).*?(</span>)', lambda m: m.group(1) + 'Caisse' + m.group(2), b, count=1, flags=re.S)
    b = re.sub(r'<path d="[^"]*"', lambda m: '<path d="%s"' % ICONE_CAISSE, b, count=1)
    m = re.search(r"data-r='([^']*)'|data-r=\"([^\"]*)\"", b)
    if m:
        brut = m.group(1) if m.group(1) is not None else m.group(2)
        try:
            d = json.loads(html.unescape(brut))
        except ValueError:
            raise Refus('data-r illisible dans la première entrée de « Ventes »')
        if sorted(d) != ['g', 't', 'v'] or d.get('v') != 'm':
            raise Refus('data-r inattendu dans la première entrée de « Ventes » : %s' % brut)
        neuf = re.sub(r'("t"|&quot;t&quot;):("|&quot;)[^"&]*("|&quot;)', lambda x: x.group(1) + ':' + x.group(2) + 'caisse' + x.group(3), brut, count=1)
        if neuf == brut and d['t'] != 'caisse':
            raise Refus('cible « t » introuvable dans data-r')
        b = b[:m.start()] + b[m.start():m.end()].replace(brut, neuf, 1) + b[m.end():]
    return b


def menu_caisse(s, e):
    avant, cible = e.get('menu_avant'), e.get('menu_cible')
    if not cible or not avant or cible == avant:
        raise Refus('pas de menu cible')
    if 'Caisse' in avant or cible != avant[:avant.index('#Ventes') + 1] + ['Caisse'] + avant[avant.index('#Ventes') + 1:]:
        raise Refus('le menu cible n’est pas le menu d’avant plus « Caisse » en tête de « Ventes »')
    ms = P['menus'](s)
    if not ms or any(m != avant for m in ms):
        raise Refus('le menu de la page n’est pas menu_avant')
    morceaux, fin = [], 0
    navs = list(P['NAV'].finditer(s))
    for nav in navs:
        corps_debut = nav.start(1)
        corps = nav.group(1)
        g = une_fois(GROUPE_VENTES, corps, 'groupe « Ventes » du menu')
        suite = corps[g.end():]
        pb = BOUTON_NI.match(suite)
        if not pb:
            raise Refus('le groupe « Ventes » ne commence pas par une entrée <button class="ni">')
        pos = corps_debut + g.end()
        morceaux.append(s[fin:pos])
        morceaux.append(bouton_caisse(pb.group(0)))
        fin = pos
    morceaux.append(s[fin:])
    t = ''.join(morceaux)
    ms2 = P['menus'](t)
    cible_n = [P['n'](x) for x in cible]
    if len(ms2) != len(navs) or any(m != cible_n for m in ms2) or not all(P['caisse_en_tete'](m) for m in ms2):
        raise Refus('menu relu différent du menu cible')
    return t


# ---------------------------------------------------------------------------------------------- frise de l'inscription
CSS_FRISE = [
    ('.parcours__liste{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));',
     '.parcours__liste{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));'),
    ('.parcours-court__barre{display:grid;grid-template-columns:repeat(6,1fr);',
     '.parcours-court__barre{display:grid;grid-template-columns:repeat(5,1fr);'),
    ('.parcours__temps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));',
     '.parcours__temps{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,2fr);'),
]


def frise(s, e):
    ol = une_fois(r'<ol class="parcours__liste">.*?</ol>', s, 'frise de l’inscription', re.S)
    liste = ol.group(0)
    etapes = re.findall(r'<li class="parcours__etape[^"]*"[^>]*>.*?</li>', liste, re.S)
    noms = [P['tx'](re.search(r'<span class="parcours__nom">(.*?)</span>', x, re.S).group(1)) for x in etapes]
    if noms != ['Activité', 'Entreprise', 'Propriétaire', 'Établissements', 'Votre vente', 'Confirmation']:
        raise Refus('frise inattendue : %s' % ' / '.join(noms))
    vente, confirmation = etapes[4], etapes[5]
    if 'parcours__etape--en-cours' in vente:
        raise Refus('l’étape en cours est « Votre vente »')
    conf2 = confirmation
    if '<span class="parcours__rond">6</span>' in confirmation:
        conf2 = confirmation.replace('<span class="parcours__rond">6</span>', '<span class="parcours__rond">5</span>', 1)
    elif '<svg' not in confirmation:
        raise Refus('numéro de « Confirmation » introuvable')
    liste2 = liste.replace(vente, '', 1).replace(confirmation, conf2, 1)
    t = s[:ol.start()] + liste2 + s[ol.end():]
    ec = une_fois(r'<span class="parcours-court__etape">Étape (\d) sur 6</span>', t, '« Étape N sur 6 »')
    k = int(ec.group(1))
    if k == 5:
        raise Refus('la page est à l’étape « Votre vente »')
    k2 = k if k <= 4 else 5
    t = t[:ec.start()] + '<span class="parcours-court__etape">Étape %d sur 5</span>' % k2 + t[ec.end():]
    ba = une_fois(r'(<div class="parcours-court__barre" aria-hidden="true">)(.*?)(</div>)', t, 'barre courte de la frise', re.S)
    traits = re.findall(r'<span class="parcours-court__trait[^"]*"></span>', ba.group(2))
    if ''.join(traits) != ba.group(2) or len(traits) != 6:
        raise Refus('barre courte de forme inattendue')
    fait = [x for x in traits if 'parcours-court__trait--fait' in x]
    reste = [x for x in traits if 'parcours-court__trait--fait' not in x]
    if len(fait) != k or traits != fait + reste:
        raise Refus('barre courte qui ne suit pas l’étape %d' % k)
    nouveaux = fait[:k2] + reste[:5 - k2] if reste else fait[:5]
    if len(nouveaux) != 5:
        raise Refus('barre courte : %d traits au lieu de 5' % len(nouveaux))
    t = t[:ba.start(2)] + ''.join(nouveaux) + t[ba.end(2):]
    for a, b in CSS_FRISE:
        if t.count(a) != 1:
            raise Refus('style de la frise inattendu (%s trouvé %d fois)' % (a.split('{')[0], t.count(a)))
        t = t.replace(a, b)
    if re.search(r'Étape \d sur 6', P['visible'](t)):
        raise Refus('« Étape N sur 6 » reste à l’écran')
    return t


# ---------------------------------------------------------------------------------------------- raccourcis
RAC_DIV = r'(<div aria-label="Raccourcis" class="db-rac" role="group">)(.*?)(</div>)'
BOUTON_RAC = re.compile(r'<button class="fi-btn[^"]*"[^>]*>.*?</button>', re.S)


def boutons_rac(s):
    d = une_fois(RAC_DIV, s, 'raccourcis', re.S)
    bs = BOUTON_RAC.findall(d.group(2))
    if ''.join(bs) != d.group(2):
        raise Refus('raccourcis de forme inattendue')
    return d, bs


def libelle(b):
    return P['tx'](re.sub(r'<svg\b.*?</svg>', '', b, flags=re.S))


def modele_rac():
    _, bs = boutons_rac(lire_texte(EC + MODELE_RAC))
    par = {libelle(b): b for b in bs}
    if 'Caisse' not in par or 'Nouvelle facture' not in par:
        raise SystemExit('modèle des raccourcis : « Caisse » ou « Nouvelle facture » introuvable')
    return par


RAC_MODELE = modele_rac()


def code_etab(b):
    m = re.search(r"data-r='(\{[^']*\})'", b)
    if not m:
        raise Refus('raccourci sans data-r à la forme du modèle')
    return json.loads(m.group(1))['g']


def raccourcis(s, ajouts, avant_lib):
    d, bs = boutons_rac(s)
    libs = [libelle(b) for b in bs]
    if libs.count(avant_lib) != 1 or any(a in libs for a in ajouts):
        raise Refus('raccourcis inattendus : %s' % ' / '.join(libs))
    g = code_etab(bs[libs.index(avant_lib)])
    neufs = []
    for a in ajouts:
        m = RAC_MODELE[a]
        gm = code_etab(m)
        neufs.append(m.replace('"g":"%s"' % gm, '"g":"%s"' % g, 1))
    i = libs.index(avant_lib)
    bs2 = bs[:i] + neufs + bs[i:]
    return s[:d.start(2)] + ''.join(bs2) + s[d.end(2):]


# ---------------------------------------------------------------------------------------------- bande
def bande_ote_ligne(s, texte):
    m = P['BANDE'].search(s)
    if not m:
        raise Refus('pas de bande')
    lis = list(re.finditer(r'<li\b[^>]*>.*?</li>', m.group(0), re.S))
    vis = [x for x in lis if P['n'](texte) in P['tx'](x.group(0))]
    if len(vis) != 1:
        raise Refus('ligne de bande « %s » trouvée %d fois' % (texte[:50], len(vis)))
    a, b = m.start() + vis[0].start(), m.start() + vis[0].end()
    return s[:a] + s[b:]


def bande_ajoute_changes(s, lignes):
    m = P['BANDE'].search(s)
    if not m:
        raise Refus('pas de bande')
    ul = list(re.finditer(r'<ul class="annotation__liste">.*?</ul>', m.group(0), re.S))
    if len(ul) != 1:
        raise Refus('liste de la bande trouvée %d fois' % len(ul))
    deja = [P['n'](x) for x in P['lignes_bande'](s)]
    neuf = ''
    for li in lignes:
        if not li.startswith('Changé · '):
            raise Refus('ligne proposée qui ne commence pas par « Changé · »')
        if P['n'](li) in deja:
            raise Refus('ligne « Changé » déjà dans la bande (jamais recopiée)')
        neuf += '<li><b>Changé</b> · %s</li>' % html.escape(li[len('Changé · '):], quote=False)
    fin = m.start() + ul[0].end() - len('</ul>')
    return s[:fin] + neuf + s[fin:]


def marques_de_travail(s):
    """Comme la porte (section E) : marques de travail et data-etiquette hors de la bande."""
    hors = P['BANDE'].sub('', s)
    out = sorted({c for c in P['MARQ'].findall(hors) if P['MAUV'] & set(c.split())})
    if re.search(r'data-etiquette="(Ajout|Correction proposée|Nouvel écran|Nouveau|Changé|Retiré)"', hors):
        out.append('data-etiquette')
    return out


def citations_perimees(s):
    """Comme la porte (section C) : citations « fichier.md l. n » de la bande vers une ligne qui n'existe pas."""
    m = P['BANDE'].search(s)
    out = []
    if not m:
        return out
    for fic, suite in re.findall(r'([\w-]+\.md),? ((?:l\. \d+(?:,| et)? ?)+)', m.group(0)):
        f = (EC + fic) if fic in P['EN_COURS_MD'] else (P['REGLES'] + fic)
        nb = len(open(f, encoding='utf-8').read().split('\n')) if os.path.isfile(f) else 0
        for ligne in re.findall(r'\d+', suite):
            if not nb or int(ligne) > nb:
                out.append('%s l. %s (%s)' % (fic, ligne, '%d lignes' % nb if nb else 'fichier inconnu'))
    return out


ETIQUETTE = re.compile(r'\s+data-etiquette="(?:Ajout|Correction proposée|Nouvel écran|Nouveau|Changé|Retiré)[^"]*"')
CLASSE = re.compile(r'(\s)class="([^"]*)"')


MODIFICATEUR = re.compile(r'^(?:ajout|correction)--[\w-]+$')
BLOCS = {'address', 'article', 'aside', 'blockquote', 'dd', 'details', 'div', 'dl', 'dt', 'fieldset', 'figcaption', 'figure',
         'footer', 'form', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'header', 'hr', 'li', 'main', 'nav', 'ol', 'p', 'pre',
         'section', 'table', 'ul'}
VIDES = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}


def regles_css(page, classe):
    """(déclarations, en_contexte) : déclarations des règles de la page dont un sélecteur est exactement .classe (médias
    compris) ; en_contexte est vrai si un autre sélecteur nomme la classe (descendant, composé, :has…), car son effet
    dépend alors de la place de l'élément."""
    decl, en_contexte = [], False
    mot = re.compile(r'\.' + re.escape(classe) + r'(?![\w-])')
    style = re.sub(r'/\*.*?\*/', '', ' '.join(re.findall(r'<style[^>]*>(.*?)</style>', page, re.S)), flags=re.S)
    for m in re.finditer(r'([^{}]*)\{([^{}]*)\}', style):
        selecteurs = [x.strip() for x in m.group(1).split(',')]
        if not any(mot.search(x) for x in selecteurs):
            continue
        for x in selecteurs:
            if mot.search(x) and x != '.' + classe:
                en_contexte = True
        if '.' + classe in selecteurs:
            decl += [d.strip() for d in m.group(2).split(';') if ':' in d]
    return [(d.split(':', 1)[0].strip().lower(), d.split(':', 1)[1].strip().lower()) for d in decl], en_contexte


def donne_de_la_place(decl):
    """Vrai si les déclarations ajoutent de la place autour de l'élément (retrait, ou marge non nulle)."""
    for k, v in decl:
        if k.startswith('padding'):
            return True
        if k.startswith('margin') and any(x not in ('0', '0px', 'auto') for x in v.split()):
            return True
    return False


class Parents(html.parser.HTMLParser):
    """Pour chaque balise d'ouverture du texte : (nom, classes de son parent), par position dans le texte."""
    def __init__(self, texte):
        super().__init__(convert_charrefs=False)
        self.debuts = [0]
        for ligne in texte.split('\n')[:-1]:
            self.debuts.append(self.debuts[-1] + len(ligne) + 1)
        self.pile, self.vu = [], {}
        self.feed(texte)

    def handle_starttag(self, tag, attrs):
        l, c = self.getpos()
        parent = self.pile[-1][1] if self.pile else ''
        self.vu[self.debuts[l - 1] + c] = (tag, parent)
        if tag not in VIDES:
            self.pile.append((tag, dict(attrs).get('class') or ''))

    def handle_startendtag(self, tag, attrs):
        l, c = self.getpos()
        self.vu[self.debuts[l - 1] + c] = (tag, self.pile[-1][1] if self.pile else '')

    def handle_endtag(self, tag):
        for i in range(len(self.pile) - 1, -1, -1):
            if self.pile[i][0] == tag:
                del self.pile[i:]
                break


def parent_en_grille(page, classes_parent):
    """Vrai si une classe du parent le met en grille ou en flex dans le style de la page (ses enfants sont alors des blocs)."""
    return any(k == 'display' and v.split()[0] in ('grid', 'flex', 'inline-grid', 'inline-flex')
               for c in classes_parent.split() for k, v in regles_css(page, c)[0])


def modificateur_a_oter(page, tok, tag, classes_parent):
    """Un modificateur ajout--… / correction--… s'ôte s'il ne servait qu'à faire de la place au cadre de travail
    (retrait ou marge non nulle) sans changer l'affichage de l'élément une fois ôté : soit il ne fixe pas « display »,
    soit il fixe celui que l'élément a déjà (bloc sur une balise de bloc), soit le parent est en grille ou en flex.
    Sinon il reste, comme s'il est nommé par un sélecteur en contexte : la page garde alors la mise en page qu'elle
    avait, sans le cadre."""
    decl, en_contexte = regles_css(page, tok)
    if en_contexte or not decl or not donne_de_la_place(decl):
        return False
    disp = [v.split()[0] for k, v in decl if k == 'display']
    if not disp:
        return True
    if all(d == 'block' for d in disp) and tag in BLOCS:
        return True
    return parent_en_grille(page, classes_parent)
ENVELOPPE = re.compile(r'<div class="([^"]*)"(?: data-etiquette="(?:Ajout|Correction proposée|Nouvel écran|Nouveau|Changé|Retiré)[^"]*")?>')
BALISE_DIV = re.compile(r'<div\b[^>]*>|</div>')


def fin_du_div(s, i):
    """Position de la balise </div> qui ferme le <div> ouvert juste avant i (i : fin de sa balise d'ouverture)."""
    prof = 1
    for m in BALISE_DIV.finditer(s, i):
        prof += -1 if m.group(0) == '</div>' else 1
        if prof == 0:
            return m.start()
    raise Refus('balise <div> de travail sans fin')


def enfants_li(contenu):
    """Vrai si le contenu n'a, au premier niveau, que des éléments <li> (et des blancs)."""
    reste = contenu.strip()
    if not reste.startswith('<li'):
        return False
    prof, pos = 0, 0
    for m in re.finditer(r'<(/?)(li|ul|ol)\b[^>]*>', reste):
        if prof == 0 and (reste[pos:m.start()].strip() or m.group(2) != 'li'):
            return False
        if m.group(2) == 'li':
            prof += -1 if m.group(1) else 1
        pos = m.end() if prof == 0 else pos
    return prof == 0 and not reste[pos:].strip()


def deballe_listes(seg):
    """Un <div> qui ne porte que la marque de travail (classes de travail et leurs modificateurs, data-etiquette de
    travail) et qui enveloppe des <li> au milieu d'une liste (après </li> ou <ul>/<ol>) ne servait qu'au cadre : il
    s'ôte et ses <li> reviennent dans leur liste."""
    while True:
        for m in ENVELOPPE.finditer(seg):
            toks = m.group(1).split()
            if not toks or not (P['MAUV'] & set(toks)) or any(x not in P['MAUV'] and not MODIFICATEUR.match(x) for x in toks):
                continue
            avant = seg[:m.start()].rstrip()
            if not (avant.endswith('</li>') or re.search(r'<(ul|ol)\b[^>]*>$', avant)):
                continue
            fin = fin_du_div(seg, m.end())
            if not enfants_li(seg[m.end():fin]):
                continue
            seg = seg[:m.start()] + seg[m.end():fin] + seg[fin + len('</div>'):]
            break
        else:
            return seg


def ote_marques(s):
    """Ôte, hors de la bande, les classes de travail que la porte refuse, ceux de leurs modificateurs (ajout--…,
    correction--…) qui ne faisaient que la place du cadre (modificateur_a_oter) et les data-etiquette de travail ; un
    <div> de travail qui enveloppe des <li> dans une liste s'ôte (deballe_listes)."""
    def nettoie(seg):
        seg = deballe_listes(seg)
        parents = Parents(seg).vu

        def classe(m):
            toks = m.group(2).split()
            if not (P['MAUV'] & set(toks)):
                return m.group(0)
            tag, classes_parent = parents.get(seg.rfind('<', 0, m.start()), ('', ''))
            garde = [x for x in toks if x not in P['MAUV']
                     and not (MODIFICATEUR.match(x) and modificateur_a_oter(s, x, tag, classes_parent))]
            return '%sclass="%s"' % (m.group(1), ' '.join(garde)) if garde else ''
        return ETIQUETTE.sub('', CLASSE.sub(classe, seg))
    out, fin = [], 0
    for b in P['BANDE'].finditer(s):
        out.append(nettoie(s[fin:b.start()]))
        out.append(b.group(0))
        fin = b.end()
    out.append(nettoie(s[fin:]))
    t = ''.join(out)
    if marques_de_travail(t):
        raise Refus('marques de travail encore là après l’outil : %s' % ', '.join(marques_de_travail(t)))
    return t


def ligne_entiere(x):
    c = x.get('consigne', '')
    return c.startswith('la ligne entière') or (c.startswith('la ligne « ') and c.endswith("s'efface"))


# ---------------------------------------------------------------------------------------------- une entrée
def plan(lot, e, src):
    """(page nouvelle ou None, [changements faits], [reste à la main], complète)"""
    faits, main_ = [], []
    t = src
    cqc = e.get('ce_qui_change')
    cqc = [cqc] if isinstance(cqc, str) else list(cqc or [])
    sorte = e.get('sorte', 'page vivante' if lot != 'W27i' else 'W27i')
    bande_ops = []
    if lot == 'W27i':
        return None, [], ['W27i : « %s » → « %s », puis une ligne « Changé » qui cite facture-electronique.md l. 100 ou caisse-et-clotures.md l. 52'
                          % (e['doit_disparaitre'][0]['texte'], e['doit_apparaitre'][0]['texte'])], False
    if sorte == 'index':
        return None, [], ['index : ' + c for c in cqc], False
    for c in cqc:
        try:
            if c.startswith(MENU):
                t = menu_caisse(t, e)
                faits.append('menu : « Caisse » en tête de « Ventes » (%d menu(s), égal(s) au menu cible)' % len(P['menus'](t)))
            elif c.startswith(LECTURE):
                faits.append('lecture seule : rien d’autre que le menu')
            elif c.startswith(FRISE):
                t = frise(t, e)
                faits.append('frise : 5 étapes, « %s »' % re.search(r'Étape \d sur 5', P['visible'](t)).group(0))
            elif c == RAC2:
                t = raccourcis(t, ['Caisse', 'Nouvelle facture'], 'Nouveau devis')
                faits.append('raccourcis : « Caisse » et « Nouvelle facture » avant « Nouveau devis »')
            elif c == RAC1:
                t = raccourcis(t, ['Caisse'], 'Nouvelle facture')
                faits.append('raccourcis : « Caisse » avant « Nouvelle facture »')
                bande_ops.append('rac1')
            elif c.startswith(BANDE_LIGNE):
                bande_ops.append('ligne')
            else:
                main_.append(c)
        except Refus as ex:
            main_.append('%s (outil : %s)' % (c, ex))
    # marques de travail héritées : seulement sur une page que l'outil écrit déjà
    if t != src and marques_de_travail(t):
        try:
            avant_m = marques_de_travail(t)
            t = ote_marques(t)
            faits.append('marques de travail ôtées hors de la bande : %s' % ', '.join(avant_m))
        except Refus as ex:
            main_.append('marques de travail (outil : %s)' % ex)
    # la bande ne se touche que si tout le reste est fait
    reste_bande = [x for x in e.get('bande_doit_disparaitre', []) if not ligne_entiere(x)]
    complet = (not main_ and not reste_bande and not e.get('bande_doit_apparaitre') and not e.get('html_doit_contenir')
               and not e.get('attributs_a_corriger') and not e.get('bande_a_creer') and e.get('ligne_changee_proposee')
               and P['BANDE'].search(t) is not None)
    if complet:
        v = P['visible'](t)
        if any(x['texte'] in v for x in e.get('doit_disparaitre', [])) or any(x['texte'] not in v for x in e.get('doit_apparaitre', [])):
            complet = False
            main_.append('textes « doit disparaître » ou « doit apparaître » encore à faire (relus après l’outil)')
    if complet:
        t0 = t
        try:
            for x in e.get('bande_doit_disparaitre', []):
                t = bande_ote_ligne(t, x['texte'])
                faits.append('bande : ligne « %s… » ôtée' % x['texte'][:60])
            t = bande_ajoute_changes(t, e['ligne_changee_proposee'])
            faits.append('bande : %d ligne(s) « Changé » ajoutée(s)' % len(e['ligne_changee_proposee']))
            if P['CASE'] in P['html_entier'](t):
                raise Refus('« %s » reste dans le HTML de la page' % P['CASE'])
        except Refus as ex:
            complet = False
            main_.append('bande (outil : %s)' % ex)
            t = t0
            faits = [x for x in faits if not x.startswith('bande : ')]
    if not complet:
        if e.get('bande_a_creer'):
            main_.append('bande à créer (la page n’a ni bande ni style de bande)')
        for x in e.get('bande_doit_disparaitre', []):
            main_.append('bande : %s' % x.get('consigne', x['texte']))
        for x in e.get('bande_doit_apparaitre', []):
            main_.append('bande : faire apparaître « %s »' % x['texte'])
        for x in e.get('attributs_a_corriger', []):
            main_.append('attribut %s="%s" : %s' % (x['attribut'], x['valeur'], x['consigne']))
        for x in e.get('html_doit_contenir', []):
            main_.append('HTML exigé : %s' % x)
        if e.get('ligne_changee_proposee'):
            main_.append('bande : ligne(s) « Changé » à écrire à la main : ' + ' | '.join(e['ligne_changee_proposee']))
    # ce que la porte refuserait encore et qu'aucune consigne de l'entrée ne décrit : retouche à la main
    retouche = []
    mq = marques_de_travail(t)
    if mq and e.get('sorte') != 'index':
        retouche.append('marques de travail hors de la bande à ôter (règles d’écran ; porte, section E) : %s' % ', '.join(mq))
    cp = citations_perimees(t)
    if cp:
        retouche.append('bande : citation vers une ligne qui n’existe pas (porte, section C), sans consigne dans l’entrée : %s' % ', '.join(cp))
    main_ += retouche
    nouvelle = t if t != src else None
    return nouvelle, faits, main_, bool(complet) and not retouche


# ---------------------------------------------------------------------------------------------- lancement
def interdits():
    out = set()
    for l in LOTS:
        d = json.load(open(W + 'lots/%s.json' % l, encoding='utf-8'))
        for e in d.get('pages_a_corriger', []):
            out.update(e.get('figees', []))
        out.update(x['chemin'] for x in d.get('exclus', []))
    return out


def main():
    args = sys.argv[1:]
    essai = '--essai' in args
    dans = args[args.index('--dans') + 1].rstrip('/') + '/' if '--dans' in args else None
    if '--tout' in args:
        lots = LOTS
    elif '--lot' in args and args.index('--lot') + 1 < len(args) and args[args.index('--lot') + 1] in LOTS:
        lots = [args[args.index('--lot') + 1]]
    else:
        print(__doc__)
        sys.exit(2)
    fig = interdits()
    bilan = {'entrees': 0, 'completes': 0, 'en_partie': 0, 'a_la_main': 0, 'ecrites': 0, 'deja_faites': 0, 'refusees': 0}
    erreurs = []
    for lot in lots:
        d = json.load(open(W + 'lots/%s.json' % lot, encoding='utf-8'))
        print('== %s' % lot)
        for e in d.get('pages_a_corriger', []):
            bilan['entrees'] += 1
            c = e['chemin']
            if c in fig or os.path.basename(c).startswith('depart-'):
                erreurs.append('%s : %s est une variante figée ou une page de départ : jamais touchée' % (e['id'], c))
                bilan['refusees'] += 1
                continue
            cible = EC + c
            avant_officielle = W + d['copies_avant'] + c.replace('/', '__')
            src = lire_texte(avant_officielle) if os.path.isfile(avant_officielle) else lire_texte(cible)
            nouvelle, faits, main_, complet = plan(lot, e, src)
            etat = 'faite par l’outil' if complet else ('en partie' if nouvelle else 'à la main')
            bilan['completes' if complet else ('en_partie' if nouvelle else 'a_la_main')] += 1
            print('%s %s : %s' % (e['id'], c, etat))
            for x in faits:
                print('   + ' + x)
            for x in main_:
                print('   reste : ' + x)
            if essai or nouvelle is None:
                continue
            if dans:
                dest, copie = dans + 'ec/' + c, dans + d['copies_avant'] + c.replace('/', '__')
            else:
                dest, copie = cible, avant_officielle
            cur = lire_texte(dest) if os.path.isfile(dest) else lire_texte(cible)
            if cur == nouvelle:
                bilan['deja_faites'] += 1
                continue
            if cur != src:
                erreurs.append('%s : la page a changé depuis sa copie « avant » : rien d’écrit' % e['id'])
                continue
            os.makedirs(os.path.dirname(copie), exist_ok=True)
            if not os.path.exists(copie):
                shutil.copyfile(cible, copie)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, 'w', encoding='utf-8', newline='') as h:
                h.write(nouvelle)
            bilan['ecrites'] += 1
    print('—' * 20)
    print('%s : %s' % ('ESSAI (rien d’écrit)' if essai else ('ÉCRIT DANS ' + dans if dans else 'ÉCRIT DANS LA MAQUETTE'), bilan))
    for x in erreurs:
        print('ERREUR : ' + x)
    sys.exit(1 if erreurs else 0)


if __name__ == '__main__':
    main()
