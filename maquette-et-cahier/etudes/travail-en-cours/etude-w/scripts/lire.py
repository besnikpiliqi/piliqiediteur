"""Outils de lecture de l'étude W : texte de l'écran (hors bande), bande, attributs.
Usage : python3 -I lire.py ecran|bande|attr|titre <page relative à EC> [...]"""
import html as H
import re
import sys

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


def lire(rel):
    return open(EC + rel, encoding='utf-8', errors='replace').read()


def ecran(txt):
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', txt, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ns(H.unescape(t))


def bande(txt):
    m = re.search(r'<ul class="annotation__liste">(.*?)</ul>\s*</aside>', txt, re.S) or re.search(r'<ul class="annotation__liste">(.*)</ul>', txt, re.S)
    if not m:
        return []
    return [ns(H.unescape(re.sub(r'<[^>]+>', '', x))) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(1), re.S)]


def attributs(txt):
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', txt, flags=re.S)
    out = [m.group(1) for m in re.finditer(r'<title>(.*?)</title>', t, flags=re.S)]
    out += [m.group(1) for m in re.finditer(r'\b(?:aria-label|alt|title|value|placeholder|data-tip)="([^"]*)"', t)]
    return ns(H.unescape(' | '.join(out)))


def titre(txt):
    m = re.search(r'<title>(.*?)</title>', txt, re.S)
    return ns(H.unescape(m.group(1))) if m else ''


if __name__ == '__main__':
    mode = sys.argv[1]
    for rel in sys.argv[2:]:
        t = lire(rel)
        print('=====', rel)
        if mode == 'ecran':
            print(ecran(t))
        elif mode == 'bande':
            for i, l in enumerate(bande(t), 1):
                print('%d. %s' % (i, l))
        elif mode == 'attr':
            print(attributs(t))
        elif mode == 'titre':
            print(titre(t))
