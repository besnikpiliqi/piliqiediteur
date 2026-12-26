"""Vérification du tour 4 (W26) : toute mention hors bande d'un rachat sans pièce d'identité, d'une pièce manquante du
livre, ou de Lebrun Mobile / dossier 0633 avec le livre de police, sur toutes les pages de en-cours (hors depart-*).
Lecture seule ; résumé sur la sortie standard."""
import glob
import os
import re

from bs4 import BeautifulSoup

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
MOTS = re.compile(r'sans pièce|pièce manquante|pièces manquantes|Pièce manquante|Pièces manquantes|Manquante|à compléter|'
                  r'Compléter la pièce|rachat[s]? à régulariser|rachats? incomplets?', re.I)


def norm(t):
    return re.sub(r'\s+', ' ', t.replace('\u00a0', ' ').replace('\u202f', ' ').replace("'", '’')).strip()


pages = sorted(p for p in glob.glob(EC + 'images-module-*/*.html') if not os.path.basename(p).startswith('depart-'))
n = 0
for p in pages:
    s = open(p, encoding='utf8').read()
    if not re.search(r'Lebrun|0633|2027-1[0-9]{2}|Livre de police|livre de police|rachat', s):
        continue
    b = s.find('<body')
    so = BeautifulSoup(s[b:] if b >= 0 else s, 'lxml')
    for a in so.select('aside.annotation'):
        a.decompose()
    txt = norm(so.get_text(' '))
    lebrun = 'Lebrun' in txt or '0633' in txt
    for m in MOTS.finditer(txt):
        ctx = txt[max(0, m.start() - 110):m.end() + 110]
        if not re.search(r'rachat|livre|pièce d’identité|Pièce d’identité|identité', ctx, re.I):
            continue
        n += 1
        print('%s%s :: %s' % ('[Lebrun/0633] ' if lebrun else '', p[len(EC):], ctx))
print('total', n)
