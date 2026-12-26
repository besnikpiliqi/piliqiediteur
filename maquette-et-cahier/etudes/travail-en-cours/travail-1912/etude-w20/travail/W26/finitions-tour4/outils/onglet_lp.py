"""Finitions W26, tour 4 : contrôle de l'onglet « Livre de police » (le même code que la porte W26b, section F, tour 4).
Le nombre de l'onglet est celui des rachats sans pièce d'identité du livre (démonstration gelée, app-fin3.js l. 582, lue
seulement) : le nombre du filtre « Pièce manquante » quand la page l'a, sinon les lignes du livre montrées sans pièce ;
aucun nombre quand il n'y en a pas, ni quand la page ne montre pas le livre. Lecture seule.

  python3 -I onglet_lp.py            balaie toutes les pages images-module-* (hors depart-* et galeries), imprime les écarts
"""
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
SANS_CSS_JS = re.compile(r'<style\b[^>]*>.*?</style>|<script\b[^>]*>.*?</script>', re.S)
ONGLET = re.compile(r'''data-r='\{[^']*"x":"lp"[^']*\}'[^>]*>(Livre de police\b.*?)</button>''', re.S)
FILTRE = re.compile(r'data-k="e" data-v="pid"[^>]*>Pièce manquante<span class="n">(\d+)</span>')
LIGNE = re.compile(r'<tr(?: class="[^"]*"| )?><td class="lp-nc".*?</tr>', re.S)
CELLULE = re.compile(r'<td(?: class="")?\s+data-l="Pièce d’identité ou facture">(.*?)</td>', re.S)


def sans_piece(hv):
    """Nombre des rachats sans pièce d'identité que la page dit : filtre « Pièce manquante », sinon lignes du livre."""
    f = FILTRE.findall(hv)
    if f:
        return int(f[0]), 'filtre'
    n = 0
    for m in LIGNE.finditer(hv):
        c = CELLULE.search(m.group(0))
        if c and ('Manquante' in c.group(1) or 'data-a="lpid"' in c.group(1)):
            n += 1
    return n, 'lignes' if LIGNE.search(hv) else 'sans livre'


def ecarts_onglet(h):
    """Liste des écarts de l'onglet « Livre de police » d'une page (texte HTML), vide si l'onglet est juste ou absent."""
    hv = SANS_CSS_JS.sub('', BANDE.sub('', h))
    out = []
    for m in ONGLET.finditer(hv):
        dedans = ' '.join(m.group(1).split())
        n, source = sans_piece(hv)
        if source == 'sans livre':
            n = 0
        attendu = 'Livre de police' if n == 0 else 'Livre de police <span>%d</span>' % n
        if dedans != attendu:
            out.append('onglet « %s » au lieu de « %s » (rachats sans pièce : %d, %s)' % (dedans, attendu, n, source))
    return out


def main():
    k, pages = 0, 0
    for d in sorted(os.listdir(EC)):
        if not d.startswith('images-module-') or not os.path.isdir(EC + d):
            continue
        for f in sorted(os.listdir(EC + d)):
            if not f.endswith('.html') or f.startswith('depart-') or f == 'index.html':
                continue
            with open(EC + d + '/' + f, encoding='utf-8') as fh:
                h = fh.read()
            if '"x":"lp"' not in h:
                continue
            pages += 1
            for e in ecarts_onglet(h):
                k += 1
                print('ÉCART %s/%s : %s' % (d, f, e))
    print('%d pages avec l’onglet « Livre de police », %d écart(s)' % (pages, k))
    return 1 if k else 0


if __name__ == '__main__':
    sys.exit(main())
