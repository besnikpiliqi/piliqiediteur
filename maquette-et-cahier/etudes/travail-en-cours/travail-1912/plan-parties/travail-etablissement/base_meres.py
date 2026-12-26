import csv, collections
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
L = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
part = {l['id']: l['partie_etude'] for l in L}
src = {}
def lignes(f):
    if f not in src:
        src[f] = open(f'/home/user/piliqiediteur/.claude/rules/{f}', encoding='utf-8').read().split('\n')
    return src[f]
c = collections.Counter(); meres = collections.Counter()
for i, p in part.items():
    f, n = i.rsplit(':', 1); n = int(n); s = lignes(f); l = s[n-1]
    ind = len(l) - len(l.lstrip(' '))
    if ind == 0 or not l.lstrip().startswith(('- ', '* ')):
        continue
    for k in range(n-2, -1, -1):
        if s[k].strip() and len(s[k]) - len(s[k].lstrip(' ')) < ind:
            m = f'{f}:{k+1}'
            if part.get(m) != p:
                c[(p.split('/')[0] if '/' in p else p)] += 1
                meres[(m, part.get(m))] += 1
            break
print(sum(c.values()), c.most_common())
for (m, pm), v in meres.most_common(40):
    if 'etablissement' in str(pm) or True:
        print(v, m, pm)
