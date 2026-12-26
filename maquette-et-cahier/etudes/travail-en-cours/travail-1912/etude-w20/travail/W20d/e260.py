import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from lib import *
DOS='images-module-11'
CPT='SH S. Haddad Propriétaire · SAS Mobile Express'
P='N11.7-liste-remboursements-rapprocher-apres-affectatio'
a=retirer_fenetre(verifier_marque(nettoyer(lire('images-module-11/N11.7-affecter-un-remboursement.html'))))
a=titre(a,'Remboursements à rapprocher · après l’affectation')
a=retirer_ligne(a,'href="#">AV-MTR-2027-000014</a>')
# retire l'alerte de ce remboursement
k='<div class="alerte alerte--attention" role="status">'
i=a.index('Remboursement de 180,00 € par virement'); i=a.rindex(k,0,i); j=a.index('</div></div>',i)+len('</div></div>')
a=a[:i]+a[j:]
a=un_main(a,'638,00 € au total','458,00 € au total')
a=apres_pile(a,alerte_ok('AV-MTR-2027-000014 est lettré avec l’opération du 25/10/2027 : il sort de la liste des remboursements à rapprocher.'))
a=bande(a,[
 li_nouveau('Banque de la société · remboursement rapproché','la liste des remboursements à rapprocher après « Affecter » : AV-MTR-2027-000014 est lettré avec l’opération du 25/10/2027 et sort de la liste, le total passe à 458,00 €','comptabilite-cloture-banque-et-tresorerie.md l. 38'),
 li_ajout('l’affectation écrit au débit le compte 4684 contre la banque, se lettre avec le remboursement et le sort de la liste ; elle porte son jeton et s’inscrit au journal d’audit (comptabilite.md l. 62 ; demandes-repetees.md l. 20).'),
])
ecrire(DOS,P,a)
enreg('E260',DOS,P,'Banque · remboursement rapproché',CPT,'après','La liste des remboursements à rapprocher sans AV-MTR-2027-000014, lettré avec l’opération du 25/10/2027 ; total 458,00 €.','comptabilite-cloture-banque-et-tresorerie.md l. 38 ; comptabilite.md l. 62')
enregistrer_liens(); enregistrer_crees()
