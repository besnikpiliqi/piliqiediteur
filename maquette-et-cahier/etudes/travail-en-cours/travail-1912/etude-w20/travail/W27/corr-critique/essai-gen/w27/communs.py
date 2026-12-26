"""Outils communs du lot W27 : pages vivantes (original, copie 1c, copie 1d), compte qui regarde, présence d'un texte."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from norm import lire, n
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
def variantes(chemin):
    """Chemins existants d'une page : l'original et ses copies des dossiers 1c et 1d."""
    d, b = chemin.split('/', 1)
    out = []
    if os.path.exists(EC + chemin):
        out.append(chemin)
    for c in ('images-module-1c', 'images-module-1d'):
        if d.startswith('images-module-'):
            p = c + '/' + d + '-' + b
            if os.path.exists(EC + p):
                out.append(p)
    return out
def vivantes(chemin):
    """(à corriger, figées) : la page vivante est la copie 1d, sinon 1c, sinon l'original ; une autre variante
    se corrige aussi si son texte visible est le même, sinon elle est figée."""
    v = variantes(chemin)
    if not v:
        return [], []
    vive = v[-1]
    tv = lire(EC + vive)
    corr, fig = [vive], []
    for p in v[:-1]:
        (corr if lire(EC + p) == tv else fig).append(p)
    return sorted(corr), sorted(fig)
def qui(chemin):
    t = lire(EC + chemin)
    m = re.search(r'Administration de la société (.{5,90}?) (?:[A-Z]{2} [A-ZÉ][A-ZÉ \-]{3,40} SIREN|Rechercher)', t)
    if m:
        return m.group(1).strip()
    m = re.search(r'([A-Z]{2} [A-ZÉ]\. [A-Za-zéèô\-]+ (?:Propriétaire|Administrat\w+|Responsable|Vendeu\w+|Observat\w+|Opérat\w+|Membre)[^·]{0,40}· [^ ]+ [^ ]+(?: [^ ]+)?)', t)
    return m.group(1).strip() if m else ''
def present(chemin, texte):
    return n(texte) in lire(EC + chemin)
