"""Tour 2 (point 5) : entrées de menu « hors » dont la décision est explicite (source élément ou règle) avec une cible_hors
servie d'une autre partie, et que relier.py relie ailleurs (par la liste des pages où l'entrée est active). Lecture seule."""
import collections, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions')
import liens_finitions as L  # noqa: E402
import commun  # noqa: E402
parts, pages, finals, servies, ordre, rel = L.charger()
c = collections.Counter()
ex = collections.Counter()
for k in ordre:
    nn, n = k.split(':', 1)
    p = pages[k]
    for e in p['elements']:
        x = finals[nn][n][e['i']]
        if x['action'] != 'hors' or e['zone'] != 'menu' or x['source'] == 'mecanique':
            continue
        ch = x.get('cible_hors')
        if not ch:
            c['sans cible_hors'] += 1
            continue
        cn, cp = ch.split(':', 1)
        if cn == nn or cp not in servies.get(cn, ()):
            c['cible_hors non servie ou même partie'] += 1
            continue
        lien = rel.get(nn, {}).get(n, {}).get(str(e['i']))
        t = lien.replace('|x', '') if lien else None
        if t == ch:
            c['relié = cible_hors'] += 1
        else:
            same = commun.meme_compte(p['compte'], pages[ch]['compte'])
            c['relié ailleurs (cible_hors même compte=%s)' % same] += 1
            ex[(commun.norm(e['libelle']), commun.role_et_personne(p['compte'])[1], ch, t, x['source'], same)] += 1
print(dict(c))
for k, v in ex.most_common(60):
    print(v, k)
