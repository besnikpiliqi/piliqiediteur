"""Pages dont l'« À faire » est à 43 : lignes de bande qui donnent encore un compteur de l'ancien compte (44, 14, 6) sans
la flèche d'un changement « 44 → 43 »."""
import os, re, html
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
BANDE = re.compile(r'<aside\b[^>]*class="annotation".*?</aside>', re.S)
PAT = re.compile(r'(?:«\s*(?:À faire|Tout|Tous les dossiers)\s*»?\s*(?:passent? à |disent? |:)?\s*44\b|Pour information\s*»?\s*14\b|Lebrun Mobile\s*»?\s*6\b|à 44 entrées|tuile[^.;]{0,40}44\b)')
for base, ds, fs in os.walk(EC):
    for f in fs:
        if not f.endswith('.html') or f.startswith('depart-'):
            continue
        p = os.path.join(base, f)
        h = open(p, encoding='utf8', errors='replace').read()
        if 'Tout<span class="filtre__nombre">43<' not in h and 'chiffre__valeur">43<' not in h:
            continue
        for b in BANDE.findall(h):
            for li in re.split(r'</li>|</p>', b):
                t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', li))).strip()
                for m in PAT.finditer(t):
                    ctx = t[max(0, m.start() - 60):m.end() + 30]
                    if '→' in t[m.start():m.end() + 6] or '→' in t[max(0, m.start() - 4):m.start() + 1]:
                        continue
                    print(os.path.relpath(p, EC), '|', ctx)
