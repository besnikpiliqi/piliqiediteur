import csv, json, sys
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
lignes = {l['id']: l for l in csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t')}
calc = json.load(open(sys.argv[1] if sys.argv[1].endswith('.json') else 'calcul-origine.json'))
args = sys.argv[2:] if sys.argv[1].endswith('.json') else sys.argv[1:]
dest = calc['dest_r']
for a in args:
    f, r = a.split(':')
    x, y = (r.split('-') + [r])[:2]
    src = open(f'/home/user/piliqiediteur/.claude/rules/{f}', encoding='utf-8').read().split('\n')
    for n in range(int(x), min(int(y), len(src)) + 1):
        i = f'{f}:{n}'
        l = lignes.get(i)
        t = src[n-1]
        ind = len(t) - len(t.lstrip(' '))
        if not t.strip():
            continue
        print(f"{i:45} ind{ind} [{l['partie_etude'] if l else '-'} -> {dest.get(i,'(défaut)')}] {l['etat'] if l else ''} len{len(t)} :: {t.strip()[:160]}")
