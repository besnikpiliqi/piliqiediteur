import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modifs
RACINE = '/home/user/piliqiediteur/.claude/rules'
ICI = os.path.dirname(os.path.abspath(__file__))
COPIES = os.path.join(ICI, 'copies')
os.makedirs(COPIES, exist_ok=True)

par_fichier = collections.defaultdict(list)
for f, n, a, b, r in modifs.DANS_LA_LIGNE:
    par_fichier[f].append((n, a, b, r))
fichiers = sorted(set(par_fichier) | set(modifs.AJOUTS))
erreurs = []
entrees = []
tailles = []
for f in fichiers:
    texte = open(os.path.join(RACINE, f), encoding='utf-8').read()
    lignes = texte.split('\n')
    fin_nl = texte.endswith('\n')
    if fin_nl:
        lignes = lignes[:-1]
    avant = list(lignes)
    raisons = collections.defaultdict(list)
    for n, a, b, r in par_fichier.get(f, []):
        l = lignes[n - 1]
        c = l.count(a)
        if c != 1:
            erreurs.append(f"{f}:{n}: segment trouvé {c} fois : {a[:80]}")
            continue
        lignes[n - 1] = l.replace(a, b)
        if r not in raisons[n]:
            raisons[n].append(r)
    for n in sorted(raisons):
        entrees.append({'fichier': f, 'ligne': n, 'actuel': avant[n - 1], 'nouveau': lignes[n - 1], 'raison': ' '.join(raisons[n]), 'nature': 'dans la ligne'})
    nb_avant = len(lignes)
    for i, l in enumerate(modifs.AJOUTS.get(f, []), 1):
        lignes.append(l)
        entrees.append({'fichier': f, 'ligne': nb_avant + i, 'actuel': '', 'nouveau': l, 'raison': 'Règle nouvelle ajoutée en fin de fichier.' if l.strip() else 'Ligne vide de mise en page, ajoutée en fin de fichier.', 'nature': 'ajout en fin de fichier'})
    nouveau = '\n'.join(lignes) + ('\n' if fin_nl else '')
    # contrôle : chaque ligne existante garde son numéro
    nl = nouveau.split('\n')
    for i in range(len(avant)):
        if i + 1 not in raisons and nl[i] != avant[i]:
            erreurs.append(f"{f}:{i+1}: ligne déplacée")
    open(os.path.join(COPIES, f), 'w', encoding='utf-8').write(nouveau)
    tailles.append({'fichier': f, 'avant': len(texte), 'apres': len(nouveau), 'lignes_avant': len(avant), 'lignes_apres': len(lignes), 'sous_40000': len(nouveau) < 40000})
json.dump({'entrees': entrees, 'tailles': tailles, 'erreurs': erreurs}, open(os.path.join(ICI, 'resultat.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('erreurs', len(erreurs))
for e in erreurs: print(e)
for t in tailles: print(t)
print('entrees', len(entrees))
