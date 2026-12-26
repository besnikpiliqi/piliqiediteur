# Lecture seule : chaque citation `fichier.md:N` (et `:N` qui suit) des fichiers de la partie vise une ligne qui existe ;
# chaque index dit existant d'etablissement/factures est encore dans ses annexes.
import re, os, glob
B = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
R = '/home/user/piliqiediteur/.claude/rules/'
fichiers = sorted(glob.glob(B + 'sortie/etablissement/tableau-de-bord*.md'))
fichiers = [f for f in fichiers if not f.endswith(('.relecture.md', '.corrections.md', '.corrections-2.md'))]
regles = {os.path.basename(f): open(f).read().split('\n') for f in glob.glob(R + '*.md')}
mauvaises = []; n = 0; vues = {}
for f in fichiers:
    t = open(f).read()
    for m in re.finditer(r'`?([a-z0-9-]+\.md)`?:(\d+)', t):
        fic, l = m.group(1), int(m.group(2)); n += 1
        if fic not in regles:
            continue
        if l > len(regles[fic]) or not regles[fic][l-1].strip():
            mauvaises.append((os.path.basename(f), fic, l))
        vues[(fic, l)] = regles[fic][l-1][:110] if l <= len(regles[fic]) else 'HORS'
print(n, 'citations ;', len(vues), 'lignes distinctes ;', len(mauvaises), 'vides ou hors du fichier')
for x in mauvaises: print('  ', x)
fact = ''.join(open(x).read() for x in glob.glob(B + 'sortie/etablissement/factures*.md'))
for idx in ['factures_liste_idx', 'factures_vendeur_idx', 'factures_brouillons_idx', 'factures_brouillons_vendeur_idx', 'factures_a_encaisser_idx',
            'factures_tri_transmission_idx', 'factures_tri_restant_du_idx', 'factures_client_idx', 'bordereaux_detaxe_a_viser_idx', 'factures_statut_idx', 'etat_transmission']:
    print(idx, 'présent' if idx in fact else 'ABSENT')
import json
json.dump({f'{k[0]}:{k[1]}': v for k, v in sorted(vues.items())}, open(B + 'travail/tableau-de-bord-correction-2/verif/citations.json', 'w'), ensure_ascii=False, indent=0)
