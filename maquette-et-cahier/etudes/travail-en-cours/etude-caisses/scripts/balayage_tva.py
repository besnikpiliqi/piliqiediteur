"""Balayage de la maquette : chaque page qui montre une ancienne valeur de la TVA de novembre ou de la banque est-elle dans le plan, avec la valeur du côté « avant » ?"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ecr import ecran, EC
import cibles as C
ICI = C.ICI
P = json.load(open(ICI + 'plan.json', encoding='utf-8'))
AV = {}
for c in P['changements']:
    AV.setdefault(c['page'], []).append(c['texte'])
VALS = ['11 262', '11 342', '11 322,73', '11 242,73', '11 642', '11 622,73', '10 922,73', '10 923 €', '16 278,00', '17 523', '16 619,37', '5 356,80', '5 376,64',
        '16 309,03', '13 863', '83 097', '83 096,93', '87 617', '9 176 €', '10 227 €', '104 782', '170 553,73', 'TVA octobre 2027 − 7 805', '11 243', '17 643', '88 217', '2 466,80', '25 743', '19 586,73', '1 464 895,68',
        '140 445,34', '1 590 760,10', '4 560,00', '3 720,00', '10 922', '6 531 688,85', '1 081 431,31', '133 200,00', '9 120,00', '182 907,74']
RAISONS = [(r'Distrimobile|DM-2027-11-0488', 'autre objet : facture d’achat Distrimobile de 9 120,00 € TTC'),
           (r'Rennes|DEV-RRN|FAC-RRN|Dubreuil|Mouettes|images-module-08/N8\.[34]-chantier', 'autre société (Rennes Rénovation, chantier de Mme Dubreuil)'),
           (r'N10\.5-banque-sans-cabinet.*7 805', 'cas sans cabinet lié : octobre payé 7 805 € (QM190 a)'),
           (r'images-module-10/index\.html.*(16 309,03|16 619,37|5 356,80|83 096,93)', 'index : texte qui décrit l’erreur d’avant la correction F10.x (« aujourd’hui »)'),
           (r'Avec les pièces en attente', 'à voir')]
EXCL = ('/depart-', 'essai-factures-recues/', 'site-public/')
out = []
n_ok = n_hors = 0
for d, _, fs in os.walk(EC):
    for f in fs:
        if not f.endswith('.html'):
            continue
        rel = os.path.relpath(os.path.join(d, f), EC)
        if any(x in '/' + rel for x in EXCL):
            continue
        try:
            S = ecran(rel)
        except Exception:
            continue
        hits = [v for v in VALS if v in S]
        if not hits:
            continue
        cib = C.cible(rel)[0]
        txt = ' '.join(AV.get(cib, []) + AV.get(rel, []))
        src = next((k for k, v in C.COPIES.items() if rel in v or cib in v), None)
        if src:
            txt += ' ' + ' '.join(AV.get(src, []))
        for v in hits:
            avant = any(v in a for a in re.findall(r'«\s*([^«»]+?)\s*»\s*→', txt))
            if avant:
                n_ok += 1
                continue
            m = re.search(r'.{0,90}' + re.escape(v) + r'.{0,60}', S)
            ctx = m.group(0) if m else ''
            raison = next((r for k, r in RAISONS if re.search(k, rel + ' ' + v + ' ' + ctx)), 'À VOIR')
            out.append((rel, cib, v, ctx, raison))
            n_hors += 1
with open(ICI + 'o-balayage-tva.txt', 'w', encoding='utf-8') as f:
    f.write('Balayage des anciennes valeurs (TVA de novembre, banque) : %d trouvées côté « avant » d’un changement du plan ; %d hors du plan\n' % (n_ok, n_hors))
    for r, c, v, m, why in sorted(out):
        f.write('  %s · %s · %s · raison : %s\n' % (r, v, m, why))
print(sum(1 for x in out if x[4] == 'À VOIR'), 'à voir')
print(n_ok, n_hors)
