import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-1d/images-module-24-R24.2-accueil-du-cabinet-menu-et-a-faire.html'
NOM = 'N24.2-fenetre-changer-moyen-paiement-cabinet-exemple'
modele, v = voile_du_modele('images-module-24/N24.3-fenetre-carte.html')
v = rep(v, 'Abonnement · SAS Mobile Express', 'Abonnement · Cabinet Exemple')
s = nettoie(lire(DEP))
s = poser_voile(s, v, modele)
s = titre(s, 'Changer le moyen de paiement du cabinet')
s = marques_css(s)
s = bande(s, [
 NOUV + 'Fenêtre « Changer le moyen de paiement » de Cabinet Exemple, ouverte par « Ajouter un moyen de paiement » de l’« À faire » de l’accueil du cabinet : Claire D., propriétaire, choisit le prélèvement SEPA ou la carte (abonnements.md l. 59 et l. 64).',
 '<b>Ajout</b> · « Comment voulez-vous payer ? » : « Prélèvement SEPA » ou « Carte », moyens que le prestataire d’encaissement enregistre sur sa page ; PILIQI ne garde ni IBAN entier ni numéro de carte (abonnements.md l. 57 et l. 59).',
 '<b>Ajout</b> · le code à 6 chiffres de la double authentification, redemandé même sur un appareil de confiance ; seul le propriétaire du cabinet ajoute, change ou retire le moyen de paiement (abonnements.md l. 64 ; abonnements.md l. 36).',
 '<b>Ajout</b> · « Continuer sur la page de Prestataire d’encaissement (fictif) » est un simple lien, sans formulaire ni script du prestataire dans PILIQI (abonnements.md l. 59).',
])
ecrire('images-module-24', NOM, s)
liens('E176', [
 {"page": NOM, "libelle": "Annuler", "cible": "depart"},
 {"page": NOM, "libelle": "Fermer", "cible": "depart"},
 {"page": NOM, "libelle": "Prélèvement SEPA", "cible": "affichage"},
 {"page": NOM, "libelle": "Carte", "cible": "affichage"},
 {"page": NOM, "libelle": "Continuer sur la page de Prestataire d’encaissement (fictif)", "cible": "24:N24.9-moyen-enregistre"},
])
