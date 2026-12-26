"""Lot W15 (20/12/2026) : fiche d'un mois après « Vérifier la signature » : signature intacte et rupture trouvée (N6.5).
Se lance après generer.py (ou tout autre outil qui écrit decisions.json) ; réécrit parties/06/decisions.json (idempotent :
retire d'abord ses propres entrées, marquées "lot": "W15")."""
import json
import os
D = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(D, '..', 'decisions.json')
RESTAURE = json.loads('[]')
ENTREES = json.loads('[{"page": "N6.5-fiche-d-un-mois-signature-intacte", "index": 32, "libelle": "Clôtures de caisse", "decision": "page", "raison": "même geste que sur la fiche du mois avant la vérification (même compte H. Perrin, même clôture)", "lot": "W15", "cible": "N6.5-clotures-du-mois"}, {"page": "N6.5-fiche-d-un-mois-rupture-trouvee", "index": 32, "libelle": "Clôtures de caisse", "decision": "page", "raison": "même geste que sur la fiche du mois avant la vérification (même compte H. Perrin, même clôture)", "lot": "W15", "cible": "N6.5-clotures-du-mois"}, {"page": "N6.5-fiche-d-un-mois", "index": 34, "libelle": "Vérifier la signature", "decision": "page", "raison": "« Vérifier la signature » : la fiche après la vérification, « Signature vérifiée le 03/12/2027 à 10:42 : intacte » (lot W15) ; avant : à dessiner. L\'état « rupture trouvée » (N6.5-fiche-d-un-mois-rupture-trouvee) est l\'autre résultat possible : aucun bouton ne le choisit", "lot": "W15", "cible": "N6.5-fiche-d-un-mois-signature-intacte"}, {"page": "N6.5-fiche-d-un-exercice", "index": 34, "libelle": "Vérifier la signature", "decision": "page", "raison": "« Vérifier la signature » : même écran de résultat, dessiné pour la clôture du mois (autres données) (lot W15) ; avant : à dessiner", "lot": "W15", "cible": "N6.5-fiche-d-un-mois-signature-intacte", "au_plus_proche": true}, {"page": "N6.5-fin-anticipee", "index": 34, "libelle": "Vérifier la signature", "decision": "page", "raison": "« Vérifier la signature » : même écran de résultat, dessiné pour la clôture du mois (autres données) (lot W15) ; avant : à dessiner", "lot": "W15", "cible": "N6.5-fiche-d-un-mois-signature-intacte", "au_plus_proche": true}, {"page": "N6.5-fiche-d-un-mois-signature-intacte", "index": 34, "libelle": "Vérifier la signature", "decision": "page", "raison": "« Vérifier la signature » une seconde fois sur une clôture intacte : même résultat, la clôture n\'écrit rien (annotation de N6.5)", "lot": "W15", "cible": "N6.5-fiche-d-un-mois-signature-intacte"}, {"page": "N6.5-fiche-d-un-mois-rupture-trouvee", "index": 34, "libelle": "Vérifier la signature", "decision": "page", "raison": "« Vérifier la signature » une seconde fois : la rupture du chaînage reste trouvée, même écran", "lot": "W15", "cible": "N6.5-fiche-d-un-mois-rupture-trouvee"}]')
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
