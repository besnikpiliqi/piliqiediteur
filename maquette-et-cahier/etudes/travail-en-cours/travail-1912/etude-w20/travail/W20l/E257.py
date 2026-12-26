import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
I='E257'
d=lire(dep(I)); m=lire('images-module-05/E5.14-stock-et-occasions-valeur-du-stock.html')
mm=m[m.index('<main'):m.index('</main>')]
inner=strip_marques(mm)[len('<main class="main" id="main">'):]
s=titre(d,'Registres et occasions · PILIQI'); s=strip_marques(s); s=marque_css(s)
s=allumer(s,'Registres et occasions')
s=remplacer_main(s,inner)
s=bande(s,[nouveau('Registres et occasions','l’écran de l’entrée « Registres et occasions » du menu : le registre des objets d’occasion, le livre de police et la TVA sur marge de l’établissement','livre-de-police-et-occasion.md l. 77'),
 ajout('chaque objet d’occasion se suit du rachat à la vente, avec son livre de police et sa TVA sur marge (livre-de-police-et-occasion.md l. 77 ; tva-sur-la-marge.md).')])
ecrire(dos(I),nom(I),s); sauver_liens(); print('ok')
