import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-1d/images-module-24-N24.1-abonnement-cabinet.html'
NOM = 'N24.1-fenetre-passer-annee-cabinet-exemple'
modele, v = voile_du_modele('images-module-24/N24.13-passer-a-l-annee-fenetre.html')
v = rep(v, '<p class="fenetre__sous-titre">SAS Mobile Express</p>', '<p class="fenetre__sous-titre">Cabinet Exemple</p>')
v = rep(v, 'Dès le 01/01/2028 : 2 499,00 € HT (2 934,54 € TTC) pour douze mois, payés d’avance, au lieu de 2 940,00 € HT en douze mois : 441,00 € HT de moins.',
        'Dès le 01/01/2028 : 877,20 € HT (1 052,64 € TTC) pour douze mois, payés d’avance, au lieu de 1 032,00 € HT en douze mois : 154,80 € HT de moins.')
s = nettoie(lire(DEP))
s = poser_voile(s, v, modele)
s = titre(s, 'Passer à l’année : fenêtre du cabinet')
s = marques_css(s)
s = bande(s, [
 NOUV + 'Fenêtre « Passer à l’année » de Cabinet Exemple, ouverte depuis sa page « Abonnement » : 877,20 € HT pour douze mois payés d’avance, au lieu de 1 032,00 € HT payés chaque mois (abonnements-formules.md l. 48 et l. 49).',
 '<b>Ajout</b> · à l’année, 15 % de moins sur chaque ligne du forfait, douze mois payés d’avance et jamais remboursés ; passer à l’année prend effet le 1er du mois suivant (abonnements-formules.md l. 48 et l. 49).',
 '<b>Ajout</b> · baisser, fermer un établissement ou résilier avant la fin de l’année ne rembourse rien ; les factures au-delà restent facturées chaque mois, sans remise (abonnements-formules.md l. 48 et l. 52).',
 '<b>Ajout</b> · le code à 6 chiffres, redemandé même sur un appareil de confiance : le propriétaire seul passe à l’année (abonnements-formules.md l. 43).',
])
ecrire('images-module-24', NOM, s)
# --- après
s = nettoie(lire(DEP))
s = bande(s, [
 NOUV + 'Abonnement du cabinet après « Passer à l’année » : un bandeau annonce l’année payée d’avance dès le 01/01/2028, le mois de décembre restant payé au mois (abonnements-formules.md l. 48 et l. 49).',
 '<b>Ajout</b> · le geste porte son jeton, s’inscrit au journal d’audit avec l’avant et l’après, et un e-mail le confirme au propriétaire (abonnements-formules.md l. 43).',
])
band = ('<div class="p24-bandeau" role="status">' + svg(ICO['info'].replace('M12 7.5v5.25M12 16.25h.01','M12 11v5.25M12 7.75h.01'), 20) +
  '<div>Le 01/01/2028, votre abonnement passe à l’année : 877,20 € HT (1 052,64 € TTC) pour douze mois, payés d’avance. Décembre reste payé au mois.</div></div>')
tabs = re.search(r'<div class="cx-tabs p21-t" role="tablist">.*?</div>', s, re.S)
s = s[:tabs.end()] + band + s[tabs.end():]
s = flash(s, 'Passage à l’année enregistré', 'Le geste est inscrit au journal d’audit de la société et un e-mail le confirme au propriétaire.')
s = titre(s, 'Abonnement du cabinet : passage à l’année')
s = marques_css(s)
ecrire('images-module-24', NOM + '-apres', s)
liens('E218', [
 {"page": NOM, "libelle": "Annuler", "cible": "depart"},
 {"page": NOM, "libelle": "Fermer", "cible": "depart"},
 {"page": NOM, "libelle": "Passer à l’année", "cible": "24:" + NOM + "-apres"},
 {"page": NOM, "libelle": "Code de votre application d’authentification", "cible": "affichage"},
])
