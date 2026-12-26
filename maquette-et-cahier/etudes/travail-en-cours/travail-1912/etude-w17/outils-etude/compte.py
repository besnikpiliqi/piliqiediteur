"""compte.py <page rel EC> <texte>… : occurrences de chaque texte dans le texte visible hors bande (espaces réduits, ’ et ' confondus)."""
import re, sys, html
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
t = open(EC + sys.argv[1], encoding='utf-8').read()
t = re.sub(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
t = re.sub(r'<(script|style|svg|title|head)\b.*?</\1>', ' ', t, flags=re.S)
t = re.sub(r'<[^>]+>', ' ', t)
t = html.unescape(t).replace('\u00a0', ' ').replace('\u202f', ' ').replace("'", '’')
t = re.sub(r'\s+', ' ', t)
for x in sys.argv[2:]:
    y = re.sub(r'\s+', ' ', x.replace("'", '’').replace('\u00a0', ' ').replace('\u202f', ' '))
    print(t.count(y), '·', x)
