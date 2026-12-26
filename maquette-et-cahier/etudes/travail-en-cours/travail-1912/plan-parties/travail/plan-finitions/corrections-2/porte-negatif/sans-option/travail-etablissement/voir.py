import csv, sys
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
L = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
part = {l['id']: l['partie_etude'] for l in L}
src = {}
def lignes(f):
    if f not in src:
        src[f] = open(f'/home/user/piliqiediteur/.claude/rules/{f}', encoding='utf-8').read().split('\n')
    return src[f]
def mere(i):
    f, n = i.rsplit(':', 1); n = int(n); s = lignes(f); l = s[n-1]
    ind = len(l) - len(l.lstrip(' '))
    if ind == 0 or not l.lstrip().startswith(('- ', '* ')):
        return None
    for k in range(n-2, -1, -1):
        if s[k].strip() and len(s[k]) - len(s[k].lstrip(' ')) < ind:
            return f'{f}:{k+1}'
w = int(sys.argv[2]) if len(sys.argv) > 2 else 140
for l in L:
    if l['partie_etude'] == sys.argv[1]:
        t = l['texte']; ind = len(t) - len(t.lstrip(' '))
        m = mere(l['id'])
        mp = '' if m is None else (m if part.get(m) == l['partie_etude'] else f'{m}[{part.get(m)}]')
        print(f"{l['id']}\t{ind}\t{mp}\t{t.strip()[:w]}")
