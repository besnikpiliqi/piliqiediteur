"""Copie en lecture seule de outils/appliquer_decoupage.py : calcule les problèmes sans écrire aucun fichier."""
import csv, glob, json, os, re, sys
from collections import Counter, defaultdict
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
problemes = []
def pb(m): problemes.append(m)
groupes = {}
for f in sorted(glob.glob(f'{P}/decoupage/*.json')):
    groupes[os.path.basename(f)[:-5]] = json.load(open(f, encoding='utf-8'))
parties = {}
for g, d in groupes.items():
    for p in d.get('parties', []):
        if p['id'] in parties:
            pb(f"partie en double : {p['id']} ({parties[p['id']]['_groupe']} et {g})")
        p['_groupe'] = g
        parties[p['id']] = p
    for c in d.get('communs_proposes', []):
        cid = c['id'] if c['id'].startswith('commun/') else 'commun/' + c['id'].split(':')[-1]
        if cid in parties and parties[cid].get('_commun'):
            pb(f'commun proposé en double : {cid} ({parties[cid]["_groupe"]} et {g})')
        if cid in parties and not parties[cid].get('_commun'):
            pb(f'commun proposé {cid} ({g}) écrase la partie à bouton du même nom ({parties[cid]["_groupe"]})')
        parties[cid] = {'id': cid, 'titre': c.get('sujet', ''), 'espace': 'commun', 'vient_de': c.get('vient_de', []), 'paths': c.get('paths', []), '_groupe': g, '_commun': True}
anc = defaultdict(set)
for pid, p in parties.items():
    for v in p.get('vient_de', []):
        anc[v.replace('commun/', 'commun:') if v.startswith('commun/') and not v.startswith('commun:') else v].add(pid)
        anc[v].add(pid)
reaff_r, reaff_e = {}, {}
src_r, src_e = {}, {}
for g, d in groupes.items():
    for r in d.get('regles', []):
        if r['id'] in reaff_r and reaff_r[r['id']] != r['partie']:
            pb(f"ligne réaffectée deux fois : {r['id']} → {reaff_r[r['id']]} ({src_r[r['id']]}) et {r['partie']} ({g})")
        reaff_r[r['id']] = r['partie']; src_r[r['id']] = g
    for e in d.get('ecrans', []):
        if e['chemin'] in reaff_e and reaff_e[e['chemin']] != e['partie']:
            pb(f"écran réaffecté deux fois : {e['chemin']} → {reaff_e[e['chemin']]} ({src_e[e['chemin']]}) et {e['partie']} ({g})")
        reaff_e[e['chemin']] = e['partie']; src_e[e['chemin']] = g
for pid in set(reaff_r.values()) | set(reaff_e.values()):
    if pid not in parties:
        pb(f'réaffectation vers une partie inconnue : {pid}')
def nouvelle(a, ex, quoi):
    if ex: return ex
    c = anc.get(a, set())
    if len(c) == 1: return next(iter(c))
    if not c: pb(f'{quoi} : ancienne partie « {a} » dans aucun vient_de')
    else: pb(f'{quoi} : ancienne partie « {a} » coupée en {sorted(c)} sans réaffectation')
    return ''
lignes = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
ids = {l['id'] for l in lignes}
for i in reaff_r:
    if i not in ids: pb(f'réaffectation d’une ligne inconnue : {i}')
sortie_r = []
for l in lignes:
    if l['partie_etude'] == 'en-tête' and l['id'] not in reaff_r:
        sortie_r.append([l['id'], 'en-tête', l['texte']]); continue
    sortie_r.append([l['id'], nouvelle(l['partie_etude'], reaff_r.get(l['id']), f"ligne {l['id']}"), l['texte']])
_src = {}
def lf(f):
    if f not in _src: _src[f] = open(f'/home/user/piliqiediteur/.claude/rules/{f}', encoding='utf-8').read().split('\n')
    return _src[f]
_partie = {r[0]: r[1] for r in sortie_r}
souspuces = []
for i, pid in _partie.items():
    f, n = i.rsplit(':', 1); s = lf(f); n = int(n)
    if n > len(s): pb(f'ligne {i} absente'); continue
    li = s[n-1]; ind = len(li) - len(li.lstrip(' '))
    if ind == 0 or not li.lstrip().startswith(('- ', '* ')): continue
    for k in range(n-2, -1, -1):
        if s[k].strip() and len(s[k]) - len(s[k].lstrip(' ')) < ind:
            m = f'{f}:{k+1}'
            if _partie.get(m) != pid: souspuces.append((i, pid, m, _partie.get(m, 'aucune')))
            break
ecr = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
chemins = {e['chemin'] for e in ecr}
for c in reaff_e:
    if c not in chemins: pb(f'réaffectation d’un écran inconnu : {c} → {reaff_e[c]} ({src_e[c]})')
sortie_e = []
for e in ecr:
    sortie_e.append([e['chemin'], e['code'], nouvelle(e['partie proposée'], reaff_e.get(e['chemin']), f"écran {e['chemin']}"), e['titre'], e['écran de la galerie'], e['état']])
anciennes = {l['partie_etude'] for l in lignes if l['partie_etude'] not in ('en-tête', '')} | {e['partie proposée'] for e in ecr}
for a in sorted(anciennes):
    if a not in anc: pb(f'ancienne partie sans suite : {a}')
nr = Counter(r[1] for r in sortie_r); ne = Counter(e[2] for e in sortie_e)
for pid, p in parties.items():
    if not p.get('_commun') and not nr.get(pid) and not ne.get(pid):
        pb(f'partie vide (ni règle ni écran) : {pid} ({p["_groupe"]})')
print(len([p for p in parties.values() if not p.get('_commun')]), 'parties', len([p for p in parties.values() if p.get('_commun')]), 'communs', len(problemes), 'problèmes', len(souspuces), 'sous-puces séparées')
for m in problemes: print(m)
json.dump({'regles': {r[0]: r[1] for r in sortie_r}, 'ecrans': {e[0]: e[2] for e in sortie_e}, 'souspuces': souspuces, 'anciennes': sorted(anciennes)}, open(f'{P}/travail-critique-final/resultat.json', 'w', encoding='utf-8'), ensure_ascii=False)
