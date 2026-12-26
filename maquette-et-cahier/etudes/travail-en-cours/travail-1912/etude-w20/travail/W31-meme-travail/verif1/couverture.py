import csv,os,re
R='/tmp/claude-0/s/776445562285/scratchpad/regles-w30-fusion'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W31-meme-travail'
rows=list(csv.reader(open(W+'/releve.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
have=set((r[0],r[1]) for r in rows[1:])
pat=re.compile(r"(expert-comptable déclaré|expert-comptable de la société|déclaration (de son|d'un) expert|de sa déclaration|de la déclaration|rattach|Tenue par mon cabinet|Mon cabinet|Mon expert-comptable|vue miroir|comptabilité d'un dossier|comptabilité du dossier|comptabilité de ses dossiers|dossier du cabinet|soldes_comptes_dossier|_declaration\b|_dossier\b|ca3_societe|estimations_is_societe|propositions? d'écriture|copie figée|copie de fin|copiée?s? dans la société|copie dans la société|remis par le cabinet|remise par \[cabinet\]|notée ou copiée|ou copiée|déposée, notée ou copiée|lien terminé)",re.I)
files=['CLAUDE.md']+['.claude/rules/'+x for x in sorted(os.listdir(R+'/.claude/rules')) if x.endswith('.md')]
miss=[]
for f in files:
    name=f.split('/')[-1]
    for i,l in enumerate(open(R+'/'+f,encoding='utf-8').read().split('\n'),1):
        if pat.search(l) and (name,str(i)) not in have:
            miss.append((name,i,pat.search(l).group(0),l[:200]))
print(len(miss))
for m in miss: print(m[0],m[1],'['+m[2]+']',m[3][:170])
