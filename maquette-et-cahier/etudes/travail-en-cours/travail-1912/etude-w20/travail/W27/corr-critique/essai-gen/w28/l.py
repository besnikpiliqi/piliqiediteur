import sys
B='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28/archi/base/'
f=sys.argv[1]
L=open(B+f,encoding='utf-8').read().split('\n')
for a in sys.argv[2:]:
    if '-' in a:
        x,y=map(int,a.split('-'))
    else:
        x=y=int(a)
    for i in range(x,y+1):
        print(f'{f}:{i}: {L[i-1]}')
