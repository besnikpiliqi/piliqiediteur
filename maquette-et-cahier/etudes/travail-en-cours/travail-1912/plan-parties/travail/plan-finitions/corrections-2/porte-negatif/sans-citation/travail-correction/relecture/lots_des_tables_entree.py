"""Compare, pour chaque table tenue, les lots de sa partie et les lots de cahier/5 qui la nomment en « Ce que le lot
écrit » ou dans le « But » (création) ; liste les tables dont aucun de ces lots n'est porté par la partie."""
import csv
import json
import re
import sys

P = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
C5 = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/5-plan-de-construction.md'
texte = open(C5, encoding='utf-8').read().split('\n')
lots = {}
cour = None
for l in texte:
    m = re.match(r'^#### (L\d+) ·', l)
    if m:
        cour = m.group(1)
        lots[cour] = []
        continue
    if l.startswith('### ') or l.startswith('## '):
        cour = None
    if cour:
        lots[cour].append(l)
import glob
proprio = {r['table']: r['partie'] for r in csv.DictReader(open(f'{P}/donnees/tables-par-partie.tsv', encoding='utf-8'),
                                                          delimiter='\t')}
lots_partie = {}
for f in glob.glob(f'{P}/decoupage/*.json'):
    for p in json.load(open(f, encoding='utf-8'))['parties']:
        lots_partie[p['id']] = p.get('lots', [])
ecarts = []
for t, pid in sorted(proprio.items()):
    if pid not in lots_partie:
        continue
    vus = set()
    for lot, ls in lots.items():
        for l in ls:
            if f'`{t}`' in l and (l.startswith('- **Ce que le lot écrit**') or l.startswith('  - ') or
                                   l.startswith("- **But**") or l.startswith("- **Entrée**")):
                vus.add(lot)
    if vus and not vus & set(lots_partie[pid]):
        ecarts.append((t, pid, sorted(lots_partie[pid]), sorted(vus)))
for e in ecarts:
    print(*e, sep=' | ')
print('écarts :', len(ecarts))
