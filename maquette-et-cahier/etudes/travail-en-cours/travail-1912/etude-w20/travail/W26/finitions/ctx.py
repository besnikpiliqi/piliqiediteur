"""Contexte HTML (sans svg) autour d'un motif : python3 -I ctx.py <chemin sous EC> <motif regex> [avant] [après] [max]"""
import re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
f, motif = sys.argv[1], sys.argv[2]
av = int(sys.argv[3]) if len(sys.argv) > 3 else 300
ap = int(sys.argv[4]) if len(sys.argv) > 4 else 300
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 10
s = open(EC + f, encoding='utf-8').read()
b0 = s.find('<body')
for k, m in enumerate(re.finditer(motif, s)):
    if k >= mx:
        break
    a, z = max(m.start() - av, 0), min(m.end() + ap, len(s))
    t = s[a:z]
    t = re.sub(r'<svg\b.*?</svg>', '<svg/>', t, flags=re.S)
    print('--- @%d %s' % (m.start(), '(tête)' if m.start() < b0 else ''))
    print(t)
