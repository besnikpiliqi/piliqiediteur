import re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
sql=open(P+'/travail/factures-verif-3/essai/essai-factures.correcteur.sql',encoding='utf-8').read()
txt=''.join(open(P+'/sortie/etablissement/'+f,encoding='utf-8').read()+'\n' for f in ['factures.donnees.md','factures.donnees-2.md'])
sections=re.split(r'^### ', txt, flags=re.M)
communes={'id','uuid','societe_id','etablissement_id','created_at','updated_at'}
for s in sections[1:]:
    t=s.split('\n',1)[0].strip()
    if ' ' in t: continue
    cols=set()
    for l in s.split('\n'):
        if l.startswith('| ') and not l.startswith('| Colonne') and not l.startswith('|---'):
            first=l.split('|')[1]
            first=re.sub(r'\(.*?\)','',first)
            for c in first.split(','):
                c=c.strip().strip('`')
                if re.match(r'^[a-z_0-9]+$',c): cols.add(c)
    m2=re.search(r'Colonnes : (.*?)\n', s)
    if m2: cols|=set(re.findall(r'`(\w+) (?:bigint|text|date|integer)', m2.group(1)))
    m=re.search(r'CREATE TABLE (?:public\.)?'+t+r' \((.*?)\n\);', sql, re.S)
    if not m: print('==',t,': pas de CREATE TABLE dans l\'essai'); continue
    scols=set()
    for l in m.group(1).split('\n'):
        mm=re.match(r'^\s*(\w+)\s+(bigint|integer|smallint|text|date|boolean|timestamptz|uuid|jsonb)', l)
        if mm and mm.group(1)!='CONSTRAINT': scols.add(mm.group(1))
    a=sorted(cols-scols); b=sorted(scols-cols-communes)
    print('==',t,'fiche',len(cols),'essai',len(scols),'| fiche sans essai:',a,'| essai sans fiche:',b)
