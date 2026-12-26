#!/usr/bin/env python3
"""Convertit chaque fiche de cahier/2 en fiche courte (plan-parties/tables/<table>.md), une seule fois : une fiche déjà
écrite n'est jamais remplacée sans --forcer. La liste des tables est donnees/tables-canon.tsv."""
import csv, json, os, re, sys, glob, collections
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C2 = os.path.join(os.path.dirname(P), 'maquette/maquette-et-cahier/cahier/2-base-de-donnees')
canon = {r['table']: r for r in csv.DictReader(open(f'{P}/donnees/tables-canon.tsv', encoding='utf-8'), delimiter='\t')}
NOUVEAU = {r['ancien_nom']: t for t, r in canon.items() if r['ancien_nom']}
REUNIE = {x: t for t, r in canon.items() for x in r['reunit'].split(',') if x}
IMPLICITES = {'id', 'uuid', 'societe_id', 'etablissement_id', 'created_at', 'updated_at', 'magasin_id', 'type_societe'}


def nom(t):
    t = NOUVEAU.get(t, t)
    return REUNIE.get(t, t)


def typ(t, col, cible):
    t = t.strip().strip('`').lower()
    if cible:
        return f'→ {cible}'
    m = re.match(r'(?:varchar|character varying|char|bpchar)\s*\((\d+)\)', t)
    if m:
        return f'texte({m[1]})'
    if t.startswith(('timestamp', 'timestamptz')):
        return 'instant'
    if t.startswith('date'):
        return 'jour'
    if t.startswith('bool'):
        return 'booléen'
    if t.startswith('bigint'):
        return 'grand'
    if t.startswith('smallint'):
        return 'petit'
    if t.startswith('int'):
        return 'entier'
    if t.startswith(('json', 'jsonb')):
        return 'json'
    if t.startswith('uuid'):
        return 'uuid'
    if t.startswith(('decimal', 'numeric')):
        m = re.search(r'\((\d+)\s*,\s*(\d+)\)', t)
        return f'décimal({m[1]},{m[2]})' if m else 'décimal(12,3)'
    if t.startswith('time'):
        return 'heure'
    if t.startswith('text'):
        return 'texte'
    if t.startswith('bytea'):
        return 'octets'
    return t or '?'


def bloc(texte, titre):
    m = re.search(rf'^- {titre} ?: ?(.*(?:\n  - .*)*)', texte, re.M)
    if not m:
        return []
    b = m[1]
    if '\n  - ' in b:
        return [x.strip() for x in b.split('\n  - ') if x.strip()]
    return [b.strip()] if b.strip() and b.strip() not in ('—', 'aucune', 'aucun') else []


def convertir(t, r):
    f = f"{C2}/{r['fiche']}"
    s = open(f, encoding='utf-8').read()
    g = lambda k: (re.search(rf'^- {k} ?: ?(.*)$', s, re.M) or [None, ''])[1].strip()
    fk = {}
    cles = []
    for x in bloc(s, 'Clés étrangères'):
        for y in re.split(r'\s*;\s*', x):
            m = re.match(r'`?\(?([\w, ]+?)\)?`?\s*→\s*`?(\w+)`?\s*\(([\w, ]+)\)', y.strip('` '))
            if not m:
                cles.append(y)
                continue
            cols = [c.strip() for c in m[1].split(',')]
            propres = [c for c in cols if c not in ('etablissement_id', 'societe_id')]
            if not propres:
                continue
            if len(propres) == 1:
                fk[propres[0]] = nom(m[2])
            else:
                cles.append(f"({', '.join(cols)}) → {nom(m[2])} ({m[3]})")
    out = [f'### {t}', '', f"- Niveau : {r['niveau']}", f"- Partie : {r['partie']}"]
    reprend = g('Migration existante')
    ancien = g('Nom dans le code existant')
    out.append('- Reprend : ' + (reprend if reprend and 'aucune' not in reprend else 'nouvelle') +
               (f' ({ancien})' if ancien and ancien.strip('`') != t and 'aucun' not in ancien else ''))
    if r['effet']:
        out.append(f"- À faire : {r['effet']}")
    if r['reunit']:
        out.append(f"- À faire : réunit {r['reunit']}")
    out.append('- Droits : À RÉGLER')
    out.append(f"- Règles : {r['regles'] or 'À RÉGLER'}")
    out += ['', '| Colonne | Type | Nul | Défaut | Sens |', '|---|---|---|---|---|']
    for l in re.findall(r'^\| `(\w+)` \| (.*?) \| (\w+) \| (.*?) \| (.*?) \|$', s, re.M):
        c, ty, nul, d, sens = l
        if c in IMPLICITES and not (c in ('societe_id', 'etablissement_id') and r['niveau'].split()[0] in ('Site', 'Éditeur')):
            continue
        d = d.strip('` ')
        if c in ('societe_id', 'etablissement_id'):
            fk[c] = 'societes' if c == 'societe_id' else 'etablissements'
        out.append(f"| {c} | {typ(ty, c, fk.get(c))} | {nul} | {'—' if d in ('', '—') else d} | {sens} |")
    out.append('')
    for x in bloc(s, 'Unicités'):
        x = x.strip('`')
        if re.fullmatch(r'\((uuid|id|(societe_id|etablissement_id|magasin_id), (id|uuid))\)', x):
            continue
        out.append(f'- Unique : {x}')
    for x in cles:
        out.append(f'- Clé : {x}')
    for x in bloc(s, 'Contraintes'):
        out.append(f'- Contrôle : {x}')
    for x in bloc(s, 'Index'):
        out.append(f'- Index à écrire : {x}')
    faits = bloc(s, 'Ce que font ses déclencheurs')
    for x in faits:
        out.append(f'- Déclencheur : {x}')
    if not faits:
        for x in bloc(s, 'Déclencheurs'):
            out.append(f'- Déclencheur : {x}')
    for x in re.findall(r'^- (Étude de la partie .*|Étude .*)$', s, re.M):
        out.append(f'- Note : {x}')
    return '\n'.join(out) + '\n'


def neuve(t, r):
    return '\n'.join([f'### {t}', '', f"- Niveau : {r['niveau']}", f"- Partie : {r['partie']}", '- Reprend : nouvelle',
                      f"- À faire : {r['effet']}", '- Droits : À RÉGLER', f"- Règles : {r['regles'] or 'À RÉGLER'}", '',
                      '| Colonne | Type | Nul | Défaut | Sens |', '|---|---|---|---|---|', ''])


n = collections.Counter()
for t, r in canon.items():
    dest = f'{P}/tables/{t}.md'
    if os.path.exists(dest) and '--forcer' not in sys.argv:
        n['gardée'] += 1
        continue
    x = convertir(t, r) if r['fiche'] else neuve(t, r)
    open(dest, 'w', encoding='utf-8').write(x)
    n['convertie' if r['fiche'] else 'neuve'] += 1
print(dict(n))
