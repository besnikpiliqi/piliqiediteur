"""Cherche un texte visible dans les pages de la maquette (hors depart-*, hors bande). Lecture seule.
Usage : python3 -I cherche.py "texte" [dossier...]"""
import os, re, sys, html
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def ecran(t):
    t = re.sub(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t).replace('\u00a0', ' ').replace('\u202f', ' ')).replace("'", '’')
cible = sys.argv[1].replace("'", '’')
dossiers = sys.argv[2:] or sorted(d for d in os.listdir(EC) if d.startswith('images-'))
for d in dossiers:
    for f in sorted(os.listdir(EC + d)):
        if not f.endswith('.html') or f.startswith('depart-') or f == 'index.html':
            continue
        e = ecran(open(EC + d + '/' + f, encoding='utf-8', errors='replace').read())
        n = e.count(cible)
        if n:
            print('%s/%s %d' % (d, f, n))
