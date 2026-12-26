import sys
R='/tmp/claude-0/s/776445562285/scratchpad/regles-w30-fusion/.claude/rules/'
for a in sys.argv[1:]:
    f,spec=a.split(':')
    L=open(R+f,encoding='utf-8').read().split('\n') if f!='CLAUDE.md' else open(R+'../../CLAUDE.md',encoding='utf-8').read().split('\n')
    for part in spec.split(','):
        if '-' in part: a1,b1=map(int,part.split('-'))
        else: a1=b1=int(part)
        for i in range(a1,b1+1):
            print(f'{f}:{i}: {L[i-1]}')
