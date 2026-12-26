import os, re, glob, collections, csv, sys
RULES = '/home/user/piliqiediteur/.claude/rules'
OUT = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
files = sorted(os.path.relpath(f, RULES) for f in glob.glob(os.path.join(RULES, '*.md'))) + ['laravel-boost/laravel-boost.md']
bps = collections.defaultdict(list)
for l in open('bp.tsv', encoding='utf-8'):
    l = l.rstrip('\n')
    if not l: continue
    f, n, p = l.split('\t')
    bps[f].append((int(n), p))
missing = [f for f in files if f not in bps]
extra = [f for f in bps if f not in files]
if missing or extra:
    print('MANQUE', missing, 'INCONNU', extra); sys.exit(1)
rows = []
for f in files:
    bl = sorted(bps[f])
    if len(set(n for n, _ in bl)) != len(bl): print('doublon', f); sys.exit(1)
    lines = open(os.path.join(RULES, f), encoding='utf-8').read().split('\n')
    for i, l in enumerate(lines, 1):
        if not l.strip(): continue
        part = 'en-tête'
        for n, p in bl:
            if n <= i: part = p
            else: break
        txt = l.strip().replace('\t', ' ')[:60]
        rows.append((f, i, part, txt, len(l) + 1))
with open(os.path.join(OUT, 'regles-par-partie.tsv'), 'w', encoding='utf-8') as o:
    o.write('fichier\tligne\tpartie proposée\tdébut de la ligne (60 caractères)\n')
    for f, i, p, t, _ in rows:
        o.write('%s\t%d\t%s\t%s\n' % (f, i, 'commun:' + p[len('commun/'):] if p.startswith('commun/') else p, t))
    lus = 0
    for f in files:
        with open(os.path.join(RULES, f), encoding='utf-8') as fh:
            lus += sum(1 for l in fh if l.strip())
    n = len(rows)
    nent = sum(1 for r in rows if r[2] == 'en-tête')
    o.write('# contrôle\tlignes lues (non vides, %d fichiers) = %d\tlignes rangées = %d (dont %d en-têtes de fichier)\t%s\n' % (len(files), lus, n, nent, 'égal' if lus == n else 'DIFFÉRENT'))
# sizes per partie
size = collections.Counter(); cnt = collections.Counter(); src = collections.defaultdict(lambda: collections.defaultdict(list))
for f, i, p, t, ln in rows:
    size[p] += ln; cnt[p] += 1; src[p][f].append(i)
import json
json.dump({'size': size, 'cnt': cnt, 'src': {p: {f: v for f, v in d.items()} for p, d in src.items()}}, open('regles-stats.json', 'w'), ensure_ascii=False)
print('lignes', len(rows))
for p in sorted(size, key=lambda x: -size[x]): print('%6d %4d %s' % (size[p], cnt[p], p))
