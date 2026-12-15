"""Colle dans les règles les lignes QL relues (revue.md), en ajout seul.

Usage : python3 -I appliquer.py [--ecrire]
Sans --ecrire, contrôle seulement et affiche ce qui serait fait.
"""
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
REGLES = Path('/home/user/piliqiediteur/.claude/rules')
ECRIRE = '--ecrire' in sys.argv

prop = (ICI / 'regles-proposees.md').read_text(encoding='utf-8')
revue = (ICI / 'revue.md').read_text(encoding='utf-8')

# 1. Lignes proposées, dans l'ordre : (fichier, numéro d'ancre, début d'ancre, ligne)
blocs = []
fichier = None
lignes_prop = prop.split('\n')
i = 0
while i < len(lignes_prop):
    l = lignes_prop[i]
    m = re.match(r'^### `([^`]+)` \(', l)
    if m:
        fichier = m.group(1)
    m = re.match(r'^\*\*(QL[0-9]+)\*\* — après la ligne ([0-9]+), qui commence par :', l)
    if m:
        num = int(m.group(2))
        j = i + 1
        while not lignes_prop[j].startswith('> '):
            j += 1
        debut = lignes_prop[j][2:]
        if debut.endswith('…'):
            debut = debut[:-1]
        while lignes_prop[j] != '```text':
            j += 1
        j += 1
        contenu = []
        while lignes_prop[j] != '```':
            contenu.append(lignes_prop[j])
            j += 1
        blocs.append({'fichier': fichier, 'num': num, 'debut': debut, 'lignes': contenu})
        i = j
    i += 1

L = []
for b in blocs:
    for ligne in b['lignes']:
        L.append({'fichier': b['fichier'], 'num': b['num'], 'debut': b['debut'], 'ligne': ligne})
assert len(L) == 31, len(L)

# 2. Verdicts de la revue
verdicts = {}
lignes_rev = revue.split('\n')
for k, l in enumerate(lignes_rev):
    m = re.match(r'^### L([0-9]+) · `([^`]+)` · .* — « (garder|corriger|retirer) »$', l)
    if not m:
        continue
    n = int(m.group(1))
    v = {'fichier': m.group(2), 'verdict': m.group(3), 'ligne': None}
    if v['verdict'] == 'corriger':
        j = k + 1
        while lignes_rev[j] != '```text':
            assert not lignes_rev[j].startswith('### '), n
            j += 1
        assert lignes_rev[j + 2] == '```', n
        v['ligne'] = lignes_rev[j + 1]
    verdicts[n] = v
assert sorted(verdicts) == list(range(1, 32)), sorted(verdicts)

def retrait(s):
    return len(s) - len(s.lstrip(' '))

final = []
for n in range(1, 32):
    p, v = L[n - 1], verdicts[n]
    assert p['fichier'] == v['fichier'], (n, p['fichier'], v['fichier'])
    if v['verdict'] == 'retirer':
        continue
    ligne = v['ligne'] if v['verdict'] == 'corriger' else p['ligne']
    assert retrait(ligne) == retrait(p['ligne']), n
    assert 'option recommandée' in ligne, n
    final.append(dict(p, ligne=ligne, n=n))

# 3. Contrôle des ancres et insertion, fichier par fichier
par_fichier = {}
for f in final:
    par_fichier.setdefault(f['fichier'], []).append(f)

bilan = []
for nom, items in par_fichier.items():
    chemin = REGLES / nom
    texte = chemin.read_text(encoding='utf-8')
    lignes = texte.split('\n')
    # ancres : num -> liste d'items dans l'ordre
    ancres = {}
    for it in items:
        ancres.setdefault(it['num'], []).append(it)
    for num, its in ancres.items():
        anc = lignes[num - 1]
        corps = anc.lstrip(' ')
        if corps.startswith('- '):
            corps = corps[2:]
        assert corps.startswith(its[0]['debut']), (nom, num, anc[:120], its[0]['debut'][:120])
        trouvees = [k for k, x in enumerate(lignes) if x.lstrip(' ').lstrip('- ').startswith(its[0]['debut'])]
        assert len(trouvees) == 1, (nom, num, trouvees)
        if num < len(lignes):
            suiv = lignes[num]
            if suiv.strip():
                assert retrait(suiv) <= retrait(its[0]['ligne']), (nom, num, 'coupe les enfants', suiv[:80])
    # insertion du bas vers le haut pour garder les numéros
    for num in sorted(ancres, reverse=True):
        lignes[num:num] = [it['ligne'] for it in ancres[num]]
    nouveau = '\n'.join(lignes)
    octets = len(nouveau.encode('utf-8'))
    car = len(nouveau)
    assert octets < 40000, (nom, octets)
    for it in items:
        assert nouveau.count(it['ligne']) == 1, (nom, it['n'])
    bilan.append((nom, len(texte.encode('utf-8')), octets, car, len(items)))
    if ECRIRE:
        chemin.write_text(nouveau, encoding='utf-8')

for b in sorted(bilan):
    print('%-38s %6d -> %6d octets (%6d car., reste %5d) : %d ligne(s)' % (b[0], b[1], b[2], b[3], 40000 - b[2], b[4]))
print('lignes collées :', len(final), '(retirées :', 31 - len(final), ')', 'ÉCRIT' if ECRIRE else 'contrôle seul')
