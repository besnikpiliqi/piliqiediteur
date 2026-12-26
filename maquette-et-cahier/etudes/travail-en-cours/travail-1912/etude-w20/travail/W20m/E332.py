import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
NOM=nom('E332'); DOS=dos('E332'); DEP=dep('E332')
RL='livre-de-police-et-occasion.md l. 17, l. 19 et l. 45'
s=lire(DEP); s=strip_marques(s); s=marque_css(s)
k=s.index('<div class="ov" data-a="mclose-bg">')
ref=lire('images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation.html')
r=ref.index('<div class="ov" data-a="mclose-bg">'); r2=ref.index('</div></div></div></body>',r)
ov=ref[r:r2]+'</div></div>'
ov=ov.replace('jusqu’au 30/11/2037 pour la dernière','jusqu’au 26/11/2037 pour la dernière')
assert '26/11/2037' in ov and ov.count('<div class="ov"')==1
s=s[:k]+ov+'</body></html>'
s=titre(s,'Clore le livre de police · PILIQI')
s=bande(s,[nouveau('Clore le livre de police','confirmation de la clôture du livre de police de Lyon 3e · Guillotière par le propriétaire : le livre ne recevra plus de rachat, reste consultable, et ses lignes se gardent dix ans',RL),
 ajout('clore un livre de police reste au propriétaire ; un livre clos ne reçoit plus de rachat et reste consultable (comptes-et-equipe.md l. 62 ; livre-de-police-et-occasion.md l. 17).'),
 ajout('la clôture s’inscrit au journal d’audit ; chaque ligne se garde dix ans après son inscription (livre-de-police-et-occasion.md l. 19 et l. 45).')])
ecrire(DOS,NOM,s)
lien(NOM,'Fermer','depart'); lien(NOM,'Annuler','depart')
lien(NOM,'Clore le livre','22:N21b.3-cloture-livre-police-etablissement-confirmation-apres')
sauver_liens(); print('ok')
