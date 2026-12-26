"""Lot W15 (20/12/2026) : aperçu du PDF de la lettre de prolongation (N21.4) ; entrées « Portefeuille » et « Paramètres fiscaux » gardées.
Se lance après generer.py (ou tout autre outil qui écrit decisions.json) ; réécrit parties/21/decisions.json (idempotent :
retire d'abord ses propres entrées, marquées "lot": "W15")."""
import json
import os
D = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(D, '..', 'decisions.json')
RESTAURE = json.loads('[{"cle": "menu|JM J. Masson Propriétaire · SARL Troc Multimédia|paramètres fiscaux", "pages": ["E21.3-084-remunerations-pieces-d-un-salarie", "E21.3-084-remunerations-pieces-d-un-salarie-fenetre", "F21.3-E18.3-remunerations-pieces-et-dsn", "N21.8-apres-votre-depart-export-en-preparation", "N21.8-apres-votre-depart-export-pret", "N21.8-effacer-maintenant", "N21.9-pdf-attestation-de-depart", "N21.11-pieces-d-un-salarie-expire-societe", "N21.11-pieces-d-un-salarie-inconnu-societe", "N21.11-pieces-d-un-salarie-preparation-societe", "N21.11-pieces-d-un-salarie-pret-societe"], "remplace": true, "decision": "hors", "cible_hors": "17:N17.8-reglages-fiscaux-comptes-de-paiement-des-impots", "raison": "décision d’avant le lot W15 gardée (l’inventaire en a changé la décision mécanique) : menu : écran dessiné dans une autre partie"}, {"cle": "menu|SV Sarah V. Membre du cabinet|portefeuille", "pages": ["R21.2-222-paie-et-dsn-pieces-d-un-salarie", "R21.2-222-paie-et-dsn-pieces-d-un-salarie-pret", "N21.11-pieces-d-un-salarie-expire-cabinet", "N21.11-pieces-d-un-salarie-inconnu-cabinet", "N21.11-pieces-d-un-salarie-preparation-cabinet", "N21.11-pieces-d-un-salarie-saisie-cabinet"], "remplace": true, "decision": "hors", "cible_hors": "13:R13.3-dossiers-proprietaire", "raison": "décision d’avant le lot W15 gardée (l’inventaire en a changé la décision mécanique) : « Portefeuille » du cabinet : la liste des dossiers, partie 13 (dessinée pour la propriétaire)"}]')
ENTREES = json.loads('[{"page": "N21.3-demande-prolongee", "index": 20, "libelle": "Préparer la lettre de prolongation", "decision": "page", "raison": "« Préparer la lettre de prolongation » : l\'aperçu du PDF de la lettre de prolongation (lot W15) ; avant : à dessiner", "lot": "W15", "cible": "N21.4-pdf-lettre-de-prolongation"}, {"page": "N21.4-pdf-lettre-de-prolongation", "index": 20, "libelle": "Préparer la lettre de prolongation", "decision": "page", "raison": "« Préparer la lettre de prolongation » : l\'aperçu du PDF de la lettre de prolongation (lot W15) ; avant : à dessiner", "lot": "W15", "cible": "N21.4-pdf-lettre-de-prolongation"}, {"page": "N21.4-pdf-lettre-de-prolongation", "index": 21, "libelle": "Rechercher", "decision": "page", "raison": "recherche de la personne : la page montre déjà les fiches trouvées, elle reste affichée (même décision que sur les autres états de N21.3)", "lot": "W15", "cible": "N21.4-pdf-lettre-de-prolongation"}, {"page": "E21.1-075-tableau-de-bord-a-faire-donnees-personnelles", "index": 31, "libelle": "Vérifié après appel", "decision": "hors", "raison": "« Vérifié après appel » : la carte « Comptes bancaires à vérifier » après le geste, dessinée en partie 20 pour l\'administrateur de la même société (lot W15) ; avant : à dessiner", "lot": "W15", "cible_hors": "20:N20.4-carte-apres-verifie-administrateur"}]')
MODIF_REGLES = json.loads('[]')
RETIRER_REGLES = json.loads('[]')
d = json.load(open(F, encoding='utf8'))
d['regles'] = [r for r in d['regles'] if r.get('lot') != 'W15' and r.get('cle') not in RETIRER_REGLES]
for m in MODIF_REGLES:
    for r in d['regles']:
        if r.get('cle') == m['cle'] and r.get('decision') == m.get('decision', r.get('decision')):
            r.update(m['patch'])
d['regles'] = [dict(r, lot='W15') for r in RESTAURE] + d['regles']
ids = {(e['page'], e['index']) for e in ENTREES}
d['elements'] = [e for e in d['elements'] if e.get('lot') != 'W15' and (e['page'], e['index']) not in ids] + ENTREES
json.dump(d, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('w15 : %d éléments, %d règles' % (len(d['elements']), len(d['regles'])))
