import csv, json, collections, re
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
W = f'{P}/travail-etablissement'
d = json.load(open(f'{P}/decoupage/etablissement.json', encoding='utf-8'))
assert set(d) == {'groupe', 'parties', 'parties_d_autres_espaces', 'communs_proposes', 'ecrans', 'regles', 'remarques'}, set(d)
lignes = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
ecrans = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
part_r = {l['id']: l['partie_etude'] for l in lignes}
texte = {l['id']: l['texte'] for l in lignes}
part_e = {e['chemin']: e['partie proposée'] for e in ecrans}
pb = []
ids = [p['id'] for p in d['parties']]
cids = [c['id'] for c in d['communs_proposes']]
for p in d['parties']:
    if not re.fullmatch(r'etablissement/[a-z0-9-]+', p['id']): pb.append('id ' + p['id'])
    for k in ('id', 'titre', 'espace', 'boutons', 'vient_de', 'description', 'paths', 'communs', 'lots'):
        if k not in p: pb.append(f'{p["id"]} sans {k}')
    for b in p['boutons']:
        if set(b) != {'libelle', 'sorte', 'comptes'}: pb.append(f'bouton {b}')
        if b['sorte'] not in ('entrée de menu', 'onglet du dossier', 'étape', 'sous-menu', 'page hors menu', 'page publique', 'sans bouton'): pb.append('sorte ' + b['sorte'])
    for l in p['lots']:
        if not re.fullmatch(r'L\d+', l): pb.append('lot ' + l)
    for c in p['communs']:
        if not c.startswith('commun/'): pb.append('commun ' + c)
assert len(ids) == len(set(ids))
cibles = set(ids) | set(cids)
# ancienne -> nouvelles (mon fichier seul)
anc = collections.defaultdict(set)
for x in d['parties'] + d['communs_proposes']:
    for v in x['vient_de']:
        anc[v].add(x['id'])
rr = {}
for r in d['regles']:
    if r['id'] in rr: pb.append('ligne en double ' + r['id'])
    rr[r['id']] = r['partie']
    if r['id'] not in part_r: pb.append('ligne inconnue ' + r['id'])
    if r['partie'] not in cibles: pb.append('cible inconnue ' + r['partie'])
ee = {}
for e in d['ecrans']:
    if e['chemin'] in ee: pb.append('écran en double ' + e['chemin'])
    ee[e['chemin']] = e['partie']
    if e['chemin'] not in part_e: pb.append('écran inconnu ' + e['chemin'])
    if e['partie'] not in cibles: pb.append('cible inconnue ' + e['partie'])
coupees = [a for a, s in anc.items() if len(s) > 1]
for a in coupees:
    for l in lignes:
        if l['partie_etude'] == a and l['id'] not in rr: pb.append(f'{a} : ligne non réaffectée {l["id"]}')
    for e in ecrans:
        if e['partie proposée'] == a and e['chemin'] not in ee: pb.append(f'{a} : écran non réaffecté {e["chemin"]}')
# chaque ancienne partie de l'établissement a une suite
anciennes = {l['partie_etude'] for l in lignes if l['partie_etude'].startswith('etablissement/')} | {e['partie proposée'] for e in ecrans if e['partie proposée'].startswith('etablissement/')}
for a in sorted(anciennes):
    if a not in anc: pb.append('ancienne sans suite ' + a)
# cohérence : une destination explicite vers X implique X dans vient_de de l'ancienne
for i, x in rr.items():
    if x not in anc.get(part_r[i], set()): pb.append(f'{i} vers {x} sans vient_de {part_r[i]}')
for c, x in ee.items():
    if x not in anc.get(part_e[c], set()): pb.append(f'{c} vers {x} sans vient_de {part_e[c]}')
# nouvelle partie de chaque ligne (simulation du script du coordinateur, autres groupes = ancienne partie)
def nouvelle_r(i):
    if i in rr: return rr[i]
    a = part_r[i]
    if a == 'en-tête': return 'en-tête'
    s = anc.get(a)
    if s and len(s) == 1: return next(iter(s))
    return a
newp = {i: nouvelle_r(i) for i in part_r}
# libellés
labels = json.load(open(f'{W}/labels-etab.json', encoding='utf-8'))
couverts = {b['libelle'] for p in d['parties'] for b in p['boutons']} | {a['bouton'] for a in d['parties_d_autres_espaces']}
for lab in labels:
    if lab not in couverts: pb.append('libellé sans partie : ' + lab)
# mères
src = {}
def fl(f):
    if f not in src: src[f] = open(f'/home/user/piliqiediteur/.claude/rules/{f}', encoding='utf-8').read().split('\n')
    return src[f]
def mere(i):
    f, n = i.rsplit(':', 1); n = int(n); s = fl(f); l = s[n - 1]
    ind = len(l) - len(l.lstrip(' '))
    if ind == 0 or not l.lstrip().startswith(('- ', '* ')): return None
    for k in range(n - 2, -1, -1):
        if s[k].strip() and len(s[k]) - len(s[k].lstrip(' ')) < ind: return f'{f}:{k + 1}'
mes = set(ids) | set(cids)
nouv, base = [], 0
for i in part_r:
    m = mere(i)
    if not m: continue
    avant = part_r.get(m) != part_r[i]
    apres = newp.get(m) != newp[i]
    if apres and (newp[i] in mes or newp.get(m) in mes):
        f, n = m.rsplit(':', 1)
        niveau0 = fl(f)[int(n) - 1].startswith('- ')
        nouv.append((i, newp[i], m, newp.get(m), 'avant aussi' if avant else 'NOUVEAU', 'titre de fichier' if niveau0 else 'BLOC'))
c = collections.Counter((x[4], x[5]) for x in nouv)
print('paires mère/sous-puce séparées touchant mes parties :', dict(c))
for x in nouv:
    if x[5] == 'BLOC' or x[4] == 'NOUVEAU':
        print('  ', x)
# tailles
taille = collections.Counter()
for i, p in newp.items():
    taille[p] += len(texte[i]) + 1
print('tailles :')
for x in sorted(mes, key=lambda k: -taille[k]):
    nl = sum(1 for v in newp.values() if v == x)
    print(f'  {x}\t{nl} lignes\t{taille[x]}')
ne = collections.Counter(ee.get(c) or (next(iter(anc[a])) if len(anc.get(a, ())) == 1 else a) for c, a in part_e.items())
for x in ids:
    if ne[x] == 0 and not any(v == x for v in newp.values()): pb.append('partie vide ' + x)
print('écrans par partie :', {x: ne[x] for x in ids})
print('nb_ecrans', len(d['ecrans']), 'nb_regles', len(d['regles']), 'coupées', sorted(coupees))
print('PROBLÈMES', len(pb))
for x in pb[:60]: print('  ', x)
