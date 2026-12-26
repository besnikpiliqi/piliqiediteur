import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from lib import *
DOS='images-module-11'
CPT='SH S. Haddad Propriétaire · SAS Mobile Express'
DEP='images-module-11/N11.9-sans-objet-avec-motif.html'
base=retirer_fenetre(verifier_marque(nettoyer(lire(DEP))))
def ligne(s,nom):
    k=s.index(nom+'</b>'); i=s.rindex('<tr',0,k); j=s.index('</tr>',k)+5
    return i,j
i,j=ligne(base,'Charges constatées d’avance'); cca=base[i:j]
i,j=ligne(base,'Produits constatés d’avance'); pca=base[i:j]
cell_reprendre=pca[pca.index('<td class="" data-l="Gestes">'):]
cell_menu=cca[cca.index('<td class="" data-l="Gestes">'):]
PAST_SO='<span class="pastille pastille--neutre pastille--petite"><span class="pastille__point"></span>Sans objet</span>'
PAST_AF='<span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À faire</span>'

# E262 : après « Marquer sans objet »
P1='N11.9-liste-travaux-inventaire-apres-marquer-sans-obje'
a=titre(base,'Travaux d’inventaire · travail sans objet')
motif='Aucune charge payée en 2027 ne couvre une période après le 31/12/2027.'
n=cca.replace('Se saisissent à la main : PILIQI n’en calcule aucune.',motif)
n=n.replace(PAST_AF,PAST_SO)
n=n[:n.index('<td class="" data-l="Gestes">')]+cell_reprendre
a=a.replace(cca,n)
assert n in a
a=apres_pile(a,alerte_ok('Charges constatées d’avance : marqué sans objet, le motif est enregistré. Le travail se reprend jusqu’à l’arrêté des comptes.'))
a=bande(a,[
 li_nouveau('Travaux d’inventaire · marqué sans objet','la liste après « Marquer sans objet » : les charges constatées d’avance sont « Sans objet », leur motif écrit sous le titre, avec « Reprendre »','comptabilite-cloture-banque-et-tresorerie.md l. 30'),
 li_ajout('« Reprendre » sur la ligne : un travail sans objet se reprend jusqu’à l’arrêté des comptes (comptabilite-cloture-banque-et-tresorerie.md l. 30).'),
 li_ajout('le geste porte son jeton et s’inscrit au journal d’audit de la société (demandes-repetees.md l. 20).'),
])
ecrire(DOS,P1,a)
enreg('E262',DOS,P1,'Travaux d’inventaire · marqué sans objet',CPT,'après','Les charges constatées d’avance passent « Sans objet » avec leur motif et « Reprendre ».','comptabilite-cloture-banque-et-tresorerie.md l. 30')

# E094 : après « Reprendre »
P2='N11.9-travail-inventaire-repris-sans-objet-faire-avant'
b=titre(base,'Travaux d’inventaire · travail repris')
n=pca.replace('Aucun produit encaissé ne couvre une période après le 31/12/2027.','Se saisissent à la main : PILIQI n’en calcule aucune.')
n=n.replace(PAST_SO,PAST_AF)
n=n[:n.index('<td class="" data-l="Gestes">')]+cell_menu
b=b.replace(pca,n)
assert n in b
b=apres_pile(b,alerte_ok('Produits constatés d’avance : le travail est repris, il est de nouveau à faire avant l’arrêté des comptes.'))
b=bande(b,[
 li_nouveau('Travaux d’inventaire · travail repris','la liste après « Reprendre » : les produits constatés d’avance repassent de « Sans objet » à « À faire », avec de nouveau le geste « Sans objet »','comptabilite-cloture-banque-et-tresorerie.md l. 30'),
 li_ajout('un travail « Sans objet » se reprend jusqu’à l’arrêté des comptes, par qui valide les travaux d’inventaire (comptabilite-cloture-banque-et-tresorerie.md l. 30).'),
])
ecrire(DOS,P2,b)
enreg('E094',DOS,P2,'Travaux d’inventaire · travail repris',CPT,'après','Les produits constatés d’avance repassent « À faire » après « Reprendre ».','comptabilite-cloture-banque-et-tresorerie.md l. 30')
enregistrer_liens(); enregistrer_crees()
