import csv, os, sys, collections
S='/tmp/claude-0/s/776445562285/scratchpad/'
FUS=S+'regles-w30-fusion/'
W=S+'etude-w20/travail/W31-meme-travail/'
def rulepath(f):
    b=f.split('/')[-1]
    if b=='CLAUDE.md': return FUS+'CLAUDE.md'
    p=FUS+'.claude/rules/'+b
    return p if os.path.exists(p) else None
cache={}
def lines(p):
    if p not in cache: cache[p]=open(p,encoding='utf-8').read().split('\n')
    return cache[p]
out=[]
stats=collections.Counter()
for L in 'ABCD':
    rows=list(csv.reader(open(W+f'releve-{L}.tsv',encoding='utf-8'),delimiter='\t'))
    for r in rows[1:]:
        f,ln,ext=r[0],r[1],r[2]
        p=rulepath(f) if f.endswith('.md') else None
        if not p or not ln.isdigit():
            out.append((L,f,ln,'nonregle','',r[3])); stats['nonregle']+=1; continue
        ls=lines(p); n=int(ln)
        e=ext.strip().strip('…').strip()
        key=e[:80]
        if n<=len(ls) and key in ls[n-1]:
            out.append((L,f.split('/')[-1],ln,'meme',ln,r[3])); stats['meme']+=1; continue
        found=[i+1 for i,x in enumerate(ls) if key in x]
        if not found:
            key2=e[:40]; found=[i+1 for i,x in enumerate(ls) if key2 in x]
        if len(found)==1:
            out.append((L,f.split('/')[-1],ln,'deplace',str(found[0]),r[3])); stats['deplace']+=1
        elif found:
            out.append((L,f.split('/')[-1],ln,'multiple',','.join(map(str,found)),r[3])); stats['multiple']+=1
        else:
            out.append((L,f.split('/')[-1],ln,'absent','',r[3])); stats['absent']+=1
w=csv.writer(open(W+'outils/remap.tsv','w',encoding='utf-8'),delimiter='\t')
w.writerow(['releve','fichier','ligne_verif7','etat','ligne_fusion','sorte'])
w.writerows(out)
print(stats)
for o in out:
    if o[3] in ('absent','multiple','deplace'): print(o)
