"""Table des pages d'arrivée des onglets et des entrées de dossier de l'espace du cabinet (lecture seule).
Pour chaque page du cabinet : compte (personne + rôle), dossier (entrée allumée « NNNN … »), onglet allumé, fenêtre,
état d'après un geste, état particulier (nom). Écrit finitions/pages-cabinet.json et imprime un résumé."""
import json, os, re, sys, collections
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, M); os.chdir(M)
import decisions, commun
from assembler import lire_index
ONG = ['Synthèse', 'Fiche', 'Pièces', 'Ventes et achats', 'Charges', 'Banque', 'Écritures', 'Comptes', 'Comptabilité', 'TVA',
       'Contrôles', 'Paie et DSN', 'Juridique', 'Conseil et IS', 'Mission', 'Échanges', 'Stock et occasions']
APRES = re.compile(r'(^|-)(apres|validee|note|notee|ajoutee|supprimee|corrigee|produit|remis|remise|fige|depot-note|envoye|envoyee|telechargement)(-|$)', re.I)
def actif(p):
    for e in p['elements']:
        cl = e.get('classes') or []
        if e['zone'] == 'contenu' and e['libelle'] in ONG and ('filtre--actif' in cl or ('tab' in cl and 'on' in cl)):
            return e['libelle']
    return None
def dossier(p):
    for x in p.get('menu_actif') or []:
        m = re.match(r'(\d{4}) ', x)
        if m: return m.group(1)
    return None
parts = sorted(open(os.path.join(M, '..', 'parties-finies.txt')).read().split())
res = {}
for nn in parts:
    inv, dec = decisions.charger(nn)
    idx, _ = lire_index(nn)
    servies = {p[0] for p in idx}
    for p in inv['pages']:
        if p['page'] not in servies or p['sp'] != 'cab':
            continue
        rp = commun.role_et_personne(p['compte'])
        res[nn + ':' + p['page']] = {'compte': p['compte'], 'personne': rp[1], 'role': rp[0], 'dossier': dossier(p),
                                     'onglet': actif(p), 'fenetre': bool(p['a_fenetre']), 'apres': bool(APRES.search(p['page'])),
                                     'titre': p.get('titre'), 'menu_actif': p.get('menu_actif')}
json.dump(res, open(OUT + 'pages-cabinet.json', 'w'), ensure_ascii=False, indent=0)
c = collections.Counter((v['personne'], v['dossier'], v['onglet']) for v in res.values() if v['dossier'] and v['onglet'] and not v['fenetre'] and not v['apres'])
print(len(res), 'pages du cabinet ;', len(c), 'triplets (personne, dossier, onglet) avec une page sans fenêtre ni état d’après')
syn = sorted((k, v) for k, v in res.items() if v['onglet'] == 'Synthèse' and not v['fenetre'])
for k, v in syn:
    print('SYNTHESE', v['personne'], v['dossier'], k, '| apres' if v['apres'] else '', '|', v['titre'])
