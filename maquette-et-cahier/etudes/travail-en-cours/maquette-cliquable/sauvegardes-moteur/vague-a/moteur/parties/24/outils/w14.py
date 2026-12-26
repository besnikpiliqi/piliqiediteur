"""Lot W14 (20/12/2026) : décisions des 4 pages N24.14 et du menu « Dossiers » devenu ambigu.
Se lance après reprise.py ; réécrit parties/24/decisions.json (idempotent)."""
import json
F = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/24/decisions.json'
d = json.load(open(F, encoding='utf8'))
NOUV = ['N24.14-a-faire-cabinet-attend-votre-lien', 'N24.14-refuser-l-invitation-fenetre',
        'N24.14-changer-votre-formule-prendre-la-complete', 'N24.14-dossiers-invitation-en-attente']
MIENS = {(NOUV[3], i) for i in range(34, 43)} | {(NOUV[0], 4), (NOUV[0], 20), (NOUV[1], 20), (NOUV[2], 20), (NOUV[0], 21), (NOUV[1], 21), (NOUV[1], 24), (NOUV[2], 21), (NOUV[2], 24)}
d['elements'] = [e for e in d['elements'] if (e['page'], e['index']) not in MIENS]
d['regles'] = [r for r in d['regles'] if r.get('cle') != 'menu|CD Claire D. Propriétaire du cabinet|dossiers']
DOS = 'R24.1-dossiers-invitations-envoyees-qui-paie'
d['regles'].append({'decision': 'page', 'cible': DOS,
    'raison': "« Dossiers » du cabinet : la page d'origine (N24.14 n'en est qu'un état, l'invitation « En attente »)",
    'cle': 'menu|CD Claire D. Propriétaire du cabinet|dossiers'})
avant = {e['index']: e for e in d['elements'] if e['page'] == DOS}
P_DOS = 'N24.14-dossiers-invitation-en-attente'
for i in range(34, 43):
    e = dict(avant[i]); e['page'] = P_DOS
    e['raison'] = e['raison'] + ' (même dossier, même ligne que R24.1)'
    d['elements'].append(e)
A_FAIRE, REFUS, COMPLETE = NOUV[0], NOUV[1], NOUV[2]
d['elements'] += [
 {'decision': 'hors', 'cible_hors': '11:E11.5-accueil-de-la-societe', 'page': A_FAIRE, 'index': 4,
  'libelle': 'BQ BOULANGERIE DES QUAIS SIREN 004 981 270',
  'raison': "tableau de bord d'une société : écran dessiné en partie 11 (autre société), comme N24.12"},
 {'decision': 'page', 'cible': COMPLETE, 'page': A_FAIRE, 'index': 20, 'libelle': 'Changer votre formule et vos options',
  'raison': 'premier bouton de l’entrée : la fenêtre où la société prend la Complète (N24.14)'},
 {'decision': 'page', 'cible': COMPLETE, 'page': REFUS, 'index': 20, 'libelle': 'Changer votre formule et vos options',
  'raison': 'premier bouton de l’entrée, sous la fenêtre de refus'},
 {'decision': 'page', 'cible': COMPLETE, 'page': COMPLETE, 'index': 20, 'libelle': 'Changer votre formule et vos options',
  'raison': 'premier bouton de l’entrée, sous la fenêtre déjà ouverte'},
 {'decision': 'page', 'cible': REFUS, 'page': A_FAIRE, 'index': 21, 'libelle': 'Refuser l’invitation',
  'raison': 'second bouton de l’entrée : la fenêtre « Refuser l’invitation » (QW14-1)'},
 {'decision': 'page', 'cible': REFUS, 'page': REFUS, 'index': 21, 'libelle': 'Refuser l’invitation',
  'raison': 'bouton de l’entrée sous la fenêtre déjà ouverte'},
 {'decision': 'a_dessiner', 'page': REFUS, 'index': 24, 'libelle': 'Refuser l’invitation',
  'ecran': "« À faire » après le refus, sans l'entrée, avec « Invitation de Cabinet Exemple refusée. »",
  'raison': 'aucune page dessinée ne montre ce résultat ; texte écrit dans cabinets.md (QW14-3) : manque pour la maquette seulement'},
 {'decision': 'page', 'cible': REFUS, 'page': COMPLETE, 'index': 21, 'libelle': 'Refuser l’invitation',
  'raison': 'bouton de l’entrée sous la fenêtre : la fenêtre « Refuser l’invitation »'},
 {'decision': 'a_dessiner', 'page': COMPLETE, 'index': 24, 'libelle': 'Enregistrer le changement',
  'ecran': '« Mon cabinet » de SARL Boulangerie des Quais avec le lien né de l’invitation de Cabinet Exemple',
  'raison': 'aucune page dessinée ne montre ce résultat ; règle écrite dans cabinets.md (QW14-2) : manque pour la maquette seulement'},
]
json.dump(d, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('w14 : %d éléments, %d règles' % (len(d['elements']), len(d['regles'])))
