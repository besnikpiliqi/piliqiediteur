EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-remises-p1-p2/'
BLOC=('#modal .ov{position:absolute;bottom:auto;min-height:100%;overflow:visible;padding-top:calc(7vh + 66px)}\n'
      '@media (max-width:640px){#modal .ov{padding-top:calc(4vh + 126px)}}\n')
for n in ['PR4-retirer-ce-navigateur','PR4-retirer-deja-retire','PR4-retirer']:
    f=EC+n+'.html'
    s=open(f,encoding='utf-8',newline='').read()
    assert '#modal .ov' not in s
    i=s.index('</style>')
    s=s[:i]+BLOC+s[i:]
    open(f,'w',encoding='utf-8',newline='').write(s)
    print('ok',n)
