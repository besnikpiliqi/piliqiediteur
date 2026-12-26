"""Affiche le texte de la bande (aside.annotation) d'une page, une ligne par <li> ou <p>."""
import re, sys, html
h = open(sys.argv[1], encoding='utf8').read()
for a in re.findall(r'<aside\b[^>]*class="annotation".*?</aside>', h, re.S):
    for b in re.split(r'</li>|</p>|<br\s*/?>', a):
        t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b))).strip()
        if t: print('-', t)
