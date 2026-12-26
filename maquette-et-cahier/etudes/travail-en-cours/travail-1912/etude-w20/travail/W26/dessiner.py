"""W26a : construit les 53 pages nouvelles depuis leur cadre (après onglets.py), écrit lots/W26a-liens.json et le LISEZMOI.

  python3 -I dessiner.py

N'écrit une page que si son contenu change (la porte compare les dates des images et de la page).
"""
import collections, html, json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import barres as B
import css as C
import matrice as M
import onglets as O

W = os.path.dirname(os.path.dirname(ICI))
EC = B.EC.rstrip('/') + '/'
LOT = json.load(open(W + '/lots/W26a.json'))
MAT = json.load(open(ICI + '/matrice.json'))
CELLULE = {(c['compte'], tuple(c['roles']), c['dossier'], c['onglet']): c for c in MAT['cellules']}
TROIS = ['Paie et DSN', 'Juridique', 'Conseil et IS']
COURT = {'Paie et DSN': 'paie', 'Juridique': 'juridique', 'Conseil et IS': 'conseil'}
ROLE_TXT = {'Signataire': 'signataire', 'Chef de mission': 'chef de mission',
            'Collaboratrice comptable': 'collaboratrice comptable', 'Assistante': 'assistante',
            'Gestionnaire de paie': 'gestionnaire de paie', 'Juriste': 'juriste', 'Consultation': 'en consultation'}


def lire(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()


def ecrire(p, s):
    if os.path.isfile(p) and lire(p) == s:
        return False
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    return True


def norm(l):
    return re.sub(r'\d+$', '', l).strip()


def un(s, ancien, nouveau, quoi):
    """Remplacement visant un seul endroit."""
    if s.count(ancien) != 1:
        raise ValueError('%s : %d endroits (attendu 1) pour %r' % (quoi, s.count(ancien), ancien[:80]))
    return s.replace(ancien, nouveau)


class Page:
    def __init__(self, chemin):
        self.src = lire(EC + chemin)
        self.p = B.P(self.src)
        self.p.feed(self.src)
        self.p.close()
        _, bs, err = B.barres_src(self.src)
        bs = [b for b in bs if not b['note']]
        if err or len(bs) != 1 or bs[0]['tag'] != 'div':
            raise ValueError('%s : barre illisible' % chemin)
        self.barre = bs[0]
        noeud = [n for n in self.p.nodes if n['start'] == self.barre['start']][0]
        self.enveloppe = noeud['parent']
        self.page_m1 = self.enveloppe['parent']
        if 'bloc-onglets13' not in B.classes(self.enveloppe) or 'page-m1' not in B.classes(self.page_m1):
            raise ValueError('%s : structure inattendue' % chemin)
        if self.src[self.barre['end']:self.enveloppe['end']] != '</div>':
            raise ValueError('%s : la barre n’est pas seule dans son enveloppe' % chemin)
        if not self.src[:self.page_m1['end']].endswith('</div>'):
            raise ValueError('%s : fin de page-m1' % chemin)
        self.fin_contenu = self.page_m1['end'] - len('</div>')

    def apres_barre(self):
        """Contenu après l'enveloppe de la barre, jusqu'à la fin de page-m1."""
        return self.src[self.enveloppe['end']:self.fin_contenu]

    def roles(self):
        m = re.findall(r'<p class="roles-ici13">.*?</p>', self.src, re.S)
        if len(m) != 1:
            raise ValueError('ligne du rôle : %d' % len(m))
        return m[0]


def barre_allumee(page, onglet):
    b = page.src[page.barre['start']:page.barre['end']]
    b = un(b, ' filtre--actif', '', 'onglet allumé du cadre')
    return un(b, '<button class="filtre">%s</button>' % onglet,
              '<button class="filtre filtre--actif">%s</button>' % onglet, 'onglet à allumer')


def bandeaux(h):
    """Les bandeaux (div.bandeau) d'un morceau de HTML, entiers, dans l'ordre."""
    p = B.P(h)
    p.feed(h)
    return [h[n['start']:n['end']] for n in p.nodes if n['tag'] == 'div' and 'bandeau' in B.classes(n)]


def noeuds(h, condition):
    p = B.P(h)
    p.feed(h)
    return [n for n in p.nodes if condition(n)]


def retirer(h, condition, attendu, quoi):
    ns = noeuds(h, condition)
    if len(ns) != attendu:
        raise ValueError('%s : %d à retirer, attendu %d' % (quoi, len(ns), attendu))
    for n in sorted(ns, key=lambda n: -n['start']):
        h = h[:n['start']] + h[n['end']:]
    return h


# ---------- contenus

ROLE_SANS_ACCES = lire(EC + 'images-module-14/R14.2-role-sans-acces.html')
CADENAS = re.search(r'<div class="vide14">(<svg.*?</svg>)', ROLE_SANS_ACCES, re.S).group(1)


def contenu_refus(cadre):
    return (cadre.roles() + '<section class="carte"><div class="vide14">' + CADENAS
            + '<b>Cette page n’est pas ouverte à votre compte.</b></div></section>')


def contenu_mission(e, cadre):
    modele = Page(e['modele'])
    return un(modele.apres_barre(), modele.roles(), cadre.roles(), 'rôle du modèle')


def contenu_lien_termine(cadre):
    return un(cadre.apres_barre(), 'son juridique ne se lit plus ici', 'rien de ce dossier ne se lit plus ici', 'lien terminé')


INFO = ('<div class="co info"><svg class="i" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true">'
        '<circle cx="12" cy="12" r="9"></circle><path d="M12 11v5.25M12 7.75h.01"></path></svg>'
        '<div class="cot"><b>%s</b><p>%s</p></div></div>')


def morceau(h, debut, fin):
    a = h.index(debut)
    return h[a:h.index(fin, a)]


def contenu_paie_proprietaire(e, cadre):
    modele = Page(e['modele'])
    donnees = Page('images-module-18/N18.2-cabinet-dossier-sans-signataire.html')
    m, d = modele.apres_barre(), donnees.apres_barre()
    tenue = bandeaux(m)
    if len(tenue) != 1:
        raise ValueError('modèle de la paie : un bandeau attendu')
    sans_signataire = [x for x in bandeaux(d) if 'pas de signataire' in x]
    if len(sans_signataire) != 1:
        raise ValueError('N18.2 : bandeau « pas de signataire »')
    style = re.search(r'<style>.*?</style>', m, re.S).group(0)
    tuiles = [n for n in noeuds(d, lambda n: n['tag'] == 'div' and 'tiles' in B.classes(n))]
    if len(tuiles) != 1:
        raise ValueError('N18.2 : tuiles')
    tuiles = d[tuiles[0]['start']:tuiles[0]['end']]
    etapes = re.search(r'<ol class="steps">.*?</ol>', d, re.S).group(0)
    etat = re.search(r'<ul class="kv">.*?</ul>', d, re.S).group(0)
    etat = un(etat, '<span>État</span>', '<span><b>État</b></span>', 'état de la DSN')
    encadre = [n for n in noeuds(m, lambda n: n['tag'] == 'div' and B.classes(n) == ['co', 'info'])]
    if len(encadre) != 1:
        raise ValueError('modèle de la paie : encadré')
    encadre = m[encadre[0]['start']:encadre[0]['end']]
    titre = re.search(r'<div class="ch"><h3>Paie de novembre 2027</h3></div>', m).group(0)
    return (tenue[0] + sans_signataire[0] + cadre.roles() + style + '<div class="tabp">' + titre + tuiles
            + '<section class="card"><div class="ch"><h3>DSN de novembre · Lyon · Les Halles</h3></div>'
            + etapes + etat + '</section>' + encadre + '</div>')


def contenu_juridique_proprietaire(e, cadre):
    modele = Page(e['modele'])
    h = modele.apres_barre()
    h = un(h, modele.roles(), cadre.roles(), 'rôle du modèle')
    delai = 'delai-passe' in e['modele']
    # aucun geste : les barres de gestes (liens, boutons ou gestes montrés fermés) se retirent entières
    h = retirer(h, lambda n: n['tag'] == 'div' and B.classes(n) == ['acts'], 1 if delai else 2, 'barres de gestes')
    if delai:
        # les deux mentions qui n'expliquent que les gestes fermés
        h = retirer(h, lambda n: n['tag'] == 'p' and B.classes(n) == ['note17', 'note17--att'], 2, 'mentions des gestes')
    else:
        h = un(h, '<p class="note17">Les formalités se font sur le guichet unique, hors de PILIQI.</p>',
               '<p class="note17" style="margin-top:14px">Les formalités se font sur le guichet unique, hors de PILIQI.</p>',
               'mention du guichet unique')
        if h.count('<input type="checkbox"/>') != 3:
            raise ValueError('cases à cocher')
        h = h.replace('<input type="checkbox"/>', '<input type="checkbox" disabled/>')
        h = un(h, '<input class="champ__saisie" id="dl" type="text" value=""/>',
               '<input class="champ__saisie" id="dl" type="text" value="" disabled/>', 'délai')
    encadre = INFO % ('Lecture seule', 'Le propriétaire du cabinet, sans rôle de juriste ni de signataire, lit le '
                      'juridique de ce dossier sans aucun geste.')
    encadre = encadre.replace('<div class="co info">', '<div class="co info" style="margin-top:16px">')
    if not h.endswith('</div></div></div>'):
        raise ValueError('juridique : fin inattendue %r' % h[-60:])
    # à la fin de .tabp, après la grille
    return h[:-len('</div>')] + encadre + '</div>'


# ---------- bande

def personne(e):
    return e['depart']['compte'].split(' · ')[0]


def qui(e):
    roles = [ROLE_TXT[r] for r in e['roles']]
    p = personne(e)
    if p == 'Claire D.':
        base = 'Claire D., propriétaire du cabinet'
        return base + (', ' + ' et '.join(roles) if roles else ', sans rôle dans ce dossier')
    return '%s, %s' % (p, ' et '.join(roles))


def numero(e):
    return re.search(r'-(\d{4})-', e['page_nouvelle']).group(1)


LIT = {'Paie et DSN': '« Paie et DSN » ne s’ouvre qu’au gestionnaire de paie et au signataire du dossier '
                      '(missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 25 et l. 41).',
       'Juridique': '« Juridique » ne s’ouvre qu’au juriste et au signataire du dossier '
                    '(missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 25 et l. 41).',
       'Conseil et IS': '« Conseil et IS » ne s’ouvre qu’aux rôles qui tiennent la comptabilité du dossier : signataire, '
                        'chef de mission, collaborateur comptable et assistant (missions-du-cabinet.md l. 15 ; '
                        'equipe-du-cabinet.md l. 25 et l. 42).'}
MOT = {'Paie et DSN': 'la paie', 'Juridique': 'le juridique', 'Conseil et IS': 'le conseil'}


def textes(e):
    """(titre de galerie, ce qui se montre, lignes « Ajout », règles)."""
    o, so, n = e['onglet'], e['sorte'], numero(e)
    dos = '%s %s' % (n, e['client'])
    p = personne(e)
    if so == 'refus-role':
        titre = '%s · %s · %s · page refusée' % (o, n, p)
        montre = ('l’onglet « %s » du dossier %s, ouvert par %s : la page dit seulement « Cette page n’est pas ouverte à '
                  'votre compte. », sans rien lire du client' % (o, dos, qui(e)))
        lignes = ['<b>Ajout</b> · « Cette page n’est pas ouverte à votre compte. » : à un rôle qui ne lit pas la mission, '
                  'la page ne dit que cette phrase, sans rien lire du client (missions-du-cabinet.md l. 15 ; '
                  'ecrans.md l. 71).',
                  '<b>Ajout</b> · ' + LIT[o],
                  '<b>Ajout</b> · La ligne « Votre rôle dans ce dossier » (equipe-du-cabinet.md l. 48).']
        regles = 'missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 25, l. 41, l. 42 et l. 48 ; ecrans.md l. 71'
    elif so == 'mission-non-prevue':
        titre = '%s · %s · %s · mission non prévue' % (o, n, p)
        montre = ('l’onglet « %s » du dossier %s, ouvert par %s : la lettre de mission ne prévoit pas %s, rien du client '
                  'ne se lit' % (o, dos, qui(e), MOT[o]))
        lignes = ['<b>Ajout</b> · « La lettre de mission de ce dossier ne prévoit pas %s. » : l’onglet reste pour le '
                  'dire, sans rien lire du client (missions-du-cabinet.md l. 15).' % MOT[o]]
        if e['id'] == 'W26a-26':
            lignes.append('<b>Ajout</b> · la lettre de mission de 0633 ne prévoit pas le juridique (QW26a-1, décision de '
                          'Claude, option recommandée) : les pages qui le supposaient sont corrigées (portefeuille '
                          'juridique R18.4, « À faire » du cabinet) (missions-du-cabinet.md l. 15).')
        if not e['roles']:
            lignes.append('<b>Ajout</b> · Le propriétaire du cabinet sans rôle dans le dossier lit « %s » aux mêmes '
                          'conditions qu’un rôle : mission prévue (missions-du-cabinet.md l. 15 ; '
                          'equipe-du-cabinet.md l. 47).' % o)
        regles = 'missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 47'
    elif so == 'lien-termine':
        titre = '%s · %s · %s · lien terminé' % (o, n, p)
        montre = ('l’onglet « %s » du dossier %s, ouvert par %s : le lien avec le client a pris fin le 30/11/2027, '
                  'rien de ce dossier ne se lit plus ici' % (o, dos, qui(e)))
        lignes = ['<b>Ajout</b> · « Le lien avec Café Rivoli a pris fin le 30/11/2027 : rien de ce dossier ne se lit plus '
                  'ici. » : le dossier est marqué « lien terminé » ; le dossier et ses travaux restent au cabinet ; la '
                  'phrase vaut quelle que soit la mission, la lettre de mission n’est plus en cause (QW26a-2, décision de '
                  'Claude, option recommandée) (isolation-cabinets.md l. 77 ; missions-du-cabinet.md l. 15).']
        regles = 'missions-du-cabinet.md l. 15 ; isolation-cabinets.md l. 77'
    elif so == 'contenu':
        titre = '%s · %s · %s · dossier sans signataire' % (o, n, p)
        montre = ('l’onglet « %s » du dossier %s, ouvert par %s : la paie et la DSN de novembre d’un dossier sans '
                  'signataire, aucune fenêtre ouverte' % (o, dos, qui(e)))
        lignes = ['<b>Ajout</b> · « Ce dossier n’a pas de signataire : rien ne se dépose, ne se note ni ne se remet. » : '
                  'sans signataire valable, rien ne part ni ne se note, et le dossier n’accepte que la collecte des pièces, '
                  'la saisie en brouillard et les questions au client (equipe-du-cabinet.md l. 27, l. 31 et l. 33).',
                  '<b>Ajout</b> · « Paie et DSN » s’ouvre au gestionnaire de paie du dossier (missions-du-cabinet.md l. 15 ; '
                  'equipe-du-cabinet.md l. 41).']
        regles = 'missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 27, l. 31, l. 33 et l. 41'
    elif so == 'apercu' and e['page_nouvelle'].endswith('-decision'):
        titre = '%s · %s · %s · décision en lecture' % (o, n, p)
        montre = ('la décision des associés du 25/06/2027 du dossier %s, ouverte en lecture par %s : le PDF déposé, avec '
                  '« Fermer » seulement' % (dos, qui(e)))
        lignes = ['<b>Ajout</b> · La décision signée, déposée en PDF, se lit sans aucun geste par le propriétaire du cabinet '
                  'sans rôle de juriste ni de signataire (missions-du-cabinet.md l. 15 et l. 34 ; equipe-du-cabinet.md l. 47).']
        regles = 'missions-du-cabinet.md l. 15 et l. 34 ; equipe-du-cabinet.md l. 47'
    elif so == 'apercu':
        titre = '%s · %s · %s · récépissé en lecture' % (o, n, p)
        montre = ('le récépissé du dépôt des comptes 2026 du dossier %s, ouvert en lecture par %s, avec « Fermer » seulement'
                  % (dos, qui(e)))
        lignes = ['<b>Ajout</b> · La formalité faite sur le guichet unique se note avec son récépissé, que le propriétaire du '
                  'cabinet lit sans aucun geste (missions-du-cabinet.md l. 15 et l. 36 ; equipe-du-cabinet.md l. 47).']
        regles = 'missions-du-cabinet.md l. 15 et l. 36 ; equipe-du-cabinet.md l. 47'
    elif o == 'Paie et DSN':
        titre = '%s · %s · %s · totaux et DSN' % (o, n, p)
        montre = ('la paie du dossier %s lue par %s : les totaux de novembre et l’état de la DSN seulement, sans pièce, '
                  'sans ligne d’un salarié et sans geste' % (dos, qui(e)))
        lignes = ['<b>Ajout</b> · « Totaux du mois et état des DSN seulement » : le propriétaire du cabinet sans rôle de '
                  'gestionnaire de paie ni de signataire ne lit de la paie que les totaux du mois et l’état des DSN, '
                  'jamais une pièce ni une ligne d’un salarié (missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 47).',
                  '<b>Ajout</b> · « Ce dossier n’a pas de signataire » : sans signataire valable, rien ne se dépose ni ne '
                  'se note (equipe-du-cabinet.md l. 27 et l. 31).',
                  '<b>Ajout</b> · Effectif, brut, net et charges patronales de novembre, DSN à déposer avant le '
                  '15/12/2027 : les chiffres que la maquette donne au dossier 0702 (missions-du-cabinet.md l. 15 ; '
                  'donnees-fixes-des-images.md l. 140).']
        regles = 'missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 27, l. 31 et l. 47'
    else:
        titre = '%s · %s · %s · lecture seule' % (o, n, p)
        montre = ('le juridique du dossier %s lu par %s : la vie sociale, les associés et les réglages, sans aucun geste'
                  % (dos, qui(e)))
        lignes = ['<b>Ajout</b> · « Lecture seule » : le propriétaire du cabinet sans rôle de juriste ni de signataire '
                  'lit « Juridique » sans aucun geste (missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 47).']
        if 'delai-passe' in e['modele']:
            lignes += ['<b>Ajout</b> · « Ce dossier n’a pas de signataire » : sans signataire valable, rien ne se dépose '
                       'ni ne se note (equipe-du-cabinet.md l. 27 et l. 31).',
                       '<b>Ajout</b> · « Les comptes 2026 ne sont pas approuvés : le délai est passé. », que le '
                       'propriétaire du cabinet lit dans « Juridique », sans geste (missions-du-cabinet.md l. 15 et l. 35).']
        else:
            lignes += ['<b>Ajout</b> · La décision signée et le récépissé s’ouvrent en lecture ; les associés et les '
                       'réglages juridiques se lisent, champs fermés (missions-du-cabinet.md l. 33, l. 34 et l. 36).']
        regles = 'missions-du-cabinet.md l. 15 et l. 33 à l. 36 ; equipe-du-cabinet.md l. 47'
    return titre, montre, lignes, regles


def bande(s, titre, montre, lignes):
    m = re.search(r'(<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?<ul class="annotation__liste">)(.*?)(</ul></aside>)',
                  s, re.S)
    if not m:
        raise ValueError('bande introuvable')
    neuf = ['<b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (missions-du-cabinet.md l. 15).'
            % (titre, montre)] + lignes
    return s[:m.start(2)] + ''.join('<li>%s</li>' % l for l in neuf) + s[m.end(2):]


# ---------- CSS

def classes_de(h):
    return set(c for m in re.findall(r'class="([^"]*)"', h) for c in m.split())


def completer_css(s, contenu, sources):
    """Ajoute avant le dernier </style> de la tête les règles des pages sources (leur tête) qui visent une classe du
    contenu inséré et que la page n'a pas."""
    presentes = {C.norm(r) for r in C.blocs(C.styles(s))}
    utiles = classes_de(contenu)
    ajout = []
    for src in sources:
        tete = lire(EC + src)
        tete = tete[:tete.index('<main')]
        for media, sel, corps in C.blocs(C.styles(tete)):
            cle = C.norm((media, sel, corps))
            if cle in presentes:
                continue
            # toutes les classes d'au moins un des sélecteurs doivent être dans le contenu inséré
            jeux = [set(re.findall(r'\.(-?[_a-zA-Z][\w-]*)', un_sel)) for un_sel in sel.split(',')]
            if not any(j and j <= utiles for j in jeux):
                continue
            presentes.add(cle)
            ajout.append((media, sel, corps))
    if not ajout:
        return s, 0
    texte = ''
    for media, sel, corps in ajout:
        regle = '%s{%s}' % (sel, corps)
        for m in reversed(media):
            regle = '%s{%s}' % (m, regle)
        texte += regle + '\n'
    pos = s.rindex('</style>', 0, s.index('<main'))
    return s[:pos] + '\n' + texte + s[pos:], len(ajout)


# ---------- fenêtres de lecture de la propriétaire sur 0641

def recepisse(fenetre):
    """La fenêtre du récépissé, dans la forme de la fenêtre de lecture de la décision (N18.3), avec les seules données
    de la page de la propriétaire."""
    f = un(fenetre, '<h2 class="fenetre__titre" id="titre-fenetre">Décision des associés du 25/06/2027</h2>',
           '<h2 class="fenetre__titre" id="titre-fenetre">Récépissé du dépôt des comptes 2026</h2>', 'titre')
    f = un(f, 'Approbation des comptes 2026 · déposée par Marc L.', 'Dépôt des comptes 2026 au greffe · noté le 20/07/2027',
           'sous-titre')
    debut = f.index('<article class="w20-papier"')
    fin = f.index('</article>', debut) + len('</article>')
    papier = ('<article class="w20-papier" aria-label="Récépissé du dépôt des comptes 2026"><div class="ent"><div>'
              '<b>SAS Mobile Express</b>SIREN 005 569 900 · capital de 30 000 €</div><div style="text-align:right">'
              '<b>Récépissé de dépôt</b>du 20/07/2027</div></div><h2>Récépissé du dépôt des comptes annuels</h2>'
              '<p><small>Fichier déposé : recepisse-depot-des-comptes-2026.pdf</small></p><h3>Formalité</h3>'
              '<p>Dépôt au greffe des comptes de l’exercice clos le 31/12/2026.</p><table><tbody>'
              '<tr><th>Faite sur</th><td>le guichet unique, hors de PILIQI</td></tr>'
              '<tr><th>Notée le</th><td>20/07/2027</td></tr></tbody></table>'
              '<div class="pied">Récépissé gardé avec la formalité notée dans le dossier.</div></article>')
    return f[:debut] + papier + f[fin:]


def fenetre_de_lecture(e, fond):
    """La page de la propriétaire telle quelle, la fenêtre de lecture de N18.3 par-dessus."""
    modele = lire(EC + e['modele'])
    v = [n for n in noeuds(modele, lambda n: n['tag'] == 'div' and 'pile-m__voile' in B.classes(n))]
    if len(v) != 1:
        raise ValueError('%s : fenêtre du modèle introuvable' % e['id'])
    fenetre = modele[v[0]['start']:v[0]['end']]
    if e['page_nouvelle'].endswith('-recepisse'):
        fenetre = recepisse(fenetre)
    shell = noeuds(fond, lambda n: n['tag'] == 'div' and B.classes(n) == ['shell'])
    if len(shell) != 1:
        raise ValueError('%s : .shell du fond' % e['id'])
    a, z = shell[0]['start'], shell[0]['end']
    nouveau = fond[:a] + '<div class="pile-m"><div class="pile-m__page">' + fond[a:z] + '</div>' + fenetre + '</div>' + fond[z:]
    return nouveau, '<div class="pile-m"><div class="pile-m__page"><div class="shell">' + fenetre


# ---------- ligne du rôle

# lignes du rôle mal reprises de leur cadre (rôle écrit deux fois, ou description vide) : corrigées sur la page nouvelle
CHEF = ('<span>Chef de mission fige les mois, valide les travaux d’inventaire et produit le FEC</span>',
        '<span>fige les mois, valide les travaux d’inventaire et produit le FEC</span>')
COMPTA = ('<span class="role13 role13--compta">Collaboratrice comptable</span><span></span>',
          '<span class="role13 role13--compta">Collaboratrice comptable</span><span>saisit, valide, extourne, lettre et '
          'affecte la banque</span>')
ROLES_CORRIGES = {
    'R18.1-onglets-role-sans-acces-paie-0512-paul-r': CHEF,
    'R18.1-onglets-role-sans-acces-juridique-0512-paul-r': CHEF,
    'R18.1-onglets-role-sans-acces-paie-0633-ines-b': COMPTA,
    'R18.1-onglets-role-sans-acces-juridique-0633-ines-b': COMPTA,
}


def titre_page(s, titre):
    s, k = re.subn(r'<title>.*?</title>', lambda m: '<title>%s</title>' % titre, s, count=1, flags=re.S)
    if k != 1:
        raise ValueError('pas de <title>')
    return s


def construire_ajout(e):
    """Fond de paie sans fenêtre, ou fenêtre de lecture par-dessus la page de la propriétaire."""
    titre, montre, lignes, _ = textes(e)
    fond = lire(EC + e['cadre'])
    if e['sorte'] == 'contenu':
        voiles = noeuds(fond, lambda n: n['tag'] == 'div' and 'voile' in B.classes(n))
        if len(voiles) != 1:
            raise ValueError('%s : %d fenêtres' % (e['id'], len(voiles)))
        nouveau = fond[:voiles[0]['start']] + fond[voiles[0]['end']:]
        nouveau = titre_page(nouveau, '%s · %s · %s · PILIQI' % (e['onglet'], numero(e), personne(e)))
        return bande(nouveau, titre, montre, lignes), 0
    nouveau, contenu = fenetre_de_lecture(e, fond)
    nom = 'Récépissé du dépôt des comptes' if e['page_nouvelle'].endswith('-recepisse') else 'Décision des associés'
    nouveau = titre_page(nouveau, '%s · aperçu · %s · PILIQI' % (nom, personne(e)))
    nouveau = bande(nouveau, titre, montre, lignes)
    return completer_css(nouveau, contenu, [e['modele']])


# ---------- pages

def construire(e):
    if e['sorte'] in ('contenu', 'apercu'):
        return construire_ajout(e)
    cadre = Page(e['cadre'])
    o, so = e['onglet'], e['sorte']
    sources = []
    if so == 'refus-role':
        contenu = contenu_refus(cadre)
        sources = ['images-module-14/R14.2-role-sans-acces.html']
    elif so == 'mission-non-prevue':
        contenu = contenu_mission(e, cadre)
        sources = [e['modele']]
    elif so == 'lien-termine':
        contenu = contenu_lien_termine(cadre)
    elif o == 'Paie et DSN':
        contenu = contenu_paie_proprietaire(e, cadre)
        sources = [e['modele'], 'images-module-18/N18.2-cabinet-dossier-sans-signataire.html']
    else:
        contenu = contenu_juridique_proprietaire(e, cadre)
        sources = [e['modele']]
    s = cadre.src
    nouveau = (s[:cadre.barre['start']] + barre_allumee(cadre, o) + '</div>' + contenu + s[cadre.fin_contenu:])
    # fenêtre ouverte du cadre : retirée avec son voile
    voiles = noeuds(nouveau, lambda n: n['tag'] == 'div' and 'voile' in B.classes(n))
    if len(voiles) != (1 if e.get('cadre_fenetre_a_retirer') else 0):
        raise ValueError('%s : %d fenêtres' % (e['id'], len(voiles)))
    for v in voiles:
        nouveau = nouveau[:v['start']] + nouveau[v['end']:]
    nouveau, k = re.subn(r'<title>.*?</title>',
                         '<title>%s · %s · %s · PILIQI</title>' % (o, numero(e), personne(e)), nouveau, count=1, flags=re.S)
    titre, montre, lignes, _ = textes(e)
    nouveau = bande(nouveau, titre, montre, lignes)
    if e['page_nouvelle'] in ROLES_CORRIGES:
        nouveau = un(nouveau, *ROLES_CORRIGES[e['page_nouvelle']], 'ligne du rôle')
    ajoutees = 0
    if sources:
        nouveau, ajoutees = completer_css(nouveau, contenu, sources)
    return nouveau, ajoutees


def cible_de(chemin):
    m = re.fullmatch(r'images-module-([^/]+)/(.*)\.html', chemin)
    return '%s:%s' % (m.group(1), m.group(2))


FOND_PAIE = '18:R18.1-onglets-paie-0702-sarah-v'
INVENTAIRES = O.inventaires()


def decision_du_cadre(e, libelle):
    """Pour un onglet dont la matrice ne donne qu'un « autre exemple » : la décision que l'inventaire de la maquette
    cliquable donne au même onglet du cadre, gardée seulement si sa page est du même compte, du même dossier, sans
    fenêtre ouverte ni état d'un autre cas ; sinon le geste reste d'affichage."""
    cadre = os.path.basename(e['cadre'])[:-5]
    for nn, els in INVENTAIRES.get(cadre, []):
        for el in els:
            d = el.get('decision') or {}
            if norm(el['libelle']) != libelle or el['zone'] == 'menu' or d.get('action') not in ('page', 'hors'):
                continue
            cible = '%s:%s' % (nn, d['cible']) if d.get('action') == 'page' else d.get('cible_hors')
            if not cible:
                continue
            partie, page = cible.split(':', 1)
            f = EC + 'images-module-%s/%s.html' % (partie, page)
            if not os.path.isfile(f):
                continue
            h = re.sub(r'<aside\b[^>]*\bclass="annotation.*?</aside>', '', lire(f), flags=re.S)
            who = re.search(r'<span class="who-t"><b>(.*?)</b>', h)
            corps = re.sub(r'<style.*?</style>|<[^>]+>', ' ', h[h.find('<main'):])
            dossier = re.search(r'Dossier (\d{4})', corps)
            if (who and who.group(1) == personne(e) and 'class="voile' not in h and dossier and dossier.group(1) == numero(e)
                    and not re.search(r'suspendu|lien-insuffisant|lien-termine', page)):
                return cible
    return 'affichage'


def liens(e):
    """Onglet éteint du cadre, les autres des trois onglets (d'après la matrice) et les lectures gardées."""
    n = e['page_nouvelle']
    if e['sorte'] == 'apercu':
        # la fenêtre n'a que « Fermer » (le bouton et la croix) : retour à la page de la propriétaire
        return [{'page': n, 'libelle': 'Fermer', 'cible': cible_de(e['cadre'])}]
    if e['sorte'] == 'contenu':
        base = '18:R18.1-onglets-role-sans-acces-%s-0702-sarah-v'
        return [{'page': n, 'libelle': 'Juridique', 'cible': base % 'juridique'},
                {'page': n, 'libelle': 'Conseil et IS', 'cible': base % 'conseil'},
                {'page': n, 'libelle': 'Noter le dépôt de la DSN', 'cible': '18:N18.2-cabinet-dossier-sans-signataire'},
                # aucune fenêtre de dépôt n'est dessinée pour 0702 : jamais celle d'un autre dossier
                {'page': n, 'libelle': 'Déposer les pièces de paie', 'cible': 'affichage'}]
    cadre = Page(e['cadre'])
    ancien = norm(cadre.barre['labs'][cadre.barre['on'][0]])
    out = []
    if ancien != e['onglet']:
        cible = cible_de(e['cadre'])
        if e['cadre'].endswith('/N18.2-cabinet-dossier-sans-signataire.html'):
            cible = FOND_PAIE
        out.append({'page': n, 'libelle': ancien, 'cible': cible})
    for t in TROIS:
        if t in (e['onglet'], ancien):
            continue
        c = CELLULE.get((personne(e), tuple(e['roles']), numero(e), t))
        if c:
            out.append({'page': n, 'libelle': t, 'cible': decision_du_cadre(e, t) if c['autre_exemple'] else c['cible']})
    if e['sorte'] == 'proprietaire' and 'comptes-a-approuver' in e['modele']:
        out.append({'page': n, 'libelle': 'Ouvrir la décision', 'cible': '18:%s-decision' % n})
        out.append({'page': n, 'libelle': 'Ouvrir le récépissé', 'cible': '18:%s-recepisse' % n})
    return out


def main():
    ecrites, regles_css = 0, collections.Counter()
    tous_liens, lignes = [], []
    for e in LOT['ecrans']:
        s, k = construire(e)
        regles_css[e['sorte']] += k
        ecrites += ecrire(EC + e['dossier'] + '/' + e['page_nouvelle'] + '.html', s)
        tous_liens += liens(e)
        titre, montre, _, regles = textes(e)
        lignes.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (
            e['id'], e['dossier'], e['page_nouvelle'], titre, e['depart']['compte'],
            'aperçu' if e['sorte'] == 'apercu' else 'menu', montre[0].upper() + montre[1:] + '.', regles))
    json.dump(tous_liens, open(W + '/lots/W26a-liens.json', 'w'), ensure_ascii=False, indent=1)
    nb = collections.Counter(e['sorte'] for e in LOT['ecrans'])
    questions = (
        '\n\n## Décisions de Claude (l’éditeur n’a pas répondu ; options recommandées)\n\n'
        '- QW26a-1 : la lettre de mission de 0633 ne prévoit pas le juridique (décision de Claude, option recommandée). '
        'W26a-26 est gardée et commitée. Les pages qui le supposaient sont corrigées : R18.4 signataire et juriste et leur '
        'copie F26.22 (2777 retirée, IFU passé à 0655, ligne 0633 retirée du tableau), et les 50 « À faire » du cabinet '
        '(ligne « 0633 Programmer l’approbation des comptes 2027 » retirée). L’échéance « 0633 Approbation des comptes '
        '2027 » reste à l’échéancier (production-comptable-du-cabinet.md l. 31). Le rôle de juriste reste nommé sur 0633 ; '
        'la lettre ne prévoyant pas le juridique, l’onglet le dit (décision de Claude, option recommandée).\n'
        '- QW26a-2 : ce qui est dessiné est gardé (décision de Claude, option recommandée). Paie 0731, Juridique 0731 et '
        'Conseil 0731 : lien terminé, la lettre de mission n’est plus en cause. Juridique 0655 : prévu '
        '(R18.3-juridique-associe-unique-dirigeant ; données fixes l. 164). Conseil 0641 : non prévu (données fixes '
        'l. 139), comme 0702 (l. 123). Conseil 0655 : prévu (données fixes l. 110). Paie 0512, Paie et Juridique 0719 : '
        'pas de page ; l’onglet reste sans lien jusqu’à leur dessin.\n')
    lz = ('# Lot W26a : les onglets « Paie et DSN », « Juridique » et « Conseil et IS » du dossier\n\n'
          'Les trois onglets sont dans la barre du dossier de chaque membre. Ce lot dessine les écrans qu’ils ouvrent et '
          'qui n’existaient pas : %d pages de refus au rôle, %d pages « mission non prévue », %d pages lues par le '
          'propriétaire du cabinet et %d page de lien terminé. Trois pages les accompagnent : la paie de 0702 sans '
          'fenêtre ouverte, et la lecture de la décision et du récépissé de 0641 par la propriétaire.\n\n'
          '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |\n'
          '|---|---|---|---|---|---|---|---|\n' % (nb['refus-role'], nb['mission-non-prevue'], nb['proprietaire'],
                                                 nb['lien-termine']))
    ecrire(EC + 'images-module-1d/LISEZMOI-ECH-W26a.md', lz + '\n'.join(lignes) + questions)
    print('pages écrites : %d sur %d ; liens : %d ; règles CSS ajoutées par sorte : %s'
          % (ecrites, len(LOT['ecrans']), len(tous_liens), dict(regles_css)))


if __name__ == '__main__':
    main()
