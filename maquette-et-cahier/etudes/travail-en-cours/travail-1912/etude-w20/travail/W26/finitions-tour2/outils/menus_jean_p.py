"""Tour 2 (point 5) : pour chaque entrée du menu de Jean P., les cibles effectives (décision + reliure). Lecture seule."""
import collections, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions')
import liens_finitions as L  # noqa: E402
import commun  # noqa: E402
parts, pages, finals, servies, ordre, rel = L.charger()
d = collections.defaultdict(collections.Counter)
for k in ordre:
    p = pages[k]
    if commun.role_et_personne(p['compte'])[1] != 'jp jean p.' or p['a_fenetre']:
        continue
    nn, n = k.split(':', 1)
    for e in p['elements']:
        if e['zone'] != 'menu':
            continue
        t = L.effectif(finals, rel, nn, n, e)
        d[commun.norm(e['libelle'])][t if t != 'affichage' else 'affichage'] += 1
for lab, c in d.items():
    print(lab, dict(c.most_common(4)))
