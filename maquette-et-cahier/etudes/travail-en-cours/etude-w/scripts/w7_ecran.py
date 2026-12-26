"""Texte à l'écran (sans bande, sans script ni style) d'une ou plusieurs pages de EC, au commit 150ac2d5 (git show).
Usage : python3 -I w7_ecran.py [--bande] <page> [<page>...]   (chemins relatifs à maquette-et-cahier/en-cours/)
"""
import html as H
import re
import subprocess
import sys

MAQ = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
PREF = 'maquette-et-cahier/en-cours/'
BASE = '150ac2d5'


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u202f', ' ').replace('\u00a0', ' ')).strip()


def lire(rel):
    r = subprocess.run(['git', '-C', MAQ, 'show', BASE + ':' + PREF + rel], capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None


def sans_bande(t):
    return re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)


def ecran(t):
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', sans_bande(t), flags=re.S)
    return ns(H.unescape(re.sub(r'<[^>]+>', ' ', t)))


def bande(t):
    m = re.search(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>(.*?)</aside>', t, flags=re.S)
    if not m:
        return []
    return [ns(H.unescape(re.sub(r'<[^>]+>', '', li))) for li in re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(1), flags=re.S)]


if __name__ == '__main__':
    avec_bande = '--bande' in sys.argv
    for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
        t = lire(p)
        print('=====', p, '(absente)' if t is None else '')
        if t is None:
            continue
        print(ecran(t))
        if avec_bande:
            for i, l in enumerate(bande(t), 1):
                print('  B%d %s' % (i, l))
