import json, re
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
R = '/home/user/piliqiediteur/.claude/rules'
pid = 'societe/charges'
src = {}
def s(f):
    if f not in src: src[f] = open(f'{R}/{f}', encoding='utf-8').read().split('\n')
    return src[f]
def ind(t): return len(t) - len(t.lstrip(' '))
def parent(i):
    f, n = i.rsplit(':', 1); n = int(n); L = s(f); t = L[n-1]
    if not t.lstrip().startswith(('- ', '* ')) or ind(t) == 0: return None
    for k in range(n-2, -1, -1):
        if L[k].strip() and ind(L[k]) < ind(t): return f'{f}:{k+1}'
partie_de = {}
for l in open(f'{P}/donnees/regles-par-partie.tsv', encoding='utf-8'):
    c = l.rstrip('\n').split('\t')
    if len(c) >= 2: partie_de[c[0]] = c[1]
att = [i for i, p in partie_de.items() if p == pid]
G = json.load(open(f'{P}/sortie/societe/charges.regles.json', encoding='utf-8'))
vues = [i for g in G for i in g['ids']]
pb = []
if len(vues) != len(set(vues)): pb.append('doublons')
if set(att) != set(vues): pb.append(('écart', set(att) ^ set(vues)))
for g in G:
    for k, i in enumerate(g['ids']):
        m = parent(i)
        if m is None: continue
        if partie_de.get(m) != pid: pb.append(('mère ailleurs', i, m)); continue
        if m not in g['ids'][:k]: pb.append(('mère pas avant', i, m))
corps = open(f'{P}/sortie/societe/charges.md', encoding='utf-8').read()
if corps.count('<!-- RÈGLES -->') != 1: pb.append('marque')
bloc = []
for g in G:
    if g.get('sous_titre', '').strip(): bloc.append(f"### {g['sous_titre'].strip()}\n")
    for i in g['ids']:
        f, n = i.rsplit(':', 1); bloc.append(s(f)[int(n)-1])
    bloc.append('')
texte = corps.replace('<!-- RÈGLES -->', '\n'.join(bloc).rstrip('\n'))
for n in ('## 1.', '## 2.', '## 3.', '## 4.', '## 5.', '## 6.', '## 7.', '## 8.', '## 9.'):
    if n not in texte: pb.append(('section', n))
for suf in ('ecrans', 'donnees'):
    a = f'{P}/sortie/societe/charges.{suf}.md'
    try:
        t = open(a, encoding='utf-8').read(); print(suf, len(t))
        if len(t) >= 40000: pb.append(('annexe trop longue', suf))
    except FileNotFoundError: print(suf, 'absente')
    if f'charges.{suf}.md' not in texte: pb.append(('annexe non nommée', suf))
for mot in ('claude-', 'opus', 'sonnet', 'haiku', '@'):
    for nom, t in (('principal', corps),):
        if mot in t.lower(): pb.append(('mot interdit', mot, nom))
print('corps', len(corps), 'assemblé', len(texte), 'lignes', len(vues))
print('problèmes', pb)
# boutons de l'annexe et textes des lignes
import re as _re
ann = open(f'{P}/sortie/societe/charges.ecrans.md', encoding='utf-8').read()
somme = sum(int(x) for x in _re.findall(r'Boutons \((\d+)\)', ann))
print('boutons annexe', somme, 'écrans', len(_re.findall(r'^- \*\*[A-Z][0-9a-z.]+\*\* ·', ann, _re.M)))
txt = {}
for l in open(f'{P}/donnees/regles-par-partie.tsv', encoding='utf-8'):
    c = l.rstrip('\n').split('\t')
    if len(c) >= 3: txt[c[0]] = c[2]
diff = [i for i in vues if txt.get(i, '').strip() != s(i.rsplit(':', 1)[0])[int(i.rsplit(':', 1)[1]) - 1].strip()]
print('lignes changées depuis le relevé', diff)
