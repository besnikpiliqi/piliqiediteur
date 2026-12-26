"""Aide : pour une page de la partie 15, liste chaque élément avec le texte de sa ligne (lecture seule)."""
import sys, os, re
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import commun as C
from bs4 import BeautifulSoup

def src(n):
    a = os.path.join(C.BASE, 'images-module-1d', 'images-module-15-%s.html' % n)
    return a if os.path.exists(a) else os.path.join(C.BASE, 'images-module-15', n + '.html')

def contexte(n, zones=('contenu', 'fenetre')):
    soup = BeautifulSoup(C.corps_seul(open(src(n), encoding='utf-8').read()), 'html.parser')
    els = C.extraire(soup)
    out = []
    for d in els:
        if d['zone'] not in zones:
            continue
        el = d['el']; lib = d['libelle']
        p = el; ctx = ''
        for _ in range(7):
            p = p.parent
            if p is None or p.name in ('main', 'body'):
                break
            t = C.norm(p.get_text(' '))
            if len(t) > len(lib) + 12:
                ctx = t
                break
        out.append((d['index'], d['zone'], lib, ctx[:230]))
    return out

if __name__ == '__main__':
    for n in sys.argv[1:]:
        print('==', n)
        for i, z, l, c in contexte(n):
            print(i, z[:1], '«%s»' % l[:40], '::', c)
