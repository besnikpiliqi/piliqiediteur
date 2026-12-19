"""Lit une page de la maquette telle qu'elle est au commit c88b3302 (git show, sans rien changer à l'arbre),
et en rend le texte de l'écran, la bande, les attributs ou le titre, avec les fonctions de etude-w/scripts/lire.py.
Usage : python3 -I lire88.py ecran|bande|attr|titre <page relative à en-cours/> [...]"""
import subprocess
import sys

sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
import lire as L  # noqa: E402

MAQ = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
COMMIT = 'c88b3302'
_cache = {}


def lire(rel):
    if rel not in _cache:
        r = subprocess.run(['git', '-C', MAQ, 'show', COMMIT + ':maquette-et-cahier/en-cours/' + rel],
                           capture_output=True)
        _cache[rel] = r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None
    return _cache[rel]


def ecran(rel):
    t = lire(rel)
    return None if t is None else L.ecran(t)


def bande(rel):
    t = lire(rel)
    return None if t is None else L.bande(t)


def attr(rel):
    t = lire(rel)
    return None if t is None else L.attributs(t)


def titre(rel):
    t = lire(rel)
    return None if t is None else L.titre(t)


if __name__ == '__main__':
    mode = sys.argv[1]
    for rel in sys.argv[2:]:
        print('=====', rel)
        if mode == 'ecran':
            print(ecran(rel))
        elif mode == 'bande':
            for i, x in enumerate(bande(rel) or [], 1):
                print('%d. %s' % (i, x))
        elif mode == 'attr':
            print(attr(rel))
        elif mode == 'titre':
            print(titre(rel))
