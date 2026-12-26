"""Balayage « À faire » de toutes les pages html de EC (hors depart-*) : tuile « À faire N », filtre « Tout N »,
puce « Tous les dossiers N » et compteur de la carte ; écarts entre eux."""
import os, re, collections
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
BANDE = re.compile(r'<aside\b[^>]*class="annotation".*?</aside>', re.S)
n = 0; vus = 0; ecarts = []; valeurs = collections.Counter()
for base, ds, fs in os.walk(EC):
    for f in fs:
        if not f.endswith('.html') or f.startswith('depart-'):
            continue
        p = os.path.join(base, f); n += 1
        h = open(p, encoding='utf8', errors='replace').read()
        if 'À faire' not in h:
            continue
        h = BANDE.sub('', h)
        tuile = re.findall(r'<span class="chiffre__libelle">À faire</span><span class="chiffre__valeur">(\d+)</span>', h)
        tout = re.findall(r'<button class="filtre[^"]*">Tout<span class="filtre__nombre">(\d+)</span>', h)
        tous = re.findall(r'<span(?: class="on")?>Tous les dossiers<small>(\d+)</small></span>', h)
        if not (tuile or tout):
            continue
        vus += 1
        rel = os.path.relpath(p, EC)
        valeurs[(tuile[0] if tuile else '-', tout[0] if tout else '-', tous[0] if tous else '-')] += 1
        if tuile and tout and tuile[0] != tout[0]:
            ecarts.append((rel, 'tuile %s ≠ Tout %s' % (tuile[0], tout[0])))
        if tous and tout and tous[0] != tout[0]:
            ecarts.append((rel, 'Tous les dossiers %s ≠ Tout %s' % (tous[0], tout[0])))
        if len(set(tuile)) > 1 or len(set(tout)) > 1:
            ecarts.append((rel, 'plusieurs valeurs %s %s' % (tuile, tout)))
print('pages lues :', n, '; pages avec tuile « À faire » ou filtre « Tout » :', vus)
print('(tuile, Tout, Tous les dossiers) :', valeurs.most_common())
print('écarts :', len(ecarts))
for e in ecarts: print('  ', e)
