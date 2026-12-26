EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
# (n°, chemin sous EC, sorte, source de la copie)
LISTE = [
 (1,'images-module-13/R13.1-accueil-proprietaire.html','principale',None),
 (2,'images-module-1d/images-module-13-R13.1-accueil-proprietaire.html','copie',1),
 (3,'images-module-13/R13.1-accueil-proprietaire-etapes-depliees.html','principale',None),
 (4,'images-module-13/R13.1-accueil-cabinet-non-actif.html','principale',None),
 (5,'images-module-1d/images-module-13-R13.1-accueil-cabinet-non-actif.html','copie',4),
 (6,'images-module-13/R13.1-accueil-cabinet-suspendu.html','principale',None),
 (7,'images-module-13/R13.1-accueil-sans-dossier.html','principale',None),
 (8,'images-module-1d/images-module-13-R13.1-accueil-sans-dossier.html','copie',7),
 (9,'images-module-18/F18.2-R13.1-accueil-proprietaire.html','correction',None),
 (10,'images-module-1d/images-module-18-F18.2-R13.1-accueil-proprietaire.html','copie',9),
 (11,'images-module-26b/F26.22-R13.1-accueil-proprietaire.html','copie',1),
 (12,'images-module-1d/images-module-26b-F26.22-R13.1-accueil-proprietaire.html','copie',11),
 (13,'images-module-24/R24.2-accueil-du-cabinet-espace-du-cabinet.html','principale',None),
 (14,'images-module-1d/images-module-24-R24.2-accueil-du-cabinet-espace-du-cabinet.html','copie',13),
 (15,'images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html','principale',None),
]
VARIANTES = ['clair-1280','sombre-1280','clair-390','sombre-390']
def images(chemin):
    base = chemin[:-5]
    return [f'{base}-{v}.webp' for v in VARIANTES]
