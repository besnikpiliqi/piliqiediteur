"""Écrit boutons-par-ecran.tsv : les boutons et gestes de chaque écran, lus dans les pages construites
de la maquette cliquable (marque data-essai), avec ce que chacun fait."""
import json, os, re, sys, collections
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_ecrans as B

ICI = os.path.dirname(os.path.abspath(__file__))
MOT = B.MOT
SORTIE = os.path.join(os.path.dirname(ICI), 'boutons-par-ecran.tsv')
VIDES = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}


class Lecteur(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile = []          # (balise, zone propre ou None)
        self.elements = []
        self.capture = None     # [profondeur, dict]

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
            el = {'marque': a['data-essai'], 'href': a.get('href') or '', 'aria': a.get('aria-label') or '', 'title': a.get('title') or '',
                  'zone': self.zone() if zz is None else zz, 'texte': [], 'balise': tag}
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


def main():
    lignes = json.load(open(os.path.join(ICI, 'ecrans.json'), encoding='utf-8'))
    pages, rec, src, retirees = B.charger()
    ecrans, ratt = B.classer(pages)
    par_chemin = {l['chemin']: l for l in lignes}
    for orig, cops in ratt.items():
        for c, _ in cops:
            if orig in par_chemin:
                par_chemin.setdefault(c, par_chemin[orig])
    # page du moteur -> ligne d'écran
    par_moteur = {}
    for chemin, l in src.items():
        for cle in l:
            if chemin in par_chemin:
                par_moteur[cle] = par_chemin[chemin]
    for l in lignes:
        if l['moteur']:
            part, page = l['moteur'].split(':', 1)
            par_moteur[(part, page)] = l
    sorties = []
    vus = set()
    premier_titre = {}
    stats = collections.defaultdict(collections.Counter)
    lus = 0
    for l in lignes:
        if not l['moteur'] or l['partie'].startswith('aucune'):
            continue
        part, page = l['moteur'].split(':', 1)
        f = os.path.join(MOT, part, 'sortie', page + '.html')
        if not os.path.exists(f):
            stats[l['partie']]['page construite absente'] += 1
            continue
        r = rec.get((part, page)) or {}
        lp = Lecteur()
        lp.feed(open(f, encoding='utf-8').read())
        lus += 1
        espace = (r.get('sp') or '?')
        for el in lp.elements:
            if el['zone'] == 'note':
                continue
            lab = libelle(el)
            m = el['marque']
            cible, pcible, prec = '', '', ''
            if m == 'affichage':
                sorte, prec = 'affiche', 'geste d’affichage'
            elif m in ('lien', 'lien-exemple', 'lien-partie'):
                h = el['href'].split('#')[0]
                if h.startswith('../'):
                    tp, tpage = h[3:].split('/', 1)
                else:
                    tp, tpage = part, h
                tpage = re.sub(r'\.html$', '', tpage) or page
                t = par_moteur.get((tp, tpage))
                tr = rec.get((tp, tpage)) or {}
                if t is None:
                    sorte, cible, pcible, prec = 'mène à', '%s:%s' % (tp, tpage), '?', 'page cible hors des écrans comptés'
                else:
                    cible = '%s · %s' % (t['code'], t['titre'])
                    pcible = t['partie']
                    if t['chemin'] == l['chemin']:
                        sorte, prec = 'affiche', 'même page'
                    elif t['code'] == l['code'] and t['partie'] == l['partie']:
                        sorte, prec = 'affiche', 'autre état du même écran (onglet, filtre, fenêtre)'
                    elif tr.get('a_fenetre') and not r.get('a_fenetre') and t['partie'] == l['partie'] and \
                            (tr.get('menu_actif') or []) == (r.get('menu_actif') or []):
                        sorte, prec = 'affiche', 'fenêtre ouverte sur place'
                    else:
                        sorte = 'mène à'
                        prec = 'autre exemple du même écran' if m == 'lien-exemple' or 'Autre exemple' in el.get('title', '') else ''
                        if el['zone'] == 'fenetre' and r.get('a_fenetre') and not tr.get('a_fenetre') and t['partie'] == l['partie'] and \
                                (tr.get('menu_actif') or []) == (r.get('menu_actif') or []):
                            sorte, prec = 'affiche', 'ferme la fenêtre'
            elif m == 'hors':
                sorte, prec = 'hors', 'dessiné dans une autre partie, non relié'
            elif m == 'manque':
                sorte, prec = 'hors', 'écran à dessiner'
            elif m == 'sans-effet':
                sorte, prec = 'hors', 'sans effet (désactivé dans le dessin)'
            else:
                sorte, prec = 'hors', 'marque ' + m
            if el['zone'] in ('menu', 'entete'):
                ecran = '(%s de l’espace %s)' % ('menu' if el['zone'] == 'menu' else 'en-tête', espace)
                partie = '(cadre %s)' % espace
                cle = (partie, el['zone'], norm(lab), sorte, pcible)
            else:
                titre0 = premier_titre.setdefault((l['partie'], l['code']), l['titre'])
                ecran = '%s · %s' % (l['code'], titre0)
                partie = l['partie']
                ccode = cible.split(' · ')[0] if sorte == 'mène à' else ''
                cle = (partie, l['code'], el['zone'], norm(lab), sorte, pcible, ccode)
                stats[partie]['boutons'] += 1
                if sorte == 'mène à' and pcible not in (partie, '?'):
                    stats[partie]['vers une autre partie'] += 1
                if sorte == 'affiche':
                    stats[partie]['affiche'] += 1
                if sorte == 'mène à':
                    stats[partie]['mène à'] += 1
                if sorte == 'hors':
                    stats[partie]['hors'] += 1
            if cle in vus:
                continue
            vus.add(cle)
            sorties.append([ecran, lab[:120], sorte, cible, pcible, partie, el['zone'], prec, l['chemin'].split('/', 1)[1]])
    sorties.sort(key=lambda x: (x[5].startswith('('), x[5], x[0], {'contenu': 0, 'fenetre': 1, 'entete': 2, 'menu': 3}.get(x[6], 4), x[2], x[1]))
    with open(SORTIE, 'w', encoding='utf-8') as f:
        f.write('écran\tlibellé du bouton\tsorte\tcible\tpartie de la cible\tpartie de l’écran\tzone\tprécision\tpremière page où il paraît\n')
        for s in sorties:
            f.write('\t'.join(x.replace('\t', ' ') for x in s) + '\n')
        tot = sum(v['boutons'] for v in stats.values())
        f.write('# contrôle\tpages construites lues = %d\tlignes (gestes distincts par écran ; menu et en-tête une fois par espace) = %d\tgestes de contenu et de fenêtre lus = %d\n' % (lus, len(sorties), tot))
    json.dump({k: dict(v) for k, v in stats.items()}, open(os.path.join(ICI, 'boutons-stats.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('pages lues', lus, 'lignes', len(sorties))


if __name__ == '__main__':
    main()
