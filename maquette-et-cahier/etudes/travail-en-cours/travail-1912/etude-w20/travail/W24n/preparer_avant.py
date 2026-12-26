import os, shutil
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
AV='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24n/avant/'
pages=['images-module-26/N26.2-maintenance-bandeau-cabinet','images-module-26/N26.3-trop-de-demandes-cabinet','images-module-26/N26.4-connexion-cabinet-perdue','images-module-26/R26.1-menu-du-compte-du-cabinet-informations-legales','images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert','images-module-26/R26.2-carte-de-notification-cabinet-ouverture-de-session','images-module-26/R26.2-carte-de-notification-cabinet-trois-cartes']
tous=[]
for p in pages:
    d,n=p.split('/')
    tous+= [p, f'images-module-1d/{d}-{n}']
tous.append('images-module-03/E3.5-menu-du-cabinet-version-des-regles')
for p in tous:
    for suf in ['.html','-clair-1280.webp','-sombre-1280.webp','-clair-390.webp','-sombre-390.webp']:
        src=EC+p+suf
        dst=AV+p+suf
        os.makedirs(os.path.dirname(dst),exist_ok=True)
        if os.path.exists(dst): continue
        shutil.copy2(src,dst)
shutil.copy2(EC+'images-module-03/index.html',AV+'images-module-03/index.html') if not os.path.exists(AV+'images-module-03/index.html') else None
print(len(tous))
