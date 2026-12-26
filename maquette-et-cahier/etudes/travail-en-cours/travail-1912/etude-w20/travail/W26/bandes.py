"""Lignes de bande (<aside class="annotation">) qui disent qu'un des trois onglets du dossier est caché, retiré, absent
ou n'apparaît pas pour un compte (module commun à onglets.py et à la porte du lot W26a)."""
import re

TROIS = ('Paie et DSN', 'Juridique', 'Conseil et IS')
A = "[’']"
# motifs d'une ligne fausse : chacun porte sur l'un des trois onglets du dossier
MOTIFS = [
    ('montre-aux-roles', re.compile(r'onglet ne s' + A + r'y montre qu' + A + r'aux rôles qui le lisent')),
    ('retire-de-la-barre', re.compile(r'Retiré : « (Paie et DSN|Juridique|Conseil et IS) »')),
    ('onglet-barre', re.compile(r'onglets? barrés? « (Paie et DSN|Juridique|Conseil et IS) »', re.I)),
    ('plus-offert', re.compile(r'onglet « (Paie et DSN|Juridique|Conseil et IS) » n' + A + r'est plus offert')),
    ('n-ouvre-que', re.compile(r'n' + A + r'ouvre que « (Paie et DSN|Juridique|Conseil et IS) »')),
    ('retire-l-onglet', re.compile(r'Retiré · l' + A + r'onglet « (Paie et DSN|Juridique|Conseil et IS) »')),
    ('barre-sans', re.compile(r'barre (des onglets )?(du dossier )?(n' + A + r'a pas|sans) « (Paie et DSN|Juridique|Conseil et IS) »')),
    ('cache', re.compile(r'(Paie et DSN|Juridique|Conseil et IS) » (est |sont )?(caché|masqué|absent|retiré)', re.I)),
    ('n-apparait', re.compile(r'(Paie et DSN|Juridique|Conseil et IS) » n' + A + r'appara[iî]t pas', re.I)),
    ('ne-montre-que-les-lus', re.compile(r'la barre des onglets ne montre que ceux que lisent')),
    ('ni-onglet', re.compile(r'(?=.*onglet).*\bni « (Paie et DSN|Juridique|Conseil et IS) »')),
]

def texte(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()

def lignes_fausses(src):
    """[(debut, fin, motif, texte)] des <li> de bande qui disent un des trois onglets caché ou retiré."""
    out = []
    for m in re.finditer(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', src, re.S):
        base = m.start()
        bloc = m.group(0)
        for li in re.finditer(r'<li\b[^>]*>(.*?)</li>', bloc, re.S):
            t = texte(li.group(1))
            for nom, rx in MOTIFS:
                if rx.search(t):
                    out.append((base + li.start(), base + li.end(), nom, t))
                    break
    return out
