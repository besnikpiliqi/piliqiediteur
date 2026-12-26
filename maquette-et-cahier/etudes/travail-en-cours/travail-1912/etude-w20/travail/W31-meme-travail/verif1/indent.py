import os,re
A='/tmp/claude-0/s/776445562285/scratchpad/regles-w30-fusion'
B='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W31-meme-travail/w31/regles-copie'
def pre(s):
    m=re.match(r'^(\s*(?:- |\| )?)',s); return m.group(1)
for f in ['CLAUDE.md']+['.claude/rules/'+x for x in sorted(os.listdir(B+'/.claude/rules')) if x.endswith('.md')]:
    a=open(A+'/'+f,encoding='utf-8').read().split('\n'); b=open(B+'/'+f,encoding='utf-8').read().split('\n')
    for i in range(min(len(a),len(b))):
        if a[i]!=b[i] and pre(a[i])!=pre(b[i]): print('INDENT',f,i+1,repr(pre(a[i])),repr(pre(b[i])))
    # changed lines that contain two marks in a row or mark mid-sentence
    for i in range(min(len(a),len(b))):
        if a[i]!=b[i]:
            for m in re.finditer(r'\((décision de Claude|précisée par Claude)[^)]*\)\s+[a-zà-ÿ]',b[i]):
                print('MIDMARK',f,i+1,b[i][max(0,m.start()-60):m.end()+40])
