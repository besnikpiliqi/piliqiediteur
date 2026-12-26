"""Essai des liens placés dans le voile d'une fenêtre (vérification du tour 3 du lot W26, « liens dans le voile ») : liste
des liens « a[href] » vers une page (hors « # », http, mailto, tel) dont le premier ancêtre marqué « affichage » ou
« sans-effet » est le voile d'une fenêtre (.voile, .ov, .pile-m__voile, .modal-fige, [data-a=mclose-bg],
[data-a=m1fermerfenetre-fond]), hors des éléments « hors », « manque » et « à décider ». Pour chaque lien : partie, rang de
la page dans la partie, nom de la page, rang du lien parmi ces liens de la page (ordre du document), libellé, href, et la
destination attendue (partie:page, ou null si la page visée n'est pas dans la maquette). Lecture seule de publie-tout.

  python3 -I essai-liens-voile-liste.py <publie-tout> <sortie.json>
"""
import base64
import gzip
import json
import re
import sys

from bs4 import BeautifulSoup

PT = sys.argv[1].rstrip('/') + '/'
SEL = '.voile, .ov, .pile-m__voile, .modal-fige, [data-a="mclose-bg"], [data-a="m1fermerfenetre-fond"]'
HREF = re.compile(r'^(?:\.\./([^/]+)/)?([^/#?]+)\.html$')
man = json.load(open(PT + 'manifeste.json', encoding='utf-8'))
idx = {nn: {p[0]: i for i, p in enumerate(v['pages'])} for nn, v in man['parties'].items()}
out = []
for nn, p in man['parties'].items():
    d = json.load(open(PT + p['fichier'], encoding='utf-8'))
    pages = json.loads(gzip.decompress(base64.b64decode(d['z'])))
    for i, h in enumerate(pages):
        if not isinstance(h, str) or 'data-essai="affichage"' not in h:
            continue
        so = BeautifulSoup(h, 'lxml')
        voiles = {id(x) for x in so.select(SEL)}
        k = 0
        for a in so.select('a[href]'):
            href = a.get('href')
            if href.startswith(('#', 'http', 'mailto', 'tel')):
                continue
            if a.get('data-essai') in ('hors', 'manque', 'a-decider') or \
                    a.find_parent(attrs={'data-essai': ['hors', 'manque', 'a-decider']}):
                continue
            g = a if a.get('data-essai') in ('affichage', 'sans-effet') else \
                a.find_parent(attrs={'data-essai': ['affichage', 'sans-effet']})
            if g is None or g is a or g.get('data-essai') != 'affichage' or id(g) not in voiles:
                continue
            m = HREF.match(href)
            cible = None
            if m:
                cn, cp = m.group(1) or nn, m.group(2)
                if cn in idx and cp in idx[cn]:
                    cible = '%s:%s' % (cn, cp)
            out.append([nn, i, p['pages'][i][0], k, ' '.join(a.get_text(' ').split())[:60], href, cible])
            k += 1
json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
pages_ = {(x[0], x[1]) for x in out}
print('liens dans un voile « affichage » :', len(out), 'sur', len(pages_), 'pages ;',
      sum(1 for x in out if x[6] is None), 'vers une page absente de la maquette')
