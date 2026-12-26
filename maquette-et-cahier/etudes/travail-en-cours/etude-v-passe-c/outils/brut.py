"""Extrait brut (texte exact) du style d'une page autour d'un motif (lecture seule) : python3 -I brut.py <page> <motif> [n]"""
import re, subprocess, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
t = subprocess.run(['git', '-C', R + 'maquette', 'show', '9d3c173b:maquette-et-cahier/en-cours/' + sys.argv[1]], capture_output=True, text=True).stdout
t = re.sub(r'url\(data:[^)]*\)', 'url(data:…)', t)
n = int(sys.argv[3]) if len(sys.argv) > 3 else 160
for m in list(re.finditer(sys.argv[2], t))[:6]:
    print(repr(t[max(0, m.start() - n):m.end() + n]))
    print('--')
