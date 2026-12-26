"""Relevé des marques des pages construites : (partie, page) -> [[data-essai, href], ...] dans l'ordre des éléments.

Usage :  python3 -I marques.py <fichier.json> [parties]   (sans parties : celles de parties-finies.txt)
Sert à comparer deux constructions (avant et après la reliure)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *  # noqa: E402,F403


def dans_pied(el):
    return any(p.get('id') == 'essai-pied' for p in el.parents)


def releve(nn):
    sortie = os.path.join(dossier_sortie(nn), 'sortie')
    res = {}
    for f in sorted(os.listdir(sortie)):
        if not f.endswith('.html') or f == 'index.html':
            continue
        soup = BeautifulSoup(lire_fichier(os.path.join(sortie, f)), 'html.parser')
        els = [d for d in extraire(soup) if not dans_pied(d['el']) and 'essai-dans' not in (d['el'].get('class') or [])]
        res[f[:-5]] = [[d['el'].get('data-essai'), d['el'].get('href')] for d in els]
    return res


def main():
    if len(sys.argv) < 2:
        raise SystemExit('usage : python3 -I marques.py <fichier.json> [parties]')
    parts = sys.argv[2:] or open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'parties-finies.txt')).read().split()
    out = {nn: releve(nn) for nn in parts}
    with open(sys.argv[1], 'w', encoding='utf8') as o:
        json.dump(out, o, ensure_ascii=False)
    print('%d parties, %d pages' % (len(out), sum(len(v) for v in out.values())))


if __name__ == '__main__':
    main()
