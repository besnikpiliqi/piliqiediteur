import re
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
M=EC+'images-module-2/N2-fenetre-changer-d-application-expert-comptable.html'
m=open(M,encoding='utf-8',newline='').read()
motif=re.compile(r'(@media \([^)]*\)\{(?::root[^{]*)?\.annotation\{[^}]*\}\}|:root\[data-theme="dark"\] \.annotation\{[^}]*\}|\.annotation[^{,]*\{[^}]*\}|\.annotation b\{[^}]*\})')
regles=[]
for r in motif.findall(m):
    if r not in regles: regles.append(r)
assert len(regles)==8,(len(regles),regles)
css='\n'.join(regles)+'\n'
tete=re.search(r'<aside class="annotation"[^>]*><p class="annotation__titre">.*?</p><ul class="annotation__liste">',m,re.S).group()
ligne=("<li><b>Changé</b> · « Caisse » en tête du groupe « Ventes » du menu : le propriétaire vend d'office "
       "dans chaque établissement de sa société (comptes-et-equipe.md l. 33 ; caisse-et-clotures.md l. 18).</li>")
bande=tete+ligne+'</ul></aside>'
for n in ['PR1-postes-reconnus-bulle','PR1-postes-reconnus-vide','PR4-retirer-ce-navigateur','PR4-retirer-deja-retire','PR4-retirer','PR5-lecture-seule-cede','PR5-lecture-seule-suspendu']:
    f=EC+'images-remises-p1-p2/%s.html'%n
    s=open(f,encoding='utf-8',newline='').read()
    assert 'annotation' not in s,(n,'deja une bande')
    i=s.index('</style>')
    s=s[:i]+css+s[i:]
    bodies=re.findall(r'<body[^>]*>',s)
    assert len(bodies)==1,(n,bodies)
    s=s.replace(bodies[0],bodies[0]+bande,1)
    assert s.count('<aside class="annotation"')==1
    open(f,'w',encoding='utf-8',newline='').write(s)
    print('ok',n)
print(css); print(bande)
