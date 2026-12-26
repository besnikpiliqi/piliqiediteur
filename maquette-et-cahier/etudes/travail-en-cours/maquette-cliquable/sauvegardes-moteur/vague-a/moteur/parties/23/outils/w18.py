"""Lot W18 (20/12/2026) : page à part E23.1-message-envoye-recu-paiement-en-ligne (reçu envoyé de lui-même après le paiement en ligne).
Réécrit parties/23/decisions.json (idempotent : retire d'abord ses propres entrées, marquées "lot": "W18", puis les remet ;
une entrée par élément prime sur les règles)."""
import json
import os
D = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(D, '..', 'decisions.json')
P = 'E23.1-message-envoye-recu-paiement-en-ligne'
DEPART = 'E23.1-fiche-facture-paiement-en-ligne-recu'
ENTREES = [
    {'page': P, 'index': 37, 'libelle': 'Contre-passer', 'decision': 'hors', 'cible_hors': '06:E6.3-contre-passer-motif',
     'raison': 'même geste, même compte et mêmes données que sur la page de départ ' + DEPART},
    {'page': P, 'index': 38, 'libelle': 'Voir le message envoyé', 'decision': 'page', 'cible': P,
     'raison': '« Voir le message envoyé » sur le reçu envoyé de lui-même le 02/12/2027 : le bouton qui ouvre cette fenêtre, sous la fenêtre déjà ouverte'},
    {'page': P, 'index': 39, 'libelle': 'Voir le message envoyé', 'decision': 'page', 'cible': 'E23.1-message-envoye-recu-de-paiement',
     'au_plus_proche': True,
     'raison': '« Voir le message envoyé » sur l\'envoi du reçu de paiement : même geste, même compte que sur la page de départ ' + DEPART},
    {'page': P, 'index': 40, 'libelle': 'Voir le message envoyé', 'decision': 'page', 'cible': 'E23.2-modele-envoi-payer-en-ligne',
     'raison': '« Voir le message envoyé » sur l\'envoi du lien de paiement : même geste, même compte que sur la page de départ ' + DEPART},
    {'page': P, 'index': 41, 'libelle': 'Fermer', 'decision': 'page', 'cible': DEPART, 'au_plus_proche': True,
     'raison': '« Fermer » ferme la fenêtre : la fiche de la même facture payée en ligne, état dessiné le plus proche (même compte, sans la rangée du reçu envoyé de lui-même)'},
    {'page': P, 'index': 42, 'libelle': 'Fermer', 'decision': 'page', 'cible': DEPART, 'au_plus_proche': True,
     'raison': '« Fermer » ferme la fenêtre : la fiche de la même facture payée en ligne, état dessiné le plus proche (même compte, sans la rangée du reçu envoyé de lui-même)'},
]
for e in ENTREES:
    e['lot'] = 'W18'
d = json.load(open(F, encoding='utf8'))
ids = {(e['page'], e['index']) for e in ENTREES}
d['elements'] = [e for e in d['elements'] if e.get('lot') != 'W18' and (e['page'], e['index']) not in ids] + ENTREES
json.dump(d, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('w18 : %d éléments, %d règles' % (len(d['elements']), len(d['regles'])))
