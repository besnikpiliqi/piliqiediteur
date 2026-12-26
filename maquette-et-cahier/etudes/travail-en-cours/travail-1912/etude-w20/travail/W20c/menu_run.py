import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20c')
from menus import *
TH='« Thème clair ou sombre » passe du clair au sombre et retour ; le choix se garde dans le compte, sans appel au serveur pour l’affichage (ecrans.md l. 77).'
VP='« Votre profil », en tête du menu : ouvre le profil du compte (ecrans.md l. 75 ; connexion-et-securite.md l. 53).'
AIDE='« Aide et contact » ouvre dans un nouvel onglet la page publique de ce nom ; « Écrire à l’éditeur » la suit et ouvre la messagerie de l’appareil, le sujet ne portant que le nom de la société (ecrans.md l. 75 et l. 76).'
LEG='« Informations légales » déplie dans le menu, sans appel au serveur, les pages du pied des pages publiques, chacune s’ouvrant dans un nouvel onglet (ecrans.md l. 75).'
PAN='dans le panneau d’un établissement le menu du compte n’a ni « Administration de la société » ni « Changer d’établissement » ni « Mes établissements » (ecrans.md l. 73).'
DEC='« Déconnexion » s’écrit ainsi partout (ecrans.md l. 79).'
ETAB=['Votre profil','sep','Thème clair ou sombre','Aide et contact','Écrire à l’éditeur','Informations légales','sep','Déconnexion']
# E065 opérateur A
menu_ouvert('images-module-26/F26.21-deconnexion-espace-de-l-editeur.html','N26.21-menu-compte-ouvert-vu-operateur-editeur','Menu du compte · opérateur de l’éditeur','Opérateur A','Administrateur de l’éditeur',['Votre profil','sep','Thème clair ou sombre','sep','Déconnexion'],None,'Opérateur A, administrateur de l’éditeur',
 [ajout(VP),ajout(TH),ajout('le menu du compte de l’espace de l’éditeur n’a ni « Aide et contact », ni « Écrire à l’éditeur », ni « Informations légales » (ecrans.md l. 79).'),ajout(DEC)],'25:N25.1-connexion-formulaire','2:P9-profil-membre','2b:N13-aide-et-contact')
# E362 M. Joseph
menu_ouvert('images-module-26/E26.8-la-societe-lyon.html','N26.8-menu-compte-ouvert-vu-m-joseph-responsable-lyon','Menu du compte · responsable de Lyon','M. Joseph','Responsable de l’établissement Lyon · Les Halles',ETAB,'SAS Maison Ferrand','M. Joseph, responsable de Lyon · Les Halles',
 [ajout(VP),ajout(TH),ajout(AIDE),ajout(LEG),ajout(PAN),ajout(DEC)],'2:C1-connexion','2:P9-profil-membre','2b:N13-aide-et-contact')
# E366 T. Girard
menu_ouvert('images-module-26/E26.8-la-societe-vincennes.html','N26.8-menu-compte-ouvert-vu-t-girard-vendeur-vincennes','Menu du compte · vendeur de Vincennes','T. Girard','Vendeur · établissement Vincennes · Château',ETAB,'SAS Mobile Express','T. Girard, vendeur de Vincennes · Château',
 [ajout(VP),ajout(TH),ajout(AIDE),ajout(LEG),ajout(PAN),ajout(DEC)],'2:C1-connexion','2:P9-profil-membre','2b:N13-aide-et-contact')
# E372 Inès B.
menu_ouvert('images-module-26/F26.2-fiche-collaboratrice-troc-multimedia.html','N26.2-menu-compte-ouvert-vu-ines-b-membre-cabinet','Menu du compte · membre du cabinet','Inès B.','Membre du cabinet',ETAB,'Cabinet Exemple','Inès B., membre du cabinet',
 [ajout(VP),ajout(TH),ajout(AIDE),ajout(LEG),ajout('« Administration de la société » est réservée au propriétaire du cabinet et « Mes établissements » au membre qui a au moins une autorisation d’établissement : ni l’une ni l’autre n’est dans ce menu (ecrans.md l. 103 et l. 100).'),ajout(DEC)],'2:C1-connexion','2:P9-profil-membre','2b:N13-aide-et-contact')
