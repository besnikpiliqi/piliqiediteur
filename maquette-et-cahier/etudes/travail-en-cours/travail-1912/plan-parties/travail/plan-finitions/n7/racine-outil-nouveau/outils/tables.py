"""Relevé des tables qui existent déjà dans PILIQI, pour la phase « base » du plan par partie.

Lit les fichiers de table de cahier/2 (un par table) et les migrations du code existant
(/home/user/piliqiediteur/database/migrations), puis écrit :
- plan-parties/donnees/tables.json : par table, son en-tête (partie, niveau, état, migration),
  ses colonnes, unicités, clés étrangères (colonnes et table visée), contraintes, déclencheurs,
  index, la présence d'un uuid et d'un contrôle de la nuit, la migration existante et ses index,
  et ce qui manque pour la fiche de création (tables-de-la-base.md) ;
- plan-parties/donnees/tables-ordre.txt : l'ordre de création d'après le graphe des clés,
  et les cycles de clés ;
- plan-parties/donnees/tables-bilan.md : les nombres et les manques.
"""
import glob
import json
import os
import re
from collections import defaultdict

R = '/tmp/claude-0/s/776445562285/scratchpad'
C2 = f'{R}/maquette/maquette-et-cahier/cahier/2-base-de-donnees'
MIG = '/home/user/piliqiediteur/database/migrations'
OUT = f'{R}/plan-parties/donnees'

FLECHE = re.compile(r'(\([^)]*\)|`?[a-z_]+`?)\s*→\s*`?([a-z_0-9]+)`?\s*(\(([^)]*)\))?')


def champ(lignes, nom):
    for l in lignes:
        m = re.match(r'^- ' + re.escape(nom) + r'\s*:\s*(.*)$', l)
        if m:
            return m.group(1).strip()
    return None


def liste(lignes, nom):
    """Les sous-puces sous « - <nom> : », ou le texte de la ligne s'il n'y en a pas."""
    res = []
    for i, l in enumerate(lignes):
        m = re.match(r'^- ' + re.escape(nom) + r'\s*:\s*(.*)$', l)
        if not m:
            continue
        reste = m.group(1).strip()
        if reste and reste.lower() not in ('aucune', 'aucun', '—', '-'):
            res.append(reste)
        for k in range(i + 1, len(lignes)):
            s = lignes[k]
            if re.match(r'^\s{2,}- ', s):
                res.append(s.strip()[2:].strip())
            elif s.strip() == '':
                continue
            else:
                break
    return res


def cols_de(t):
    return [c.strip().strip('`') for c in t.strip('()').split(',') if c.strip()]


def lire_table(f):
    texte = open(f, encoding='utf-8').read()
    lignes = texte.split('\n')
    m = re.match(r'^# `([^`]+)`', lignes[0]) if lignes else None
    if not m:
        return None
    nom = m.group(1)
    desc = texte.split('## Description', 1)[1] if '## Description' in texte else texte
    desc = desc.split('## Contrôle de la nuit', 1)[0]
    dl = desc.split('\n')
    colonnes = []
    for l in dl:
        mc = re.match(r'^\|\s*`([^`]+)`\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|\s*(.*)\|\s*$', l)
        if mc:
            colonnes.append({'nom': mc.group(1), 'type': mc.group(2).strip(), 'nul': mc.group(3).strip(),
                             'defaut': mc.group(4).strip(), 'role': mc.group(5).strip()[:300]})
    cles = []
    for c in liste(dl, 'Clés étrangères'):
        mf = FLECHE.search(c)
        if mf:
            cles.append({'texte': c, 'colonnes': cols_de(mf.group(1)), 'cible': mf.group(2),
                         'colonnes_cible': cols_de(mf.group(4) or 'id')})
        else:
            cles.append({'texte': c, 'colonnes': [], 'cible': None, 'colonnes_cible': []})
    t = {
        'table': nom,
        'fichier': os.path.basename(f),
        'partie': champ(lignes, 'Partie'),
        'niveau': (champ(lignes, 'Niveau') or '').split(' · ')[0],
        'etat': (champ(lignes, 'État') or '').split(' : ')[0],
        'etat_texte': champ(lignes, 'État'),
        'nom_existant': (champ(lignes, 'Nom dans le code existant') or '').strip('`'),
        'migration_existante': (champ(lignes, 'Migration existante') or '').strip('`'),
        'ce_qui_change': champ(lignes, 'Ce qui change'),
        'modele': champ(dl, 'Modèle et scope'),
        'colonnes': colonnes,
        'unicites': liste(dl, 'Unicités'),
        'cles': cles,
        'contraintes': liste(dl, 'Contraintes'),
        'declencheurs': liste(dl, 'Déclencheurs'),
        'index': liste(dl, 'Index'),
        'controle_nuit': '## Contrôle de la nuit' in texte,
        'ne_se_cree_pas': bool(re.search(r'ne se cr[ée]e (pas|qu)', texte)),
    }
    return t


def migrations():
    res = {}
    for f in sorted(glob.glob(f'{MIG}/*.php')):
        s = open(f, encoding='utf-8').read()
        for m in re.finditer(r"Schema::create\(\s*'([a-z_0-9]+)'", s):
            res[m.group(1)] = {
                'fichier': 'database/migrations/' + os.path.basename(f),
                'index': len(re.findall(r'->index\(|\$table->index\(|CREATE INDEX', s)),
                'uniques': len(re.findall(r'->unique\(|UNIQUE', s)),
                'cascade': len(re.findall(r'cascadeOnDelete|onDelete\(\s*.cascade', s)),
                'rls': bool(re.search(r'ROW LEVEL SECURITY', s, re.I)),
                'uuid': bool(re.search(r"->uuid\(|uuid'", s)),
                'check': len(re.findall(r'\bCHECK\b', s)),
            }
    return res


def main():
    tables = []
    for f in sorted(glob.glob(f'{C2}/*.md')):
        b = os.path.basename(f)
        if b.startswith('0-') or b.startswith('partie-'):
            continue
        t = lire_table(f)
        if t:
            tables.append(t)
    mig = migrations()
    noms = {t['table'] for t in tables}
    actives = [t for t in tables if t['etat'] != 'supprimée' and t['niveau'] != 'Autre base']

    # manques pour la fiche de création
    for t in tables:
        man = []
        cols = {c['nom'] for c in t['colonnes']}
        if t['etat'] == 'supprimée' or t['niveau'] == 'Autre base':
            t['manques'] = []
            continue
        if not t['index']:
            man.append('aucun index déclaré')
        couverts = []
        for u in t['unicites']:
            m = re.match(r'^(?:[a-z_0-9]+\s*:\s*)?\(([^)]*)\)', u)
            if m:
                couverts.append(cols_de(m.group(1)))
        for k in t['cles']:
            if not k['colonnes']:
                man.append(f"clé non lue : {k['texte'][:80]}")
                continue
            if k['colonnes'] == ['id']:
                continue
            if not any(c[:len(k['colonnes'])] == k['colonnes'] for c in couverts):
                man.append(f"clé sans index déclaré : ({', '.join(k['colonnes'])}) → {k['cible']}")
            if k['cible'] and k['cible'] not in noms:
                man.append(f"clé vers une table absente de cahier/2 : {k['cible']}")
        if 'uuid' not in cols and t['niveau'] not in ('Technique', 'Site (globale)'):
            man.append('pas de colonne uuid')
        if not any('CHECK' in c.upper() or '`' in c for c in t['contraintes']):
            man.append('aucune contrainte de contrôle')
        if t['niveau'] not in ('Technique', 'Site (globale)', 'Dérivée'):
            man.append('politique de sécurité au niveau des lignes à écrire')
            man.append('droits du rôle de PILIQI à écrire')
        if not t['controle_nuit'] and t['niveau'] not in ('Technique', 'Site (globale)'):
            man.append('pas de contrôle de la nuit')
        me = mig.get(t['nom_existant'] or t['table'])
        if me and me['cascade']:
            man.append(f"la migration existante a {me['cascade']} suppression(s) en cascade")
        t['migration_trouvee'] = me
        t['manques'] = man

    # ordre de création (graphe des clés)
    dep = defaultdict(set)
    for t in actives:
        for k in t['cles']:
            if k['cible'] and k['cible'] != t['table'] and k['cible'] in {a['table'] for a in actives}:
                dep[t['table']].add(k['cible'])
    noms_act = [t['table'] for t in actives]
    # tables proposées par le plan (decoupage/*.json, « tables_proposees ») et clés ajoutées par les parties
    # (donnees/cles-des-parties.tsv : table, table visée, partie, raison) : elles entrent dans l'ordre de création
    for _f in sorted(glob.glob(f'{R}/plan-parties/decoupage/*.json')):
        for _x in json.load(open(_f, encoding='utf-8')).get('tables_proposees', []):
            if _x['table'] not in noms_act:
                noms_act.append(_x['table'])
    _cp = f'{OUT}/cles-des-parties.tsv'
    if os.path.exists(_cp):
        for _l in open(_cp, encoding='utf-8'):
            if not _l.strip() or _l.startswith('#'):
                continue
            _t, _c = _l.rstrip('\n').split('\t')[:2]
            for _n in (_t, _c):
                if _n not in noms_act:
                    raise SystemExit(f'cles-des-parties.tsv : table inconnue {_n}')
            dep[_t].add(_c)
    # composantes fortement connexes (Tarjan)
    index, low, pile, sur_pile, comps = {}, {}, [], set(), []
    compteur = [0]

    def strong(v):
        index[v] = low[v] = compteur[0]
        compteur[0] += 1
        pile.append(v)
        sur_pile.add(v)
        for w in sorted(dep[v]):
            if w not in index:
                strong(w)
                low[v] = min(low[v], low[w])
            elif w in sur_pile:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = pile.pop()
                sur_pile.discard(w)
                comp.append(w)
                if w == v:
                    break
            comps.append(sorted(comp))

    import sys
    sys.setrecursionlimit(10000)
    for v in sorted(noms_act):
        if v not in index:
            strong(v)
    cycles = [c for c in comps if len(c) > 1]
    # Tarjan rend les composantes dans un ordre topologique inverse des dépendances : on peut les prendre dans l'ordre
    rang = {}
    ordre = []
    for c in comps:
        for v in c:
            rang[v] = len(ordre) + 1
            ordre.append(v)
    for t in tables:
        t['rang_creation'] = rang.get(t['table'])
    with open(f'{OUT}/tables-ordre.txt', 'w', encoding='utf-8') as f:
        f.write(f'{len(ordre)} tables à créer, dans cet ordre (une table après celles que ses clés visent) ; '
                f'{len(cycles)} cycle(s) de clés\n\n')
        for c in cycles:
            f.write('CYCLE\t' + ' ↔ '.join(c) + '\n')
        f.write('\n')
        for i, v in enumerate(ordre, 1):
            f.write(f"{i}\t{v}\t← {', '.join(sorted(dep[v])) or '—'}\n")

    json.dump({'tables': tables, 'migrations': mig, 'cycles': cycles}, open(f'{OUT}/tables.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)

    from collections import Counter
    etats = Counter(t['etat'] for t in tables)
    niveaux = Counter(t['niveau'] for t in actives)
    manques = Counter()
    manques_tables = defaultdict(set)
    for t in actives:
        for m in t['manques']:
            k = re.sub(r'\s*:.*$', '', m)
            k = re.sub(r'\d+ suppression\(s\)', 'des suppressions', k)
            manques[k] += 1
            manques_tables[k].add(t['table'])
    avec_migration = sum(1 for t in actives if t.get('migration_trouvee'))
    sans_fichier = sorted(set(mig) - {t['nom_existant'] or t['table'] for t in tables} - noms)
    with open(f'{OUT}/tables-bilan.md', 'w', encoding='utf-8') as f:
        f.write('# Tables qui existent déjà dans PILIQI : relevé pour le plan\n\n')
        f.write(f'- Fichiers de table de `cahier/2` : {len(tables)} ; à créer : {len(actives)} '
                f'(hors tables supprimées et tables d\'une autre base).\n')
        f.write('- États : ' + ', '.join(f'{k or "?"} {v}' for k, v in etats.most_common()) + '.\n')
        f.write('- Niveaux des tables à créer : ' + ', '.join(f'{k or "?"} {v}' for k, v in niveaux.most_common()) + '.\n')
        f.write(f'- Migrations du code existant : {len(mig)} tables créées ; '
                f"{sum(1 for m in mig.values() if m['cascade'])} avec une suppression en cascade ; "
                f"{sum(1 for m in mig.values() if m['rls'])} avec la sécurité au niveau des lignes.\n")
        f.write(f'- Tables de `cahier/2` déjà créées par une migration du code existant : {avec_migration}.\n')
        f.write(f'- Tables des migrations sans fichier dans `cahier/2` : {", ".join(sans_fichier) or "aucune"}.\n')
        f.write(f'- Cycles de clés : {len(cycles)}' + (' : ' + ' ; '.join(' ↔ '.join(c) for c in cycles) if cycles else '') + '.\n\n')
        f.write('Un cycle se ferme par la migration de la seconde table, qui ajoute la clé vers la première '
                '(`tables-de-la-base.md`). Ordre complet : `tables-ordre.txt`.\n\n')
        f.write('## Ce qui manque pour la fiche de création\n\n'
                'La phase « base » du plan complète chaque fiche de création (`tables-de-la-base.md`).\n\n'
                '| Manque | Tables | Cas |\n| --- | --- | --- |\n')
        for k, v in manques.most_common():
            f.write(f'| {k} | {len(manques_tables[k])} | {v} |\n')
    print(open(f'{OUT}/tables-bilan.md', encoding='utf-8').read())


main()
