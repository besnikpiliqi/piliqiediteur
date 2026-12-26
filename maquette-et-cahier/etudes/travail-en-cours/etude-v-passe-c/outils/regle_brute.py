"""Texte brut exact des règles d'une page (commit 9d3c173b) dont le sélecteur est exactement donné : python3 -I regle_brute.py <page> <sélecteur>…"""
import re, subprocess, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
t = subprocess.run(['git', '-C', R + 'maquette', 'show', '9d3c173b:maquette-et-cahier/en-cours/' + sys.argv[1]], capture_output=True, text=True).stdout
for sel in sys.argv[2:]:
    rx = re.compile(r'(?<=[{}/])(\s*)(' + re.escape(sel) + r')\{([^{}]*)\}')
    ms = list(rx.finditer(t))
    print('%-45s %d × %s' % (sel, len(ms), ' ‖ '.join(repr(m.group(0).strip()) for m in ms)[:700]))
