import csv, sys, os, re
R='/tmp/claude-0/s/776445562285/scratchpad/regles-w30-fusion'
rel='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W31-meme-travail/releve.tsv'
rows=list(csv.reader(open(rel,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
hdr=rows[0]
bad=0
for r in rows[1:]:
    f,l,ex=r[0],r[1],r[2]
    if f=='CLAUDE.md': p=R+'/CLAUDE.md'
    elif f.endswith('.md') and os.path.exists(R+'/.claude/rules/'+f): p=R+'/.claude/rules/'+f
    else: continue
    try: n=int(l)
    except: print('NOLINE',f,l); continue
    lines=open(p,encoding='utf-8').read().split('\n')
    if n<1 or n>len(lines): print('OUT',f,l); bad+=1; continue
    t=lines[n-1]
    e=ex.rstrip('…').rstrip()
    e2=e[:80]
    if e2 not in t:
        bad+=1
        print('MISMATCH',f,l,'|',ex[:100],'||',t[:100])
print('bad',bad)
