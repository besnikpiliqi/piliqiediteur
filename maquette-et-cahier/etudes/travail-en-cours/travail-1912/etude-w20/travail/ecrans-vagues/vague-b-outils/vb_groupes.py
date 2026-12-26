"""Groupes de variantes et pages vivantes (règle des pages vivantes) d'après l'arbre de la maquette.
Une page a une clé (module d'origine, nom) ; sa copie 1d est vivante, sinon sa copie 1c, sinon l'originale."""
import os
import re

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
MODULES = sorted([d for d in os.listdir(EC) if os.path.isdir(EC + d) and (d.startswith('images-') or d == 'site-public')], key=len, reverse=True)


def cle(chemin):
    d, f = chemin.split('/', 1) if '/' in chemin else ('', chemin)
    if d in ('images-module-1d', 'images-module-1c'):
        for m in MODULES:
            if m in ('images-module-1d', 'images-module-1c'):
                continue
            if f.startswith(m + '-'):
                return (m, f[len(m) + 1:]), d
        return (d, f), 'orig'
    return (d, f), 'orig'


def groupes(pages):
    g = {}
    for c in pages:
        k, sorte = cle(c)
        g.setdefault(k, {})[sorte] = c
    out = {}
    for k, d in g.items():
        vivante = d.get('images-module-1d') or d.get('images-module-1c') or d.get('orig')
        out[k] = {'vivante': vivante, 'variantes': sorted(v for v in d.values() if v != vivante)}
    return out
