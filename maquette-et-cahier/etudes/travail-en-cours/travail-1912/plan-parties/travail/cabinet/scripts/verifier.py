"""Vérifie decoupage/cabinet.json : chargement, réaffectations complètes, ids connus, boutons couverts, sous-puces."""
import csv, json, re
from collections import defaultdict
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
d = json.load(open(f'{P}/decoupage/cabinet.json', encoding='utf-8'))
pb = []
cles = {'groupe', 'parties', 'parties_d_autres_espaces', 'communs_proposes', 'ecrans', 'regles', 'remarques'}
if set(d) != cles:
    pb.append(f'clés : {set(d) ^ cles}')
cles_p = ['id', 'titre', 'espace', 'boutons', 'vient_de', 'description', 'paths', 'communs', 'lots']
sortes = {'entrée de menu', 'onglet du dossier', 'étape', 'sous-menu', 'page hors menu', 'page publique', 'sans bouton'}
ids = set()
for p in d['parties']:
    if list(p) != cles_p: pb.append(f"clés de {p.get('id')} : {list(p)}")
    if not re.fullmatch(r'cabinet/[a-z0-9-]+', p['id']): pb.append(f"id : {p['id']}")
    if p['id'] in ids: pb.append(f"double : {p['id']}")
    ids.add(p['id'])
    for b in p['boutons']:
        if set(b) != {'libelle', 'sorte', 'comptes'} or b['sorte'] not in sortes: pb.append(f"bouton de {p['id']} : {b}")
    for c in p['communs']:
        if not c.startswith('commun/'): pb.append(f"commun mal nommé : {c}")
    for l in p['lots']:
        if not re.fullmatch(r'L\d{2,3}', l): pb.append(f"lot : {l}")
for c in d['communs_proposes']:
    if set(c) != {'id', 'sujet', 'vient_de', 'paths', 'taille_estimee'}: pb.append(f"clés du commun {c['id']}")
    if c['taille_estimee'] > 40000: pb.append(f"commun trop grand : {c['id']}")
communs_ids = {c['id'] for c in d['communs_proposes']}
lignes = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
ecr = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
lid = {l['id']: l for l in lignes}
ech = {e['chemin']: e for e in ecr}
# doublons et ids connus
for k, cle in (('ecrans', 'chemin'), ('regles', 'id')):
    vus = set()
    for x in d[k]:
        if x[cle] in vus: pb.append(f'{k} en double : {x[cle]}')
        vus.add(x[cle])
for x in d['ecrans']:
    if x['chemin'] not in ech: pb.append(f"écran inconnu : {x['chemin']}")
for x in d['regles']:
    if x['id'] not in lid: pb.append(f"ligne inconnue : {x['id']}")
cibles_valides = ids | communs_ids | {'societe/charges', 'societe/tva', 'societe/ecritures'}
for k in ('ecrans', 'regles'):
    for x in d[k]:
        if x['partie'] not in cibles_valides: pb.append(f"{k} vers {x['partie']}")
# anciennes parties coupées : tout est réaffecté
anc = defaultdict(set)
for p in d['parties'] + d['communs_proposes']:
    for v in p['vient_de']:
        anc[v].add(p['id'])
re_e = {x['chemin']: x['partie'] for x in d['ecrans']}
re_r = {x['id']: x['partie'] for x in d['regles']}
coupees = sorted(a for a, c in anc.items() if len(c) > 1)
for a in coupees:
    for e in ecr:
        if e['partie proposée'] == a and e['chemin'] not in re_e: pb.append(f"écran non réaffecté de {a} : {e['chemin']}")
    for l in lignes:
        if l['partie_etude'] == a and l['id'] not in re_r: pb.append(f"ligne non réaffectée de {a} : {l['id']}")
# anciennes parties du cabinet : chacune a une suite
anciennes = {e['partie proposée'] for e in ecr if e['partie proposée'].startswith('cabinet/')} | {l['partie_etude'] for l in lignes if l['partie_etude'].startswith('cabinet/')}
sans = sorted(a for a in anciennes if a not in anc)
for a in sans:
    manque = [e['chemin'] for e in ecr if e['partie proposée'] == a and e['chemin'] not in re_e] + [l['id'] for l in lignes if l['partie_etude'] == a and l['id'] not in re_r]
    if manque: pb.append(f'ancienne partie sans suite et non réaffectée : {a} ({len(manque)})')
# ligne changée
if 'missions-du-cabinet.md:15' not in re_r: pb.append('missions-du-cabinet.md:15 (changée) absente de regles')
# boutons couverts
lib = set()
for p in d['parties']:
    for b in p['boutons']:
        lib.add(b['libelle'])
autres = ' '.join(x['bouton'] for x in d['parties_d_autres_espaces'])
menus = open(f'{P}/donnees/menus-par-compte.txt', encoding='utf-8').read().split('\n')
labels = set()
for i, l in enumerate(menus):
    if l.startswith("== ('cab'"):
        for x in menus[i + 1].split(' | ')[1:]:
            if not re.match(r'\d{4} ', x) and not x.startswith('Règles fiscales'):
                labels.add(x.strip())
labels.add('Méthodes du cabinet')
for l in open(f'{P}/donnees/onglets-du-dossier.txt', encoding='utf-8').read().split('\n')[1:]:
    if '· mir ·' in l or not l.strip(): continue
    for x in l.split(' · ')[-1].split(' | '):
        labels.add(x.strip())
non_couverts = sorted(x for x in labels if x not in lib and x not in autres and x != 'Stock et occasions')
for x in non_couverts: pb.append(f'bouton sans partie : {x}')
print('libellés relevés :', len(labels), '; couverts sauf « Stock et occasions » (onglet retiré)')
# sous-puces : mère et fille dans la même partie
part = {l['id']: l['partie_etude'] for l in lignes}
part.update(re_r)
for a in anciennes:
    if a in anc and len(anc[a]) == 1:
        for l in lignes:
            if l['partie_etude'] == a and l['id'] not in re_r: part[l['id']] = next(iter(anc[a]))
src = {}
def L(f):
    if f not in src: src[f] = open(f'/home/user/piliqiediteur/.claude/rules/{f}', encoding='utf-8').read().split('\n')
    return src[f]
def ind(t): return len(t) - len(t.lstrip(' '))
internes, croisees = [], []
for l in lignes:
    f, n = l['id'].rsplit(':', 1); n = int(n); s = L(f); t = s[n - 1]
    if ind(t) == 0 or not t.lstrip().startswith(('- ', '* ')): continue
    for k in range(n - 2, -1, -1):
        if s[k].strip() and ind(s[k]) < ind(t):
            m = f'{f}:{k + 1}'
            a1, a2 = part[l['id']], part.get(m)
            if a1 != a2 and (a1.startswith(('cabinet/',)) or (a2 or '').startswith('cabinet/') or a1 in communs_ids or a2 in communs_ids):
                ext = not (a1.startswith('cabinet/') or a1 in communs_ids) or not ((a2 or '').startswith('cabinet/') or a2 in communs_ids)
                (croisees if ext or ind(s[k]) == 0 else internes).append((l['id'], a1, m, a2, ind(s[k])))
            break
print('sous-puces séparées de leur mère, mère en retrait (règle dans une règle) :', len(internes))
for x in internes: print('  ', x)
print('sous-puces séparées d’un chapeau (mère au niveau 0) ou d’une mère d’un autre groupe :', len(croisees))
for x in croisees: print('  ', x)
print('anciennes coupées :', coupees)
print('anciennes sans suite :', sans)
print('écrans réaffectés', len(d['ecrans']), '; lignes réaffectées', len(d['regles']))
print(len(pb), 'problème(s)')
for x in pb: print(' -', x)
