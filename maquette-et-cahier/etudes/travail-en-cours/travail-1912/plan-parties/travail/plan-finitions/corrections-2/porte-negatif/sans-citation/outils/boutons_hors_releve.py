"""Écrit donnees/boutons-hors-releve.tsv : les boutons et gestes des pages « hors relevé » de donnees/ecrans-par-partie.tsv
(pages venues après le relevé des écrans, comme les 61 pages du lot W26), lus dans les pages construites de la maquette
cliquable (marque data-essai), avec ce que chacun fait. Le relevé historique/parties/boutons-par-ecran.tsv, écrit par
historique/parties/outils/boutons.py, ne les a pas : il a été écrit avant elles, et cet outil ne le réécrit jamais.

Même lecture et même classement que historique/parties/outils/boutons.py (classe Lecteur, sortes « affiche », « mène à »
et « hors », mêmes précisions), mêmes colonnes ; la partie de l'écran et celle de la cible sont celles du découpage
(donnees/ecrans-par-partie.tsv). Les gestes du menu et de l'en-tête ne s'écrivent pas : ils sont ceux de l'espace, déjà
relevés une fois par espace dans historique/parties/boutons-par-ecran.tsv, et outils/fiche_ecrans.py ne les lit pas.
Une page hors relevé sans page construite (les pages du site public, que la maquette cliquable n'a pas) est dite dans
la ligne de contrôle, à la fin du fichier, et dans la sortie de l'outil.

Entrées, toutes lues seulement :
- donnees/ecrans-par-partie.tsv (outils/appliquer_decoupage.py) ;
- maquette-cliquable/moteur/parties/<NN>/sources.json, inventaire.json et sortie/<page>.html ;
- historique/parties/outils/ecrans.json, pages.json et base_ecrans.py (lien de chaque page construite et de chaque
  copie à son écran, comme boutons.py).

Usage :
  python3 -I outils/boutons_hors_releve.py [--racine DIR]
      écrit <racine>/donnees/boutons-hors-releve.tsv (racine : le plan par défaut) ;
  python3 -I outils/boutons_hors_releve.py --essai-releve FICHIER
      classe de même les pages du relevé et écrit FICHIER (essai : comparer à historique/parties/boutons-par-ecran.tsv),
      sans rien écrire dans le plan.
"""
import collections
import csv
import json
import os
import re
import sys
from html.parser import HTMLParser

R = '/tmp/claude-0/s/776445562285/scratchpad'
P = sys.argv[sys.argv.index('--racine') + 1] if '--racine' in sys.argv else f'{R}/plan-parties'
H = f'{R}/historique/parties'
MOT = f'{R}/maquette-cliquable/moteur/parties'
ESSAI = sys.argv[sys.argv.index('--essai-releve') + 1] if '--essai-releve' in sys.argv else None
# historique/ ne s'écrit jamais : pas de cache de Python à côté de base_ecrans.py
sys.dont_write_bytecode = True
sys.path.insert(0, f'{H}/outils')
import base_ecrans as B  # noqa: E402

VIDES = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
ENTETE = ['écran', 'libellé du bouton', 'sorte', 'cible', 'partie de la cible', 'partie de l’écran', 'zone', 'précision',
          'première page où il paraît']


class Lecteur(HTMLParser):
    """Recopie de la classe Lecteur de historique/parties/outils/boutons.py : chaque élément marqué data-essai, sa zone
    (contenu, fenêtre, menu, en-tête ou note), son lien, son libellé."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile = []
        self.elements = []
        self.capture = None

    def zone(self):
        z = 'contenu'
        for _, zz in self.pile:
            if zz == 'note':
                return 'note'
            if zz == 'fenetre':
                z = 'fenetre'
            elif zz in ('menu', 'entete') and z == 'contenu':
                z = zz
        return z

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cl = (a.get('class') or '').split()
        zz = None
        if tag == 'nav' and 'side' in cl:
            zz = 'menu'
        elif tag == 'header' and 'top' in cl:
            zz = 'entete'
        elif a.get('role') in ('dialog', 'alertdialog'):
            zz = 'fenetre'
        elif tag == 'aside' and 'annotation' in cl:
            zz = 'note'
        elif tag == 'details' and 'essai-notes' in cl:
            zz = 'note'
        if 'data-essai' in a and self.capture is None:
            el = {'marque': a['data-essai'], 'href': a.get('href') or '', 'aria': a.get('aria-label') or '',
                  'title': a.get('title') or '', 'zone': self.zone() if zz is None else zz, 'texte': [], 'balise': tag}
            if tag in VIDES:
                el['texte'].append(a.get('value') or '')
                self.elements.append(el)
            else:
                self.capture = [len(self.pile), el]
        if tag not in VIDES:
            self.pile.append((tag, zz))

    def handle_endtag(self, tag):
        if tag in VIDES:
            return
        for i in range(len(self.pile) - 1, -1, -1):
            if self.pile[i][0] == tag:
                del self.pile[i:]
                break
        if self.capture is not None and len(self.pile) <= self.capture[0]:
            self.elements.append(self.capture[1])
            self.capture = None

    def handle_data(self, data):
        if self.capture is not None:
            self.capture[1]['texte'].append(data)


def libelle(el):
    t = re.sub(r'\s+', ' ', ''.join(el['texte'])).strip()
    return t or el['aria'].strip() or '(sans libellé)'


def norm(t):
    return re.sub(r'\d[\d\s.,/:]*', '#', t).strip().lower()


def classer_geste(el, part, page, l, r, par_moteur, rec):
    """(sorte, cible, partie de la cible, précision) d'un geste, comme historique/parties/outils/boutons.py."""
    m = el['marque']
    cible, pcible, prec = '', '', ''
    if m == 'affichage':
        return 'affiche', '', '', 'geste d’affichage'
    if m in ('lien', 'lien-exemple', 'lien-partie'):
        h = el['href'].split('#')[0]
        if h.startswith('../'):
            tp, tpage = h[3:].split('/', 1)
        else:
            tp, tpage = part, h
        tpage = re.sub(r'\.html$', '', tpage) or page
        t = par_moteur.get((tp, tpage))
        tr = rec.get((tp, tpage)) or {}
        if t is None:
            return 'mène à', '%s:%s' % (tp, tpage), '?', 'page cible hors des écrans comptés'
        cible = '%s · %s' % (t['code'], t['titre'])
        pcible = t['partie']
        if t['chemin'] == l['chemin']:
            return 'affiche', cible, pcible, 'même page'
        if t['code'] == l['code'] and t['partie'] == l['partie']:
            return 'affiche', cible, pcible, 'autre état du même écran (onglet, filtre, fenêtre)'
        if tr.get('a_fenetre') and not r.get('a_fenetre') and t['partie'] == l['partie'] and \
                (tr.get('menu_actif') or []) == (r.get('menu_actif') or []):
            return 'affiche', cible, pcible, 'fenêtre ouverte sur place'
        prec = 'autre exemple du même écran' if m == 'lien-exemple' or 'Autre exemple' in el.get('title', '') else ''
        if el['zone'] == 'fenetre' and r.get('a_fenetre') and not tr.get('a_fenetre') and t['partie'] == l['partie'] and \
                (tr.get('menu_actif') or []) == (r.get('menu_actif') or []):
            return 'affiche', cible, pcible, 'ferme la fenêtre'
        return 'mène à', cible, pcible, prec
    if m == 'hors':
        return 'hors', '', '', 'dessiné dans une autre partie, non relié'
    if m == 'manque':
        return 'hors', '', '', 'écran à dessiner'
    if m == 'sans-effet':
        return 'hors', '', '', 'sans effet (désactivé dans le dessin)'
    return 'hors', '', '', 'marque ' + m


def main():
    lignes = [e for e in csv.DictReader(open(f'{P}/donnees/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t')
              if (e.get('chemin') or '').endswith('.html')]
    par_chemin = {e['chemin']: e for e in lignes}
    pages, rec, src, _ = B.charger()
    _, ratt = B.classer(pages)
    # chaque copie mène à l'écran de son original, comme dans boutons.py
    for orig, cops in ratt.items():
        for c, _sorte in cops:
            if orig in par_chemin:
                par_chemin.setdefault(c, par_chemin[orig])
    # page construite -> ligne d'écran du découpage
    par_moteur = {}
    for chemin, cles in src.items():
        if chemin in par_chemin:
            for cle in cles:
                par_moteur[cle] = par_chemin[chemin]
    moteur_de = {}
    for l in json.load(open(f'{H}/outils/ecrans.json', encoding='utf-8')):
        if l['moteur'] and l['chemin'] in par_chemin:
            part, page = l['moteur'].split(':', 1)
            par_moteur[(part, page)] = par_chemin[l['chemin']]
            moteur_de[l['chemin']] = (part, page)
    for chemin, cles in src.items():
        construites = sorted(c for c in cles if os.path.exists(os.path.join(MOT, c[0], 'sortie', c[1] + '.html')))
        if construites and chemin not in moteur_de:
            moteur_de[chemin] = construites[0]

    if ESSAI:
        choisies = [e for e in lignes if e['etat'] != 'hors relevé' and e['chemin'] in moteur_de]
    else:
        choisies = [e for e in lignes if e['etat'] == 'hors relevé']
    sorties, vus, sans_page = [], set(), []
    premier_titre = {}
    lus = gestes = 0
    for l in choisies:
        if l['partie'].startswith('aucune') or l['partie'] == 'retirée':
            continue
        cle_m = moteur_de.get(l['chemin'])
        f = os.path.join(MOT, cle_m[0], 'sortie', cle_m[1] + '.html') if cle_m else None
        if not f or not os.path.exists(f):
            sans_page.append(l['chemin'])
            continue
        part, page = cle_m
        r = rec.get((part, page)) or {}
        lp = Lecteur()
        lp.feed(open(f, encoding='utf-8').read())
        lus += 1
        for el in lp.elements:
            if el['zone'] in ('note', 'menu', 'entete'):
                continue
            lab = libelle(el)
            sorte, cible, pcible, prec = classer_geste(el, part, page, l, r, par_moteur, rec)
            titre0 = premier_titre.setdefault((l['partie'], l['code']), l['titre'])
            ccode = cible.split(' · ')[0] if sorte == 'mène à' else ''
            gestes += 1
            cle = (l['partie'], l['code'], el['zone'], norm(lab), sorte, pcible, ccode)
            if cle in vus:
                continue
            vus.add(cle)
            sorties.append(['%s · %s' % (l['code'], titre0), lab[:120], sorte, cible, pcible, l['partie'], el['zone'],
                            prec, l['chemin'].split('/', 1)[1]])
    sorties.sort(key=lambda x: (x[5], x[0], {'contenu': 0, 'fenetre': 1}.get(x[6], 2), x[2], x[1]))
    chemin_sortie = ESSAI or f'{P}/donnees/boutons-hors-releve.tsv'
    with open(chemin_sortie, 'w', encoding='utf-8') as f:
        f.write('\t'.join(ENTETE) + '\n')
        for s in sorties:
            f.write('\t'.join(x.replace('\t', ' ') for x in s) + '\n')
        f.write('# contrôle\tpages %s : %d\tpages construites lues = %d\tlignes (gestes distincts par écran, hors menu '
                'et en-tête) = %d\tgestes de contenu et de fenêtre lus = %d\tsans page construite = %d%s\n'
                % ('du relevé' if ESSAI else 'hors relevé', len(choisies), lus, len(sorties), gestes, len(sans_page),
                   (' : ' + ', '.join(sans_page)) if sans_page else ''))
    print(f'{len(choisies)} page(s) {"du relevé" if ESSAI else "hors relevé"}, {lus} page(s) construite(s) lue(s), '
          f'{len(sorties)} ligne(s), {len(sans_page)} sans page construite → {chemin_sortie}')
    for c in sans_page:
        print(f'  sans page construite : {c}')


if __name__ == '__main__':
    main()
