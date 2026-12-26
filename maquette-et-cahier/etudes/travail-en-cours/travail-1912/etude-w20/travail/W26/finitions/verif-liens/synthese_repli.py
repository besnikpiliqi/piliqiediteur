"""Finitions W26 : (1) pages « TVA » du dossier 0702 de Paul R. ; (2) onglets « Synthèse » en défaut pour lesquels
relier.accueil_du_dossier() rend l'accueil du même dossier d'un autre membre (repli « Autre exemple » des entrées de menu,
non appliqué aux onglets). Lecture seule."""
import collections, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
F = R + 'etude-w20/travail/W26/finitions/'
sys.path.insert(0, F)
import liens_finitions as L  # noqa: E402
import commun  # noqa: E402
import relier  # noqa: E402
parts, pages, finals, servies, ordre, rel = L.charger()
pr = pages['14:R14.1-societe-suspendue']['compte']
print('TVA 0702 de Paul R. :', [k for k, q in pages.items() if commun.meme_compte(q['compte'], pr) and L.dossier(q) == '0702' and L.actif(q) == 'TVA'])
cpt = collections.Counter()
ex = []
for nn, n, e, sorte, t, df, juste in L.parcourir(pages, finals, servies, ordre, rel):
    if sorte != 'onglet' or commun.norm(e['libelle']) != 'Synthèse' or not df:
        continue
    p = pages[nn + ':' + n]
    acc = relier.accueil_du_dossier(p['compte'], L.dossier(p) + ' x', lambda c: pages[c]['compte'] if c in pages else None)
    cle = 'repli possible' if acc and acc[1] else ('accueil du même compte' if acc else 'aucun accueil du dossier')
    cpt[cle] += 1
    if cle == 'repli possible' and len(ex) < 5:
        ex.append((nn + ':' + n, L.personne(p), L.dossier(p), t, acc[0]))
print('onglets « Synthèse » en défaut :', sum(cpt.values()), dict(cpt))
for x in ex:
    print('  ex.', x)
