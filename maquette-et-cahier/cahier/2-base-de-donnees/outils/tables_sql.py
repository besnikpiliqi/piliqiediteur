#!/usr/bin/env python3
"""Lit les fiches courtes (plan-parties/tables/<table>.md), les contrôle et fabrique la base entière en SQL, essayée sur
PostgreSQL 18 dans /dev/shm. Tout ce qui suit du niveau d'une table se fabrique ici : id, uuid, colonnes de portée, clés
composées, unicités de portée, index de chaque clé, sécurité au niveau des lignes, politiques, droits, déclencheurs
communs. Usage : tables_sql.py [--essai] [--table T …]  ; sortie : /dev/shm/tables/base.sql et la liste des défauts."""
import csv, glob, hashlib, os, re, subprocess, sys, collections
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get('TABLES_OUT', '/dev/shm/tables')
os.makedirs(OUT, exist_ok=True)
S = "NULLIF(current_setting('piliqi.societe_id', true), '')::bigint"
SE = "NULLIF(current_setting('piliqi.societe_ecriture', true), '')::bigint"
EA = "NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint"
OP = "NULLIF(current_setting('piliqi.operateur_id', true), '')::bigint"
li = lambda v: f"string_to_array(NULLIF(current_setting('piliqi.{v}', true), ''), ',')::bigint[]"
L, E, LA, SC, LT = [li(v) for v in ('etablissements_lisibles', 'etablissements_ecriture', 'liens_actifs', 'societes_clientes', 'liens_termines')]
canon = {r['table']: r for r in csv.DictReader(open(f'{P}/donnees/tables-canon.tsv', encoding='utf-8'), delimiter='\t')}
defauts = collections.defaultdict(list)
REGLES = {i for f in glob.glob('/home/user/piliqiediteur/.claude/rules/*/*.md') for i in re.findall(r'\[([A-Z]{3}\d+)\]', open(f, encoding='utf-8').read())}
CMP = {'grand': 'bigint', 'entier': 'integer', 'petit': 'smallint', 'centimes': 'bigint', 'taux': 'smallint', 'instant': 'timestamptz(0)',
       'jour': 'date', 'heure': 'time(0)', 'booléen': 'boolean', 'json': 'jsonb', 'uuid': 'uuid', 'octets': 'bytea'}


def court(n):
    if len(n.encode()) <= 63:
        return n
    return n.encode()[:55].decode('ascii', 'ignore').rstrip('_') + '_' + hashlib.sha1(n.encode()).hexdigest()[:7]


def niveau(n):
    n = n.strip()
    for k in ('Lien et établissement', 'Société et établissement', 'Établissement (ou Société', 'Établissement', 'Société', 'Cabinet', 'Lien', 'Site', 'Éditeur', 'Technique', 'Racine'):
        if n.startswith(k):
            return {'Établissement (ou Société': 'Société et établissement'}.get(k, k)
    return '?'


class T:
    pass


def lire(f):
    t = T()
    s = open(f, encoding='utf-8').read()
    t.nom = os.path.basename(f)[:-3]
    if not s.startswith(f'### {t.nom}\n'):
        defauts[t.nom].append('titre')
    t.niv = niveau((re.search(r'^- Niveau : (.*)$', s, re.M) or [0, '?'])[1])
    t.partie = (re.search(r'^- Partie : (.*)$', s, re.M) or [0, '?'])[1].strip()
    if re.search(r'À RÉGLER|^- À faire|^- Index à écrire|^- Note', s, re.M):
        defauts[t.nom].append('brouillon')
    else:
        for k in ('Reprend', 'Rôle', 'Droits', 'Formulaire', 'Conservation', 'Règles'):
            if not re.search(rf'^- {k} : \S', s, re.M):
                defauts[t.nom].append(f'sans « {k} »')
        ligne = re.search(r'^- Règles : (.*)$', s, re.M)
        codes = {i[:3] for i in REGLES}
        for c, n in re.findall(r'\b([A-Z]{3})(\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*)', ligne[1] if ligne else ''):
            for x in re.findall(r'\d+', n):
                if c in codes and c + x not in REGLES:
                    defauts[t.nom].append(f'règle inconnue : {c}{x}')
        if ligne and not re.search(r'\b[A-Z]{3}\d+', ligne[1]):
            defauts[t.nom].append('aucune règle citée par son numéro')
        if re.search(r'[ée]tude de la partie|cahier/|QW?\d+[.\-]\d|\(W\d\d\)|\b[EN]\d+\.\d', s):
            defauts[t.nom].append('renvoi à une étude, au cahier ou à une question (la fiche ne cite que des règles)')
        m = re.search(r'^- Formulaire : (.*)$', s, re.M)
        if m and not m[1].startswith('aucune'):
            pas = [c.strip('` ') for c in m[1].split(' — ')[0].split(',') if c.strip('` ') not in re.findall(r'^\| (\w+) \|', s, re.M)]
            if pas:
                defauts[t.nom].append(f'formulaire sur une colonne inconnue : {pas}')
    t.cols = []
    for l in re.findall(r'^\| (\w+) \| (.*?) \| (oui|non) \| (.*?) \| ?(.*?) ?\|$', s, re.M):
        t.cols.append(l)
    lignes = len([1 for l in s.split('\n') if l.startswith('| ')]) - 1
    if lignes != len(t.cols):
        defauts[t.nom].append(f'{lignes - len(t.cols)} ligne(s) de colonne illisible(s)')
    pr = lambda k: re.findall(rf'^- {k} : (.*)$', s, re.M)
    t.droits = (pr('Droits') or ['À RÉGLER'])[0]
    t.uniques, t.index, t.cles, t.controles, t.figes = pr('Unique'), pr('Index'), pr('Clé'), pr('Contrôle'), pr('Figé')
    t.exclusions = pr('Sans chevauchement')
    t.ecrits = []
    for x in pr('Déclencheur'):
        m = re.match(r'`(\w+)` : (\S.*)$', x)
        if not m or not m[1].startswith(t.nom[:40]) or len(m[1].encode()) > 63:
            defauts[t.nom].append(f'déclencheur illisible (`<table>_20_<sens>` : ce qu’il refuse) : {x[:80]}')
        else:
            t.ecrits.append((m[1], m[2]))
    t.sans_uuid = bool(re.search(r'^- Sans uuid', s, re.M))
    t.cle_primaire = (pr('Clé primaire') or [None])[0]
    t.lecture = (pr('Lecture') or [''])[0].split(' — ')[0].strip()
    m = re.fullmatch(r'liens terminés où `(.+)`', t.lecture)
    t.lecture, t.lecture_si = ('liens terminés', m[1]) if m else (t.lecture, '')
    m = re.fullmatch(r'société où `(.+)`', t.lecture)
    t.lecture, t.lecture_si = ('société où', m[1]) if m else (t.lecture, t.lecture_si)
    if t.lecture == 'société où' and t.niv not in ('Société', 'Société et établissement'):
        defauts[t.nom].append(f'lecture « société où » hors de son niveau : {t.niv}')
    if t.lecture not in ('', 'comptable', 'liens précédents', 'liens terminés', 'hors établissement', 'société où', 'hors société'):
        defauts[t.nom].append(f'lecture inconnue : {t.lecture}')
    t.auteurs = [x.split(' — ')[0].strip() for x in pr('Auteurs')]
    t.texte = s
    return t


tables = {}
for f in sorted(glob.glob(f'{P}/tables/*.md')):
    x = lire(f)
    if x.nom not in canon:
        defauts[x.nom].append('hors de tables-canon.tsv')
        continue
    tables[x.nom] = x
for n in canon:
    if n not in tables:
        defauts[n].append('sans fiche')

for t in tables.values():
    t.portee = []
    if t.niv in ('Société', 'Cabinet', 'Lien', 'Lien et établissement', 'Établissement', 'Société et établissement') or t.nom in ('etablissements', 'liens_cabinet'):
        t.portee.append('societe_id')
    if t.niv in ('Établissement', 'Lien et établissement', 'Société et établissement'):
        t.portee.append('etablissement_id')
    t.noms = [c[0] for c in t.cols]
    if t.niv in ('Lien', 'Lien et établissement') and 'lien_id' not in t.noms:
        t.cols.insert(0, ('lien_id', '→ liens_cabinet', 'non', '—', 'lien ou déclaration'))
    # « - Auteurs : <geste> » : les colonnes d'auteur d'une ligne que la société ou son comptable écrit
    # (tables-de-la-base.md, « Tables d'un lien ») ; « <geste> facultatif » : le geste peut ne pas avoir eu lieu
    t.gestes = []
    for a in t.auteurs:
        m = re.match(r'(\w+)( facultatif)?$', a)
        if not m:
            defauts[t.nom].append(f'auteurs illisibles : {a}')
            continue
        b, fac = m[1], bool(m[2])
        t.gestes.append((b, fac))
        deja = {c[0] for c in t.cols}
        for c in ((('lien_id', '→ liens_cabinet', 'oui'),) if 'lien_id' not in deja else ()) + ((('cabinet_id', '→ societes', 'oui'),) if 'cabinet_id' not in deja else ()) + ((f'{b}_id', '→ users', 'oui'), (f'{b}_cabinet_id', 'grand', 'oui')):
            t.cols.append((*c, '—', 'auteur'))
    t.noms = [c[0] for c in t.cols]
    t.un, t.idx, t.fk, t.ck = [], [], [], []
    for b, fac in t.gestes:
        n = f'num_nonnulls({b}_id, {b}_cabinet_id)'
        t.ck.append((court(f'{t.nom}_{b}_un_auteur'), f'{n} <= 1' if fac else f'{n} = 1'))
        t.ck.append((court(f'{t.nom}_{b}_cabinet_exige'), f'{b}_cabinet_id IS NULL OR (cabinet_id IS NOT NULL AND lien_id IS NOT NULL)'))
    t.figements = []

PROPRE = ('Établissement',)


def cols_de(x):
    out, prof, cur = [], 0, ''
    for ch in x:
        if ch == ',' and prof == 0:
            out.append(cur.strip())
            cur = ''
            continue
        prof += (ch == '(') - (ch == ')')
        cur += ch
    return [c for c in out + [cur.strip()] if c]


def parenthese(x):
    i = x.find('(')
    if i < 0:
        return None, x
    prof = 0
    for j in range(i, len(x)):
        prof += (x[j] == '(') - (x[j] == ')')
        if prof == 0:
            return x[i + 1:j], x[j + 1:]
    return None, x


def unicite(t, cols, ou=None, nom=None, nuls=False):
    base = [re.split(r'\s', c)[0] for c in cols]
    if ou is None and any(u[1] == base and not u[2] for u in t.un):
        return
    n = nom or court(f"{t.nom}_{'_'.join(re.sub(r'[^a-z0-9_]', '', b) for b in base)}_unique")
    while any(u[0] == n for u in t.un):
        n = court(n + '_bis')
    t.un.append((n, cols if ou else base, ou, nuls))


for t in tables.values():
    if t.niv in ('Technique',):
        continue
    if not t.sans_uuid:
        if 'etablissement_id' in t.portee and t.niv == 'Établissement':
            unicite(t, ['etablissement_id', 'uuid'])
        elif t.portee:
            unicite(t, ['societe_id', 'uuid'])
        else:
            unicite(t, ['uuid'])
    if t.niv == 'Établissement':
        unicite(t, ['etablissement_id', 'id'])
    elif t.portee:
        unicite(t, ['societe_id', 'id'])

type_soc = next((c[0] for c in tables['societes'].cols if c[0] in ('type', 'type_activite')), 'type') if 'societes' in tables else 'type'


def type_sql(t, c):
    nom, ty, nul, d, _ = c
    ty = ty.strip()
    ex = []
    if ty.startswith('→'):
        return 'bigint', ex
    m = re.match(r'texte\((\d+)(?:, ?(\d+))?\)$', ty)
    if m:
        a, b = (1, m[1]) if not m[2] else (m[1], m[2])
        ex.append((f'{nom}_longueur', f'char_length({nom}) = {a}' if a == b else f'char_length({nom}) BETWEEN {a} AND {b}'))
        return 'text', ex
    if ty == 'texte':
        defauts[t.nom].append(f'texte sans longueur : {nom}')
        return 'text', ex
    m = re.match(r'liste\((.*)\)$', ty)
    if m:
        v = [x.strip().strip("'`") for x in m[1].split(',')]
        ex.append((f'{nom}_connu', f"{nom} IN ({', '.join(chr(39) + x + chr(39) for x in v)})"))
        return 'text', ex
    m = re.match(r'(centimes|taux|grand|entier|petit)\((-?\d+), ?(-?\d+)\)$', ty)
    if m:
        ex.append((f'{nom}_borne', f'{nom} BETWEEN {m[2]} AND {m[3]}'))
        return CMP[m[1]], ex
    m = re.match(r'décimal\((\d+), ?(\d+)\)$', ty)
    if m:
        return f'numeric({m[1]},{m[2]})', ex
    m = re.match(r'(clé|compacte)\((\w+)\)$', ty)
    if m:
        f = 'sans_casse_ni_accents' if m[1] == 'clé' else 'forme_compacte'
        return f'text COLLATE "C" GENERATED ALWAYS AS (public.{f}({m[2]})) STORED', ex
    m = re.match(r'calculé (\w+(?:\(\d+\))?) : `(.*)`$', ty)
    if m:
        if m[1] not in CMP and m[1] != 'texte':
            defauts[t.nom].append(f'type calculé inconnu : {nom} · {m[1]} (texte, {", ".join(CMP)})')
        return f'{CMP.get(m[1], "text")} GENERATED ALWAYS AS ({m[2]}) STORED', ex
    m = re.match(r'liste de (grand|entier|petit|texte|uuid)$', ty)
    if m:
        return ('text' if m[1] == 'texte' else CMP[m[1]]) + '[]', ex
    if ty in CMP:
        return CMP[ty], ex
    defauts[t.nom].append(f'type inconnu : {nom} · {ty}')
    return 'text', ex


def defaut_sql(ty, d):
    d = d.strip().strip('`')
    if d in ('—', '-', ''):
        return ''
    if re.fullmatch(r"-?\d+|true|false|now\(\)|uuidv7\(\)|'.*'(::\w+(\[\])?)?|CURRENT_DATE", d):
        return f' DEFAULT {d}'
    return " DEFAULT '" + d.strip("'").replace("'", "''") + "'"


def cible_cols(t, c, u):
    """clé composée de la colonne c de t vers la table u"""
    if u.nom == 'societes' or u.niv in ('Site', 'Éditeur', 'Technique') or not t.portee:
        return [c], ['id']
    if u.niv == 'Établissement' and 'etablissement_id' in t.portee:
        return ['etablissement_id', c], ['etablissement_id', 'id']
    return ['societe_id', c], ['societe_id', 'id']


def ajoute_fk(t, cols, u, vers, nom=None):
    if u not in tables:
        defauts[t.nom].append(f'clé vers une table inconnue : {u}')
        return
    k = tables[u]
    if vers != ['id']:
        if not any(sorted(x[1]) == sorted(vers) and not x[2] for x in k.un):
            connues = set(k.noms) | set(k.portee) | {'id', 'uuid', 'type_societe'}
            if not set(vers) <= connues:
                defauts[t.nom].append(f'clé vers des colonnes inconnues : {u} ({", ".join(vers)})')
                return
            unicite(k, vers)
    elif k.cle_primaire:
        defauts[t.nom].append(f'clé vers {u}, dont la clé primaire n’est pas id')
        return
    n = nom or court(f"{t.nom}_{'_'.join(cols)}_fk")
    if not any(x[1] == cols and x[2] == u for x in t.fk):
        t.fk.append((n, cols, u, vers))


for t in tables.values():
    if t.niv == 'Technique':
        continue
    if 'etablissement_id' in t.portee:
        ajoute_fk(t, ['societe_id', 'etablissement_id'], 'etablissements', ['societe_id', 'id'])
    elif t.niv == 'Cabinet':
        ajoute_fk(t, ['societe_id', 'type_societe'], 'societes', ['id', type_soc])
    elif t.portee:
        ajoute_fk(t, ['societe_id'], 'societes', ['id'])
    explicites = set()
    if t.gestes:
        explicites.add(('cabinet_id', 'societes'))
        ajoute_fk(t, ['societe_id', 'lien_id', 'cabinet_id'], 'liens_cabinet', ['societe_id', 'id', 'cabinet_id'])
        for b, fac in t.gestes:
            ajoute_fk(t, ['cabinet_id', f'{b}_cabinet_id'], 'users', ['societe_id', 'id'])
    for x in t.cles:
        m = re.match(r'`?(?:(\w+)`? )?`?\(([\w, ]+)\) → (\w+) \(([\w, ]+)\)', x)
        if not m:
            defauts[t.nom].append(f'clé illisible : {x[:80]}')
            continue
        cc = cols_de(m[2])
        manque = [c for c in cc if c not in t.noms and c not in t.portee + ['id', 'uuid', 'type_societe']]
        if manque:
            defauts[t.nom].append(f'clé sur une colonne inconnue : {manque}')
            continue
        ajoute_fk(t, cc, m[3], cols_de(m[4]), m[1])
        explicites |= {(cc[-1], m[3])}
        explicites |= {(c, m[3]) for c in cc}
    for c in t.cols:
        m = re.match(r'→ (\w+)', c[1])
        if not m:
            continue
        if t.niv in ('Site', 'Éditeur') and c[0] == 'etablissement_id' and 'societe_id' in t.noms:
            ajoute_fk(t, ['societe_id', 'etablissement_id'], 'etablissements', ['societe_id', 'id'])
            continue
        if (c[0], m[1]) in explicites:
            continue
        if m[1] not in tables:
            defauts[t.nom].append(f'colonne vers une table inconnue : {c[0]} → {m[1]}')
            continue
        a, b = cible_cols(t, c[0], tables[m[1]])
        ajoute_fk(t, a, m[1], b)

NOM = r'(?:`(\w+)` ?:? ?)?'
for t in tables.values():
    for genre, liste in (('u', t.uniques), ('i', t.index)):
        for x in liste:
            m = re.match(NOM, x)
            nom = m[1]
            reste = x[m.end():]
            trg = 'trigrammes' in reste.split('—')[0]
            dedans, apres = parenthese(re.sub(r'^\s*`\(', '(', reste))
            if dedans is None:
                defauts[t.nom].append(f'{"unicité" if genre == "u" else "index"} illisible : {x[:80]}')
                continue
            ou = re.search(r'où `([^`]*)`', apres)
            if not ou and re.search(r'\boù\b', apres.split(' — ')[0]):
                defauts[t.nom].append(f'condition sans accents graves : {x[:80]}')
                continue
            cc = cols_de(dedans)
            libres = [re.split(r'\s', c)[0] for c in cc if '(' not in c]
            inc = [c for c in libres if c not in t.noms and c not in t.portee + ['id', 'uuid', 'type_societe', 'created_at', 'updated_at'] and t.niv != 'Technique']
            if inc:
                defauts[t.nom].append(f'{"unicité" if genre == "u" else "index"} sur une colonne inconnue : {inc}')
                continue
            if genre == 'u':
                unicite(t, cc, ou[1] if ou else None, nom, 'nuls égaux' in apres)
            else:
                n = nom or court(f"{t.nom}_{'_'.join(re.sub(r'[^a-z0-9_]', '', re.split(r'[ ]', c)[0]) for c in cc)}{'_partiel' if ou else ''}_{'trgm_' if trg else ''}idx")
                while any(i[0] == n for i in t.idx):
                    n = court(n + '_bis')
                t.idx.append((n, cc, ou[1] if ou else None, trg))
            if '—' not in apres and genre == 'i':
                defauts[t.nom].append(f'index sans sa lecture : {x[:60]}')
    for x in t.controles:
        m = re.match(r'`(\w+)` : `(.*?)`(?: — .*)?$', x)
        if not m:
            defauts[t.nom].append(f'contrôle illisible : {x[:80]}')
            continue
        t.ck.append((m[1], m[2]))
    t.exclus = []
    for x in t.exclusions:
        m = re.match(r'\(([\w, ]+)\) de (\w+) à (\w+)(?: où `([^`]*)`)?(?: — .*)?$', x)
        types = {c[0]: c[1].strip() for c in t.cols}
        if not m or m[2] not in types or m[3] not in types:
            defauts[t.nom].append(f'chevauchement illisible : {x[:80]}')
            continue
        cc = cols_de(m[1])
        inc = [c for c in cc if c not in t.noms and c not in t.portee]
        if inc or types[m[2]] != types[m[3]] or types[m[2]] not in ('jour', 'instant'):
            defauts[t.nom].append(f'chevauchement : colonne inconnue, ou bornes qui ne sont ni deux jours ni deux instants : {inc or x[:60]}')
            continue
        borne = f"daterange({m[2]}, {m[3]}, '[]')" if types[m[2]] == 'jour' else f"tstzrange({m[2]}, {m[3]}, '[)')"
        t.exclus.append((court(f'{t.nom}_sans_chevauchement' + ('' if not t.exclus else f'_{len(t.exclus) + 1}')), ', '.join(f'{c} WITH =' for c in cc) + f', {borne} WITH &&', m[4]))
    for x in t.figes:
        m = re.match(r'(?:quand `(.*?)` : |toujours : )(.*?)(?: — .*)?$', x)
        if not m:
            defauts[t.nom].append(f'figement illisible : {x[:80]}')
            continue
        cc = [c.strip('` ') for c in m[2].split(',')]
        cc = [] if cc == ['toute la ligne'] else cc
        inc = [c for c in cc if c not in t.noms]
        if inc:
            defauts[t.nom].append(f'figement d’une colonne inconnue : {inc}')
            continue
        t.figements.append((m[1], cc))

sql = {k: [] for k in ('tables', 'uniques', 'fk', 'index', 'rls', 'droits', 'declencheurs')}
for t in tables.values():
    corps = []
    if t.niv == 'Technique':
        if t.nom == 'migrations':
            continue
    if t.cle_primaire is None and 'id' not in t.noms:
        corps.append('id bigint GENERATED ALWAYS AS IDENTITY')
    if not t.sans_uuid and t.niv != 'Technique' and 'uuid' not in t.noms:
        corps.append('uuid uuid NOT NULL DEFAULT uuidv7()')
    if 'societe_id' in t.portee:
        corps.append('societe_id bigint NOT NULL')
    if 'etablissement_id' in t.portee:
        corps.append('etablissement_id bigint' + (' NULL' if t.niv == 'Société et établissement' else ' NOT NULL'))
    if t.niv == 'Cabinet':
        corps.append("type_societe text NOT NULL DEFAULT 'cabinet'")
        t.ck.append((f'{t.nom}_type_societe_cabinet', "type_societe = 'cabinet'"))
    nomsck = {c[0] for c in t.ck}
    for c in t.cols:
        if c[0] in t.portee or c[0] in ('id', 'created_at', 'updated_at') and t.niv != 'Technique':
            defauts[t.nom].append(f'colonne commune écrite deux fois : {c[0]}')
            continue
        ty, ex = type_sql(t, c)
        g = 'GENERATED' in ty
        corps.append(f"{c[0]} {ty}" + ('' if g else (' NULL' if c[2] == 'oui' else ' NOT NULL') + defaut_sql(c[1], c[3])))
        for n, e in ex:
            n = court(f'{t.nom}_{n}')
            if n not in nomsck:
                t.ck.append((n, e))
                nomsck.add(n)
    d = t.droits
    ajout_seul = d.startswith('ajout seul')
    lecture = d.startswith('lecture seule')
    modif = not ajout_seul and not lecture and ('modifier' in d or 'À RÉGLER' in d)
    if t.niv != 'Technique':
        corps.append('created_at timestamptz(0) NOT NULL')
        if modif or lecture:
            corps.append('updated_at timestamptz(0) NOT NULL')
    corps.append(f"CONSTRAINT {court(t.nom + '_pkey')} PRIMARY KEY ({t.cle_primaire or 'id'})")
    for n, e in t.ck:
        if len(n.encode()) > 63:
            defauts[t.nom].append(f'nom trop long : {n}')
        corps.append(f'CONSTRAINT {n} CHECK ({e})')
    sql['tables'].append((t.nom, f'CREATE TABLE {t.nom} (\n  ' + ',\n  '.join(corps) + '\n);'))
    for n, cc, ou, nuls in t.un:
        if ou or any('(' in c or ' ' in c for c in cc):
            sql['uniques'].append((t.nom, f"CREATE UNIQUE INDEX {n} ON {t.nom} ({', '.join(cc)})" + (' NULLS NOT DISTINCT' if nuls else '') + (f' WHERE {ou}' if ou else '') + ';'))
        else:
            sql['uniques'].append((t.nom, f"ALTER TABLE {t.nom} ADD CONSTRAINT {n} UNIQUE" + (' NULLS NOT DISTINCT' if nuls else '') + f" ({', '.join(cc)});"))
    for n, corps_x, ou in t.exclus:
        sql['uniques'].append((t.nom, f'ALTER TABLE {t.nom} ADD CONSTRAINT {n} EXCLUDE USING gist ({corps_x})' + (f' WHERE ({ou})' if ou else '') + ';'))
    for n, cc, u, v in t.fk:
        sql['fk'].append((t.nom, f"ALTER TABLE {t.nom} ADD CONSTRAINT {n} FOREIGN KEY ({', '.join(cc)}) REFERENCES {u} ({', '.join(v)}) ON DELETE RESTRICT;"))
        menees = [[re.split(r'\s', c)[0] for c in x[1]] for x in t.un if not x[2]] + [[re.split(r'\s', c)[0] for c in x[1]] for x in t.idx if not x[2] and not x[3]]
        if not any(set(m[:len(cc)]) == set(cc) for m in menees):
            nuls = [c[0] for c in t.cols if c[0] in cc and c[2] == 'oui']
            t.idx.append((court(f"{t.nom}_{'_'.join(cc)}_idx"), cc, ' AND '.join(f'{c} IS NOT NULL' for c in nuls) or None, False))
    for n, cc, ou, trg in t.idx:
        if trg:
            cc = [c + (' gin_trgm_ops' if i == len(cc) - 1 and ' ' not in c else '') for i, c in enumerate(cc)]
        sql['index'].append((t.nom, f"CREATE INDEX {n} ON {t.nom}{' USING gin' if trg else ''} ({', '.join(cc)}){' WHERE ' + ou if ou else ''};"))
    gen = {c[0] for c in t.cols if re.match(r'(clé|compacte)\(|calculé ', c[1])}
    m = re.search(r'modifier \(([^)]*)\)', d)
    colonnes = [c.strip('` ') for c in m[1].split(',')] if m else [c for c in t.noms if c not in gen]
    inc = [c for c in colonnes if c not in t.noms and c != 'updated_at']
    if inc:
        defauts[t.nom].append(f'droit de modifier une colonne inconnue : {inc}')
        colonnes = [c for c in colonnes if c not in inc]
    ajoute = ajout_seul or 'ajouter' in d or 'À RÉGLER' in d
    droits = ['SELECT'] + (['INSERT'] if ajoute else []) + (['DELETE'] if 'supprimer' in d else [])
    sql['droits'].append((t.nom, f'REVOKE ALL ON {t.nom} FROM PUBLIC;'))
    if t.niv == 'Technique':
        sql['droits'].append((t.nom, f'GRANT SELECT, INSERT, UPDATE, DELETE ON {t.nom} TO piliqi_app;'))
        continue
    sql['droits'].append((t.nom, f"GRANT {', '.join(droits)} ON {t.nom} TO piliqi_app;"))
    if modif and colonnes:
        sql['droits'].append((t.nom, f"GRANT UPDATE ({', '.join(dict.fromkeys(colonnes + ['updated_at']))}) ON {t.nom} TO piliqi_app;"))
    if t.niv != 'Site' or t.lecture == 'hors société':
        lit, ecrit = None, None
        if t.nom == 'societes':
            lit, ecrit = f'id = {S}', f'id = {SE}'
        elif t.nom == 'etablissements':
            lit, ecrit = f'societe_id = {S} AND id = ANY ({L})', f'societe_id = {S} AND id = ANY ({E})'
        elif t.nom == 'liens_cabinet':
            lit, ecrit = f'societe_id = {S} OR cabinet_id = {S}', f'societe_id = {SE}'  # un lien naît, change et finit dans le contexte de la société cliente
        elif t.niv == 'Éditeur':
            lit = ecrit = f'{OP} IS NOT NULL'
        elif t.niv == 'Site':
            lit = ecrit = f'{S} IS NULL'
        elif t.niv in ('Société', 'Cabinet'):
            lit, ecrit = f'societe_id = {S}', f'societe_id = {SE}'
            if t.lecture == 'comptable':
                lit += f' OR societe_id = ANY ({SC})'
            if t.lecture in ('hors établissement', 'société où'):
                lit, ecrit = f'{lit} AND {EA} IS NULL', f'{ecrit} AND {EA} IS NULL'
        elif t.niv == 'Établissement':
            lit, ecrit = f'societe_id = {S} AND etablissement_id = ANY ({L})', f'societe_id = {S} AND etablissement_id = ANY ({E})'
        elif t.niv == 'Lien et établissement':  # le comptable n'a aucun établissement où écrire : la société où écrire, sur un établissement lisible
            lit, ecrit = f'societe_id = {S} AND etablissement_id = ANY ({L})', f'societe_id = {SE} AND etablissement_id = ANY ({L})'
        elif t.niv == 'Société et établissement':
            lit = f'societe_id = {S} AND (etablissement_id = ANY ({L}) OR (etablissement_id IS NULL AND {EA} IS NULL))'
            # un comptable, qui n'a aucun établissement où écrire, écrit par la société où écrire sur un établissement lisible
            ecrit = (f'societe_id = {S} AND (etablissement_id = ANY ({E}) OR ({EA} IS NULL AND societe_id = {SE}'
                     f' AND (etablissement_id IS NULL OR ({E} IS NULL AND etablissement_id = ANY ({L})))))')
            if t.lecture in ('hors établissement', 'société où'):
                lit = f'societe_id = {S} AND {EA} IS NULL AND (etablissement_id IS NULL OR etablissement_id = ANY ({L}))'
                ecrit = f'societe_id = {SE} AND {EA} IS NULL AND (etablissement_id IS NULL OR etablissement_id = ANY ({L}))'
        elif t.niv == 'Lien':
            # le panneau d'un établissement ne lit et n'écrit du lien que les lignes de son établissement
            ou = f'(etablissement_id = ANY ({L}) OR (etablissement_id IS NULL AND {EA} IS NULL))' if 'etablissement_id' in t.noms else f'{EA} IS NULL'
            if t.lecture == 'liens précédents':  # la paie et les documents remis ne s'ouvrent jamais depuis ce panneau
                ou = f'{EA} IS NULL' + (f' AND (etablissement_id IS NULL OR etablissement_id = ANY ({L}))' if 'etablissement_id' in t.noms else '')
            lit, ecrit = f'(societe_id = {S} AND {ou}) OR (lien_id = ANY ({LA}) AND societe_id = ANY ({SC}))', f'societe_id = {SE} AND {ou}'
            if t.lecture in ('liens précédents', 'liens terminés'):
                lit = f'(societe_id = {S} AND {ou}) OR societe_id = ANY ({SC})'
            if t.lecture == 'liens terminés':
                lit += f' OR (lien_id = ANY ({LT}) AND ({t.lecture_si}))' if t.lecture_si else f' OR lien_id = ANY ({LT})'
        else:
            defauts[t.nom].append(f'niveau sans politique : {t.niv}')
            continue
        if t.lecture == 'société où':  # l'opérateur de l'éditeur lit toute la société ; elle, ses lignes de la condition
            lit += f' AND ({OP} IS NOT NULL OR ({t.lecture_si}))'
        r = [f'ALTER TABLE {t.nom} ENABLE ROW LEVEL SECURITY;', f'ALTER TABLE {t.nom} FORCE ROW LEVEL SECURITY;',
             f'CREATE POLICY {court(t.nom + "_lecture")} ON {t.nom} FOR SELECT TO piliqi_app USING ({lit});']
        if ajoute:
            r.append(f'CREATE POLICY {court(t.nom + "_ajout")} ON {t.nom} FOR INSERT TO piliqi_app WITH CHECK ({ecrit});')
        if modif:
            r.append(f'CREATE POLICY {court(t.nom + "_modification")} ON {t.nom} FOR UPDATE TO piliqi_app USING ({ecrit}) WITH CHECK ({ecrit});')
        if 'supprimer' in d:
            r.append(f'CREATE POLICY {court(t.nom + "_suppression")} ON {t.nom} FOR DELETE TO piliqi_app USING ({ecrit});')
        sql['rls'].append((t.nom, '\n'.join(r)))
    if ajout_seul:
        sql['declencheurs'].append((t.nom, f"CREATE TRIGGER {court(t.nom + '_10_ajout_seul')} BEFORE UPDATE OR DELETE ON {t.nom} FOR EACH ROW EXECUTE FUNCTION public.garde_ajout_seul();\n"
                                    f"CREATE TRIGGER {court(t.nom + '_10_ajout_seul_vidage')} BEFORE TRUNCATE ON {t.nom} FOR EACH STATEMENT EXECUTE FUNCTION public.garde_ajout_seul();"))
    for i, (cond, cc) in enumerate(t.figements):
        w = ''
        if cond:
            w = ' WHEN (' + re.sub(r"'[^']*'|\b([a-z_][a-z0-9_]*)\b", lambda m: f'OLD.{m[1]}' if m[1] and m[1] in t.noms else m[0], cond) + ')'
        suf = '' if i == 0 else f'_{i + 1}'
        sql['declencheurs'].append((t.nom, f"CREATE TRIGGER {court(t.nom + '_10_fige' + suf)} BEFORE UPDATE{' OR DELETE' if cond or not cc else ''} ON {t.nom} FOR EACH ROW{w} EXECUTE FUNCTION public.garde_colonnes_figees({', '.join(chr(39) + c + chr(39) for c in cc)});"))

essai = open(f'{P}/travail/plan-socle/essai-socle.sql', encoding='utf-8').read()


def fonction(n):
    m = re.search(rf'CREATE OR REPLACE FUNCTION public\.{n}\(.*?\$\$;', essai, re.S)
    k = re.search(rf'CREATE OR REPLACE FUNCTION public\.{n}\(.*?AS \$\$.*?\$\$;', essai, re.S)
    return (k or m)[0]


tete = ['\\set ON_ERROR_STOP off', 'SET client_min_messages = warning;'] + [
    f"CREATE ROLE {r} NOLOGIN{x};" for r, x in (('piliqi_migrations', ''), ('piliqi_app', ''), ('piliqi_controle', ' BYPASSRLS'))] + [
    'CREATE EXTENSION pg_trgm; CREATE EXTENSION btree_gin; CREATE EXTENSION btree_gist;', 'GRANT ALL ON SCHEMA public TO piliqi_migrations; GRANT USAGE ON SCHEMA public TO piliqi_app, piliqi_controle;', 'SET ROLE piliqi_migrations;'] + [
    fonction(n) for n in ('sans_casse_ni_accents', 'forme_compacte', 'garde_ajout_seul', 'garde_colonnes_figees')]
with open(f'{OUT}/base.sql', 'w', encoding='utf-8') as f:
    f.write('\n'.join(tete) + '\n')
    for k in ('tables', 'uniques', 'fk', 'index', 'rls', 'droits', 'declencheurs'):
        f.write(f'\\echo == {k}\n')
        for n, x in sql[k]:
            f.write(f'-- {n}\n{x}\n')
CONTROLES = {
    'table sans sécurité au niveau des lignes': "SELECT relname FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE nspname='public' AND relkind='r' AND NOT (relrowsecurity AND relforcerowsecurity) AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid=c.oid AND a.attname='societe_id')",
    'clé étrangère sans index': "SELECT c.conrelid::regclass||' '||c.conname FROM pg_constraint c WHERE c.contype='f' AND NOT EXISTS (SELECT 1 FROM pg_index i WHERE i.indrelid=c.conrelid AND (SELECT array_agg(k ORDER BY k) FROM unnest((i.indkey::int2[])[0:cardinality(c.conkey)-1]) k) = (SELECT array_agg(k ORDER BY k) FROM unnest(c.conkey) k))",
    'clé simple vers une table d’une société': "SELECT c.conrelid::regclass||' → '||c.confrelid::regclass FROM pg_constraint c WHERE c.contype='f' AND cardinality(c.conkey)=1 AND c.confrelid<>'societes'::regclass AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid=c.confrelid AND a.attname='societe_id') AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid=c.conrelid AND a.attname='societe_id' AND a.attnotnull)",
    'droit TRUNCATE au rôle de PILIQI': "SELECT relname FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE nspname='public' AND relkind='r' AND has_table_privilege('piliqi_app', c.oid, 'TRUNCATE')",
}
with open(f'{OUT}/controles.sql', 'w', encoding='utf-8') as f:
    f.write("SELECT count(*) || ' tables' FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE nspname='public' AND relkind='r';\n")
    f.write("SELECT count(*) || ' clés étrangères' FROM pg_constraint WHERE contype='f';\nSELECT count(*) || ' index' FROM pg_index i JOIN pg_class c ON c.oid=i.indrelid JOIN pg_namespace n ON n.oid=c.relnamespace WHERE nspname='public';\n")
    for k, q in CONTROLES.items():
        f.write(f"SELECT 'DÉFAUT {k.replace(chr(39), chr(39) * 2)} : ' || q.x FROM ({q}) q(x);\n")
if OUT == '/dev/shm/tables':
    with open(f'{P}/donnees/declencheurs-a-ecrire.tsv', 'w', encoding='utf-8') as f:
        f.write('table\tdéclencheur\tce qu’il refuse\n' + ''.join(f'{t.nom}\t{n}\t{q}\n' for t in tables.values() for n, q in t.ecrits))
qui = [a for a in sys.argv[1:] if not a.startswith('--') and a in tables]
qui += [n for n, r in canon.items() if r['groupe'] in sys.argv[1:]]
brouillons = [n for n, d in defauts.items() if 'brouillon' in d]
print(f'{len(tables)} fiches, {len(brouillons)} encore en brouillon')
for n in sorted(defauts):
    d = [x for x in defauts[n] if x != 'brouillon' or n in qui]
    if d and (not qui or n in qui):
        print(f'  {n} : ' + ' ; '.join(d))
if '--essai' in sys.argv:
    r = subprocess.run(['bash', f'{P}/outils/tables_essai.sh'], capture_output=True, text=True, timeout=300)
    print(r.stdout[-9000:], r.stderr[-1500:])
