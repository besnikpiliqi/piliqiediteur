"""Texte visible d'une page (hors bande), et sa bande. Lecture seule.
Usage : python3 -I voir.py <page relative à EC> [texte à centrer] [largeur]"""
import re, sys, html
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
t = open(EC + sys.argv[1], encoding='utf-8', errors='replace').read()
m = re.search(r'<title>(.*?)</title>', t, re.S)
print('TITLE:', m.group(1) if m else None)
b = re.search(r'<ul class="annotation__liste">(.*?)</ul>', t, re.S)
e = re.sub(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
e = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', e, flags=re.S)
e = re.sub(r'<[^>]+>', ' ', e)
e = re.sub(r'\s+', ' ', html.unescape(e))
if len(sys.argv) > 2:
    w = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    for mm in re.finditer(re.escape(sys.argv[2]), e):
        print('...', e[max(0, mm.start() - w):mm.end() + w], '...\n')
else:
    print(e)
if b and '--bande' in sys.argv or (b and len(sys.argv) <= 2):
    print('\nBANDE:')
    for li in re.findall(r'<li>(.*?)</li>', b.group(1), re.S):
        print(' -', re.sub(r'<[^>]+>', '', li)[:400])
