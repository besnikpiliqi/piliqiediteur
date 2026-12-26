# usage : python3 -I chercher.py URL motif [largeur] : affiche les extraits autour du motif
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lire import lire
code, modif, texte = lire(sys.argv[1])
print('##', code, '| dateModified:', modif, '|', len(texte), 'car.')
t = re.sub(r'\s+', ' ', texte)
w = int(sys.argv[3]) if len(sys.argv) > 3 else 250
fin = 0
n = 0
for m in re.finditer(sys.argv[2], t, re.I):
    if m.start() < fin:
        continue
    a = max(0, m.start() - w)
    fin = m.end() + w
    print('--', t[a:fin])
    n += 1
    if n >= 20:
        break
