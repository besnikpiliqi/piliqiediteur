import re, sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
C='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees'
sql=open(P+'/travail/factures-verif-3/essai/essai-factures.correcteur.sql',encoding='utf-8').read()
ecarts=open(P+'/sortie/etablissement/factures.donnees-4.md',encoding='utf-8').read()
ecarts=ecarts[ecarts.index('## Écarts avec cahier/2'):ecarts.index('## Code existant repris')]
plan=''.join(open(P+'/sortie/etablissement/'+f,encoding='utf-8').read() for f in ['factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md','factures.donnees-4.md'])
tables=['sequences_documents','factures','lignes_facture','preuves_operation','annulations_preuve_operation','bordereaux_detaxe','annulations_bordereau_detaxe','visas_detaxe']
for t in tables:
    c=open(f'{C}/{t}.md',encoding='utf-8').read()
    ccols={}
    for m in re.finditer(r'^\| `(\w+)` \| ([^|]+)\| (\w+) \| ([^|]*)\|', c, re.M):
        ccols[m.group(1)]=(m.group(2).strip(), m.group(3), m.group(4).strip())
    m=re.search(r'CREATE TABLE (?:public\.)?'+t+r' \((.*?)\n\);', sql, re.S)
    if not m: print('== ',t,': CREATE TABLE absent du SQL'); continue
    body=m.group(1)
    scols={}
    for l in body.split('\n'):
        l=l.strip()
        mm=re.match(r'^(\w+)\s+(bigint|integer|smallint|text|date|boolean|timestamptz|uuid|jsonb|numeric[^ ,]*|char\(\d+\))(.*)$', l)
        if mm and mm.group(1).upper()!='CONSTRAINT':
            scols[mm.group(1)]=(mm.group(2), 'NOT NULL' in mm.group(3) or 'PRIMARY KEY' in mm.group(3), mm.group(3)[:80])
    print('==',t,'cahier/2:',len(ccols),'SQL essayé:',len(scols))
    for k in ccols:
        if k not in scols:
            print('   retirée/renommée :',k, '| dans les écarts :', ('`'+k+'`' in ecarts) or (k in ecarts))
    for k in scols:
        if k not in ccols:
            print('   ajoutée :',k, '| dans les écarts :', k in ecarts, '| dans le plan :', k in plan)
    for k in ccols:
        if k in scols:
            ct, cn, cd = ccols[k]; st, snn, rest = scols[k]
            cnn = (cn=='non')
            if cnn != snn:
                print(f'   nullité changée : {k} cahier2 nul={cn} SQL not null={snn} | dans les écarts : {k in ecarts}')
            if ct.startswith('varchar') and st=='text':
                pass
            elif ct.split()[0] not in (st,) and not (ct.startswith('bigint') and st=='bigint'):
                print(f'   type changé : {k} {ct} -> {st} | dans les écarts : {k in ecarts}')
