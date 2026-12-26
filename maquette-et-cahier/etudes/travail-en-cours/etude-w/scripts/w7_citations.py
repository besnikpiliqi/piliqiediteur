"""Lots W7 et W8 (19/12/2026) : vérifie chaque citation de règle « fichier.md, « début de ligne » » d'un texte.
Une citation vaut si une ligne du fichier, puces et espaces de tête ôtés, commence par ce début ; dans le début cité, “ ” valent « ».
Fichiers lus : consolidation/nouveau/*.md (règles réécrites) et, pour donnees-fixes-des-images.md, la version du commit 150ac2d5.
Usage : python3 -I w7_citations.py <fichier.json>   (lit tous les champs « regles » du plan) ; ou importé (verifier(texte))."""
import glob
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
NOUVEAU = R + 'consolidation/nouveau/'
CIT = re.compile(r'([\w.-]+\.md), «\s*([^«»]+?)\s*»')
_LIGNES = {}


def lignes(f):
    if f not in _LIGNES:
        if f == 'donnees-fixes-des-images.md':
            r = subprocess.run(['git', '-C', R + 'maquette', 'show', '150ac2d5:maquette-et-cahier/en-cours/' + f], capture_output=True)
            t = r.stdout.decode('utf-8') if r.returncode == 0 else ''
        elif os.path.exists(NOUVEAU + f):
            t = open(NOUVEAU + f, encoding='utf-8').read()
        else:
            t = None
        _LIGNES[f] = None if t is None else [re.sub(r'^\s*(?:[-*]\s+|\d+\.\s+)?', '', l) for l in t.splitlines()]
    return _LIGNES[f]


def verifier(texte):
    """Liste des problèmes de citation d'un texte « regles »."""
    pb = []
    for f, debut in CIT.findall(texte):
        ls = lignes(f)
        d = debut.replace('“', '« ').replace('”', ' »')
        d = re.sub(r'\s+', ' ', d)
        if ls is None:
            pb.append('fichier inconnu : %s' % f)
        elif not any(re.sub(r'\s+', ' ', l).startswith(d) for l in ls):
            pb.append('début de ligne introuvable : %s, « %s »' % (f, debut))
    if re.search(r'\bl\. \d', texte):
        pb.append('numéro de ligne cité : %s' % texte[:80])
    return pb


if __name__ == '__main__':
    p = json.load(open(sys.argv[1], encoding='utf-8'))
    n, pbs = 0, []
    for lot in [a for a in sys.argv[2:]] or list(p['lots']):
        for x in p['lots'][lot]:
            for ch in x['changements']:
                n += 1
                pbs += ['%s · %s : %s' % (lot, x['page'], q) for q in verifier(ch['regles'])]
    print('%d changements lus, %d problèmes de citation' % (n, len(pbs)))
    for q in pbs:
        print('  PROBLÈME', q)
    sys.exit(1 if pbs else 0)
