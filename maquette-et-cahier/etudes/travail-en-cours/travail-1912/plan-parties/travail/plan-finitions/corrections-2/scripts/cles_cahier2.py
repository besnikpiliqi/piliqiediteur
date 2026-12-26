"""Relevé des clés primaires de cahier/2 (maquette au commit 9e5a6807, lu par git show, jamais dans l'arbre de travail).

Pour chaque fichier de table : le type de la colonne `id` (tableau des colonnes), les colonnes nommées « clé primaire »
(rôle d'une colonne, ou ligne « clé primaire (…) » des unicités). Une table est écartée de la règle de
tables-de-la-base.md:44 quand sa clé primaire n'est pas la seule colonne `id`, ou que `id` n'est pas un bigint.
Écrit sur la sortie : une ligne par table hors règle, avec sa partie propriétaire du découpage
(donnees/tables-par-partie.tsv, decoupage/autres.json pour les tables techniques et retirées), son niveau et sa clé.
Usage : python3 -I -B cles_cahier2.py"""
import csv
import json
import re
import subprocess
import sys

M = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
COMMIT = '9e5a6807'
D = 'maquette-et-cahier/cahier/2-base-de-donnees'


def git(*a):
    return subprocess.run(['git', '-C', M, *a], capture_output=True, text=True, check=True).stdout


fichiers = [f.rsplit('/', 1)[1] for f in git('ls-tree', '--name-only', COMMIT, D + '/').split('\n') if f]
tables = sorted(f for f in fichiers if re.fullmatch(r'[a-z][a-z0-9_]*\.md', f))
proprietaires = {}
with open(f'{P}/donnees/tables-par-partie.tsv', encoding='utf-8') as fh:
    for r in csv.DictReader(fh, delimiter='\t'):
        proprietaires[r['table']] = (r['partie'], r['niveau'])
autres = json.load(open(f'{P}/decoupage/autres.json', encoding='utf-8'))
techniques = {x['table']: x['decrite_par'] for x in autres['tables_techniques']}
retirees = {x['table'] for x in autres['tables_retirees']}

hors = []
sans_fichier = []
for f in tables:
    t = f[:-3]
    texte = git('show', f'{COMMIT}:{D}/{f}')
    lignes = texte.split('\n')
    type_id = None
    cle_colonnes = []
    for l in lignes:
        m = re.match(r'\|\s*`([a-z_0-9]+)`\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*(.*?)\s*\|\s*$', l)
        if m:
            if m.group(1) == 'id' and type_id is None:
                type_id = m.group(2)
            if re.match(r'clé primaire', m.group(5)):
                cle_colonnes.append(m.group(1))
    cle_unicite = None
    for l in lignes:
        m = re.match(r'\s*-\s*clé primaire \(([^)]*)\)', l)
        if m:
            cle_unicite = [c.strip().strip('`') for c in m.group(1).split(',')]
            break
    cle = cle_unicite or cle_colonnes
    if not cle:
        sans_fichier.append((t, 'clé primaire non écrite'))
        continue
    raisons = []
    if cle != ['id']:
        raisons.append('clé primaire (' + ', '.join(cle) + ')')
    if type_id is None:
        raisons.append('sans colonne id')
    elif type_id.lower().split()[0] != 'bigint':
        raisons.append('id ' + type_id)
    if raisons:
        if t in techniques:
            proprio, niveau = 'technique (' + techniques[t] + ')', 'Technique'
        elif t in proprietaires:
            proprio, niveau = proprietaires[t]
        elif t in retirees:
            proprio, niveau = 'retirée', '—'
        else:
            proprio, niveau = '?', '?'
        hors.append((t, proprio, niveau, ' ; '.join(raisons)))

print(f'# cahier/2 au commit {COMMIT} : {len(tables)} fichiers de table, {len(hors)} hors de tables-de-la-base.md:44 '
      f'(clé primaire sur la seule colonne id, en bigint), {len(sans_fichier)} sans clé primaire écrite')
print('table\tpartie\tniveau\tecart')
for h in hors:
    print('\t'.join(h))
for t, r in sans_fichier:
    print(f'{t}\t{proprietaires.get(t, ("?", "?"))[0]}\t{proprietaires.get(t, ("?", "?"))[1]}\t{r}')
sys.exit(0)
