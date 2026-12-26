"""Finitions : decisions.py (fusion) sur chaque partie ; nombre d'erreurs et d'éléments « à décider »."""
import os
import sys
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
sys.path.insert(0, M)
os.chdir(M)
import decisions  # noqa: E402

parts = sys.argv[1:] or sorted(open(os.path.join(M, '..', 'parties-finies.txt')).read().split())
total = 0
for nn in parts:
    inv, dec = decisions.charger(nn)
    final, erreurs, extra = decisions.fusionner(inv, dec)
    ad = sum(1 for p, els in final.items() for x in (els.values() if isinstance(els, dict) else els) if isinstance(x, dict) and x.get('source') == 'a_decider')
    total += len(erreurs)
    print('%s : %d erreur(s), %d à décider' % (nn, len(erreurs), ad))
    for e in erreurs[:5]:
        print('   ', str(e)[:220])
print('total erreurs :', total)
