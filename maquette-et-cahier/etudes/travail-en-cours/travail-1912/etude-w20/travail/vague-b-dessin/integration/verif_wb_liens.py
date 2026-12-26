"""Contrôle des liens de lots/WB-liens.json contre les liens effectifs du moteur (liens-v23.json) : chaque lien est-il porté par
un élément de sa page de départ, et sinon d'où l'écran visé s'ouvre-t-il ? Lecture seule."""
import json
R = '/tmp/claude-0/s/776445562285/scratchpad/'
L = json.load(open(R + 'etude-w20/travail/vague-b-dessin/integration/liens-v23.json', encoding='utf-8'))
W = json.load(open(R + 'etude-w20/lots/WB-liens.json', encoding='utf-8'))
entrants = {}
for k, v in L.items():
    zone, lib, t, m, compte = v
    if t:
        src, i = k.rsplit('#', 1)
        c = t.split('|')[0]
        if c != src:
            entrants.setdefault(c, []).append((src, int(i), lib))
tenus = sans = 0
for x in W:
    dep = '%s:%s' % (x['partie'], x['page'])
    els = [(int(k.rsplit('#', 1)[1]), v[1]) for k, v in L.items() if k.rsplit('#', 1)[0] == dep and (v[2] or '').split('|')[0] == x['cible']]
    if els:
        tenus += 1
        print('RELIÉ   %s -> %s : %s' % (dep, x['cible'], ', '.join('#%d « %s »' % e for e in els[:3])))
    else:
        sans += 1
        e = entrants.get(x['cible'], [])
        print('SANS    %s -> %s ; ouvert depuis : %s' % (dep, x['cible'], ', '.join('%s #%d « %s »' % y for y in e[:3]) + (' (%d en tout)' % len(e) if len(e) > 3 else '') or 'aucune page (menu « Tous les écrans » seulement)'))
print('liens de WB-liens.json : %d ; portés par la page de départ : %d ; sans geste sur la page de départ : %d' % (len(W), tenus, sans))
import contextlib, io, sys
sys.path.insert(0, R + 'etude-w20/travail/vague-b-dessin/integration/')
sys.path.insert(0, R + 'maquette-cliquable/moteur/')
sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    from galeries_wb import ecrans_nouveaux
seuls = [k for k in ('%s:%s' % (e['partie'], e['page']) for e in ecrans_nouveaux()) if k not in entrants]
print('écrans nouveaux sans aucun lien entrant : %d' % len(seuls))
for k in seuls:
    print('  ', k)
