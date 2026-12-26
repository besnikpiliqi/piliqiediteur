import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
MOD='images-module-21/N21.1-donnees-personnelles-aucune-demande.html'
RD='donnees-personnelles.md l. 18 et l. 20'
def page_dp(i,societe,qui,prof):
    s=lire(dep(i)); s=strip_marques(s); s=marque_css(s)
    m=strip_marques(lire(MOD))
    mn=tout_le_main(m)
    inner=mn[len('<main class="main" id="main">'):-len('</main>')]
    inner=rempl(inner,'SAS Mobile Express',societe)
    s=titre(s,'Données personnelles · PILIQI')
    s=remplacer_main(s,inner)
    s=allumer(s,'Données personnelles')
    s=css_force(s,m,[r'\.p21-',r'\.cx-',r'\.lx',r'\.nouveau-ecran',r'\.filtres?\b',r'\.filtre\b'])
    s=bande(s,[nouveau('Données personnelles · vue de '+qui,'page « Données personnelles » de '+societe+' lue par '+qui+', '+prof+' : onglet « Demandes », aucune demande notée',RD),
      ajout('« Données personnelles » de l’espace de la société s’ouvre au propriétaire et à l’administrateur de tous les établissements, qui notent une demande depuis la page (donnees-personnelles.md l. 18 et l. 20).'),
      ajout('texte « Aucune demande. Quand une personne vous demande ses données, notez-la ici : PILIQI suit son échéance. » (donnees-personnelles.md l. 18 et l. 21).')])
    return s
for i,soc,qui,prof in [('E334','SAS Atelier Morel','J. Morel','propriétaire'),('E336','SAS Atelier Morel','N. Bernard','administrateur de tous les établissements')]:
    s=page_dp(i,soc,qui,prof)
    n=nom(i); ecrire(dos(i),n,s)
    lien(n,'Noter une demande','21:N21.2-noter-une-demande-vide')
    for t in ('Demandes','Registre des traitements','Conservation','Violations signalées','Sous-traitants de PILIQI','Contrat de sous-traitance'): lien(n,t,'affichage')
sauver_liens()
print('ok')
