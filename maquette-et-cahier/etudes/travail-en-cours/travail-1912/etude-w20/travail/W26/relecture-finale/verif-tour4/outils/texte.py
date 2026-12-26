"""Texte d'une page de en-cours : en-tête, menu, corps (hors bande) et bande, séparés. Lecture seule."""
import re
import sys
from bs4 import BeautifulSoup


def norm(t):
    return re.sub(r'\s+', ' ', t.replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


def texte(chemin, source=None):
    s = source if source is not None else open(chemin, encoding='utf8').read()
    b = s.find('<body')
    so = BeautifulSoup(s[b:] if b >= 0 else s, 'lxml')
    bande = ' || '.join(norm(a.get_text(' ')) for a in so.select('aside.annotation'))
    for a in so.select('aside.annotation'):
        a.decompose()
    tete = ' | '.join(norm(x.get_text(' ')) for x in so.select('header.top'))
    menu = ' | '.join(norm(x.get_text(' | ')) for x in so.select('nav.side'))
    for x in so.select('header.top, nav.side'):
        x.decompose()
    return tete, menu, norm(so.get_text(' ')), bande


if __name__ == '__main__':
    t, m, c, b = texte(sys.argv[1])
    quoi = sys.argv[2] if len(sys.argv) > 2 else 'tmcb'
    if 't' in quoi:
        print('EN-TÊTE :', t)
    if 'm' in quoi:
        print('MENU :', m)
    if 'c' in quoi:
        print('CORPS :', c)
    if 'b' in quoi:
        print('BANDE :', b)
