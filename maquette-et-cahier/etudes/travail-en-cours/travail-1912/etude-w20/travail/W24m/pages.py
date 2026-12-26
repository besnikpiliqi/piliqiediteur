EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
# (n°, chemin sous EC, sorte, source de la copie)
LISTE = [
 (1,'images-module-13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont.html','fond',None),
 (2,'images-module-18/N18.2-revue-annuelle-vigilance-dossier.html','fond',None),
 (3,'images-module-26/N26.1-revue-annuelle-vigilance-dossier-cabinet.html','fond',None),
 (4,'images-module-26b/N26.22-noter-date-fin-relation-avec-client.html','fond',None),
 (5,'images-module-26b/N26.22-revue-annuelle-vigilance-dossier.html','fond',None),
 (6,'images-module-24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple.html','fond',None),
 (7,'images-module-21/R21.1-menu-du-cabinet-donnees-personnelles.html','fond',None),
 (8,'images-module-1d/images-module-21-R21.1-menu-du-cabinet-donnees-personnelles.html','copie',7),
 (9,'images-module-22/R22.1-menu-du-cabinet-api-et-webhooks.html','fond',None),
 (10,'images-module-1d/images-module-22-R22.1-menu-du-cabinet-api-et-webhooks.html','copie',9),
 (11,'images-module-25/R25.2-menu-du-cabinet-assistance-de-piliqi.html','fond',None),
 (12,'images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html','copie',11),
 (13,'images-module-26/R26.2-carte-de-notification-cabinet-une-carte.html','fond',None),
 (14,'images-module-1d/images-module-26-R26.2-carte-de-notification-cabinet-une-carte.html','copie',13),
]
VARIANTES = ['clair-1280','sombre-1280','clair-390','sombre-390']
def images(chemin):
    base = chemin[:-5]
    return [f'{base}-{v}.webp' for v in VARIANTES]
