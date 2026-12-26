"""Découpage de PILIQI en parties : python3 -I outils/decoupage.py (après ecrans_presents.py, lignes.py et ecrans_parties.py)

Lit decoupage/*.json (parties, fichiers communs, partie de chaque ligne de règle), donnees/lignes-regles.tsv,
donnees/ecrans-des-parties.tsv, donnees/tables-canon.tsv et cahier/5 (lots).
Écrit donnees/parties.json, donnees/regles-par-partie.tsv, donnees/ecrans-par-partie.tsv et donnees/porte-decoupage.txt
(0 problème attendu).

Une table a une seule partie, celle de donnees/tables-canon.tsv ; la partie en a le motif de migration.
Une sous-puce se range dans une autre partie que sa ligne mère seulement si sa mère est un titre seul (clé « meres_titres »),
est dans un commun que sa partie nomme, ou est citée en renvoi par sa partie (clé « meres_en_renvoi »).
"""
import csv
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_commun as pc  # noqa: E402

# racine du travail : la vraie par défaut, ou une copie donnée en argument (essais de travail-correction/essai_porte.py)
P = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier'
CAHIER5 = f'{M}/cahier/5-plan-de-construction.md'
problemes = []


def pb(msg):
    problemes.append(msg)


groupes = {}
for f in sorted((f for f in glob.glob(f'{P}/decoupage/*.json') if 'choisis' not in f)):
    groupes[os.path.basename(f)[:-5]] = json.load(open(f, encoding='utf-8'))



def citations_a_accents(x, chemin):
    """[(chemin, extrait)] de chaque citation entre accents graves dans une valeur du découpage."""
    if isinstance(x, str):
        return [(chemin, e) for _, e in pc.citations_touchees_par_un_accent(x)]
    if isinstance(x, list):
        return [c for k, v in enumerate(x) for c in citations_a_accents(v, f'{chemin}[{k}]')]
    if isinstance(x, dict):
        return [c for k, v in x.items() for c in citations_a_accents(v, f'{chemin}.{k}')]
    return []


for g, d in groupes.items():
    for chemin, extrait in citations_a_accents(d, ''):
        pb(f'decoupage/{g}.json {chemin} : citation entre accents graves, forme refusée (seule forme admise '
           f'fichier.md:N, CONSIGNES.md « Citations », C11) : « {extrait} »')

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
                        'paths': c.get('paths', []), 'meres_en_renvoi': c.get('meres_en_renvoi', []), '_groupe': g,
                        '_commun': True}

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


def _texte_ligne(i):
    fichier, n = i.rsplit(':', 1)
    src = _lignes_fichier(fichier)
    return src[int(n) - 1] if int(n) <= len(src) else ''


def titre_seul(i):
    """Une mère-titre ne porte aucune règle : son texte, sans sa puce, finit par « : » ou n'est qu'un mot."""
    t = re.sub(r'^[-*]\s+', '', _texte_ligne(i).strip()).strip()
    return t.endswith(':') or len(t.split()) == 1


for m in sorted(meres_titres):
    if m in _partie and not titre_seul(m):
        pb(f'mère-titre qui porte une règle (son texte ne finit pas par « : » et n’est pas un seul mot) : {m}')


def est_commun(pid):
    return pid.startswith('commun/')


def communs_de(pid):
    return set(parties.get(pid, {}).get('communs', []))


lecteurs = defaultdict(set)  # commun -> parties (et parties « commun/… ») qui le nomment
for _pid, _p in parties.items():
    for _c in _p.get('communs', []):
        lecteurs[_c].add(_pid)
renvois = {}  # (partie qui tient la sous-puce, mère citée en renvoi) -> sert-il ?
for _pid, _p in parties.items():
    for _m in _p.get('meres_en_renvoi', []):
        if (_pid, _m) in renvois:
            pb(f'renvoi de mère en double : {_pid} · {_m}')
        renvois[(_pid, _m)] = False
        if _m not in _partie:
            pb(f'renvoi vers une mère inconnue : {_pid} · {_m}')
meres_servies = set()
cas_sous_puces = Counter()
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
            pm = _partie.get(mere, '')
            if pm != pid:
                if mere in meres_titres and titre_seul(mere):
                    meres_servies.add(mere)
                    cas_sous_puces['a'] += 1
                elif est_commun(pm) and pm in communs_de(pid):
                    cas_sous_puces['b'] += 1
                elif (est_commun(pm) and est_commun(pid) and lecteurs.get(pid)
                      and all(pm in communs_de(q) for q in lecteurs[pid])):
                    cas_sous_puces['c'] += 1
                elif (pid, mere) in renvois:
                    renvois[(pid, mere)] = True
                    cas_sous_puces['d'] += 1
                else:
                    pb(f'sous-puce {i} dans {pid}, sa ligne mère {mere} dans {pm or "aucune partie"}, '
                       f'que {pid} ne lit pas (ni mère-titre seule, ni commun nommé, ni renvoi)')
            break
for m in sorted(meres_titres - meres_servies):
    if m in _partie:
        pb(f'mère-titre sans sous-puce séparée (à retirer de meres_titres) : {m}')
for (pid, m), sert in sorted(renvois.items()):
    if not sert:
        pb(f'renvoi de mère inutile (aucune sous-puce séparée de cette mère dans {pid}) : {m}')

with open(f'{P}/donnees/regles-par-partie.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['id', 'partie', 'texte'])
    w.writerows(sortie_r)

# écrans et tables de chaque partie
lire = lambda f: list(csv.DictReader(open(f'{P}/donnees/{f}', encoding='utf-8'), delimiter='\t'))
sortie_e = [['en-cours/' + e['chemin'], e['code'], e['partie'], e['titre'], e['titre'], 'écran'] for e in lire('ecrans-des-parties.tsv')]
for e in sortie_e:
    if e[2] not in parties or parties[e[2]].get('_commun') and not parties[e[2]].get('boutons'):
        pb(f'écran vers une partie inconnue : {e[0]} → {e[2]}')
with open(f'{P}/donnees/ecrans-par-partie.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['chemin', 'code', 'partie', 'titre', 'ecran_galerie', 'etat'])
    w.writerows(sortie_e)
tables = defaultdict(list)
for t in lire('tables-canon.tsv'):
    if t['partie'] in parties:
        tables[t['partie']].append(t['table'])
    elif t['partie'] != 'technique' and not t['partie'].startswith('technique'):
        pb(f"table d'une partie inconnue : {t['table']} → {t['partie']}")
for pid, p in parties.items():
    p['tables'] = sorted(tables.get(pid, []))
    p['paths'] = [x for x in p.get('paths', []) if not x.startswith('database/migrations/')] + [
        f'database/migrations/*_create_{t}_table.php' for t in p['tables']]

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
    n = [p for p in parties.values() if not p.get('_commun')]
    f.write(f"{len(n)} parties, {len(parties) - len(n)} fichiers communs ; {len(sortie_r)} lignes de règles, {len(sortie_e)} écrans, "
            f"{sum(len(x) for x in tables.values())} tables ; {len(problemes)} problème(s)\n")
    for m in problemes:
        f.write(m + '\n')
    f.write('\nPartie\tlignes\técrans\ttables\ttaille des règles\n')
    for pid in sorted(parties):
        p = parties[pid]
        f.write(f"{pid}\t{p['_lignes']}\t{p['_ecrans']}\t{len(p['tables'])}\t{p['_taille_regles']}\n")
print(open(f'{P}/donnees/porte-decoupage.txt', encoding='utf-8').read()[:6000])
sys.exit(1 if problemes else 0)
