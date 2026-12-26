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
        # appliquer quand même : W27 sera rebasé sur HEAD ; on garde le texte W27 nouveau
    L[i] = e['nouveau']
for f, L in lignes.items():
    open(os.path.join(B, f), 'w', encoding='utf-8').write('\n'.join(L))
print('écarts entre l\'actuel W27 et HEAD :', ecarts)
for f in sorted(lignes):
    a = open(os.path.join(W + '/travail/W27/archi/regles-apres', f), encoding='utf-8').read()
    b = open(os.path.join(B, f), encoding='utf-8').read()
    if a != b:
        print('diffère de regles-apres :', f)
# Ligne 33 d'abonnements-formules.md : HEAD (480/500) + l'ajout W27 de la caisse au comptoir.
f = 'abonnements-formules.md'
L = open(os.path.join(B, f), encoding='utf-8').read().split('\n')
H = open(os.path.join(R, f), encoding='utf-8').read().split('\n')
ajout = "la caisse au comptoir de chaque établissement où elle est active, 20 € HT par mois, aucune n'étant comprise (ci-dessous, « Caisse en option ») ; "
cle = "chaque compte en plus des comptes compris, 5 € HT par mois ; "
assert H[32].count(cle) == 1
L[32] = H[32].replace(cle, cle + ajout)
open(os.path.join(B, f), 'w', encoding='utf-8').write('\n'.join(L))
print('l. 33 rebasée')
