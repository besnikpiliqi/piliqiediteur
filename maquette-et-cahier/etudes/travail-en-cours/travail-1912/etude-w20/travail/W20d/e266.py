import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from lib import *
DOS='images-module-11'
CPT='RL R. Lemoine Propriétaire · EI Atelier Lemoine'
P='N11.15-faire-r-lemoine-sans-rappel-formules-passage-ree'
a=verifier_marque(nettoyer(lire('images-module-11/N11.15-a-faire-passage-au-reel-formule.html')))
a=titre(a,'À faire · rappel du régime réel compris')
i=a.index('<div class="liste-cartes">'); j=a.index('</section></div>',a.index('J’ai compris'))+len('</section></div>')
a=a[:i]+'<div class="sb"><p class="phrase-grise">Rien à faire pour le moment.</p></div>'+a[j:]
a=bande(a,[
 li_nouveau('À faire de l’espace de la société · rappel compris','l’« À faire » de R. Lemoine après « J’ai compris » : le message « Important » du passage au régime réel a disparu','comptabilite.md l. 96'),
 li_ajout('le message reste jusqu’au passage à la Complète ou jusqu’à ce que le propriétaire choisisse « J’ai compris » ; ce choix est gardé au journal d’audit de la société (comptabilite.md l. 96).'),
 li_ajout('« Rien à faire pour le moment. » : texte d’une liste sans entrée, repris des autres « À faire » de la maquette.'),
])
ecrire(DOS,P,a)
enreg('E266',DOS,P,'À faire · rappel du régime réel compris',CPT,'après','L’« À faire » de R. Lemoine sans le message « Important » après « J’ai compris ».','comptabilite.md l. 96')
enregistrer_liens(); enregistrer_crees()
