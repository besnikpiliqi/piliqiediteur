"""html.py <page rel EC> <texte> [avant] [après] : HTML (svg réduits) autour de chaque occurrence du texte, et nombre d'occurrences dans le HTML brut."""
import re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
p, x = sys.argv[1], sys.argv[2]
a = int(sys.argv[3]) if len(sys.argv) > 3 else 200
b = int(sys.argv[4]) if len(sys.argv) > 4 else 300
brut = open(EC + p, encoding='utf-8').read()
t = re.sub(r'<svg.*?</svg>', '<svg/>', brut, flags=re.S)
i0 = t.find('</aside>')
print('brut:', brut.count(x), 'hors bande:', t[i0:].count(x) if i0 > 0 else t.count(x))
for m in re.finditer(re.escape(x), t):
    if i0 > 0 and m.start() < i0:
        continue
    print('---', m.start())
    print(t[max(0, m.start() - a):m.end() + b])
