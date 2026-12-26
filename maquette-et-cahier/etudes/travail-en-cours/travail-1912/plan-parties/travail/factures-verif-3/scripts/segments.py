import re, os, sys
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
O = P + '/travail/factures-correction-2/avant-origine'
S = P + '/sortie/etablissement'
def lire(d, noms):
    return {n: open(f'{d}/{n}', encoding='utf-8').read() for n in noms if os.path.exists(f'{d}/{n}')}
orig = lire(O, ['factures.md','factures.ecrans.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md'])
cur = lire(S, ['factures.md','factures.ecrans.md','factures.ecrans-2.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md','factures.donnees-4.md','factures.noms.tsv','factures.tables-proposees.json'])
def norm(s):
    s = s.replace('`','').replace('’',"'").replace('\u202f',' ').replace('\xa0',' ')
    s = re.sub(r'\*\*', '', s)
    s = re.sub(r'\s+', ' ', s).strip().lower()
    return s
def segs(t):
    out = []
    for l in t.split('\n'):
        l = l.strip()
        if not l or l.startswith('---') or l.startswith('|---'): continue
        for p in re.split(r'(?<=[.;])\s+|\s+;\s+|\s*\|\s*', l):
            p = norm(p.strip(' -;.|'))
            if len(p) >= 25: out.append(p)
    return out
C = norm('\n'.join(cur.values()))
cur_segs = set()
for t in cur.values(): cur_segs.update(segs(t))
def mots(s): return set(w for w in re.findall(r'[a-z0-9_àâçéèêëîïôûùüÿœ:.]+', s) if len(w) > 3)
cur_list = [(s, mots(s)) for s in cur_segs]
# index inversé
from collections import defaultdict
inv = defaultdict(set)
for i,(s,m) in enumerate(cur_list):
    for w in m: inv[w].add(i)
manque = []
for n, t in orig.items():
    for s in segs(t):
        if s in C: continue
        m = mots(s)
        if not m: continue
        cand = defaultdict(int)
        for w in m:
            for i in inv.get(w, ()): cand[i] += 1
        best = 0; bs = ''
        for i, k in cand.items():
            sc = k / len(m)
            if sc > best: best, bs = sc, cur_list[i][0]
        # mots absents de tout le texte actuel
        absents = sorted(w for w in m if w not in C)
        manque.append((best, n, s, bs, absents))
manque.sort()
seuil = float(sys.argv[1]) if len(sys.argv) > 1 else 0.7
print('segments absents mot pour mot :', len(manque), '; sous le seuil', seuil, ':', sum(1 for x in manque if x[0] < seuil))
for best, n, s, bs, absents in manque:
    if best < seuil:
        print(f'\n[{best:.2f}] {n} :: {s}\n   ≈ {bs[:250]}\n   mots absents partout : {absents}')
