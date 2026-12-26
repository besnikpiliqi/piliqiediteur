import csv, json, os, re, collections, sys
ICI = os.path.dirname(os.path.abspath(__file__))
B = os.path.dirname(ICI)
def lire(n):
    with open(os.path.join(B, n), encoding='utf-8') as fh:
        r = list(csv.reader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))
    return r[0], r[1:]
lignes = collections.defaultdict(list)  # (fichier, ligne) -> [(releve, sorte, change, raison, extrait)]
tables = []
for nom in 'ABCD':
    h, rows = lire(f'releve-{nom}.tsv')
    for r in rows:
        if len(r) < 6: r = r + [''] * (6 - len(r))
        f, l, ex, so, ch, ra = r[:6]
        if not f.endswith('.md'):
            tables.append((nom, f, l, ex, so, ch, ra)); continue
        f = os.path.basename(f)
        try: l = int(re.match(r'\d+', l).group())
        except Exception: continue
        if f == 'tables-de-la-base-suite.md' and nom in 'ABCD' and l > 27:
            l -= 1
        lignes[(f, l)].append((nom, so, ch, ra, ex))
json.dump({'lignes': {f'{k[0]}:{k[1]}': v for k, v in lignes.items()}, 'tables': tables}, open(os.path.join(ICI, 'releves.json'), 'w', encoding='utf-8'), ensure_ascii=False)
rap = json.load(open(os.path.join(ICI, 'rapport.json'), encoding='utf-8'))
faits = {(r['fichier'], r['ligne']) for r in rap}
print('lignes relevées', len(lignes), 'tables', len(tables), 'changées par moi', len(faits), 'changées non relevées', len(faits - set(lignes)))
fortes = {'écart', 'copie', 'table à part', 'comptabilité en double', 'adm1'}
reste = []
for k, v in sorted(lignes.items()):
    if k in faits: continue
    so = {x[1] for x in v}
    if so & fortes:
        reste.append((k, v))
print('relevées écart/copie/adm1/double non changées', len(reste))
with open(os.path.join(ICI, 'a-revoir.txt'), 'w', encoding='utf-8') as out:
    for k, v in reste:
        out.write(f'== {k[0]}:{k[1]}\n')
        for x in v:
            out.write(f'  [{x[0]}] {x[1]} | {x[2][:300]}\n')
