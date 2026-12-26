import csv,re,glob,os,sys
D='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/tri-des-tables/'
inv={x['table'] for x in csv.DictReader(open(D+'inventaire.tsv'),delimiter='\t')}
rows={}
for f in 'ABC':
    for x in csv.DictReader(open(D+'tri-%s.tsv'%f),delimiter='\t'): rows[x['table']]=x
known=set(inv)|set(rows)
# renamed names mentioned in effets
ren=set()
for x in rows.values():
    for m in re.finditer(r'renomm\w* « ?([a-z_]+)|devient « ?([a-z_]+)|renommée ([a-z_]+)|devient ([a-z_]+)',x['effet']):
        ren|={g for g in m.groups() if g}
known|=ren|{'exercices','comptes','journaux','tiers','echeances','clotures_exercice','imputations','taux_achats','pieces_etablissement','consultations_livre','regularisations_tva','referentiel_autorisations','clotures_caisse_personnelles_pieces'}
# all tables-par-partie
tpp=list(csv.reader(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/tables-par-partie.tsv'),delimiter='\t'))
hdr=tpp[0]; print('tpp header',hdr)
names=[r[0] for r in tpp[1:]]
ret=[r[0] for r in tpp[1:] if any('retir' in c for c in r[1:2])]
live=[r[0] for r in tpp[1:] if r[0] not in ret]
print('tpp',len(names),'retirees',len(ret),'live',len(live))
print('live not in inv',sorted(set(live)-inv)); print('inv not in live',sorted(inv-set(live)))
print('retirees present in tri:',sorted(set(ret)&set(rows)))
# columns from fiches
cols=set()
for fp in glob.glob('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/*.md'):
    for l in open(fp,encoding='utf-8'):
        m=re.match(r'\| `([a-z0-9_]+)` \|',l)
        if m: cols.add(m.group(1))
fiches={os.path.basename(p)[:-3] for p in glob.glob('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/2-base-de-donnees/*.md')}
tok={}
for fp in glob.glob('/home/user/piliqiediteur/.claude/rules/*.md')+['/home/user/piliqiediteur/CLAUDE.md']:
    for i,l in enumerate(open(fp,encoding='utf-8'),1):
        for m in re.finditer(r'`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`',l):
            t=m.group(1); tok.setdefault(t,[]).append('%s:%d'%(os.path.basename(fp),i))
cand={t:v for t,v in tok.items() if t not in known and t not in cols}
for t,v in sorted(cand.items()):
    print(t, t in fiches, t in set(ret), v[:3])
