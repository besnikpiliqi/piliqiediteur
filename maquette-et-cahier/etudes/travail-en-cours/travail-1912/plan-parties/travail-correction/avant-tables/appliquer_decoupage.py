"""Applique le découpage par bouton (decoupage/*.json) aux lignes de règles et aux écrans.

Sorties :
- donnees/parties.json : la liste des parties et des fichiers communs, fusionnée ;
- donnees/regles-par-partie.tsv : chaque ligne de règle et sa nouvelle partie ;
- donnees/ecrans-par-partie.tsv : chaque écran et sa nouvelle partie ;
- donnees/porte-decoupage.txt : le contrôle (0 problème attendu).

Clés lues dans tous les fichiers du découpage, en plus des parties, des écrans et des lignes :
- « meres_titres » : lignes mères-titres dont une sous-puce peut aller dans une autre partie ; toute autre sous-puce
  séparée de sa mère est un problème, comme une mère de la liste qui n'a aucune sous-puce séparée ;
- « ecrans_hors_releve » : pages absentes du relevé des écrans (site public), comptées pour leur partie ;
- « lots_transversaux » : lots de cahier/5 sans partie (outillage, CI, hébergement) ; un lot de cahier/5 qui n'est ni
  dans une partie ni dans cette liste est un problème, hors les lots retirés (« — retiré » dans leur titre).
Un écran dont l'ancienne partie est « aucune (retirée) » va dans la partie « retirée », sauf s'il est réaffecté ;
les lignes de pied du relevé, qui commencent par « # », ne sont pas des écrans.
"""
import csv
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier'
CAHIER5 = f'{M}/cahier/5-plan-de-construction.md'
RETIREE = 'aucune (retirée)'
problemes = []


def pb(msg):
    problemes.append(msg)


groupes = {}
for f in sorted(glob.glob(f'{P}/decoupage/*.json')):
    groupes[os.path.basename(f)[:-5]] = json.load(open(f, encoding='utf-8'))

parties = {}
for g, d in groupes.items():
    for p in d.get('parties', []):
        if p['id'] in parties:
            pb(f"partie en double : {p['id']} ({parties[p['id']]['_groupe']} et {g})")
        if not re.fullmatch(r'(acces|etablissement|societe|cabinet|editeur|site-public|commun)/[a-z0-9-]+', p['id']):
            pb(f"identifiant mal formé : {p['id']}")
        p['_groupe'] = g
        parties[p['id']] = p
    for c in d.get('communs_proposes', []):
        cid = c['id'] if c['id'].startswith('commun/') else 'commun/' + c['id'].split(':')[-1]
        if cid in parties and parties[cid].get('_commun'):
            pb(f'commun proposé en double : {cid}')
        parties[cid] = {'id': cid, 'titre': c.get('sujet', ''), 'espace': 'commun', 'vient_de': c.get('vient_de', []),
                        'paths': c.get('paths', []), '_groupe': g, '_commun': True}

# clés lues dans tous les fichiers du découpage
meres_titres = set()
ecrans_hors_releve = []
lots_transversaux = {}
for g, d in groupes.items():
    for m in d.get('meres_titres', []):
        if m in meres_titres:
            pb(f'mère-titre en double : {m}')
        meres_titres.add(m)
    for e in d.get('ecrans_hors_releve', []):
        ecrans_hors_releve.append(e)
    for x in d.get('lots_transversaux', []):
        if x['lot'] in lots_transversaux:
            pb(f"lot transversal en double : {x['lot']}")
        if not x.get('sujet'):
            pb(f"lot transversal sans sujet : {x['lot']}")
        lots_transversaux[x['lot']] = x.get('sujet', '')

# ancienne partie -> nouvelles parties
anc = defaultdict(set)
for pid, p in parties.items():
    for v in p.get('vient_de', []):
        anc[v.replace('commun/', 'commun:') if v.startswith('commun/') and not v.startswith('commun:') else v].add(pid)
        anc[v].add(pid)

reaff_r, reaff_e = {}, {}
for g, d in groupes.items():
    for r in d.get('regles', []):
        if r['id'] in reaff_r and reaff_r[r['id']] != r['partie']:
            pb(f"ligne réaffectée deux fois : {r['id']} → {reaff_r[r['id']]} et {r['partie']}")
        reaff_r[r['id']] = r['partie']
    for e in d.get('ecrans', []):
        if e['chemin'] in reaff_e and reaff_e[e['chemin']] != e['partie']:
            pb(f"écran réaffecté deux fois : {e['chemin']} → {reaff_e[e['chemin']]} et {e['partie']}")
        reaff_e[e['chemin']] = e['partie']

for pid in set(reaff_r.values()) | set(reaff_e.values()):
    if pid not in parties:
        pb(f'réaffectation vers une partie inconnue : {pid}')


def nouvelle(ancienne, explicite, quoi):
    if explicite:
        return explicite
    cibles = anc.get(ancienne, set())
    if len(cibles) == 1:
        return next(iter(cibles))
    if not cibles:
        pb(f'{quoi} : ancienne partie « {ancienne} » dans aucun vient_de')
    else:
        pb(f'{quoi} : ancienne partie « {ancienne} » coupée en {sorted(cibles)} sans réaffectation')
    return ''


# règles
lignes = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
ids = {l['id'] for l in lignes}
for i in reaff_r:
    if i not in ids:
        pb(f'réaffectation d’une ligne inconnue : {i}')
sortie_r = []
for l in lignes:
    if l['partie_etude'] == 'en-tête' and l['id'] not in reaff_r:
        sortie_r.append([l['id'], 'en-tête', l['texte']])
        continue
    n = nouvelle(l['partie_etude'], reaff_r.get(l['id']), f"ligne {l['id']}")
    sortie_r.append([l['id'], n, l['texte']])
# une sous-puce reste dans la partie de sa ligne mère
_src = {}


def _lignes_fichier(fichier):
    if fichier not in _src:
        _src[fichier] = open(f'/home/user/piliqiediteur/.claude/rules/{fichier}', encoding='utf-8').read().split('\n')
    return _src[fichier]


_partie = {r[0]: r[1] for r in sortie_r}
for m in sorted(meres_titres):
    if m not in _partie:
        pb(f'mère-titre inconnue : {m}')
meres_servies = set()
for i, pid in _partie.items():
    fichier, n = i.rsplit(':', 1)
    src = _lignes_fichier(fichier)
    n = int(n)
    if n > len(src):
        pb(f'ligne {i} absente du fichier actuel')
        continue
    ligne = src[n - 1]
    ind = len(ligne) - len(ligne.lstrip(' '))
    if ind == 0 or not ligne.lstrip().startswith(('- ', '* ')):
        continue
    for k in range(n - 2, -1, -1):
        if src[k].strip() and len(src[k]) - len(src[k].lstrip(' ')) < ind:
            mere = f'{fichier}:{k + 1}'
            if _partie.get(mere) != pid:
                if mere in meres_titres:
                    meres_servies.add(mere)
                else:
                    pb(f'sous-puce {i} dans {pid}, sa ligne mère {mere} dans {_partie.get(mere, "aucune partie")}')
            break
for m in sorted(meres_titres - meres_servies):
    if m in _partie:
        pb(f'mère-titre sans sous-puce séparée (à retirer de meres_titres) : {m}')

with open(f'{P}/donnees/regles-par-partie.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['id', 'partie', 'texte'])
    w.writerows(sortie_r)

# écrans
# les lignes de pied du relevé (« # contrôle », « # écrans comptés ») ne sont pas des écrans
ecr = [e for e in csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t')
       if not e['chemin'].startswith('#')]
chemins = {e['chemin'] for e in ecr}
for c in reaff_e:
    if c not in chemins:
        pb(f'réaffectation d’un écran inconnu : {c}')
sortie_e = []
n_retirees = 0
for e in ecr:
    if e['partie proposée'] == RETIREE and e['chemin'] not in reaff_e:
        n = 'retirée'
        n_retirees += 1
    else:
        n = nouvelle(e['partie proposée'], reaff_e.get(e['chemin']), f"écran {e['chemin']}")
    sortie_e.append([e['chemin'], e['code'], n, e['titre'], e['écran de la galerie'], e['état']])
# pages hors du relevé (site public), rangées par la clé « ecrans_hors_releve »
vus_hors = set()
for e in ecrans_hors_releve:
    c, pid = e['chemin'], e['partie']
    if c in chemins:
        pb(f'écran hors relevé déjà dans le relevé : {c}')
        continue
    if c in vus_hors:
        pb(f'écran hors relevé en double : {c}')
        continue
    vus_hors.add(c)
    if pid not in parties or parties[pid].get('_commun'):
        pb(f'écran hors relevé vers une partie inconnue : {c} → {pid}')
    if not os.path.isfile(f'{M}/{c}'):
        pb(f'écran hors relevé introuvable dans la maquette : {c}')
        titre = ''
    else:
        t = re.search(r'<title>(.*?)</title>', open(f'{M}/{c}', encoding='utf-8').read(), re.S)
        titre = re.sub(r'\s+', ' ', t.group(1)).strip() if t else ''
    code = os.path.basename(c).split('-')[0]
    sortie_e.append([c, code, pid, titre, '', 'hors relevé'])
with open(f'{P}/donnees/ecrans-par-partie.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['chemin', 'code', 'partie', 'titre', 'ecran_galerie', 'etat'])
    w.writerows(sortie_e)

# anciennes parties absentes
anciennes = ({l['partie_etude'] for l in lignes if l['partie_etude'] not in ('en-tête', '')}
             | {e['partie proposée'] for e in ecr}) - {RETIREE}
for a in sorted(anciennes):
    if a not in anc:
        pb(f'ancienne partie sans suite : {a}')

# lots de cahier/5 : chacun dans une partie ou dans « lots_transversaux », hors les lots retirés
lots_cahier, lots_retires = {}, set()
for ligne in open(CAHIER5, encoding='utf-8'):
    m = re.match(r'#### (L\d+) · (.*)', ligne)
    if m:
        lots_cahier[m.group(1)] = m.group(2).strip()
        if '— retiré' in m.group(2):
            lots_retires.add(m.group(1))
lots_portes = defaultdict(list)
for pid, p in parties.items():
    for lot in p.get('lots', []):
        lots_portes[lot].append(pid)
for g, d in groupes.items():
    for c in d.get('communs_proposes', []):
        if c.get('lots'):
            pb(f"fichier commun avec des lots (un commun ne porte pas de lot) : {c['id']}")
for lot in sorted(set(lots_portes) | set(lots_transversaux), key=lambda x: int(x[1:])):
    if lot not in lots_cahier:
        pb(f'lot inconnu de cahier/5 : {lot}')
    elif lot in lots_retires:
        pb(f'lot retiré porté par une partie : {lot} ({", ".join(lots_portes.get(lot, [])) or "lots_transversaux"})')
for lot in lots_cahier:
    if lot not in lots_retires and lot not in lots_portes and lot not in lots_transversaux:
        pb(f'lot de cahier/5 ni dans une partie ni dans lots_transversaux : {lot} · {lots_cahier[lot]}')

# bilan par partie
nr = Counter(r[1] for r in sortie_r)
ne = Counter(e[2] for e in sortie_e)
taille = Counter()
for r in sortie_r:
    taille[r[1]] += len(r[2]) + 1
for pid, p in parties.items():
    p['_lignes'] = nr.get(pid, 0)
    p['_ecrans'] = ne.get(pid, 0)
    p['_taille_regles'] = taille.get(pid, 0)
    if not p.get('_commun') and not p['_lignes'] and not p['_ecrans']:
        pb(f'partie vide (ni règle ni écran) : {pid}')

json.dump({'parties': parties,
           'autres_espaces': {g: d.get('parties_d_autres_espaces', []) for g, d in groupes.items()},
           'remarques': {g: d.get('remarques', []) for g, d in groupes.items()}},
          open(f'{P}/donnees/parties.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

with open(f'{P}/donnees/porte-decoupage.txt', 'w', encoding='utf-8') as f:
    f.write(f"{len([p for p in parties.values() if not p.get('_commun')])} parties, "
            f"{len([p for p in parties.values() if p.get('_commun')])} fichiers communs ; "
            f"{len(sortie_r)} lignes de règles, {len(sortie_e)} écrans ; {len(problemes)} problème(s)\n")
    f.write(f"dont {n_retirees} écrans rangés dans « retirée » (ancienne partie « {RETIREE} »), "
            f"{len(vus_hors)} pages hors du relevé ; {len(meres_titres)} mères-titres ; "
            f"{len(lots_cahier) - len(lots_retires)} lots de cahier/5 ({len(lots_retires)} retirés), "
            f"{len(lots_transversaux)} transversaux\n")
    for m in problemes:
        f.write(m + '\n')
    f.write('\nPartie\tlignes\técrans\ttaille des règles\n')
    for pid in sorted(parties):
        p = parties[pid]
        f.write(f"{pid}\t{p['_lignes']}\t{p['_ecrans']}\t{p['_taille_regles']}\n")
    f.write(f"retirée\t0\t{ne.get('retirée', 0)}\t0\n")
print(open(f'{P}/donnees/porte-decoupage.txt', encoding='utf-8').read()[:3000])
sys.exit(1 if problemes else 0)
