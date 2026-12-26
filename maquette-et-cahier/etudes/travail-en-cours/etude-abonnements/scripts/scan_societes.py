"""Relève, dans les pages de la maquette (arbre de travail, texte seul : la passe C ne change que les styles),
les pages qui nomment une des petites sociétés d'exemple, avec le début de l'écran et les mots des fonctions
réservées à une formule. Écrit scan/societes.json."""
import json
import os
import re
import sys

sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
import lire as L  # noqa: E402

EN = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
SOC = {
    'Brasserie': r'BRASSERIE DU QUAI|Brasserie du Quai',
    'Lemoine': r'ATELIER LEMOINE|Atelier Lemoine',
    'Vasseur': r'LIBRAIRIE VASSEUR|Librairie Vasseur',
    'Ferme': r'FERME DU VAL|Ferme du Val',
    'Cedres': r'DOMAINE DES CÈDRES|Domaine des Cèdres',
    'Marchand': r'L\. MARCHAND|L\. Marchand|Boulangerie Marchand|BOULANGERIE MARCHAND',
}
MOTS = ['Charges', 'TVA', 'Trésorerie', 'Chiffres clés', 'Cabinet comptable', 'Mon cabinet', 'Mon expert-comptable',
        'Votre comptable', 'Comptabilité', 'FEC', 'Grand livre', 'Balance', 'lien de paiement', 'Lien de paiement',
        'Envoyer par e-mail', 'par e-mail', 'fidélité', 'stock bas', 'Notes de frais', 'note de frais', 'Banque',
        'relevé', 'CA3', 'Graphiques', 'graphique', 'Échanges', 'Indemnités kilométriques', 'Paie']
out = {}
for racine, _, fichiers in os.walk(EN):
    for f in fichiers:
        if not f.endswith('.html'):
            continue
        chemin = os.path.join(racine, f)
        rel = os.path.relpath(chemin, EN)
        if rel.startswith('site-public/') or '/depart-' in rel:
            continue
        t = open(chemin, encoding='utf-8', errors='replace').read()
        noms = [k for k, rx in SOC.items() if re.search(rx, t)]
        if not noms:
            continue
        e = L.ecran(t) or ''
        out[rel] = {'societes': noms, 'debut': e[:400], 'mots': [m for m in MOTS if m in e], 'ecran': e}
json.dump(out, open('/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/scan/societes.json', 'w'),
          ensure_ascii=False, indent=1)
print(len(out))
