"""Passe C : dans une mesure d'après (outils/apres.py), les textes dont la couleur change en sombre alors qu'ils tenaient déjà le
seuil AA (4,5:1, 3:1 pour un grand texte), page par page, et les alertes « contraste » qui restent après la passe.

Usage : python3 -I outils/verifier_sombre.py <mesure-apres.json> [--clair]   (--clair : aussi en clair)
"""
import collections
import json
import sys

m = json.load(open(sys.argv[1], encoding='utf-8'))['mesures']
modes = ('sombre', 'clair') if '--clair' in sys.argv else ('sombre',)
deja = collections.defaultdict(list)
alertes = collections.Counter()
for rel, v in sorted(m.items()):
    for var, x in v.items():
        if not var.endswith(':diff'):
            if isinstance(x, list):
                alertes[rel] += sum(1 for a in x if 'ratio' in a)
            continue
        if not var.startswith(modes):
            continue
        for d in x.get('d', []):
            if d.get('desactive'):
                continue
            seuil = 3 if d.get('grand') else 4.5
            if d['r_av'] >= seuil and (d['fg_av'], d['bg_av']) != (d['fg_ap'], d['bg_ap']):
                deja[rel].append((var.split(':')[0], d['el'], d['fg_av'], d['bg_av'], d['r_av'], d['fg_ap'], d['r_ap']))
print('pages mesurées %d ; alertes « contraste » après la passe : %d sur %d pages ; textes déjà au seuil dont la couleur change '
      '(%s) : %d sur %d pages' % (len(m), sum(alertes.values()), len(alertes), '/'.join(modes),
                                  sum(len(x) for x in deja.values()), len(deja)))
for rel, l in sorted(deja.items()):
    vus = collections.Counter(l)
    for (var, el, fa, ba, ra, fp, rp), n in sorted(vus.items()):
        print('  %s [%s] %s : %s sur %s %.2f → %s %.2f ×%d' % (rel, var, el[:60], fa, ba, ra, fp, rp, n))
for rel, n in sorted(alertes.items()):
    if n:
        print('  alerte après : %s ×%d' % (rel, n))
