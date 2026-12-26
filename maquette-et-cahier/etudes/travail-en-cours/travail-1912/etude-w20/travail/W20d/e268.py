import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from menus import *
DOS='images-module-11'
CPT='AM A. Marchal Propriétaire · EI Studio Marchal'
depart='images-module-11/N11.17-registre-des-immobilisations-et-des-amortissements.html'
mod=main_de(nettoyer(lire('images-module-11/N11.1-tenue-dans-piliqi.html')))
M=mod
M=un(M,'<span class="lecture__libelle">Depuis le</span><span class="lecture__valeur">08/01/2027</span>','<span class="lecture__libelle">Depuis le</span><span class="lecture__valeur">01/01/2027</span>')
M=un(M,'<span class="lecture__valeur">S. Haddad</span>','<span class="lecture__valeur">A. Marchal</span>')
M=un(M,'Version 2027.1, datée du 04/01/2027','Version 2027.1, datée du 04/01/2027')
assert M.count('Changer la tenue')==2
a=verifier_marque(nettoyer(lire(depart)))
a=titre(a,'Tenue de l’exercice · EI au BNC')
a=nav_on(a,'Tenue de l’exercice')
a=remplacer_main(a,M)
P='N11.17-page-tenue-exercice-menu-entrepreneur-individuel'
a=bande(a,[
 li_nouveau('Tenue de l’exercice · EI au BNC','la page « Tenue de l’exercice » de A. Marchal, propriétaire de STUDIO MARCHAL (BNC, déclaration contrôlée, Complète) : l’exercice 2027 en cours et le suivant, chacun avec sa tenue, le bandeau des douze mois et la documentation','comptabilite.md l. 33'),
 li_ajout('l’exercice 2027 est « Tenue dans PILIQI » depuis le 01/01/2027, choisie par A. Marchal ; janvier à octobre sont figés, novembre et décembre ouverts : un mois se fige d’un geste de qui tient la comptabilité, ou de lui-même au plus tard le dernier jour du mois qui le suit (comptabilite.md l. 33).'),
 li_ajout('documentation « Comptabilité tenue par PILIQI · description » : datée, une version par changement des règles de génération (comptabilite.md l. 77).'),
 li_ajout('le menu garde « Fichier des écritures » et « Journal d’audit » : l’entrepreneur individuel est le propriétaire, qui tient sa comptabilité (comptabilite.md l. 14 ; comptabilite.md l. 98).'),
 li_ajout('la date de choix (01/01/2027) et la page, vue au 03/12/2027, sont inventées pour cette entreprise fictive.'),
])
ecrire(DOS,P,a)
lister_liens(P,M,{'Changer la tenue':'11:N11.1-changer-la-tenue','Télécharger la description (PDF)':'11:N11.12-apercu-pdf-description-comptabilite-description'})
enreg('E268',DOS,P,'Tenue de l’exercice · EI au BNC',CPT,'menu','La page « Tenue de l’exercice » de A. Marchal : exercice 2027 « Tenue dans PILIQI », dix mois figés, documentation.','comptabilite.md l. 33 ; comptabilite.md l. 77 ; comptabilite.md l. 98')
enregistrer_liens(); enregistrer_crees()
