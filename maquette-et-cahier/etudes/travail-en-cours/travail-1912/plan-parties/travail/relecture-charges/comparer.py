import re, sys, collections
S = sys.argv[1]; plus = sys.argv[2]
tables = ['charges', 'lignes_de_charge', 'pieces_de_charge', 'fichiers_en_controle_societe', 'types_de_charge_de_la_societe']
cat = collections.defaultdict(lambda: collections.defaultdict(set))
for l in open(plus, encoding='utf-8'):
    p = l.rstrip('\n').split('|')
    if len(p) == 3 and p[0] in ('COL', 'CON', 'IDX', 'TRG', 'POL'):
        cat[p[0]][p[1]].add(p[2])
fiche = collections.defaultdict(set); noms_fiche = collections.defaultdict(set)
cur = None
for f in ('charges.donnees.md', 'charges.donnees-2.md'):
    for l in open(f'{S}/{f}', encoding='utf-8'):
        m = re.match(r'^### (\S+)\s*$', l)
        if m:
            cur = m.group(1) if m.group(1) in tables else None
            continue
        if l.startswith('## '):
            cur = None
        if cur is None:
            continue
        if l.startswith('| ') and not l.startswith('| Colonne') and not l.startswith('|---'):
            cell = l.split('|')[1]
            for c in re.split(r',| et ', cell):
                c = c.strip().strip('`')
                if re.fullmatch(r'[a-z_][a-z0-9_]*', c):
                    fiche[cur].add(c)
        for n in re.findall(r'`([a-z][a-z0-9_]+)`', l):
            noms_fiche[cur].add(n)
for t in tables:
    cols = cat['COL'][t]
    print(f'== {t} : essai {len(cols)} colonnes, fiche {len(fiche[t])} noms en tête de ligne')
    print('   dans l essai, absentes des lignes de la fiche :', sorted(cols - fiche[t]))
    print('   dans la fiche, absentes de l essai :', sorted(fiche[t] - cols))
    for k in ('CON', 'IDX', 'TRG'):
        manq = sorted(n for n in cat[k][t] if n not in noms_fiche[t] and not n.endswith('_pkey'))
        print(f'   {k} de l essai non nommés dans la fiche :', manq)
