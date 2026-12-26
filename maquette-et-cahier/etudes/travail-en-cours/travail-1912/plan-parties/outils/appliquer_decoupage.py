"""Applique le découpage par bouton (decoupage/*.json) aux lignes de règles et aux écrans.

Sorties :
- donnees/parties.json : la liste des parties et des fichiers communs, fusionnée ;
- donnees/regles-par-partie.tsv : chaque ligne de règle et sa nouvelle partie ;
- donnees/ecrans-par-partie.tsv : chaque écran et sa nouvelle partie ;
- donnees/tables-par-partie.tsv : chaque table, sa partie propriétaire (ou « technique », « retirée »), son niveau,
  son état et sa source ;
- donnees/porte-decoupage.txt : le contrôle (0 problème attendu).

Tables : chaque partie a une clé « tables » (sa liste, vide si elle n'en tient aucune) ; chaque table de la liste
complète (cahier/2, migrations existantes qui n'y sont pas sous un ancien nom, tables citées par les règles sans
fichier) a une seule place : une partie, « tables_techniques » ou « tables_retirees » (decoupage/autres.json, la raison
d'un retrait citant sa ligne de règle « fichier.md:ligne ») ; une partie a, pour chacune de ses tables, le motif
« database/migrations/*_create_<table>_table.php » et aucun autre motif de migration ; un fichier commun n'en a aucun.

Clés lues dans tous les fichiers du découpage, en plus des parties, des écrans et des lignes :
- « meres_titres » : lignes mères-titres seules (le texte, sans sa puce, finit par « : » ou n'est qu'un mot), dont une
  sous-puce peut aller dans une autre partie ; une mère de la liste qui porte une règle est un problème, comme une mère de
  la liste qui n'a aucune sous-puce séparée ;
- une sous-puce séparée de sa mère n'est acceptée que dans l'un de ces cas : (a) sa mère est une mère-titre seule ;
  (b) sa mère est dans un commun que sa partie nomme dans « communs » ; (c) elle est dans un commun X, sa mère dans un
  commun que nomme toute partie qui nomme X (au moins une) ; (d) la partie ou le commun qui la tient cite sa mère exacte
  dans sa clé « meres_en_renvoi » (renvoi écrit aussi dans « Points ouverts ») ; un renvoi qui ne sert à aucune
  sous-puce séparée est un problème ;
- « ecrans_hors_releve » : pages absentes du relevé des écrans (site public), comptées pour leur partie ;
- « lots_transversaux » : lots de cahier/5 sans partie (outillage, CI, hébergement) ; un lot de cahier/5 qui n'est ni
  dans une partie ni dans cette liste est un problème, hors les lots retirés (« — retiré » dans leur titre).
Un écran dont l'ancienne partie est « aucune (retirée) » va dans la partie « retirée », sauf s'il est réaffecté ;
les lignes de pied du relevé, qui commencent par « # », ne sont pas des écrans.

Citations : aucun texte du découpage (chaque valeur de chaque fichier decoupage/*.json, recopiée dans
donnees/parties.json) n'écrit une citation d'une ligne de règle ou de cahier/2 entre accents graves ni collée à un
accent grave (fichier.md:N, `fichier.md`:N ou :N, cherchés comme CommonMark par plan_commun.segments_de_code) : la seule
forme admise est fichier.md:N (CONSIGNES.md, « Citations », C11). Les autres formes que C11 refuse dans les parties
(:N seul, plage, fichier sans ligne) restent les notes de travail du découpage, qu'aucune partie ne recopie telles
quelles : la porte des parties les refuse dans chaque fichier qui les reprendrait.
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

# tables : chacune a une seule partie propriétaire, ou se note technique ou retirée (decoupage/autres.json)
# liste complète : les tables de cahier/2 (donnees/tables.json), celles des migrations existantes qui n'y sont pas
# (un ancien nom de « nom_existant » compte pour son nouveau nom) et celles que citent les règles sans fichier
REGLES = '/home/user/piliqiediteur/.claude/rules'
LARAVEL = {'migrations'}
_t = json.load(open(f'{P}/donnees/tables.json', encoding='utf-8'))
_cahier2 = {x['table']: x for x in _t['tables']}
_anciens = {}
for x in _t['tables']:
    _ne = x['nom_existant'].strip('`')
    if _ne and 'aucun' not in _ne and _ne != x['table']:
        _anciens[_ne] = x['table']
toutes = {}
for n, x in _cahier2.items():
    toutes[n] = (x['niveau'], x['etat'], 'cahier/2')
# niveau des tables sans fichier dans cahier/2, d'après les règles qui les citent (vitesse-et-tables-de-totaux.md,
# integrations-et-paiement-en-ligne.md) ; une table d'une migration existante hors de cahier/2 est supprimée
NIVEAUX_CITEES = {
    'connexions_stripe_en_cours': 'Société',
    'lignes_a_lettrer': 'Société (ou Cabinet pour un dossier)',
    'paiements_en_ligne_a_verser': 'Établissement',
    'soldes_comptes_dossier_jour': 'Cabinet (société du cabinet)',
    'soldes_comptes_jour': 'Établissement',
    'totaux_temps_jour': 'Cabinet (société du cabinet)',
    # tables de la carte (abonnements-formules.md:55, tables-de-la-base.md:226, vitesse-et-tables-de-totaux.md:97)
    'tarifs_abonnement': 'Site (globale)',
    'tarifs_fonctions': 'Site (globale)',
    'tarifs_propres': 'Société',
    'reglages_abonnement': 'Société',
    'fonctions_societe': 'Société',
    'place_documents': 'Société',
}
for n in _t['migrations']:
    if n not in _cahier2 and n not in _anciens:
        toutes[n] = ('Supprimée (cahier/2, 0-tables-supprimees.md)', 'existe', 'migration existante')
# tables des deux autres bases du code existant (registre des démonstrations, base de démonstration), nommées
# « base.table » comme dans cahier/2, 0-tables-supprimees.md
for _base, _dossier in (('registre', 'migrations-registre'), ('demonstration', 'migrations-demonstration')):
    for _f in sorted(glob.glob(f'/home/user/piliqiediteur/database/{_dossier}/*.php')):
        for _n in re.findall(r"Schema::(?:connection\([^)]*\)->)?create\('([a-z0-9_]+)'", open(_f, encoding='utf-8').read()):
            toutes[f'{_base}.{_n}'] = ('Autre base (supprimée, cahier/2, 0-tables-supprimees.md)', 'existe',
                                       f'migration existante (database/{_dossier})')
for r in csv.DictReader(open(f'{P}/donnees/tables-citees-sans-fichier.tsv', encoding='utf-8'), delimiter='\t'):
    niveau = NIVEAUX_CITEES.get(r['table'], 'Établissement' if r['table'].startswith('totaux_') else '?')
    toutes.setdefault(r['table'], (niveau, 'nouvelle', 'règles : ' + r['citee_dans']))
for n in LARAVEL:
    toutes.setdefault(n, ('Technique', 'Laravel', 'Laravel'))
# tables proposées par le plan (decoupage/autres.json, « tables_proposees ») : nommées par aucun fichier de cahier/2 ni par les
# règles, mais exigées par une ligne de règle citée (fichier:ligne qui doit exister), décision de Claude écrite dans la fiche
# de la partie propriétaire
for _f in sorted(glob.glob(f'{P}/decoupage/*.json')):
    for _x in json.load(open(_f, encoding='utf-8')).get('tables_proposees', []):
        _n = _x.get('table', '')
        _m = re.fullmatch(r'([a-z0-9-]+\.md):(\d+)', _x.get('regle', ''))
        if not _m:
            pb(f'table proposée sans ligne de règle « fichier.md:ligne » : {_n}')
        else:
            _ch = f'{REGLES}/{_m.group(1)}'
            _lignes = open(_ch, encoding='utf-8').read().split('\n') if os.path.exists(_ch) else []
            if int(_m.group(2)) > len(_lignes):
                pb(f'table proposée : ligne de règle introuvable {_x.get("regle")} ({_n})')
            elif not _x.get('extrait') or _x['extrait'] not in _lignes[int(_m.group(2)) - 1]:
                pb(f'table proposée : l’extrait cité n’est pas dans {_x.get("regle")} ({_n})')
        if _n in toutes:
            pb(f'table proposée déjà connue : {_n}')
        toutes[_n] = (_x.get('niveau', '?'), 'nouvelle', 'plan : ' + _x.get('regle', ''))
# tables de tous (organisation-du-travail.md:54 : « à un fichier commun pour une table de tous (journal d'audit, jetons,
# notifications) ») : seules tables qu'une entrée « commun/… » de « parties » peut tenir, chacune à son fichier commun ;
# versions_des_regles, écrite par migration seulement et lue de tous (developpement.md:50-52)
TABLES_DE_TOUS = {
    'journal_audit': 'commun/emails-audit-et-fichiers',
    'tetes_journal_audit': 'commun/emails-audit-et-fichiers',
    'traces_audit': 'commun/emails-audit-et-fichiers',
    'actions_traitees': 'commun/demandes-repetees',
    'actions_traitees_editeur': 'commun/demandes-repetees',
    'actions_traitees_societe': 'commun/demandes-repetees',
    'codes_du_site': 'commun/veille-et-mises-a-jour',
    'notifications': 'commun/cloche',
    'versions_des_regles': 'commun/veille-et-mises-a-jour',
}
# motifs généraux qu'un fichier commun garde pour que ses règles se chargent sur toute migration ou tout fichier PHP,
# comme les en-têtes de developpement.md, outillage.md, vitesse-et-tables-de-totaux.md, tables-de-la-base.md
# (« database/** ») et laravel-boost.md (« **/*.php ») ; ils ne donnent aucune table : la propriété d'une table est
# le seul motif exact « database/migrations/*_create_<table>_table.php » de sa partie
MOTIFS_GENERAUX_DES_COMMUNS = {'database/**', '**/*.php'}
MIG = re.compile(r'database/migrations/\*_create_([a-z0-9_]+)_table\.php')
proprietaires = defaultdict(list)
for pid, p in parties.items():
    migs = [x for x in p.get('paths', []) if x.startswith('database/migrations/')]
    if p.get('_commun'):
        if migs:
            pb(f'motif de migration dans un fichier commun (un commun ne tient pas de table) : {pid} · {migs}')
        continue
    if 'tables' not in p:
        pb(f'partie sans clé « tables » : {pid}')
        continue
    tabs = p['tables']
    if len(set(tabs)) != len(tabs):
        pb(f'table en double dans la clé « tables » : {pid}')
    for n in tabs:
        proprietaires[n].append(pid)
        if n not in toutes:
            pb(f'table inconnue : {n} ({pid})')
    attendus = {f'database/migrations/*_create_{n}_table.php' for n in tabs}
    for x in migs:
        if x not in attendus:
            m = MIG.fullmatch(x)
            if m and m.group(1) in toutes:
                pb(f'motif de migration d’une table que la partie ne tient pas : {pid} · {x}')
            else:
                pb(f'motif de migration hors de la forme « database/migrations/*_create_<table>_table.php » ou sans table connue : {pid} · {x}')
    for x in sorted(attendus - set(migs)):
        pb(f'table sans son motif de migration : {pid} · {x}')
for g, d in groupes.items():
    for c in d.get('communs_proposes', []):
        if c.get('tables'):
            pb(f"fichier commun avec des tables : {c['id']}")
for pid, p in parties.items():
    if est_commun(pid) and not p.get('_commun'):
        for n in p.get('tables', []):
            if TABLES_DE_TOUS.get(n) != pid:
                pb(f'table qui n’est pas une table de tous de ce fichier commun (organisation-du-travail.md:54) : '
                   f'{pid} · {n}')
for n, cid in sorted(TABLES_DE_TOUS.items()):
    if proprietaires.get(n) != [cid]:
        pb(f'table de tous hors de son fichier commun : {n} → {proprietaires.get(n) or "aucune partie"} (attendu {cid})')


# motifs qui couvrent une migration : moteur de motifs des « paths » (« ** » : des dossiers, « * » : dans un nom,
# « ? » : un signe, « {a,b} » : l'un ou l'autre)
def motif_regex(m):
    out, i = '', 0
    while i < len(m):
        if m.startswith('**/', i):
            out += '(?:[^/]*/)*'
            i += 3
        elif m.startswith('**', i):
            out += '.*'
            i += 2
        elif m[i] == '*':
            out += '[^/]*'
            i += 1
        elif m[i] == '?':
            out += '[^/]'
            i += 1
        elif m[i] == '{' and '}' in m[i:]:
            j = m.index('}', i)
            out += '(?:' + '|'.join(re.escape(x) for x in m[i + 1:j].split(',')) + ')'
            i = j + 1
        else:
            out += re.escape(m[i])
            i += 1
    return re.compile(out + r'\Z')


def chemin_migration(n):
    return f'database/migrations/2026_01_01_000000_create_{n}_table.php'


TYPE_MIGRATION = chemin_migration('x')
_tables_simples = [n for n in toutes if '.' not in n]
for pid, p in sorted(parties.items()):
    propres = {f'database/migrations/*_create_{n}_table.php' for n in p.get('tables', [])}
    for x in p.get('paths', []):
        if x in propres:
            continue
        if est_commun(pid) and x in MOTIFS_GENERAUX_DES_COMMUNS:
            continue
        rx = motif_regex(x)
        if rx.match(TYPE_MIGRATION):
            pb(f'motif qui couvre toute migration (seuls {sorted(MOTIFS_GENERAUX_DES_COMMUNS)} dans un commun) : {pid} · {x}')
            continue
        autres = [n for n in _tables_simples if rx.match(chemin_migration(n)) and n not in p.get('tables', [])]
        if autres:
            pb(f'motif qui couvre la migration d’une table qu’il ne tient pas : {pid} · {x} → {", ".join(sorted(autres)[:5])}')
techniques = {}
retirees = {}
C2 = f'{M}/cahier/2-base-de-donnees'
_texte_cahier5 = open(CAHIER5, encoding='utf-8').read()
_supprimees = open(f'{C2}/0-tables-supprimees.md', encoding='utf-8').read()
for g, d in groupes.items():
    for x in d.get('tables_techniques', []):
        n = x.get('table')
        if n in techniques:
            pb(f'table technique en double : {n}')
        techniques[n] = x
        if n not in toutes:
            pb(f'table technique inconnue : {n}')
        if x.get('decrite_par') not in parties:
            pb(f"table technique décrite par une partie ou un commun inconnu : {n} → {x.get('decrite_par')}")
    for x in d.get('tables_retirees', []):
        n = x.get('table')
        if n in retirees:
            pb(f'table retirée en double : {n}')
        retirees[n] = x
        if n not in toutes:
            pb(f'table retirée inconnue : {n}')
        raison = x.get('raison', '')
        refs = re.findall(r'([a-z0-9-]+\.md):(\d+)', raison)
        if not refs:
            pb(f'table retirée sans ligne de règle dans sa raison : {n}')
        lignes_citees = []
        for fichier, ligne in refs:
            chemin = f'{REGLES}/{fichier}'
            if fichier == '0-tables-supprimees.md':
                continue
            if not os.path.exists(chemin):
                pb(f'table retirée : fichier de règles introuvable {fichier} ({n})')
            elif int(ligne) > len(open(chemin, encoding='utf-8').read().split('\n')):
                pb(f'table retirée : ligne introuvable {fichier}:{ligne} ({n})')
            else:
                lignes_citees.append(open(chemin, encoding='utf-8').read().split('\n')[int(ligne) - 1])
        # la raison tient si la ligne citée nomme la table entre accents graves, si sa fiche de cahier/2 ou cahier/5 dit
        # qu'elle « ne se crée pas », si cahier/2 la range dans 0-tables-supprimees.md, ou si une citation « … » de la
        # raison est recopiée exactement de la ligne citée ; toute citation doit se trouver dans une ligne citée, dans
        # la fiche de la table, dans cahier/5 ou dans 0-tables-supprimees.md
        fiche = _cahier2.get(n, {}).get('fichier')
        texte_fiche = open(f'{C2}/{fiche}', encoding='utf-8').read() if fiche else ''
        citations = [q for q in re.findall(r'«\s*(.*?)\s*»', raison)]
        citation_exacte = any(len(q) >= 15 and any(q in lc for lc in lignes_citees) for q in citations)
        for q in citations:
            if not (any(q in lc for lc in lignes_citees) or q in texte_fiche or q in _texte_cahier5 or q in _supprimees):
                pb(f'table retirée : citation introuvable dans les lignes citées, sa fiche de cahier/2, cahier/5 et '
                   f'0-tables-supprimees.md : {n} · « {q} »')
        if not (any(f'`{n}`' in lc for lc in lignes_citees) or 'ne se crée pas' in texte_fiche
                or f'`{n}` ne se crée pas' in _texte_cahier5 or f'`{n}`' in _supprimees or citation_exacte):
            pb(f'raison de retrait qui ne nomme pas la table : {n}')
# tables réunies (decoupage/autres.json, « tables_reunies », tri des tables) : leurs lignes ou leurs colonnes vont dans la
# table « cible », qui a sa partie ; sort « retirer » : rien à garder, la raison dit pourquoi
reunies = {}
for g, d in groupes.items():
    for x in d.get('tables_reunies', []):
        n = x.get('table')
        if n in reunies:
            pb(f'table réunie en double : {n}')
        reunies[n] = x
        if n not in toutes:
            pb(f'table réunie inconnue : {n}')
        if not x.get('raison', '').strip():
            pb(f'table réunie sans raison : {n}')
        if x.get('sort') not in ('fondre', 'colonne', 'retirer'):
            pb(f"table réunie au sort inconnu : {n} · {x.get('sort')}")
for n, x in sorted(reunies.items()):
    c = x.get('cible', '')
    if c and not (proprietaires.get(c) or c in techniques):
        pb(f'table réunie dans une table sans partie : {n} → {c}')
    if not c and x.get('sort') != 'retirer':
        pb(f'table réunie sans table cible : {n}')
lignes_tables = []
for n in sorted(toutes):
    niveau, etat, source = toutes[n]
    places = list(proprietaires.get(n, []))
    if n in techniques:
        places.append('technique')
    if n in retirees:
        places.append('retirée')
    if n in reunies:
        places.append('réunie')
    if len(places) == 0:
        pb(f'table sans partie propriétaire (ni technique ni retirée) : {n}')
    elif len(places) > 1:
        pb(f'table à plus d’une place : {n} → {places}')
    if n in techniques:
        partie = f"technique ({techniques[n].get('decrite_par')})"
    elif n in retirees:
        partie = 'retirée'
    elif n in reunies:
        partie = f"réunie ({reunies[n].get('cible') or 'aucune donnée à garder'})"
    else:
        partie = ', '.join(proprietaires.get(n, [])) or 'aucune'
    lignes_tables.append((n, partie, niveau, etat, source))
with open(f'{P}/donnees/tables-par-partie.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['table', 'partie', 'niveau', 'état', 'source'])
    for r in lignes_tables:
        w.writerow(r)
n_par_espace = Counter(r[1].split('/')[0] for r in lignes_tables if '/' in r[1] and not r[1].startswith('technique'))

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
            f"sous-puces séparées : {cas_sous_puces['a']} sous une mère-titre, {cas_sous_puces['b']} par un commun nommé, "
            f"{cas_sous_puces['c']} par les lecteurs de leur commun, {cas_sous_puces['d']} par un renvoi "
            f"({len(renvois)} renvois) ; "
            f"{len(lots_cahier) - len(lots_retires)} lots de cahier/5 ({len(lots_retires)} retirés), "
            f"{len(lots_transversaux)} transversaux\n")
    f.write(f"{len(toutes)} tables : {sum(n_par_espace.values())} avec une partie propriétaire "
            f"({', '.join(f'{k} {v}' for k, v in sorted(n_par_espace.items()))}), "
            f"{len(techniques)} techniques, {len(reunies)} réunies, {len(retirees)} retirées\n")
    for m in problemes:
        f.write(m + '\n')
    f.write('\nPartie\tlignes\técrans\ttaille des règles\n')
    for pid in sorted(parties):
        p = parties[pid]
        f.write(f"{pid}\t{p['_lignes']}\t{p['_ecrans']}\t{p['_taille_regles']}\n")
    f.write(f"retirée\t0\t{ne.get('retirée', 0)}\t0\n")
print(open(f'{P}/donnees/porte-decoupage.txt', encoding='utf-8').read()[:3000])
sys.exit(1 if problemes else 0)
