"""carte_w16.py : pour chaque point mécanique de W16, les pages dont l'écran (hors bande) porte le texte fautif,
leur façon (test de facon.py) et leur page cible. Écrit etude-w16/o-carte.json. Lecture seule de la maquette.

Exclus : pages `depart-*` ; pages et galeries du plan W15 et fichiers changés ou nouveaux du dossier de travail (W15) ;
partie 22 (API refusée, api-et-webhooks.md l. 16) pour les points 2 et 4.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facon as F  # noqa: E402

EC = F.EC
W16 = '/tmp/claude-0/s/776445562285/scratchpad/etude-w16/'
W15 = set(l.strip() for l in open(W16 + 'o-w15-plan-pages.txt') if l.strip())
for l in open(W16 + 'o-w15-fichiers.txt'):
    W15.add(l[3:].strip())

ASIDE = re.compile(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', re.S)


def ecran(t):
    t = ASIDE.sub(' ', t)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t).replace('\u00a0', ' ').replace('\u202f', ' ').replace("'", '’')
    return re.sub(r'\s+', ' ', t)


POINTS = {
    'P1': re.compile(r'REC-(?:MTR|RRN)-\d{5}|ACC-RRN-2027-000019'),
    'P2': re.compile(r'Ma démonstration|Créer ma démonstration'),
    'P4a': re.compile(r'Sans double authentification, PILIQI demande votre mot de passe\.'),
    'P8': re.compile(r'\b4674\b'),
    'P13': re.compile(r'Véhicule de tourisme \(achat, location, entretien\)'),
}


def partie22(rel):
    return rel.startswith('images-module-22/') or '-images-module-22-' in rel or re.search(r'/images-module-22-', rel) is not None


def main():
    pages = []
    for racine, ds, fs in os.walk(EC):
        for f in fs:
            if f.endswith('.html'):
                pages.append(os.path.relpath(os.path.join(racine, f), EC))
    carte = {}
    for rel in sorted(pages):
        b = rel.split('/', 1)[1] if '/' in rel else rel
        if b.startswith('depart-') or '/' not in rel:
            continue
        e = ecran(open(EC + rel, encoding='utf-8').read())
        for k, rx in POINTS.items():
            occ = rx.findall(e)
            if not occ:
                continue
            cible, fac = F.facon(rel)
            entree = {'page': rel, 'occurrences': len(occ), 'textes': sorted(set(occ)), 'facon': fac, 'cible': cible}
            if rel in W15:
                entree['exclue'] = 'page du lot W15'
            elif k in ('P2', 'P4a') and partie22(rel):
                entree['exclue'] = 'partie 22 (API refusée)'
            elif cible != rel and fac == 'part':
                entree['exclue'] = 'écran de la maquette unique : sa page à part ' + cible + ' se corrige'
            elif fac.startswith('part-a-creer'):
                entree['exclue'] = 'à décider : pas de page à part'
            carte.setdefault(k, []).append(entree)
    json.dump(carte, open(W16 + 'o-carte.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for k, v in carte.items():
        cibles = [x for x in v if 'exclue' not in x]
        print(k, 'pages vues', len(v), '; à corriger', len(cibles))
        for x in v:
            if 'exclue' in x and not x['exclue'].startswith('écran de la maquette unique'):
                print('   exclue :', x['page'], '·', x['exclue'])
        for x in v:
            if x['facon'].startswith('part-a-creer'):
                print('   SANS PAGE À PART :', x['page'])
            if 'exclue' in x and x['exclue'].startswith('écran de la maquette unique'):
                if not any(y['page'] == x['cible'] for y in v):
                    print('   PAGE À PART SANS LE TEXTE :', x['page'], '→', x['cible'])


if __name__ == '__main__':
    main()
