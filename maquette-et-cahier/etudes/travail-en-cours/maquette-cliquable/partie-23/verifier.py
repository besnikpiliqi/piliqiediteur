"""Vérifie la maquette cliquable de la partie 23.

Lancer :  python3 -I verifier.py   (depuis n'importe où ; le dossier vérifié est celui de ce fichier)

Contrôles :
 1. chaque href / src / url() local pointe un fichier existant du dossier ;
 2. aucune adresse extérieure (http, https, //) ni formulaire, ni gestionnaire onclick/onsubmit ;
 3. chaque page est atteignable depuis index.html ;
 4. chaque <a> / <button> de la page (menu, en-tête, contenu, fenêtres), hors notes du dessin et lien de retour, est classé (lien, hors, manque, affichage),
    et aucun href="#" nu ne reste ;
 5. information : pages atteignables depuis « Commencer » par les seuls liens des pages, et orphelines.
"""
import os
import re
import sys
from html.parser import HTMLParser

ICI = os.path.dirname(os.path.abspath(__file__))
VOID = {'meta', 'link', 'br', 'hr', 'img', 'input', 'area', 'base', 'col', 'embed', 'source', 'track', 'wbr'}
CLASSES = {'lien', 'hors', 'manque', 'affichage'}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.hrefs = []        # (balise, valeur)
        self.srcs = []
        self.urls = []
        self.bad = []          # problèmes de principe
        self.nonclasses = []   # éléments cliquables sans classe
        self.in_style = False
        self.in_script = False
        self.script_txt = []
        self.title = ''
        self.index = False
        self.in_title = False
        self.n_click = 0
        self.counts = {k: 0 for k in CLASSES}

    def zone(self):
        z = None
        for tag, at in self.stack:
            c = (at.get('class') or '').split()
            if tag == 'aside' and 'annotation' in c:
                return 'note'
            if tag == 'details' and at.get('id') == 'essai-notes':
                return 'note'
            if tag == 'nav' and 'side' in c:
                z = 'side'
            elif tag == 'header' and 'top' in c:
                z = 'top'
            elif tag == 'main' and z is None:
                z = 'main'
            elif tag == 'body' and z is None:
                z = 'reste'   # fenêtres, pied de page, e-mails : hors <main>, mais classés aussi
        return z

    def handle_starttag(self, tag, attrs):
        at = dict(attrs)
        if tag in VOID:
            self._visit(tag, at)
            return
        self._visit(tag, at)
        self.stack.append((tag, at))
        if tag == 'style':
            self.in_style = True
        if tag == 'script':
            self.in_script = True
        if tag == 'title':
            self.in_title = True

    def handle_startendtag(self, tag, attrs):
        self._visit(tag, dict(attrs))

    def _visit(self, tag, at):
        for k in at:
            if k.startswith('on'):
                self.bad.append('attribut %s sur <%s>' % (k, tag))
        if tag in ('form', 'iframe', 'object', 'embed'):
            self.bad.append('balise <%s>' % tag)
        if tag == 'script' and at.get('src'):
            self.bad.append('script externe')
        if tag == 'link' and at.get('href') and 'stylesheet' in (at.get('rel') or ''):
            self.bad.append('feuille de style externe')
        if 'href' in at and tag in ('a', 'link', 'area'):
            self.hrefs.append((tag, at['href']))
        if 'src' in at:
            self.srcs.append(at['src'])
        if 'style' in at:
            self.urls += re.findall(r'url\(\s*[\'"]?([^\'")]+)', at['style'])
        if tag in ('a', 'button') and self.zone() in ('side', 'top', 'main', 'reste') and 'essai-retour' not in (at.get('class') or '') and not self.index:
            self.n_click += 1
            e = at.get('data-essai')
            if e not in CLASSES:
                self.nonclasses.append((tag, at.get('href'), (at.get('class') or '')[:40]))
            else:
                self.counts[e] += 1
            if tag == 'a' and at.get('href') in ('#', '', None):
                self.nonclasses.append(('href nu', at.get('href'), (at.get('class') or '')[:40]))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break
        if tag == 'style':
            self.in_style = False
        if tag == 'script':
            self.in_script = False
        if tag == 'title':
            self.in_title = False

    def handle_data(self, data):
        if self.in_style:
            self.urls += re.findall(r'url\(\s*[\'"]?([^\'")]+)', data)
        if self.in_script:
            self.script_txt.append(data)
        if self.in_title:
            self.title += data


def locale(v):
    v = v.strip()
    if not v or v.startswith('#') or v.startswith('data:') or v.startswith('mailto:'):
        return None
    return v


def main():
    pages = sorted(f for f in os.listdir(ICI) if f.endswith('.html'))
    erreurs = []
    infos = {}
    graphe = {}
    tot_cl = {k: 0 for k in CLASSES}
    n_click = 0
    for f in pages:
        p = P()
        p.index = (f == 'index.html')
        p.feed(open(os.path.join(ICI, f), encoding='utf8').read())
        infos[f] = p
        cibles = set()
        for tag, v in p.hrefs:
            if re.match(r'^(https?:)?//', v.strip()):
                erreurs.append('%s : adresse extérieure %s' % (f, v[:80]))
                continue
            l = locale(v)
            if l is None:
                continue
            base = re.split(r'[?#]', l)[0]
            if not os.path.isfile(os.path.join(ICI, base)):
                erreurs.append('%s : href introuvable %s' % (f, v))
            else:
                cibles.add(base)
        for v in p.srcs + p.urls:
            if re.match(r'^(https?:)?//', v.strip()):
                erreurs.append('%s : ressource extérieure %s' % (f, v[:80]))
                continue
            l = locale(v)
            if l is None:
                continue
            if not os.path.isfile(os.path.join(ICI, re.split(r'[?#]', l)[0])):
                erreurs.append('%s : src/url() introuvable %s' % (f, v[:80]))
        for b in p.bad:
            erreurs.append('%s : %s' % (f, b))
        scripts = ''.join(p.script_txt)
        if re.search(r'fetch|XMLHttpRequest|WebSocket|localStorage|indexedDB|sendBeacon|location\.|eval\(', scripts):
            erreurs.append('%s : script suspect' % f)
        for nc in p.nonclasses:
            erreurs.append('%s : élément cliquable non classé %s' % (f, nc))
        n_click += p.n_click
        for k in CLASSES:
            tot_cl[k] += p.counts[k]
        graphe[f] = cibles
    # accessibilité depuis index.html
    def atteint(depart):
        vus, pile = set(), [depart]
        while pile:
            x = pile.pop()
            if x in vus or x not in graphe:
                continue
            vus.add(x)
            pile.extend(c for c in graphe[x] if c != 'index.html')
        return vus
    depuis_index = set()
    pile = ['index.html']
    while pile:
        x = pile.pop()
        if x in depuis_index or x not in graphe:
            continue
        depuis_index.add(x)
        pile.extend(graphe[x])
    non_atteintes = [f for f in pages if f not in depuis_index]
    for f in non_atteintes:
        erreurs.append('%s : non atteignable depuis index.html' % f)
    # « Commencer »
    commencer = None
    for tag, v in infos['index.html'].hrefs:
        pass
    m = re.search(r'<a class="go" href="([^"]+)">Commencer</a>', open(os.path.join(ICI, 'index.html'), encoding='utf8').read())
    if m:
        commencer = m.group(1)
    else:
        erreurs.append('index.html : lien « Commencer » absent')
    depuis_commencer = atteint(commencer) if commencer else set()  # le lien de retour vers index.html n'est pas suivi
    orphelines = [f for f in pages if f not in depuis_commencer and f != 'index.html']
    # pages liées depuis l'index uniquement
    print('pages html (index compris) :', len(pages))
    print('éléments cliquables classés :', n_click, '=', ' + '.join('%d %s' % (tot_cl[k], k) for k in sorted(CLASSES)))
    print('atteignables depuis index.html :', len(depuis_index), '/', len(pages))
    print('atteignables depuis « Commencer » (%s) par les seuls liens des pages : %d / %d' % (commencer, len(depuis_commencer & set(pages)), len(pages) - 1))
    print('pages que seul l\'index mène à (information) :', len(orphelines))
    for f in orphelines:
        print('   -', f)
    if erreurs:
        print('\nERREURS (%d) :' % len(erreurs))
        for e in erreurs[:200]:
            print('  ', e)
        return 1
    print('\nRÉSULTAT : OK — tous les href/src/url() locaux existent, aucune adresse extérieure, aucune page hors de l\'index, tous les éléments cliquables sont classés.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
