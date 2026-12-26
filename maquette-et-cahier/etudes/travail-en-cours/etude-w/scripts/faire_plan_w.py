"""Écrit plan.json, plan.md et questions.txt de l'étude W depuis donnees_plan_w.py et questions_w.py (15/12/2026).
Lancer : python3 -I scripts/faire_plan_w.py (depuis n'importe où). Sortie : ../o-faire-plan-w.txt."""
import json
import os
import re
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
import donnees_plan_w as D
from questions_w import QUESTIONS

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
ORDRE = ['W1', 'W1b', 'W2', 'W3', 'W4', 'W5', 'W6']
BASE = ('maquette au commit c88b3302, arbre de travail identique hors essai-factures-recues/ et etudes/travail-en-cours/ (non suivis) ; '
        'règles de /home/user/piliqiediteur/.claude/rules/ au commit 72d0745e ; données fixes : 194 lignes ; pages relues le 15/12/2026')
TITRES = {
    'W1b': 'Pages sœurs des écrans de W1, qui a ses 35 pages : nouvelle facture d’achat (E5.5), liste et fiche d’achat (E5.4, E5.6), prix de vente (E5.9)',
    'W1': 'Déclinaisons, échéance et paiement des achats, commandes, remise de fidélité (parties 19 et 5)',
    'W2': 'Commandes (suite), factures répétées, logo et bon de livraison (parties 5, 6 et 7)',
    'W3': 'Indemnités kilométriques, aide publique et « Écrire à l’éditeur » (parties 10, 2b et 26, site public)',
    'W4': 'Formules : page « Abonnement », résiliation, changement de formule, limite de factures (partie 24)',
    'W5': 'Formules : paiement, réactivation, premières étapes, conditions, factures de PILIQI, e-mails, éditeur, SP8 (parties 24 et 25, site public)',
    'W6': 'Pages partagées avec les lots K, à revérifier après eux : factures, trésorerie, caisse, charges (parties 6, 10 et 19)',
}
POINTS = {
    'QL1': 'Factures répétées : documents-de-vente.md l. 115 à l. 120 ; donnees-fixes-des-images.md l. 175 et l. 176',
    'QL2': 'Déclinaisons : catalogue.md l. 51 et l. 52 ; donnees-fixes-des-images.md l. 177',
    'QL3': 'Échéance, restant à payer et semaines à venir de la trésorerie : prix-et-tva-des-achats.md l. 22 ; comptabilite.md l. 105 et l. 106 ; donnees-fixes-des-images.md l. 178 et l. 179',
    'QL4': 'Commandes aux fournisseurs : achats-et-stock.md l. 117 ; donnees-fixes-des-images.md l. 180',
    'QL5': 'Logo : documents-de-vente.md l. 62 ; emails-audit-fichiers.md l. 86 ; donnees-fixes-des-images.md l. 181',
    'QL6': 'Indemnités kilométriques : charges-et-tva.md l. 50 à l. 54 ; donnees-fixes-des-images.md l. 182, l. 183 et l. 189',
    'QL7': 'Bon de livraison : documents-de-vente.md l. 129 ; donnees-fixes-des-images.md l. 184',
    'QL8': 'Remise de fidélité : catalogue.md l. 83 ; donnees-fixes-des-images.md l. 185',
    'QL9': 'Aide publique : ecrans.md l. 42 et l. 43 ; donnees-fixes-des-images.md l. 186',
    'QL10': '« Écrire à l’éditeur » : ecrans.md l. 76 ; donnees-fixes-des-images.md l. 187',
    'F': 'Formules d’abonnement : abonnements.md l. 24 à l. 36 ; donnees-fixes-des-images.md l. 188 ; données fixes proposées W1 à W5',
}
# Compte qui voit un état, quand ce n'est pas celui de l'écran (refus)
VU_PAR = {
    'N19.11-produits-groupes-par-modele-vide': 'H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 125 ; la page de départ telle quelle : Montreuil n’a aucun modèle)',
    'N5.11-commandes-refus-vendeur': 'R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129 ; un vendeur n’a pas « Factures d’achat : voir »)',
    'N6.13-modeles-repetes-vendeur': 'A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; m01.js l. 128 ; donnees-fixes-des-images.md l. 176)',
    'N6.14-modele-repete-refus-prix': 'A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; donnees-fixes-des-images.md l. 176)',
    'N6.15-a-emettre-refus-prix-fixe': 'A. Morin · Vendeur · Paris 11e · Oberkampf (SAS Mobile Express ; donnees-fixes-des-images.md l. 176)',
    'N6.16-remise-de-fidelite-proposee-vendeur': 'R. Diallo · Vendeur · Montreuil · Croix-de-Chavaux (SAS Mobile Express ; m01.js l. 129 ; sans l’autorisation des remises)',
    'N10.7-tresorerie-semaines-a-venir-refus-compte': ('C. Lemoine · Administrateur d’une sélection (Paris 11e · Oberkampf, Montreuil · Croix-de-Chavaux) · SAS Mobile Express '
                                                       '(donnees-fixes-des-images.md l. 57 ; isolation-espace-de-la-societe.md l. 51 : jamais la banque pour un administrateur d’une sélection)'),
}
ENTETE_VU_PAR = {
    'R. Diallo': 'en-tête et menu de R. Diallo, vendeur de Montreuil · Croix-de-Chavaux : avatar « RD », « Vendeur de l’établissement » (m01.js l. 129), menu du vendeur comme celui de N. Roux sur N10.4-mes-notes-de-frais',
    'A. Morin': 'en-tête et menu de A. Morin, vendeur de Paris 11e · Oberkampf : avatar « AM », « Vendeur de l’établissement », sélecteur « PA » « Paris 11e · Oberkampf » (m01.js l. 128 ; donnees-fixes-des-images.md l. 156)',
    'C. Lemoine': 'en-tête de l’espace de la société de C. Lemoine : avatar « CL », « Administrateur d’une sélection » (donnees-fixes-des-images.md l. 57), page de refus de ecrans.md l. 71',
}
QUESTION_DE = {  # question → prédicat sur (texte, règles, page)
    'QM140': lambda t, r, p: 'N5.13' in p and 'legere' in p,
    'QM141': lambda t, r, p: 'Hôtel des Tilleuls' in t or 'S. Renaud' in t,
    'QM142': lambda t, r, p: 'Hôtel des Tilleuls' in t and ('illustratif' in t or '/11/2027' in t or '01/01/2028' in t),
    'QM143': lambda t, r, p: 'proposées W1' in r,
    'QM144': lambda t, r, p: 'Factures du mois' in t,
    'QM145': lambda t, r, p: 'QM145' in r,
    'QM146': lambda t, r, p: p.endswith('SP8-abonnements.html'),
    'QM147': lambda t, r, p: 'QM147' in r or ('N10.7' in p and 'Départ 201 774,13 €' in t),
    'QM148': lambda t, r, p: False,
    'QM149': lambda t, r, p: 'QM149' in t,
    'QM150': lambda t, r, p: 'QM150' in t,
    'QM151': lambda t, r, p: 'Changer de formule' in t and ('N24.1-' in p or 'N24.3-' in p or 'N24.4-' in p),
    'QM152': lambda t, r, p: False,
    'QM153': lambda t, r, p: 'QM153' in t,
    'QM154': lambda t, r, p: 'QM154' in t,
}

FRERES = json.load(open(W + 'scripts/freres.json', encoding='utf-8'))
# ------------------------------------------------------------------------------------------------ changements et ids
ids_de = {}
changements = []


def id_de(texte, regles, point, page):
    cle = (texte, regles)
    if cle not in ids_de:
        n = 'Z%03d' % (len(ids_de) + 1)
        ids_de[cle] = n
        changements.append({'id': n, 'point': point, 'etiquette': texte.split(' · ')[0].split(' ')[0], 'texte': texte, 'regles': regles,
                            'pages': 0, 'pages_liste': [], 'erreurs': []})
    n = ids_de[cle]
    c = next(x for x in changements if x['id'] == n)
    c['pages'] += 1
    c['pages_liste'].append(page)
    return n


def facon_texte(p):
    t = D.FACON_TEXTE[p['facon']].format(o=p['o'])
    if p['k']:
        t += ' ; ' + D.K_MARQUE
    if p['note']:
        t += ' ; ' + p['note']
    return t


lot_de = {}
lots = {l: [] for l in ORDRE}
for p in D.PAGES:
    ent = {'page': p['page'], 'compte': p['compte'], 'facon': p['facon'], 'facon_texte': facon_texte(p), 'points': p['points'], 'ids': [],
           'changements': [], 'lot': p['lot']}
    if p['k']:
        ent['a_reverifier'] = D.K_MARQUE
    for texte, regles in p['changements']:
        ent['ids'].append(id_de(texte, regles, p['points'][0], p['page']))
        ent['changements'].append({'texte': texte, 'regles': regles, 'erreurs': []})
    lots[p['lot']].append(ent)
    lot_de[p['page']] = p['lot']

nouveaux = []
for s in D.ECRANS:
    for suf, etat, textes in s['etats']:
        nom = '%s-%s%s' % (s['num'], s['nom'], suf)
        rel = '%s/%s.html' % (s['dossier'], nom)
        vu = VU_PAR.get(nom)
        quoi = D.QUOI_ETAT.get(nom, s['quoi'])
        compte = vu or s['compte']
        apres = ''
        if s['depart'] in lot_de:
            apres = ', prise après son changement du lot %s' % lot_de[s['depart']]
        premiere = 'Nouvel écran · %s ; état « %s »%s' % (quoi, etat, ' ; vu par ' + vu.split(' (')[0] if vu else '')
        ft = ('nouvel écran à créer depuis %s (recopiée, puis changée comme dit ; la page de départ ne change pas%s) ; première ligne de bande « %s », '
              'puis une ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px)'
              % (s['depart'], apres, premiere.replace('« ', '“').replace(' »', '”').replace('«', '“').replace('»', '”')))
        if s['k']:
            ft += ' ; ' + D.K_MARQUE
        chs = []
        chs.append(('Ajout · nouvel écran : %s ; état « %s »%s ; à 390 px : %s' % (quoi, etat, ' ; vu par ' + vu if vu else '', s['telephone']),
                    s['regles']))
        nom_vu = vu.split(' · ')[0] if vu else None
        if vu:
            if nom_vu in ENTETE_VU_PAR:
                chs.append(('Changé · ' + ENTETE_VU_PAR[nom_vu] + ' (seulement dans cet état)', 'ecrans.md l. 71 ; donnees-fixes-des-images.md l. 156'))
        elif s['dossier'] == 'images-module-24' and s['num'].startswith('EM') and s['compte'] == D.SR:
            chs.append(('Changé · ' + D.ENTETE_EMAIL_SR, 'abonnements.md l. 30 et l. 84'))
        elif s['compte'] in D.ENTETES:
            chs.append(('Changé · ' + D.ENTETES[s['compte']], 'donnees-fixes-des-images.md l. 156'))
        cle = '%s-%s' % (s['num'], s['nom'])
        for r in D.RETOUCHES.get(cle, []):
            if len(r) < 3 or etat in r[2]:
                chs.append((r[0], r[1]))
        if suf:
            for r in D.RETOUCHES.get(nom, []):
                chs.append((r[0], r[1]))
        propres = [t for t in textes]
        chs.append(('Ajout · textes de cet état : ' + ' ; '.join('« %s »' % t for t in propres), s['regles']))
        coul = [(m, c) for m, c in D.COULEURS.get(s['num'], []) if any(m in t for t in textes)]
        if coul:
            chs.append(('Ajout · pastilles : ' + ' ; '.join('« %s » en %s' % mc for mc in coul), 'ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94, option a)'))
        chs.append(('Données fixes · ' + s['donnees'], s['donnees']))
        ent = {'page': rel, 'compte': compte, 'facon': 'nouveau', 'facon_texte': ft, 'points': s['points'], 'ids': [], 'changements': [], 'lot': s['lot'],
               'depart': s['depart'], 'etat': etat}
        if s['k']:
            ent['a_reverifier'] = D.K_MARQUE
        for texte, regles in chs:
            ent['ids'].append(id_de(texte, regles, s['points'][0], rel))
            ent['changements'].append({'texte': texte, 'regles': regles, 'erreurs': []})
        lots[s['lot']].append(ent)
        lot_de[rel] = s['lot']
        nouveaux.append({'page': rel, 'depart': s['depart'], 'ce_qui_se_montre': quoi, 'etat': etat, 'compte': compte, 'lot': s['lot'],
                         'telephone': s['telephone'], 'regles': s['regles'], 'donnees': s['donnees'], 'textes': textes,
                         **({'a_reverifier': D.K_MARQUE} if s['k'] else {})})

# questions → ids
questions = {}
for q in QUESTIONS:
    pred = QUESTION_DE[q['id']]
    lies = []
    for l in ORDRE:
        for e in lots[l]:
            for i, c in zip(e['ids'], e['changements']):
                if pred(c['texte'], c['regles'], e['page']) and i not in lies:
                    lies.append(i)
    questions[q['id']] = {'titre': q['titre'], 'changements': lies, 'option_a': q['options'][0], 'pages': q['plan'], **({'tranchee': q['tranchee']} if q.get('tranchee') else {})}
    for l in ORDRE:
        for e in lots[l]:
            if any(i in lies for i in e['ids']) and q['id'] not in e['ids']:
                e.setdefault('questions', []).append(q['id'])

points = {}
for k, ligne in POINTS.items():
    ids = sorted({i for l in ORDRE for e in lots[l] if k in e['points'] for i in e['ids']})
    points[k] = {'ligne': ligne, 'changements': ids, 'sans_changement': ''}
points['QL3']['sans_changement'] = 'N10.5 relue sans changement (QM148)'

pages_a_creer = [{'page': p['page'], 'origine': p['o'], 'lot': p['lot']} for p in D.PAGES if p['facon'] == 'part-a-creer']
CONTROLES = [
    {'sorte': 'documents', 'script': 'c-documents.py', 'quoi': 'numéros, dates, clients, TTC', 'a_surveiller': 'BC-MTR-2027-000001, FAC-PAR-2027-000303, FAC-MTR-2027-000394, ACH-MTR-2027-000088 ; factures de PILIQI P8T3LQ6V2HZD9K4W-000009 à -000011'},
    {'sorte': 'personnes', 'script': 'c-personnes.py', 'quoi': 'noms, initiales, rôle de l’en-tête', 'a_surveiller': 'K. Benali, S. Renaud, R. Diallo, A. Morin, C. Lemoine, N. Roux en en-tête'},
    {'sorte': 'compteurs', 'script': 'c-compteurs.py', 'quoi': 'pieds, onglets, sommes', 'a_surveiller': 'N5.11 « 1 à 1 sur 1 », N6.13 « 1 à 2 sur 2 » ; E6.2 et E19.1 inchangés'},
    {'sorte': 'calculs', 'script': 'c-calculs.py', 'quoi': 'HT + TVA = TTC', 'a_surveiller': 'N24.1, N24.6 de SARL Hôtel des Tilleuls ; N6.16 ; N10.7'},
    {'sorte': 'ordre', 'script': 'c-ordre.py', 'quoi': 'listes et séries', 'a_surveiller': 'N24.6 (factures de PILIQI du plus récent au plus ancien), N10.7 (semaines dans l’ordre)'},
    {'sorte': 'états', 'script': 'c-etats.py', 'quoi': 'un mot, une couleur', 'a_surveiller': 'Actif, Brouillon, Envoyée, À revoir, À valider, Payée'},
    {'sorte': 'identifiants', 'script': 'c-identifiants.py', 'quoi': 'SIREN, TVA, sélecteur', 'a_surveiller': 'SIREN 002 233 443, FR66 002 233 443, sélecteurs « HO » et « PA »'},
    {'sorte': 'dates', 'script': 'c-dates.py', 'quoi': 'dates, jour des images, états illustratifs', 'a_surveiller': 'jours illustratifs de W4 et W5 au registre ; « Texte à jour au 03/12/2027 » de SP15'},
    {'sorte': 'etablissements', 'script': 'c-etablissements.py', 'quoi': 'établissement et société', 'a_surveiller': 'Hôtel des Tilleuls (HTL) seul sur les pages de sa société'},
    {'sorte': 'totaux, par-page, cellule-etat, filtre-couleur, dates-calculees, bande-ecran', 'script': 'c-totaux.py et suivants', 'quoi': 'contrôles du plan V', 'a_surveiller': 'chaque page changée ou nouvelle'},
    {'sorte': 'stripe, api', 'script': 'c-stripe.py, c-api.py', 'quoi': 'Stripe nommé ; aucune API', 'a_surveiller': 'N24.10-fenetre-changer-de-formule-descendre (Stripe nommé) ; SP8 et E24.9 sans API (abonnements.md l. 35)'},
    {'sorte': 'contraste', 'script': 'c-contraste.py', 'quoi': 'contraste AA', 'a_surveiller': 'chaque page nouvelle, avec la palette de la passe P'},
]

nb_pages = sum(len(v) for v in lots.values())
plan = {
    'base': BASE,
    'lots': lots,
    'titres_des_lots': TITRES,
    'ordre_des_lots': ['passe C du plan V', 'lots K (étude des caisses)'] + ORDRE,
    'nombre_de_pages': nb_pages,
    'changements': [{k: v for k, v in c.items() if k != 'pages_liste'} for c in changements],
    'questions': questions,
    'pages_retirees': [],
    'nouveaux_ecrans': nouveaux,
    'pages_a_part_a_creer': pages_a_creer,
    'erreurs_sans_issue': [],
    'controles': CONTROLES,
    'points': points,
    'pages_relues': [{'page': p, 'raison': r} for p, r in D.RELUES],
    'a_reverifier_apres_les_lots_K': [e['page'] for e in lots['W6']],
    'pages_soeurs': FRERES,
}
json.dump(plan, open(W + 'plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------------------------------------ questions.txt
out = []
out.append('# Questions de l’étude W (15/12/2026)\n')
out.append('Chaque option a est la décision de Claude, option recommandée : le plan l’applique tout de suite. Une question de droit se tranche par la règle écrite.\n')
for q in QUESTIONS:
    out.append('### %s · %s\n' % (q['id'], q['titre']))
    out.append(' '.join(q['contexte']) + '\n')
    if q.get('tranchee'):
        out.append('**Tranchée par la règle écrite** : %s.\n' % q['tranchee'])
    for k, o in enumerate(q['options']):
        lettre = 'abc'[k]
        out.append('- **%s** : %s' % ('tranchée' if q.get('tranchee') else 'a (décision de Claude, option recommandée)' if k == 0 else lettre, o))
    out.append('\nDans le plan : %s ; changements %s.\n' % (q['plan'], ', '.join(questions[q['id']]['changements']) or 'aucun'))
open(W + 'questions.txt', 'w', encoding='utf-8').write('\n'.join(out))

# ------------------------------------------------------------------------------------------------ plan.md
M = []
nb_chg = len(D.PAGES)
nb_new = len(nouveaux)
nb_ecr = len(D.ECRANS)
ecr_ql = [s for s in D.ECRANS if s['points'] != ['F']]
ecr_f = [s for s in D.ECRANS if s['points'] == ['F']]
pg_ql = [p for p in D.PAGES if 'F' not in p['points'] or len(p['points']) > 1 and p['page'].endswith('SP8-abonnements.html') is False]
pg_ql = [p for p in D.PAGES if any(x.startswith('QL') for x in p['points']) and 'F' not in p['points']]
pg_f = [p for p in D.PAGES if 'F' in p['points']]
M.append('# Plan W : écrans des fonctions QL et des formules d’abonnement\n')
M.append('Étude du 15/12/2026. Base : %s.\n' % BASE)
M.append('## 1. Synthèse\n')
M.append('- **%d pages** en tout : %d pages existantes à changer et %d pages nouvelles.' % (nb_pages, nb_chg, nb_new))
M.append('- **%d écrans nouveaux** : %d pour les fonctions QL et %d pour les formules. Chaque état d’un écran est une page à part.' % (nb_ecr, len(ecr_ql), len(ecr_f)))
M.append('- **Pages existantes à changer** :')
M.append('  - %d pour les fonctions QL ;' % len(pg_ql))
M.append('  - %d pour les formules, dont SP8, qui porte aussi QL3, QL4 et QL8.' % len(pg_f))
M.append('  - Elles se répartissent ainsi : %d pages de Claude, %d pages à part existantes, %d écrans du cabinet, %d copies, %d pages à part à créer et %d page à part que crée la passe C.' % tuple(
    sum(1 for p in D.PAGES if p['facon'] == f) for f in ('claude', 'part', 'cabinet', 'copie', 'part-a-creer', 'part-passe-c')))
M.append('  - Parmi elles, %d pages sœurs (§ 13) : %d « même ajout » du tri par script et %d tranchées page par page qui changent.' % (
    sum(1 for p in D.PAGES if p.get('soeur')), sum(1 for p in D.PAGES if p.get('soeur') and not p.get('tranchee')), sum(1 for p in D.PAGES if p.get('tranchee'))))
M.append('- **%d changements distincts** (ids Z001 à Z%03d). Le même changement fait sur plusieurs pages garde le même id.' % (len(changements), len(changements)))
M.append('- **%d pages relues, qui ne changent pas** (partie 9).' % len(D.RELUES))
M.append('- **%d questions**, QM140 à %s. %s Le plan applique l’option a de chacune des %d autres.' % (len(QUESTIONS), QUESTIONS[-1]['id'], ' '.join('%s est %s.' % (q['id'], q['tranchee']) for q in QUESTIONS if q.get('tranchee')), sum(1 for q in QUESTIONS if not q.get('tranchee'))))
M.append('- **7 lignes de données fixes proposées**, W1, W1b et W2 à W6, dans `etude-w/donnees-fixes-proposees.md`.')
M.append('- **Vérification** : `scripts/verifier_plan_w.py`, sortie `o-verifier-plan-w.txt`. Elle trouve 0 problème :')
M.append('  - chaque texte d’avant est à l’écran aujourd’hui ;')
M.append('  - chaque nom nouveau est libre ;')
M.append('  - chaque ligne de règle citée existe et a été relue ;')
M.append('  - chaque montant est recalculé en centimes ;')
M.append('  - chaque couleur d’état suit le tableau.')
M.append('')
M.append('| Lot | Titre | Pages changées | Pages nouvelles | Total |')
M.append('|---|---|---|---|---|')
for l in ORDRE:
    a = sum(1 for e in lots[l] if e['facon'] != 'nouveau')
    b = sum(1 for e in lots[l] if e['facon'] == 'nouveau')
    M.append('| %s | %s | %d | %d | %d |' % (l, TITRES[l], a, b, a + b))
M.append('| | **Total** | %d | %d | %d |' % (nb_chg, nb_new, nb_pages))
M.append('')
M.append('**Ordre** :')
M.append('1. la passe C du plan V ;')
M.append('2. les lots K de l’étude des caisses ;')
M.append('3. W1, W1b, W2, W3, W4, W5, puis W6.')
M.append('')
M.append('Pourquoi cet ordre :')
M.append('- Une page de départ se change avant l’écran nouveau qui part d’elle : dans un lot plus tôt, ou plus haut dans le même lot.')
M.append('- W6 réunit les pages partagées avec les lots K. Elles portent « %s ».' % D.K_MARQUE)
M.append('')
M.append('## 2. Façons et porte des lots W\n')
M.append('- **claude** : la page se corrige à sa place, et ses quatre images sont recapturées.')
M.append('- **part** : la page d’origine de la maquette unique ne change pas. La correction va sur sa page à part existante de `images-module-1d/`.')
M.append('- **part-a-creer** : %d pages à part à créer (%s). Leur bande commence par « Correction proposée ». Suivent les lignes de la bande de l’original, telles quelles, puis les nouvelles lignes.' % (len(pages_a_creer), ', '.join(p['page'].split('/')[-1].replace('.html', '') for p in pages_a_creer)))
M.append('- **part-passe-c** : la page à part que la passe C du plan V crée (E19.1-produits-lecture-seule). Elle se corrige à sa place, une fois créée : ses lignes de la passe C restent telles quelles, les nouvelles s’ajoutent à la fin.')
M.append('- **cabinet** : un écran de l’espace du cabinet, modernisé à sa place.')
M.append('- **copie** : la page se recopie après sa source, par script.')
M.append('- **nouveau** :')
M.append('  - La page se recopie depuis sa page de départ, puis change comme dit.')
M.append('  - La première ligne de sa bande est « Nouvel écran · … ».')
M.append('  - Chaque autre ligne de la bande dit un changement, avec sa règle.')
M.append('  - L’en-tête change quand le compte qui regarde n’est pas celui de la page de départ (`ENTETES` de `donnees_plan_w.py`).')
M.append('- **Bande** : les lignes `<aside class="annotation">` existantes ne changent jamais. Les nouvelles lignes s’ajoutent à la fin, sous les étiquettes « Changé », « Retiré », « Ajout » et « Données fixes ».')
M.append('')
M.append('**Porte des lots W.** Elle se bâtit sur `etude-v/verif/porte-lot-v.py`. Il lui faut trois choses de plus :')
M.append('1. **Une branche « nouveau »**, comme `etude-u/verif/porte-lot.py`. Une page absente du commit de base y est un écran nouveau du plan, de façon « nouveau » ou « part-a-creer », et non une erreur ; une page de façon « part-passe-c » se lit après la passe C. La porte V n’a pas cette branche.')
M.append('2. **Le contrôle des pages de `site-public/`**, que `HORS` écarte aujourd’hui : SP8, SP10, SP14 et SP15.')
M.append('3. **La présence de chaque texte cité dans une ligne « Ajout · »** : sur un écran nouveau, chacun des « textes de cet état ». Aujourd’hui, la porte V ne vérifie que les paires « avant » → « après ».')
M.append('')
M.append('**Règle d’écriture.** Aucune ligne du plan ne met des guillemets « » dans d’autres guillemets, car `avant_fleches()` les lit mal. Quand un texte cité en contient, ils deviennent “ ”.')
M.append('')
M.append('**Passe C du plan V.** Elle passe avant les lots W. Elle change des couleurs (contraste AA) sur environ 2 650 pages, ajoute une ligne à la fin de leur bande sans changer le texte des écrans, et crée cinq pages à part dans `images-module-1d/`.')
M.append('- Le dessinateur part de chaque page telle qu’elle sera au moment du dessin : couleurs après la passe C, et changements des lots W plus tôt. Les couleurs dites dans ce plan sont des mots d’état (`etude-u/etats-et-couleurs.md`), jamais des valeurs de couleur.')
M.append('- La ligne de bande de la passe C vient avant les lignes W, qui s’ajoutent à la fin.')
M.append('- Si le dessinateur relit une page pendant l’écriture, il la relit ensuite, avant de capturer.')
M.append('- Des cinq pages à part de la passe C (E5.1-liste-produits-lecture-seule, E6.11-paiement-lecture-seule, E10.2-charges-etablissement-ferme, E19.1-produits-lecture-seule, E19.10-bandeau-cession-en-cours), aucune n’est page de départ dans les lots W1 à W6, et quatre ne changent pas (vérifié le 15/12/2026). Le plan touche E19.1-produits et E6.11-paiement-titres-restaurant-et-bulle, d’autres pages. E19.1-produits-lecture-seule, page sœur de E19.1-produits (§ 13), se corrige dans le lot W1 une fois que la passe C l’a créée (façon part-passe-c) : elle reçoit la bascule « Grouper par modèle », sans « Nouveau modèle » (lecture seule).')
M.append('')
M.append('## 3. Pages partagées avec les lots K\n')
M.append('`etude-caisses/` n’a pas encore de `plan.json`. La liste des pages K est donc provisoire. C’est la réunion de deux listes :')
M.append('- `scripts/liste_k.py` (118 pages, `o-liste-k-provisoire.txt`). Elle prend les erreurs « totaux » et « compteurs » de porte-V6, les pages de la l. 171 et les écrans E6.1, E6.2 et E10.1, avec leurs pages à part.')
M.append('- `etude-caisses/plan-brut.json`, lu à 11:18 (93 pages, `o-k-plan-brut.txt`).')
M.append('')
M.append('Dans le plan W, ces pages sont toutes au lot W6 et portent « %s » :' % D.K_MARQUE)
for e in lots['W6']:
    M.append('- `%s` (%s)' % (e['page'], e['facon']))
M.append('')
M.append('Ce qui est au lot W6, et pourquoi :')
M.append('- **E10.4 et E10.4-sans-releve**, par prudence : elles montrent les espèces des caisses (3 284 €), que les lots K peuvent changer.')
M.append('- **N10.7**, qui part d’elles.')
M.append('- **N19.14 et N6.16**, qui partent de la caisse E6.1.')
M.append('- **N10.11**, qui part de E10.1.')
M.append('')
M.append('Une fois le `plan.json` des caisses écrit, il faut refaire `liste_k.json` et relancer `verifier_plan_w.py`.')
M.append('')
M.append('## 4. Contradictions, et comment chacune se règle\n')
CONTRA = [
    ('Brouillon QL et pages d’aujourd’hui',
     '`ecrans.md` disait « nouvelle page à part » pour 12 originaux. Ces pages à part existent toutes maintenant dans `images-module-1d/`.',
     'façon « part » (consignes).'),
    ('Brouillon QL et pages d’aujourd’hui',
     '`ecrans.md` donnait à P15 la façon « claude », pour N. Roux. P15 est un original de la maquette unique, et sa page à part montre C. Ferrand, propriétaire de SAS Maison Ferrand.',
     'la page à part de P15 reçoit la carte « Mes véhicules », vide. N10.9 (N. Roux) part de `images-module-2/P9-profil-membre`, le profil d’un membre d’un établissement (données fixes proposées W6).'),
    ('Brouillon QL et pages d’aujourd’hui',
     '`ecrans.md` disait que les pages de R26.1 dans `images-module-1d/` sont des pages à part. `pages-suivies.json` en fait des copies.',
     'façon « copie », dans le même lot que leur source.'),
    ('Brouillon QL et pages d’aujourd’hui',
     'E6.2 : le brouillon voulait les onglets « Modèles répétés » et « À émettre (n) ».',
     'QM150 a : un bouton seulement.'),
    ('Brouillon QL et données fixes',
     'E5.4 : le brouillon voulait une colonne « Échéance · Payée le », qui contredirait la l. 178.',
     'QM149 a : pas de colonne. E5.4 n’a pas d’onglets : « Commandes » y est un bouton.'),
    ('Brouillon QL et données fixes',
     'N10.5 : le brouillon voulait une proposition contre un achat, mais aucune opération ne paie un achat des données fixes.',
     'QM148 a : N10.5 ne change pas.'),
    ('Brouillon QL et règle',
     'N10.7 : dans le brouillon, un administrateur d’une sélection voyait « Montants des seuls établissements de votre portée ». Or isolation-espace-de-la-societe.md l. 51 ne lui ouvre jamais la banque, et donc pas la « Trésorerie ».',
     'par la règle : la page de refus de ecrans.md l. 71, vue par C. Lemoine.'),
    ('Brouillon QL et pages d’aujourd’hui',
     'N10.7 : le brouillon partait de 201 774,00 € (l. 178). Onze pages écrivent 198 490,13 € en banque.',
     'QM147 a.'),
    ('Brouillon QL et données',
     'N5.11 : le refus du brouillon était vu par un observateur, mais Montreuil n’en a pas.',
     'R. Diallo, vendeur, sans « Factures d’achat : voir », reçoit « Cette page n’est pas ouverte à votre compte. » (ecrans.md l. 71).'),
    ('Brouillon QL et données',
     'N5.12 : le refus du brouillon portait sur un fournisseur archivé, mais aucun ne l’est dans les données.',
     'le refus devient le fournisseur non choisi, « Choisissez le fournisseur de la commande. ». Aucune donnée n’est inventée.'),
    ('Brouillon QL et règle',
     'N5.13 : le brouillon voulait une phrase qui dit la formule, sur un écran d’établissement. abonnements.md l. 48 ne le permet pas.',
     'QM140 a.'),
    ('Brouillon QL',
     'N4.8 était annoncé libre, mais aucun écran ne l’utilise.',
     'il n’est pas pris.'),
    ('Brouillon QL et règle',
     'Le brouillon citait achats-et-stock.md l. 31 et l. 32 pour le champ du bon de commande. Ces lignes parlent des documents joints.',
     'seule l. 117 fonde le champ « N° du bon de commande ».'),
    ('Brouillon des formules et règle',
     '`etude-formules.md` § 9 mettait l’API dans la Complète. abonnements.md l. 35 dit qu’aucune formule n’a d’API.',
     'par la règle : aucune page ne nomme l’API (contrôle « api »).'),
    ('Brouillon des formules et données',
     'Le brouillon parlait d’une « Boutique du port », inconnue de m01.js.',
     'QM141 a : SARL Hôtel des Tilleuls.'),
    ('Brouillon des formules et pages d’aujourd’hui',
     'SP1 et SP8 montrent déjà les trois formules.',
     'SP1 est seulement relue. SP8 ne reçoit que ce que QL ajoute.'),
    ('Brouillon des formules et règle',
     'E24.1 : le brouillon y voulait le bouton « Changer de formule ». abonnements.md l. 44 dit ce que montre l’écran, sans ce bouton.',
     'l’écran nomme la formule ; on en change depuis « Abonnement » (l. 31).'),
    ('Brouillon des formules et pages d’aujourd’hui',
     'E24.9-conditions-changent-prix est vue par C. Ferrand (SAS Maison Ferrand), pas par S. Haddad.',
     'SAS Maison Ferrand est dans la Complète (W1).'),
    ('Brouillon des formules et pages d’aujourd’hui',
     'Les 62 pages du brouillon se relisent toutes, et la recherche sur toute la maquette en trouve d’autres (`o-recherche-formules.txt`, `o-pages-formules-sort.txt`).',
     'N25.4-fiche-societe-validee-abonnement s’ajoute. Les autres trouvailles sont du bruit : un livre par établissement, 58,80 € de CB Emballages Express, menus.'),
    ('Règle et règle',
     'abonnements.md l. 33 met encore « Lien ouvert le … » dans chaque formule ; la l. 34 dit qu’il ne se fait pas.',
     'QM146 : tranché par la l. 34, sans rien demander à l’éditeur ; rien ne se dessine.'),
    ('QL et formules',
     'QL3 (semaines à venir), QL4 (quantités proposées) et QL8 (fidélité) ne sont que dans l’Étendue et la Complète (l. 33).',
     'par la règle et la l. 188 : SAS Mobile Express est dans la Complète, donc ses écrans QL valent. L’état Légère de N5.13 est illustratif (QM140). En descendant, N24.10-descendre dit ce qui se coupe (Stripe, l. 35) et ce qui reste (l. 32).'),
    ('QL et formules',
     'SP8 : les fonctions QL de chaque formule doivent suivre la l. 33.',
     'SP8 : carte Étendue, tableau ligne par ligne, et « Dans chaque formule ».'),
    ('Données et pages',
     'L’en-tête N24.1 de SAS Atelier Morel donne « Début 11/01/2027 ». Or m01.js, avec `age: 335`, donne le 02/01/2027.',
     'QM152 a : les pages font foi (11/01/2027, jour du lien avec Cabinet Exemple) ; W1 renvoie à QM152 sans autre date ; aucune page ne change, et l’écart avec m01.js se signale à l’éditeur.'),
]
M.append('| # | Entre | Contradiction | Réglée par |')
M.append('|---|---|---|---|')
for k, (entre, quoi, regle) in enumerate(CONTRA, 1):
    M.append('| C%d | %s | %s | %s |' % (k, entre, quoi, regle))
M.append('')
M.append('## 5. Écrans nouveaux\n')
M.append('Les numéros ont été vérifiés libres le 15/12/2026, dans tous les dossiers, y compris 1c et 1d. N24.1 et N24.6 sont des écrans existants qui reçoivent des états nouveaux ; N24.10, N24.11, N24.12 et EM24.13 à EM24.15 sont libres.')
M.append('')
M.append('Pour chaque écran, les pages sont décrites à 1 280 px. « Téléphone » dit sa mise en page à 390 px, capturée pour chaque page d’état.')
M.append('')
for s in D.ECRANS:
    M.append('### %s · %s (%s%s)\n' % (s['num'], s['nom'], s['lot'], ', ' + D.K_MARQUE if s['k'] else ''))
    M.append('- Dossier : `%s` ; page de départ : `%s`' % (s['dossier'], s['depart']))
    M.append('- Compte : %s' % s['compte'])
    if s['compte'] in D.ENTETES:
        M.append('- En-tête : %s' % D.ENTETES[s['compte']])
    M.append('- Ce qui se montre : %s' % s['quoi'])
    M.append('- Règles : %s ; données : %s' % (s['regles'], s['donnees']))
    for suf, etat, textes in s['etats']:
        nom = '%s-%s%s' % (s['num'], s['nom'], suf)
        vu = VU_PAR.get(nom)
        M.append('- **%s.html** (%s%s) : %s' % (nom, etat, ', vu par ' + vu if vu else '', ' ; '.join('« %s »' % t for t in textes)))
    coul = D.COULEURS.get(s['num'])
    if coul:
        M.append('- Pastilles : %s' % ' ; '.join('« %s » en %s' % mc for mc in coul))
    M.append('- Téléphone : %s' % s['telephone'])
    M.append('')
M.append('## 6. Pages à part à créer\n')
for p in pages_a_creer:
    M.append('- `%s`, depuis `%s` (%s)' % (p['page'], p['origine'], p['lot']))
M.append('')
M.append('## 7. Détail par lot\n')
for l in ORDRE:
    M.append('### %s · %s\n' % (l, TITRES[l]))
    for e in lots[l]:
        if e['facon'] == 'nouveau':
            continue
        M.append('- **`%s`** · %s · %s · points %s · ids %s%s' % (e['page'], e['compte'], e['facon_texte'], ', '.join(e['points']), ', '.join(e['ids']),
                                                                  ' · questions ' + ', '.join(e['questions']) if e.get('questions') else ''))
        for c in e['changements']:
            M.append('  - %s (%s)' % (c['texte'], c['regles']))
    nv = [e for e in lots[l] if e['facon'] == 'nouveau']
    if nv:
        M.append('- Pages nouvelles (partie 5) : ' + ', '.join('`%s`' % e['page'].split('/')[-1] for e in nv))
    M.append('')
M.append('## 8. Données fixes proposées\n')
M.append('Elles sont dans `etude-w/donnees-fixes-proposees.md`. Ces lignes sont à ajouter ; aucune ligne existante ne se réécrit :')
M.append('- **W1** : formule de chaque société (QM143).')
M.append('- **W2** : abonnement de SARL Hôtel des Tilleuls (QM141). Elle est validée le 06/02/2027, selon m01.js l. 58.')
M.append('- **W3** : banque à 198 490,13 € et nouveaux soldes (QM147).')
M.append('- **W4** : jours illustratifs de la limite (QM142).')
M.append('- **W5** : descente illustrative de SAS Mobile Express.')
M.append('- **W6** : autres états illustratifs.')
M.append('')
M.append('## 9. Pages relues, qui ne changent pas\n')
for p, r in D.RELUES:
    M.append('- `%s` : %s' % (p, r))
M.append('')
M.append('## 10. Questions (texte entier dans `questions.txt`)\n')
for q in QUESTIONS:
    if q.get('tranchee'):
        M.append('- **%s** · %s : %s ; %s' % (q['id'], q['titre'], q['tranchee'], q['options'][0]))
    else:
        M.append('- **%s** · %s : a (décision de Claude, option recommandée) : %s' % (q['id'], q['titre'], q['options'][0]))
M.append('')
M.append('## 11. Contrôles qui doivent rester à zéro sur les pages du plan\n')
for c in CONTROLES:
    M.append('- %s (`%s`) : %s ; à surveiller : %s' % (c['sorte'], c['script'], c['quoi'], c['a_surveiller']))
M.append('')
M.append('## 12. Ce que l’étude n’a pas pu trancher\n')
M.append('- **Liste des pages K.** Elle reste provisoire tant que `etude-caisses/plan.json` n’existe pas (partie 3).')
M.append('- **Espèces des caisses de E10.4.** « 3 284 € » est écrit sans centimes. Le départ de N10.7, 201 774,13 €, prend 3 284,00 €. Les lots K peuvent changer ce chiffre : N10.7 se revérifie avec eux.')
M.append('- **Proposition de N10.5 contre un achat.** Elle est remise à plus tard (QM148).')
M.append('- **Prix.** Ils restent fictifs jusqu’à l’accord écrit de l’éditeur (Q24.1, abonnements.md l. 15).')
M.append('- **E19.1-produits-lecture-seule.** La passe C du plan V la crée ; le lot W1 la corrige ensuite (§ 13). Si la passe C ne la crée pas, elle sort du lot W1, et rien d’autre ne change.')
M.append('- **Date de validation de SAS Atelier Morel.** Ses pages disent 11/01/2027, m01.js (`age: 335`) le 02/01/2027. Le plan suit les pages et ne change rien (QM152) ; m01.js, base arrêtée, ne se change pas dans cette étude (consignes), et l’écart se signale à l’éditeur.')
M.append('- **Hors du plan W, signalé : ACH-MTR-2027-000092.** E5.6-fiche-achat-a-recevoir et E5.6-joindre-la-facture disent « Date du bon de livraison 01/12/2027 » et « Validée le 24/11/2027 ». Or la facture à recevoir se valide à la réception de la marchandise (achats-et-stock.md l. 28) : la validation ne peut pas précéder le bon de livraison. Aucune ligne W ne touche ces deux dates ; l’écart est à corriger par un autre plan.')
M.append('')
M.append('## 13. Pages sœurs\n')
M.append('Une page qui reçoit un « Ajout · » a souvent d’autres pages du même écran (autres états, fenêtre ouverte par-dessus, autre onglet). Sans le même ajout, deux images du même écran se contrediraient (`nouveau-piliqi.md` l. 35, zéro erreur). Le script `scripts/freres_w.py` les relève, dédoublonnées (d’un original, seule sa page à part de `images-module-1d/` compte), et les trie :')
M.append('- **même ajout** : chaque repère et chaque texte cité de la page du plan est à l’écran, même compte, sans nombre ni nom propres à la page du plan ; la même ligne s’y recopie, avec sa règle, dans le lot de l’écran (lot W1b pour les 22 pages de E5.5) ;')
M.append('- **exclue par la règle** : lecture seule pour un geste qui crée (`societe-et-etablissements.md` l. 18), devis non accepté (`documents-de-vente.md` l. 129), page de refus de l’abonnement (`abonnements.md` l. 48) ;')
M.append('- **à trancher** : un repère ou un texte manque, l’ajout porte des données, un nombre ou un nom propres à sa page, le compte n’est pas le même, ou la règle dépend du document (bon de livraison : biens ou non).')
_tri = {}
for s in FRERES['pages']:
    _tri[s['classe_du_tri']] = _tri.get(s['classe_du_tri'], 0) + 1
_ch = [s for s in FRERES['pages'] if s['classe'] == 'change (tranchée)']
_nc = [s for s in FRERES['pages'] if s['classe'] == 'ne change pas (tranchée)']
M.append('')
M.append('Le tri donne %d pages : %d « même ajout », %d « exclue par la règle » et %d « à trancher ». Chacune des %d pages à trancher a été relue le 15/12/2026 avec le changement de la page du plan de son écran, puis tranchée par les règles écrites (`scripts/soeurs_tranchees.py`) : elle reçoit l’ajout quand il serait à l’écran dans son état à elle (compte et autorisations, formule de la société, type et état du document, biens du document, lecture seule), sinon elle ne change pas. %d changent et %d ne changent pas.' % (
    len(FRERES['pages']), _tri.get('même ajout', 0), _tri.get('exclue par la règle', 0), _tri.get('à trancher', 0), _tri.get('à trancher', 0), len(_ch), len(_nc)))
M.append('')
M.append('**Pages tranchées qui changent** (dans le lot de leur écran ; W1 ayant ses 35 pages, celles de E5.4, E5.6 et E5.9 vont dans W1b, le lot ajouté juste après lui) :')
for s in _ch:
    M.append('- `%s` (%s, lot %s)%s' % (s['page'], s['ecran'], s['lot'], ' : ' + s['note'] if s['note'] else ''))
M.append('')
M.append('**Pages tranchées qui ne changent pas**, avec leur raison :')
_grp = {}
for s in _nc:
    _grp.setdefault((s['ecran'], s['raison'], s['regle']), []).append(s)
for (ecr, raison, regle), ss in _grp.items():
    M.append('- %s, %d page%s · %s : %s (%s)' % (ecr, len(ss), 's' if len(ss) > 1 else '', ', '.join('`%s`%s' % (x['page'].split('/')[-1].replace('.html', ''), ' (%s)' % x['detail'] if x['detail'] else '') for x in ss), raison, regle))
M.append('')
M.append('| Écran | Page du plan | Même ajout | Change (tranchée) | Ne change pas (tranchée) | Exclues |')
M.append('|---|---|---|---|---|---|')
par = {}
for s in FRERES['pages']:
    k = (s['ecran'], s['page_du_plan'])
    par.setdefault(k, {'même ajout': 0, 'change (tranchée)': 0, 'ne change pas (tranchée)': 0, 'exclue par la règle': 0})[s['classe']] += 1
for (ecr, pp), c in par.items():
    M.append('| %s | `%s` | %d | %d | %d | %d |' % (ecr, pp, c['même ajout'], c['change (tranchée)'], c['ne change pas (tranchée)'], c['exclue par la règle']))
M.append('')
M.append('La liste entière, page par page et ajout par ajout, avec le tri et la décision, est dans `o-freres.txt` et dans `plan.json` (`pages_soeurs`). Les pages de la liste K y sont marquées « K » : celles du plan sont dans le lot W6.')
open(W + 'plan.md', 'w', encoding='utf-8').write('\n'.join(M) + '\n')

with open(W + 'o-faire-plan-w.txt', 'w', encoding='utf-8') as o:
    o.write('plan.json : %d pages (%d changées, %d nouvelles), %d changements, %d questions\n' % (nb_pages, nb_chg, nb_new, len(changements), len(questions)))
    for l in ORDRE:
        o.write('%s : %d pages\n' % (l, len(lots[l])))
    for q, v in questions.items():
        o.write('%s : %d changements liés\n' % (q, len(v['changements'])))
print('ok', nb_pages, len(changements))
