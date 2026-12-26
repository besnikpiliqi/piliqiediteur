# Construit la base W28 : règles de HEAD + propositions W27 appliquées (lignes changées et lignes de fin).
import json, os, shutil, sys
R = '/home/user/piliqiediteur/.claude/rules'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
B = W + '/travail/W28/archi/base'
props = json.load(open(W + '/travail/W27/propositions-regles.json', encoding='utf-8'))
for f in os.listdir(R):
    if f.endswith('.md'):
        shutil.copyfile(os.path.join(R, f), os.path.join(B, f))
lignes = {}
def get(f):
    if f not in lignes:
        lignes[f] = open(os.path.join(B, f), encoding='utf-8').read().split('\n')
    return lignes[f]
ecarts = []
for e in props:
    L = get(e['fichier'])
    if e.get('fin'):
        # dernière ligne vide éventuelle
        if L and L[-1] == '':
            L.insert(len(L) - 1, e['nouveau'])
        else:
            L.append(e['nouveau'])
        continue
    i = e['ligne'] - 1
    if L[i] != e['actuel']:
        ecarts.append((e['fichier'], e['ligne']))
    L[i] = e['nouveau']
for f, L in lignes.items():
    open(os.path.join(B, f), 'w', encoding='utf-8').write('\n'.join(L))
print('écarts entre l\'actuel W27 et HEAD :', ecarts)
assert not ecarts, ecarts
for f in sorted(lignes):
    a = open(os.path.join(W + '/travail/W27/archi/regles-apres', f), encoding='utf-8').read()
    b = open(os.path.join(B, f), encoding='utf-8').read()
    if a != b:
        print('diffère de regles-apres :', f)
# W27 est rebasé sur HEAD fd76b5d0 : la ligne 33 d'abonnements-formules.md n'a plus de proposition W27 et reste celle de HEAD.
