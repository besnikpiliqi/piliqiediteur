"""Texte visible d'une page (sans la bande, ni script, ni style) : python3 -I txt.py <chemin sous EC> [début] [longueur]"""
import re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
f = sys.argv[1]
s = open(EC + f, encoding='utf-8').read()
b = s[s.find('<body'):]
b = re.sub(r'<aside class="annotation".*?</aside>', '', b, flags=re.S)
b = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', b, flags=re.S)
t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b))
import html
t = html.unescape(t)
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
n = int(sys.argv[3]) if len(sys.argv) > 3 else 2500
print(t[a:a + n])
