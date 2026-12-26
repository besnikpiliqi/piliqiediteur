"""Lecture des deux maquettes cliquables d'essai (« haut » et « moyen ») de la partie 23 : classe de chaque bouton.
Reprend la logique de comparaison/comparer.py (classification par href, titre et classe)."""
import collections
import html.parser
import os
import re

ESSAIS = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable'


def norm(s):
    return re.sub(r'\s+', ' ', s or '').strip()


class P(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile, self.items, self.saut = [], [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script', 'style'):
            self.saut += 1
        if tag in ('a', 'button'):
            self.pile.append({'href': a.get('href'), 'title': a.get('title') or '', 'disabled': 'disabled' in a or a.get('aria-disabled') == 'true',
                              'cls': a.get('class') or '', 'aria': a.get('aria-label') or '', 'texte': ''})

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.saut = max(0, self.saut - 1)
        if tag in ('a', 'button') and self.pile:
            e = self.pile.pop()
            e['texte'] = norm(e['texte']) or norm(e['aria']) or norm(e['title'])
            if self.pile:
                par = self.pile[-1]
                if not par['href'] and e['href']:
                    par['href'] = e['href']
                par['title'] = par['title'] or e['title']
                par['cls'] = (par['cls'] + ' ' + e['cls']).strip()
                par['disabled'] = par['disabled'] or e['disabled']
            else:
                self.items.append(e)

    def handle_data(self, d):
        if self.saut:
            return
        for e in self.pile:
            e['texte'] += ' ' + d


def classe(e, noms):
    h = e['href'] or ''
    t = (e['title'] + ' ' + e['cls']).lower()
    if h and not h.startswith('#') and not h.startswith('javascript'):
        b = os.path.basename(h.split('#')[0].split('?')[0])
        if b.endswith('.html'):
            if b == 'index.html':
                return 'index'
            return ('lien:' + b[:-5]) if b[:-5] in noms else 'lien-hors-dossier:' + b[:-5]
    if 'hors' in t:
        return 'hors'
    if 'dessiner' in t:
        return 'a-dessiner'
    if e['disabled'] or 'désactiv' in t:
        return 'desactive'
    return 'sans-lien'


def lire(dos):
    """{page: {(libellé, occurrence): classe}}"""
    pages = {}
    for f in sorted(os.listdir(dos)):
        if f.endswith('.html') and f != 'index.html':
            p = P()
            p.feed(open(os.path.join(dos, f), encoding='utf-8').read())
            pages[f[:-5]] = p.items
    noms = set(pages)
    res = {}
    for k, items in pages.items():
        vus = collections.Counter()
        d = {}
        for e in items:
            if not e['texte'] or 'Notes du dessin' in e['texte'] or e['texte'].startswith('←') or e['texte'].startswith('↩'):
                continue
            vus[e['texte']] += 1
            d[(e['texte'], vus[e['texte']])] = classe(e, noms)
        res[k] = d
    return res
