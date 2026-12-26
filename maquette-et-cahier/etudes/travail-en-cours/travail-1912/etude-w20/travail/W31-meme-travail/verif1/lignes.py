import os,re
A='/tmp/claude-0/s/776445562285/scratchpad/regles-w30-fusion'
B='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W31-meme-travail/w31/regles-copie'
C='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W31-meme-travail/conception.md'
txt=open(C,encoding='utf-8').read()
sec=txt.split('## (f)')[1].split('## (g)')[0]
listed=set()
cur=None
for l in sec.split('\n'):
    m=re.match(r'### `([^`]+)`',l)
    if m: cur=m.group(1); continue
    m=re.match(r'- l\. (\d+) ',l)
    if m and cur: listed.add((cur,int(m.group(1))))
changed=set()
for f in ['CLAUDE.md']+['.claude/rules/'+x for x in sorted(os.listdir(B+'/.claude/rules')) if x.endswith('.md')]:
    a=open(A+'/'+f,encoding='utf-8').read().split('\n'); b=open(B+'/'+f,encoding='utf-8').read().split('\n')
    n=f.split('/')[-1]
    for i in range(max(len(a),len(b))):
        if (a[i] if i<len(a) else None)!=(b[i] if i<len(b) else None):
            if i<len(b) and b[i]=='' : continue
            changed.add((n,i+1))
print('listed not changed:',sorted(listed-changed))
print('changed not listed:',sorted(changed-listed))
print(len(listed),len(changed))
