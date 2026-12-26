import re,glob,os,csv
R='/home/user/piliqiediteur/.claude/rules/'
inv={r[0] for r in csv.reader(open('inventaire.tsv'),delimiter='\t')}
retirees=set()
for r in csv.reader(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/tables-par-partie.tsv'),delimiter='\t'):
    if len(r)>1 and 'retir' in r[1]: retirees.add(r[0])
found={}
for f in sorted(glob.glob(R+'*.md'))+['/home/user/piliqiediteur/CLAUDE.md']:
    for i,l in enumerate(open(f),1):
        for m in re.finditer(r'`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`',l):
            n=m.group(1)
            ctx=l[max(0,m.start()-80):m.end()+80].lower()
            if 'table' in ctx and n not in inv:
                found.setdefault(n,[]).append(f"{os.path.basename(f)}:{i}")
for n,v in sorted(found.items()):
    print(n,'RETIREE' if n in retirees else '',' '.join(v[:4]))
