EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
# (n°, chemin sous EC, sorte, source de la copie)
LISTE = [
 (1,'images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html','copie','images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html'),
 (2,'images-module-13/R13.2-accueil-chef-de-mission.html','principale',None),
 (3,'images-module-13/R13.2-accueil-assistante-paie.html','principale',None),
 (4,'images-module-13/R13.2-accueil-membre-sans-role.html','principale',None),
 (5,'images-module-13/N13.3-page-accueil-vue-ib-ines-b.html','principale',None),
 (6,'images-module-18/F18.2-R13.2-accueil-chef-de-mission.html','correction',None),
 (7,'images-module-18/F18.2-R13.2-accueil-assistante-paie.html','correction',None),
 (8,'images-module-26b/F26.22-R13.2-accueil-chef-de-mission.html','copie','images-module-13/R13.2-accueil-chef-de-mission.html'),
 (9,'images-module-13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont-apres.html','principale',None),
 (10,'images-module-18/N18.2-revue-annuelle-vigilance-dossier-apres.html','principale',None),
 (11,'images-module-26b/N26.22-noter-date-fin-relation-avec-client-apres.html','principale',None),
 (12,'images-module-26b/N26.22-revue-annuelle-vigilance-dossier-apres.html','principale',None),
]
VARIANTES = ['clair-1280','sombre-1280','clair-390','sombre-390']
def images(chemin):
    base = chemin[:-5]
    return [f'{base}-{v}.webp' for v in VARIANTES]
