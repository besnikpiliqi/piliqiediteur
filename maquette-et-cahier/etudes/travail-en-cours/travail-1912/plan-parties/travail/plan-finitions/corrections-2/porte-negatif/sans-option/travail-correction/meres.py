"""Affiche chaque ligne mère candidate et ses sous-puces directes, avec leur partie (lecture seule)."""
import csv
import sys

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
R = '/home/user/piliqiediteur/.claude/rules'
partie = {r['id']: r['partie'] for r in csv.DictReader(open(f'{P}/donnees/regles-par-partie.tsv', encoding='utf-8'), delimiter='\t')}
for mid in sys.argv[1:]:
    f, n = mid.rsplit(':', 1)
    n = int(n)
    src = open(f'{R}/{f}', encoding='utf-8').read().split('\n')
    m = src[n - 1]
    ind = len(m) - len(m.lstrip(' '))
    print(f'=== {mid} [{partie.get(mid)}] {m.strip()[:400]}')
    child = None
    for k in range(n, len(src)):
        l = src[k]
        if not l.strip():
            if k + 1 < len(src) and src[k + 1].strip() and (len(src[k + 1]) - len(src[k + 1].lstrip(' '))) <= ind:
                break
            continue
        i = len(l) - len(l.lstrip(' '))
        if i <= ind:
            break
        if child is None:
            child = i
        if i == child:
            print(f'   :{k + 1} [{partie.get(f"{f}:{k + 1}")}] {l.strip()[:170]}')
