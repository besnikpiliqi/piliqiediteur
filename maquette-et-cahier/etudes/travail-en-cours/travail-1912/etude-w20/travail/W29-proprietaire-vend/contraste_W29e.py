EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-remises-p1-p2/'
BADGE=':root[data-theme="dark"] .bell .badge{color:var(--g950)}\n'
def media(regles):
    return '@media (prefers-color-scheme:dark){'+''.join(':root:not([data-theme="light"]) '+r for r in regles)+'}\n'
badge='.bell .badge{color:var(--g950)}'
autres=['.fi-ta th{background:rgba(255,255,255,.05)}','.fi-lk.danger{color:var(--da400)}']
for n in ['PR1-postes-reconnus-bulle','PR1-postes-reconnus-vide','PR4-retirer-ce-navigateur','PR4-retirer-deja-retire','PR4-retirer','PR5-lecture-seule-cede','PR5-lecture-seule-suspendu']:
    f=EC+n+'.html'
    s=open(f,encoding='utf-8',newline='').read()
    bloc=BADGE+media([badge]+([] if n=='PR1-postes-reconnus-vide' else autres))
    assert bloc not in s
    i=s.index('</style>')
    s=s[:i]+bloc+s[i:]
    open(f,'w',encoding='utf-8',newline='').write(s)
    print('ok',n)
