import csv, os, re, glob, collections
S='/tmp/claude-0/s/776445562285/scratchpad/'
FUS=S+'regles-w30-fusion/'
W=S+'etude-w20/travail/W31-meme-travail/'
couverts=set()
for L in 'ABCD':
    for r in list(csv.reader(open(W+f'releve-{L}.tsv',encoding='utf-8'),delimiter='\t'))[1:]:
        if r[1].isdigit(): couverts.add((r[0].split('/')[-1],int(r[1])))
pat=re.compile(r"(copi|rattach|déclaré|déclaration en cours|de la déclaration|du dossier|Tenue par mon cabinet|Tenue dans PILIQI|Mon expert-comptable|Mon cabinet|_declaration|dossier_id|lien_id|livrable|remis|remet|Repris|archive|plan standard|propositions? d'écriture|comptabilité d'un dossier|comptabilité du dossier|soldes du dossier|écritures du dossier|FEC du dossier|tables de sa déclaration|tables du lien)",re.I)
files=sorted(glob.glob(FUS+'.claude/rules/*.md'))+[FUS+'CLAUDE.md']
out=collections.defaultdict(list)
for p in files:
    b=os.path.basename(p)
    for i,l in enumerate(open(p,encoding='utf-8').read().split('\n'),1):
        if i<9 and l.startswith('  - "'): continue
        m=pat.findall(l)
        if m and (b,i) not in couverts:
            out[b].append((i,sorted(set(x.lower() for x in m))))
for b in sorted(out):
    print(b, [(i,','.join(t)[:60]) for i,t in out[b]])
