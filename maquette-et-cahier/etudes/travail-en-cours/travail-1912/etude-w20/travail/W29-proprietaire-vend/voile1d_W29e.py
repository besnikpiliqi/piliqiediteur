EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-1d/'
for n in ['PR4-retirer-ce-navigateur','PR4-retirer-deja-retire','PR4-retirer']:
    f=EC+'images-remises-p1-p2-'+n+'.html'
    s=open(f,encoding='utf-8',newline='').read()
    for a,b in [('padding-top:calc(7vh + 352px)','padding-top:calc(7vh + 375px)'),('padding-top:calc(4vh + 1032px)','padding-top:calc(4vh + 1135px)')]:
        assert s.count(a)==1,(n,a,s.count(a))
        s=s.replace(a,b)
    open(f,'w',encoding='utf-8',newline='').write(s)
    print('ok',n)
