"""Pages sœurs (étude W, 15/12/2026) : pages qui montrent le même écran qu'une page que le plan change par un « Ajout · »
(même numéro d'écran), hors du plan. Dédoublonnées : d'un original dont la page à part de images-module-1d/ existe, seule
celle-ci compte ; un original sans page à part donne une page à part à créer. Classées par script, sans dessin :
  - « même ajout » : chaque repère de l'ajout est à l'écran ;
  - « exclue par la règle » : lecture seule (societe-et-etablissements.md l. 18 : consultation seulement) pour un geste qui crée,
    devis qui n'est pas accepté (documents-de-vente.md l. 129 : bon de livraison d'une facture émise ou d'un devis accepté) ;
  - « à trancher » : un repère manque (autre état, autre onglet, fenêtre par-dessus) ou l'ajout porte des données propres
    à la page de départ (date, montant). Chacune se tranche ensuite page par page (soeurs_tranchees.py) : « change (tranchée) »,
    avec ses lignes et son lot, ou « ne change pas (tranchée) », avec sa raison et sa règle.
Sorties : ../o-freres.txt et freres.json (lu par faire_plan_w.py et donnees_plan_w.py)."""
import json
import os
import re
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
import donnees_plan_w as D
from lire import EC, lire, ecran
from facons import facon

R = '/tmp/claude-0/s/776445562285/scratchpad/'
PLAN = [p for p in D.PAGES if not p.get('soeur')]
dans = {p['page'] for p in PLAN} | {p['o'] for p in PLAN if p['o']} | {r[0] for r in D.RELUES}
tous = []
for racine, ds, fs in os.walk(EC):
    for f in fs:
        if f.endswith('.html') and not f.startswith('depart-') and 'essai-factures-recues' not in racine and '/site-public' not in racine:
            tous.append(os.path.relpath(os.path.join(racine, f), EC))
tous_set = set(tous)
liste_k = set(json.load(open(R + 'etude-w/scripts/liste_k.json', encoding='utf-8')))
brut = R + 'etude-caisses/plan-brut.json'
if os.path.exists(brut):
    pk = json.load(open(brut, encoding='utf-8'))
    liste_k |= {e['page'] for v in pk['lots'].values() for e in v}
PASSE_C = {'images-module-1d/images-module-05-E5.1-liste-produits-lecture-seule.html', 'images-module-1d/images-module-06-E6.11-paiement-lecture-seule.html',
           'images-module-1d/images-module-10-E10.2-charges-etablissement-ferme.html', 'images-module-1d/images-module-19-E19.1-produits-lecture-seule.html',
           'images-module-1d/images-module-19-E19.10-bandeau-cession-en-cours.html'}
CREE = ('Nouveau modèle', 'Ajouter un trajet', 'Reprendre une commande', 'Noter le paiement', 'Rattacher à un modèle', 'Imprimer un bon de livraison',
        'Changer de formule', 'Déposer un logo')
REPERE = r'(?:après(?: l’étape)?|à côté de|à gauche de|sous(?: le titre)?|au-dessus de|en tête de)\s+«\s*([^«»]+?)\s*»'


def tete(e):
    i = e.find('Ctrl K')
    return e[i:i + 60] if i >= 0 else ''


def dessinable(x):
    """Page à dessiner pour la page x : (page, façon, origine)."""
    f = facon(x)[1]
    if f in ('part', 'part-a-creer') and not x.startswith('images-module-1d/'):
        m = re.match(r'images-module-([0-9a-z]+)/(.+)$', x)
        p1d = 'images-module-1d/images-module-%s-%s' % (m.group(1), m.group(2))
        if p1d in tous_set:
            return p1d, 'part', x
        return p1d, 'part-a-creer', x
    return x, f, None


sortie, vus = [], set()
for p in PLAN:
    ajouts = [c[0] for c in p['changements'] if c[0].startswith('Ajout ·') and 'ligne de bande' not in c[0]]
    if not ajouts:
        continue
    nom = os.path.basename(p['page'])[:-5]
    m = re.match(r'(?:images-module-[0-9a-z]+-)?([A-Z]+[0-9]+[a-z]?\.[0-9]+)-', nom)
    if not m:
        continue
    ecr = m.group(1)
    rep = p['o'] if p['facon'] == 'part-a-creer' else p['page']
    e_plan = ecran(lire(rep))
    for x in sorted(t for t in tous if re.search(r'(^|-)' + re.escape(ecr) + '-', os.path.basename(t)) and t not in dans):
        pg, fa, o = dessinable(x)
        if pg in dans or pg in vus:
            continue
        vus.add(pg)
        src = pg if fa != 'part-a-creer' else o
        e = ecran(lire(src))
        classes = []
        for a in ajouts:
            geste = next((g for g in CREE if g in a), None)
            reps = re.findall(REPERE, a)
            donnees = bool(re.search(r'\d{2}/\d{2}/\d{4}|\d,\d{2} €', a))
            if 'compte-sans-acces' in pg:
                classes.append(('exclue par la règle', 'page de refus : abonnements.md l. 48 (aucun autre compte n’en voit la page)', a))
            elif 'lecture-seule' in pg and geste:
                classes.append(('exclue par la règle', 'lecture seule : societe-et-etablissements.md l. 18', a))
            elif ecr in ('E7.6', 'E7.2') and 'accepte' in pg or ecr == 'E7.6':
                classes.append(('à trancher', 'le document porte-t-il des biens ? (documents-de-vente.md l. 129)', a))
            elif ecr == 'E7.2' and 'accepte' not in pg:
                classes.append(('exclue par la règle', 'devis qui n’est pas accepté : documents-de-vente.md l. 129', a))
            elif reps and not all(r in e for r in reps):
                classes.append(('à trancher', 'repère absent : ' + ' ; '.join(r for r in reps if r not in e)[:80], a))
            elif [c for c in re.findall(r'«\s*([^«»]+?)\s*»', a) if c in e_plan and c not in e]:
                manque = [c for c in re.findall(r'«\s*([^«»]+?)\s*»', a) if c in e_plan and c not in e]
                classes.append(('à trancher', 'texte de la page du plan absent ici : ' + ' ; '.join(manque)[:80], a))
            elif [n for n in (re.split(r' n’a | : ', x)[0] for x in re.findall(r'\(([^()]+)\)', a)) if len(n) > 4 and n in e_plan and n not in e]:
                classes.append(('à trancher', 'la parenthèse nomme ce que la page du plan montre, pas celle-ci', a))
            elif tete(e_plan) != tete(e):
                classes.append(('à trancher', 'autre compte que la page du plan : le geste lui est-il ouvert ?', a))
            elif re.search(r'\b(?:\d+|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze) (?:produits|factures|lignes|notes|modèles)\b', a):
                classes.append(('à trancher', 'nombre propre à la page du plan', a))
            elif donnees:
                classes.append(('à trancher', 'données propres à la page de départ', a))
            else:
                classes.append(('même ajout', 'repères à l’écran' if reps else 'sans repère nommé', a))
        if pg in PASSE_C:
            fa = 'part (créée par la passe C du plan V : corriger la page à part existante)'
        sortie.append({'page': pg, 'facon': fa, 'o': o, 'ecran': ecr, 'page_du_plan': p['page'], 'lot_du_plan': p['lot'],
                       'k': pg in liste_k or (o in liste_k if o else False), 'ajouts': [{'classe': c, 'pourquoi': w, 'texte': a} for c, w, a in classes]})


def classe(s):
    cs = {a['classe'] for a in s['ajouts']}
    if cs == {'exclue par la règle'}:
        return 'exclue par la règle'
    if 'à trancher' in cs:
        return 'à trancher'
    return 'même ajout'


# pages que la passe C du plan V crée : elles n'existent pas encore, la porte les dirait absentes
for s in sortie:
    if s['page'] in PASSE_C and not os.path.exists(EC + s['page']):
        s['attente'] = 'créée par la passe C du plan V, pas encore là : elle se corrige dans le lot W1, après la passe C, façon « corriger la page à part existante »'


import soeurs_tranchees as T
compte = {}
for s in sortie:
    s['classe_du_tri'] = classe(s)
    s['classe'] = s['classe_du_tri']
    if s['classe_du_tri'] == 'à trancher':
        if s['page'] in T.CHANGE:
            d = T.CHANGE[s['page']]
            s['classe'] = 'change (tranchée)'
            s['lot'] = d['lot']
            s['lignes'] = [{'texte': t, 'regles': r} for t, r in d['changements']]
            s['note'] = d['note']
        elif s['page'] in T.NE_CHANGE_PAS:
            s['classe'] = 'ne change pas (tranchée)'
            v = T.NE_CHANGE_PAS[s['page']]
            s['raison'], s['regle'] = v[0], v[1]
            s['detail'] = v[2] if len(v) > 2 else ''
    compte[s['classe']] = compte.get(s['classe'], 0) + 1
_tri = {s['page'] for s in sortie if s['classe_du_tri'] == 'à trancher'}
for _pg in list(T.CHANGE) + list(T.NE_CHANGE_PAS):
    if _pg not in _tri:
        print('TRANCHÉE MAIS PAS À TRANCHER :', _pg)
if set(T.CHANGE) & set(T.NE_CHANGE_PAS):
    print('TRANCHÉE DEUX FOIS :', set(T.CHANGE) & set(T.NE_CHANGE_PAS))
json.dump({'pages': sortie, 'compte': compte}, open(R + 'etude-w/scripts/freres.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(R + 'etude-w/o-freres.txt', 'w', encoding='utf-8') as o:
    o.write('Pages sœurs des pages du plan, dédoublonnées : %d (%s)\n' % (len(sortie), ', '.join('%s %d' % kv for kv in sorted(compte.items()))))
    o.write('Tri par script : %s ; les pages « à trancher » du tri sont tranchées page par page (soeurs_tranchees.py)\n'
            % ', '.join('%s %d' % (c, sum(1 for s in sortie if s['classe_du_tri'] == c)) for c in sorted({s['classe_du_tri'] for s in sortie})))
    o.write('Façons : %s\n\n' % ', '.join('%s %d' % (f, sum(1 for s in sortie if s['facon'] == f)) for f in sorted({s['facon'] for s in sortie})))
    for s in sortie:
        o.write('%s · %s · %s%s (écran %s, comme %s, lot %s)%s\n' % (s['classe'], s['page'], s['facon'], ' · K' if s['k'] else '', s['ecran'], s['page_du_plan'], s['lot_du_plan'],
                                                                     ' · EN ATTENTE : ' + s['attente'] if s.get('attente') else ''))
        for a in s['ajouts']:
            o.write('    - tri : %s (%s) : %s\n' % (a['classe'], a['pourquoi'], a['texte']))
        if s['classe'] == 'change (tranchée)':
            o.write('    => change, lot %s%s\n' % (s['lot'], ' ; ' + s['note'] if s['note'] else ''))
            for l in s['lignes']:
                o.write('       · %s (%s)\n' % (l['texte'], l['regles']))
        elif s['classe'] == 'ne change pas (tranchée)':
            o.write('    => ne change pas : %s%s (%s)\n' % (s['detail'] + ' : ' if s['detail'] else '', s['raison'], s['regle']))
print(len(sortie), compte)
