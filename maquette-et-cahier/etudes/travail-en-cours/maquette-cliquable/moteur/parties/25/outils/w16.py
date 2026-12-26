"""Lot W16 (20/12/2026) : pages nouvelles et pages à part (W15, W16), liens vers les écrans dessinés depuis.
Se lance après le générateur / w15 / w16_realigne.py ; réécrit parties/25/decisions.json (idempotent : retire d'abord ses propres
entrées et règles, marquées "lot": "W16", puis les remet ; une entrée par élément prime sur les règles)."""
import json
import os
D = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(D, '..', 'decisions.json')
ENTREES = json.loads('[{"page": "E25.7-etablissements-suspendu-par-l-editeur", "index": 37, "libelle": "Changer de SIRET", "decision": "hors", "raison": "« Changer de SIRET » : la page qui montre le changement de SIRET d\'un établissement (confirmation, contrôle au répertoire Sirene) est dessinée en partie 1b", "cible_hors": "1b:N1.2-etablissements-changer-de-siret", "lot": "W16", "w16": "nouveau"}, {"page": "E25.7-etablissements-suspendu-par-l-editeur", "index": 46, "libelle": "Changer de SIRET", "decision": "hors", "raison": "« Changer de SIRET » : la page qui montre le changement de SIRET d\'un établissement (confirmation, contrôle au répertoire Sirene) est dessinée en partie 1b", "cible_hors": "1b:N1.2-etablissements-changer-de-siret", "lot": "W16", "w16": "nouveau"}, {"page": "E25.7-etablissements-suspendu-par-l-editeur", "index": 56, "libelle": "Changer de SIRET", "decision": "hors", "raison": "« Changer de SIRET » : la page qui montre le changement de SIRET d\'un établissement (confirmation, contrôle au répertoire Sirene) est dessinée en partie 1b", "cible_hors": "1b:N1.2-etablissements-changer-de-siret", "lot": "W16", "w16": "nouveau"}, {"page": "E25.7-etablissements-suspendu-par-l-editeur", "index": 47, "libelle": "Indiquer comme principal", "decision": "hors", "raison": "« Indiquer comme principal » : la page qui montre le changement d\'établissement principal est dessinée en partie 1b", "cible_hors": "1b:N1.1-etablissements-indiquer-comme-principal", "lot": "W16", "w16": "nouveau"}, {"page": "E25.7-etablissements-suspendu-par-l-editeur", "index": 57, "libelle": "Indiquer comme principal", "decision": "hors", "raison": "« Indiquer comme principal » : la page qui montre le changement d\'établissement principal est dessinée en partie 1b", "cible_hors": "1b:N1.1-etablissements-indiquer-comme-principal", "lot": "W16", "w16": "nouveau"}]')
REGLES = json.loads('[]')
RETIRER_REGLES = json.loads('[]')
d = json.load(open(F, encoding='utf8'))
ids = {(e['page'], e['index']) for e in ENTREES}
d['elements'] = [e for e in d['elements'] if e.get('lot') != 'W16' and (e['page'], e['index']) not in ids] + ENTREES
d['regles'] = REGLES + [r for r in d['regles'] if r.get('lot') != 'W16' and not any(
    r.get('cle') == x['cle'] and r.get('pages') == x.get('pages') for x in RETIRER_REGLES)]
json.dump(d, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('w16 : %d éléments, %d règles' % (len(d['elements']), len(d['regles'])))
