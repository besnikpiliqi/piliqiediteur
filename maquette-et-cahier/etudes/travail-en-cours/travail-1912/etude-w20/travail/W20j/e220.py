import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-1d/images-module-24-N24.1-abonnement-cabinet.html'
NOM = 'N24.1-fenetre-resilier-abonnement-cabinet-exemple'
modele, v = voile_du_modele('images-module-24/N24.4-resilier-date-future.html')
v = rep(v, '<p class="fenetre__sous-titre">SAS Mobile Express</p>', '<p class="fenetre__sous-titre">Cabinet Exemple</p>')
v = rep(v, 'value="SAS Mobile Express"', 'value="Cabinet Exemple"')
s = nettoie(lire(DEP))
s = poser_voile(s, v, modele)
s = titre(s, 'Résilier l’abonnement du cabinet')
s = marques_css(s)
s = bande(s, [
 NOUV + 'Fenêtre « Résilier l’abonnement » de Cabinet Exemple, ouverte depuis sa page « Abonnement » : le cabinet choisit le jour de la fin (ici le 31/12/2027), retape son nom et saisit le code (abonnements.md l. 78).',
 '<b>Ajout</b> · la résiliation prend effet à la fin du jour choisi, aujourd’hui ou plus tard ; payée chaque mois, la dernière facture part le 1er du mois suivant, le 01/01/2028 (abonnements.md l. 78).',
 '<b>Ajout</b> · le propriétaire seul résilie, avec la double authentification redemandée et le nom de la société retapé ; la réception des factures électroniques continue après la résiliation, au plus un an (abonnements.md l. 78 ; abonnements.md l. 80).',
 '<b>Ajout</b> · ni le droit de rétractation ni la reconduction tacite ne s’imposent, PILIQI offrant quand même la résiliation en ligne (abonnements.md l. 79).',
])
ecrire('images-module-24', NOM, s)
# --- après : résiliation à venir
s = nettoie(lire(DEP))
s = bande(s, [
 NOUV + 'Abonnement du cabinet après la résiliation : « Résiliation à venir », un bandeau dit que l’abonnement prend fin le 31/12/2027 au soir et que la dernière facture arrive le 01/01/2028 ; le bloc « Votre contrat » dit « Fin le 31/12/2027 » (abonnements.md l. 78).',
 '<b>Ajout</b> · un e-mail confirme la résiliation avec la date de fin et ses effets ; le geste porte son jeton et s’inscrit au journal d’audit (abonnements.md l. 78 ; abonnements.md l. 64).',
])
band = ('<div class="p24-bandeau" role="status">' + svg('<circle cx="12" cy="12" r="9"></circle><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"></path>', 20) +
  '<div><b>Votre abonnement prend fin le 31/12/2027</b> au soir. Votre dernière facture arrivera le 01/01/2028.</div></div>')
tabs = re.search(r'<div class="cx-tabs p21-t" role="tablist">.*?</div>', s, re.S)
s = s[:tabs.end()] + band + s[tabs.end():]
s = rep(s, '<span class="pastille pastille--ok"><span class="pastille__point"></span>Actif</span>', '<span class="pastille pastille--neutre"><span class="pastille__point"></span>Résiliation à venir</span>')
s = rep(s, '<div><span>Durée</span><b>Sans terme fixé</b></div>', '<div><span>Durée</span><b>Fin le 31/12/2027</b></div>')
m = re.search(r'<div class="p24-btns"><a class="bouton bouton--danger" href="#">(?:<svg.*?</svg>)?Résilier l’abonnement</a></div>', s, re.S)
assert m
s = s[:m.start()] + s[m.end():]
s = flash(s, 'Résiliation enregistrée', 'Votre abonnement prend fin le 31/12/2027 au soir. Un e-mail la confirme, avec la date de fin et ses effets.')
s = titre(s, 'Abonnement du cabinet : résiliation à venir')
s = marques_css(s)
ecrire('images-module-24', NOM + '-apres', s)
liens('E220', [
 {"page": NOM, "libelle": "Annuler", "cible": "depart"},
 {"page": NOM, "libelle": "Fermer", "cible": "depart"},
 {"page": NOM, "libelle": "Résilier", "cible": "24:" + NOM + "-apres"},
 {"page": NOM, "libelle": "Aujourd’hui, 03/12/2027", "cible": "affichage"},
 {"page": NOM, "libelle": "À une autre date : 31/12/2027", "cible": "affichage"},
 {"page": NOM, "libelle": "Retapez le nom de la société", "cible": "affichage"},
 {"page": NOM, "libelle": "Code de votre application d’authentification", "cible": "affichage"},
])
