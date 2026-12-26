# Compare colonne par colonne les tables de cahier/2 et celles de l'essai SQL (type, nul, défaut, noms de contraintes et déclencheurs).
import re, sys
C2 = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/'
ESSAI = sys.argv[1]
TABLES = ['sequences_documents', 'factures', 'lignes_facture', 'preuves_operation', 'annulations_preuve_operation',
          'bordereaux_detaxe', 'annulations_bordereau_detaxe', 'visas_detaxe']
sql = open(ESSAI, encoding='utf-8').read()

def norm_type(t):
    t = t.lower().strip()
    t = t.replace('bigint identité', 'bigint').replace('timestamp with time zone', 'timestamptz')
    return t

def essai_table(t):
    m = re.search(r'CREATE TABLE ' + t + r' \((.*?)\n\);', sql, re.S)
    cols, cons = {}, []
    for line in m.group(1).split('\n'):
        line = line.strip().rstrip(',')
        if not line:
            continue
        if line.startswith('CONSTRAINT'):
            cons.append(line.split()[1]); continue
        mm = re.match(r'([a-z_0-9]+) ([a-z]+(?: with time zone)?(?:\(\d+\))?)(.*)', line)
        if not mm or mm.group(1) in ('or', 'and'):
            continue
        name, typ, rest = mm.groups()
        nul = 'non' if ('NOT NULL' in rest or 'IDENTITY' in rest) else 'oui'
        d = re.search(r"DEFAULT ('[^']*'|[^ ,]+(?:\(\))?)", rest)
        gen = 'GENERATED ALWAYS AS (' in rest
        cols[name] = (norm_type(typ), nul, d.group(1) if d else ('généré' if gen else '—'))
    for mm in re.finditer(r'CREATE (?:UNIQUE )?INDEX ([a-z_0-9]+) ON ' + t + r'\b', sql):
        cons.append(mm.group(1))
    for mm in re.finditer(r'CREATE TRIGGER ([a-z_0-9]+) [A-Z ,]+ ON ' + t + r'\b', sql):
        cons.append(mm.group(1))
    for mm in re.finditer(r"CREATE TRIGGER ([a-z_0-9]+)\s+(?:BEFORE|AFTER)[^;]*? ON " + t + r'\s', sql):
        if mm.group(1) not in cons:
            cons.append(mm.group(1))
    return cols, cons

def cahier_table(t):
    txt = open(C2 + t + '.md', encoding='utf-8').read()
    cols = {}
    for mm in re.finditer(r'^\| `([a-z_0-9]+)` \| ([^|]+) \| (oui|non) \| ([^|]*) \|', txt, re.M):
        cols[mm.group(1)] = (norm_type(mm.group(2)), mm.group(3), mm.group(4).strip())
    names = re.findall(r'`([a-z_0-9]+)` :', txt) + re.findall(r'^\s+- `?([a-z_]+_[a-z_]+)`?\s*$', txt, re.M) + re.findall(r'^\s+- ([a-z_0-9]+) : \(', txt, re.M)
    return cols, sorted(set(names)), txt

for t in TABLES:
    ec, econs = essai_table(t)
    cc, cnames, txt = cahier_table(t)
    print('=== ' + t)
    for c in cc:
        if c not in ec:
            print(f'  cahier seul : {c} {cc[c]}')
    for c in ec:
        if c not in cc:
            print(f'  essai seul : {c} {ec[c]}')
    for c in cc:
        if c in ec:
            a, b = cc[c], ec[c]
            diffs = []
            ta, tb = a[0], b[0]
            if not (ta == tb or (ta.startswith('varchar') and tb == 'text') or (ta == 'bigint' and tb == 'bigint')):
                diffs.append(f'type {ta} -> {tb}')
            if a[1] != b[1]:
                diffs.append(f'nul {a[1]} -> {b[1]}')
            da, db = a[2], b[2]
            if da not in ('—', '') or db != '—':
                if da.strip("'") != db.strip("'") and not (da == 'now()' and db == 'now()'):
                    diffs.append(f'défaut {da or "—"} -> {db}')
            if ta.startswith('varchar') and tb == 'text':
                diffs.append(f'{ta} -> text (contrôle)')
            if diffs:
                print(f'  {c} : ' + ' ; '.join(diffs))
    absent = [n for n in cnames if n.startswith(t[:6]) or n.startswith('garde')]
    for n in absent:
        if n not in econs and n not in sql:
            print(f'  nom du cahier absent de l\'essai : {n}')
