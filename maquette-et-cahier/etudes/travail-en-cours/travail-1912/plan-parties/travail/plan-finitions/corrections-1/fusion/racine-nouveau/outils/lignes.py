"""Lignes de règles à HEAD, avec la partie de l'étude reportée depuis 29ec4fa7.
Sortie : donnees/lignes-regles.tsv (id, fichier, ligne, partie_etude, etat, texte)."""
import subprocess, csv, sys, difflib, os, json
REPO = '/home/user/piliqiediteur'
BASE = '29ec4fa7'
ETUDE = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties/regles-par-partie.tsv'
OUT = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/lignes-regles.tsv'
def git(*a):
    return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, text=True, check=True).stdout
fichiers = [l for l in git('ls-tree', '-r', '--name-only', 'HEAD', '.claude/rules').split('\n') if l.endswith('.md')]
etude = {}
with open(ETUDE, encoding='utf-8') as f:
    r = csv.reader(f, delimiter='\t')
    next(r)
    for row in r:
        if len(row) < 3 or not row[1].isdigit():
            continue
        etude[(row[0], int(row[1]))] = (row[2], row[3] if len(row) > 3 else '')
rows = []; bilan = {'reportees': 0, 'nouvelles': 0, 'verif_debut_ko': 0}
for p in fichiers:
    nom = p[len('.claude/rules/'):]
    try:
        old = git('show', f'{BASE}:{p}').split('\n')
    except subprocess.CalledProcessError:
        old = []
    new = git('show', f'HEAD:{p}').split('\n')
    sm = difflib.SequenceMatcher(a=old, b=new, autojunk=False)
    corr = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1):
                corr[j1 + k] = ('reportee', i1 + k)
        elif tag == 'replace':
            for k in range(j2 - j1):
                corr[j1 + k] = ('changee', i1 + min(k, i2 - i1 - 1))
        elif tag == 'insert':
            for k in range(j2 - j1):
                corr[j1 + k] = ('nouvelle', max(i1 - 1, 0))
    # fichier nouveau depuis BASE : son en-tête (paths, titres, phrase d'introduction) est « en-tête » ; ses lignes
    # à puce n'ont pas de partie de l'étude et se rangent par une réaffectation du découpage
    fin_paths = -1
    if new and new[0].strip() == '---':
        fin_paths = next((k for k in range(1, len(new)) if new[k].strip() == '---'), -1)
    for j, txt in enumerate(new):
        if not txt.strip():
            continue
        etat, i = corr[j]
        part, debut = etude.get((nom, i + 1), ('', ''))
        if not old and (j <= fin_paths or not txt.lstrip().startswith(('- ', '* '))):
            part = 'en-tête'
        if etat == 'reportee' and debut and not txt.lstrip().startswith(debut[:40].rstrip('…').strip()):
            bilan['verif_debut_ko'] += 1
        if etat == 'reportee':
            bilan['reportees'] += 1
        else:
            bilan['nouvelles'] += 1
        rows.append([f'{nom}:{j+1}', nom, j + 1, part, etat, txt])
with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['id', 'fichier', 'ligne', 'partie_etude', 'etat', 'texte'])
    w.writerows(rows)
print(len(fichiers), 'fichiers ;', len(rows), 'lignes non vides ;', bilan)
for r_ in rows:
    if r_[4] != 'reportee':
        print('  ', r_[0], r_[4], r_[3], '·', r_[5][:90])
