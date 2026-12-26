import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail-correction-cabinet')
R='/home/user/piliqiediteur/.claude/rules/'
def bloc(fichier, n):
    """Retourne (n, fin) : la ligne n et toutes ses sous-puces."""
    src=open(R+fichier,encoding='utf-8').read().split('\n')
    l=src[n-1]; ind=len(l)-len(l.lstrip(' '))
    fin=n
    for k in range(n, len(src)):
        s=src[k]
        if not s.strip():
            # ligne vide : regarder la suivante
            continue
        if len(s)-len(s.lstrip(' '))>ind: fin=k+1
        else: break
    return n,fin
def taille(fichier,a,b):
    src=open(R+fichier,encoding='utf-8').read().split('\n')
    return sum(len(src[i-1])+1 for i in range(a,b+1) if src[i-1].strip())
if __name__=='__main__':
    for a in sys.argv[1:]:
        f,n=a.split(':'); n=int(n)
        x,y=bloc(f,n)
        print(a,'->',f'{x}-{y}',taille(f,x,y))
