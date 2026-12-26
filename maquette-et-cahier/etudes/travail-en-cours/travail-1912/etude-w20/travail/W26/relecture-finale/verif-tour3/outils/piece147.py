"""Balayage : traces d'une pièce d'identité manquante au livre de police (rachat 2027-147 ou sans numéro), corps hors bande,
et pastille de l'onglet « Livre de police N » (nombre de rachats sans pièce, app-fin3.js l. 582). Lecture seule."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texte import texte
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
pages = sorted(p for p in glob.glob(EC + 'images-module-*/*.html') if not os.path.basename(p).startswith('depart-') and not p.endswith('/index.html'))
motifs = {
 'piece manquante (livre)': re.compile(r"pi[eè]ce d[’']identit[ée] manquante|sans pi[eè]ce d[’']identit[ée]|n[’']a pas de pi[eè]ce d[’']identit[ée]|Compl[ée]ter la pi[eè]ce d[’']identit[ée]", re.I),
 'Manquante': re.compile(r'\bManquante\b'),
 'Pièce manquante N>0': re.compile(r'Pi[eè]ce manquante\s*»?\s*([1-9]\d*)'),
 'onglet Livre de police N': re.compile(r'Registre des objets\s*\d+\s*Livre de police\s*(\d+)'),
}
for p in pages:
    s = open(p, encoding='utf8').read()
    if 'livre de police' not in s.lower() and 'pièce d’identité' not in s.lower():
        continue
    t, m, c, b = texte(p)
    hits = {}
    for k, r in motifs.items():
        f = r.findall(c)
        if f:
            hits[k] = f[:4] if isinstance(f[0], str) and k.endswith('N') or k.endswith('N>0') else len(f)
    if hits:
        print(os.path.relpath(p, EC), hits, '2027-147' in c)
