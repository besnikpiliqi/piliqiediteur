import csv,re,os,sys
B='/tmp/claude-0/s/776445562285/scratchpad/'
R=B+'regles-w30-fusion/.claude/rules/'
cov=set()
for r in 'ABCD':
    rows=list(csv.reader(open(f'releve-{r}.tsv',encoding='utf-8'),delimiter='\t'))[1:]
    for x in rows:
        f=x[0].replace('verif7/etat-complet/.claude/rules/','')
        f=os.path.basename(f)
        cov.add((f,x[1]))
terms=sys.argv[1:]
for fn in sorted(os.listdir(R)):
    if not fn.endswith('.md'): continue
    for i,l in enumerate(open(R+fn,encoding='utf-8'),1):
        for t in terms:
            if re.search(t,l):
                if (fn,str(i)) not in cov:
                    print(f'{fn}:{i} [{t}] {l.strip()[:220]}')
                break
