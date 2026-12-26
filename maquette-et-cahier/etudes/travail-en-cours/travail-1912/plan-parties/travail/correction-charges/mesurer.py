"""Mesure les fichiers de societe/charges et simule l'assemblage (même calcul que outils/assembler.py, sans l'écrire)."""
import csv, json, glob, os, sys
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
REGLES = '/home/user/piliqiediteur/.claude/rules'
MARQUE = '<!-- RÈGLES -->'
lignes = {r['id']: r for r in csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t')}
src = {}
def source(f):
    if f not in src:
        src[f] = open(f'{REGLES}/{f}', encoding='utf-8').read().split('\n')
    return src[f]
def texte(i):
    f, n = i.rsplit(':', 1)
    return source(f)[int(n) - 1]
groupes = json.load(open(f'{P}/sortie/societe/charges.regles.json', encoding='utf-8'))
bloc = []
for g in groupes:
    st = g.get('sous_titre', '').strip()
    if st:
        bloc.append(f'### {st}\n')
    for i in g['ids']:
        bloc.append(texte(i))
    bloc.append('')
corps = open(f'{P}/sortie/societe/charges.md', encoding='utf-8').read()
assemble = corps.replace(MARQUE, '\n'.join(bloc).rstrip('\n'))
print('marque', corps.count(MARQUE))
print('principal', len(corps), 'assemblé', len(assemble), 'marge', 40000 - len(assemble))
for f in sorted(glob.glob(f'{P}/sortie/societe/charges.*.md')):
    if f.endswith(('relecture.md', 'corrections.md')):
        continue
    t = open(f, encoding='utf-8').read()
    print(os.path.basename(f), len(t), 'marge', 40000 - len(t), 'nommée' if os.path.basename(f) in corps else 'NON NOMMÉE')
