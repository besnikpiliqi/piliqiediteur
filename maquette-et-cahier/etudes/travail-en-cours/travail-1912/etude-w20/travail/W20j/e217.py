import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-1d/images-module-24-N24.1-abonnement-cabinet.html'
NOM = 'N24.1-fenetre-changer-votre-formule-vos-options-cabine'
modele, v = voile_du_modele('images-module-24/N24.10-changer-votre-formule-fenetre.html')
v = rep(v, '<p class="fenetre__sous-titre">SAS Mobile Express</p>', '<p class="fenetre__sous-titre">Cabinet Exemple</p>')
# la formule du cabinet est l'Étendue
v = rep(v, '<label class="p24-radio"><input name="formule" type="radio"/> <span><b>Étendue 45 € HT</b>', '<label class="p24-radio p24-radio--on"><input checked="" name="formule" type="radio"/> <span><b>Étendue 45 € HT · votre formule</b>')
v = rep(v, '<label class="p24-radio p24-radio--on"><input checked="" name="formule" type="radio"/> <span><b>Complète 79 € HT · votre formule</b>', '<label class="p24-radio"><input name="formule" type="radio"/> <span><b>Complète 79 € HT</b>')
v = rep(v, '5, dont 1 compris : ils suivent vos établissements ouverts', '2, dont 1 compris : ils suivent vos établissements ouverts')
v = rep(v, '13, dont 3 compris : ils suivent votre équipe', '6, dont 3 compris : ils suivent votre équipe')
v = rep(v, '150 (aujourd’hui 200)', '60 (aujourd’hui 50)')
v = rep(v, 'Dès le 01/01/2028 : 235,00 € HT par mois (275,70 € TTC), au lieu de 245,00 € HT.', 'Dès aujourd’hui : 88,00 € HT par mois (105,60 € TTC), au lieu de 86,00 € HT.')
v = rep(v, 'Une baisse prend effet le 1er du mois suivant ; vous pouvez l’annuler jusque-là.', 'Une hausse prend effet le jour même.')
s = nettoie(lire(DEP))
s = poser_voile(s, v, modele)
s = titre(s, 'Changer la formule du cabinet')
s = marques_css(s)
s = bande(s, [
 NOUV + 'Fenêtre « Changer votre formule et vos options » de Cabinet Exemple, ouverte depuis sa page « Abonnement » : la formule Étendue du cabinet, ses options et un passage de 50 à 60 factures par mois (abonnements-formules.md l. 42 et l. 43).',
 '<b>Ajout</b> · les quatre formules, la sienne marquée « votre formule », et ce que chacune ajoute ; l’espace du cabinet est dans chaque formule, sans prix par dossier (abonnements-formules.md l. 27 et l. 30).',
 '<b>Ajout</b> · les options : établissements et comptes qui suivent ceux du cabinet, et le nombre de factures par mois, par dizaine de 30 à 490 (abonnements-formules.md l. 33 et l. 37).',
 '<b>Ajout</b> · une hausse prend effet le jour même ; le code à 6 chiffres est redemandé, même sur un appareil de confiance ; le propriétaire seul change la formule (abonnements-formules.md l. 42 et l. 43).',
])
ecrire('images-module-24', NOM, s)
# --- après
s = nettoie(lire(DEP))
s = bande(s, [
 NOUV + 'Abonnement du cabinet après le changement : 60 factures par mois dès aujourd’hui, prix, lignes du mois et prochaine facture recalculés, avec un bandeau qui le dit (abonnements-formules.md l. 42 et l. 43).',
 '<b>Ajout</b> · le geste porte son jeton, s’inscrit au journal d’audit avec l’avant et l’après, et un e-mail le confirme au propriétaire (abonnements-formules.md l. 43).',
])
s = rep(s, '86,00 €', '88,00 €', 2)
s = rep(s, '3 comptes et 30 factures en plus.', '3 comptes et 40 factures en plus.')
s = rep(s, 'Vos factures ce mois-ci : 4 sur 50 au 03/12/2027', 'Vos factures ce mois-ci : 4 sur 60 au 03/12/2027')
s = rep(s, 'aria-valuemax="50"', 'aria-valuemax="60"')
s = rep(s, 'width:8%;background:var(--m1-accent-trait)', 'width:6.7%;background:var(--m1-accent-trait)')
s = rep(s, '<small>50 par mois, dont 20 comprises</small></td><td data-l="Jours ou nombre">3 × 2,00 €</td><td class="r" data-l="HT prévu">6,00 €</td>', '<small>60 par mois, dont 20 comprises</small></td><td data-l="Jours ou nombre">4 × 2,00 €</td><td class="r" data-l="HT prévu">8,00 €</td>')
s = rep(s, '17,20 €', '17,60 €')
s = rep(s, '103,20 €', '105,60 €', 2)
s = flash(s, 'Votre formule et vos options sont changées', 'Vos 60 factures par mois comptent dès aujourd’hui. Le geste est inscrit au journal d’audit de la société et un e-mail le confirme au propriétaire.')
s = titre(s, 'Abonnement du cabinet : options changées')
s = marques_css(s)
ecrire('images-module-24', NOM + '-apres', s)
liens('E217', [
 {"page": NOM, "libelle": "Annuler", "cible": "depart"},
 {"page": NOM, "libelle": "Fermer", "cible": "depart"},
 {"page": NOM, "libelle": "Enregistrer le changement", "cible": "24:" + NOM + "-apres"},
 {"page": NOM, "libelle": "Simple 13 € HT", "cible": "affichage"},
 {"page": NOM, "libelle": "Essentielle 25 € HT", "cible": "affichage"},
 {"page": NOM, "libelle": "Étendue 45 € HT", "cible": "affichage"},
 {"page": NOM, "libelle": "Complète 79 € HT", "cible": "affichage"},
 {"page": NOM, "libelle": "Code de votre application d’authentification", "cible": "affichage"},
])
