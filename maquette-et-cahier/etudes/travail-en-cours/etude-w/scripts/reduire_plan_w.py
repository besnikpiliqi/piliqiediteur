"""Réduction du plan W (décision de l'éditeur du 19/12/2026, nouveau-piliqi.md l. 41) : le zéro erreur vaut pour le code, pas pour
la maquette ; dans la maquette ne se corrige que ce qui changerait le code (règle, fonction, droit, mention, façon de calculer) ou une
erreur visible sur un seul écran ; les données d'exemple ne s'accordent plus d'une page à l'autre.

Part toujours des copies d'avant (plan.avant-reduction.json, plan.avant-reduction.md, questions.avant-reduction.txt,
donnees-fixes-proposees.avant-reduction.md, faites par cp --update=none) et réécrit plan.json, plan.md, questions.txt et
donnees-fixes-proposees.md. Se relance sans risque.

Ce qu'elle fait :
  1. retire des lots W1, W1b, W2, W3 et W6 les changements qui ne font qu'accorder des données d'exemple entre pages (RETIRES) ;
  2. range W4 et W5, remplacés par le plan des abonnements (etude-abonnements/plan.json, AB1 à AB4), hors des lots ;
  3. ajoute la correction de ACH-MTR-2027-000092 (a-ajouter-au-plan-w.md : erreur visible sur un seul écran, contraire à
     achats-et-stock.md l. 28) ;
  4. met à jour deux renvois aux règles : abonnements.md l. 33 (remplacée par abonnements-formules.md l. 36) et
     nouveau-piliqi.md l. 35 pour les données d'exemple (remplacée par la l. 41) ;
  5. donne à chaque changement sa ligne de bande (champ « bande ») ; une page sans changement restant sort du plan ;
  6. porte les trois textes de etude-abonnements/a-ajouter-ailleurs.md, partie 1 : QM140, la puce W6 des données fixes proposées, C21.
Usage : python3 -I reduire_plan_w.py
"""
import collections
import copy
import json
import re

ICI = '/tmp/claude-0/s/776445562285/scratchpad/etude-w/'
AVANT = json.load(open(ICI + 'plan.avant-reduction.json', encoding='utf-8'))
P = copy.deepcopy(AVANT)
GARDES = ['W1', 'W1b', 'W2', 'W3', 'W6']
REMPLACES = ['W4', 'W5']
MAX_PAGES = 35

# 1. changements retirés, par sorte
ACCORD = {
    'Z092': 'accord des produits d’un établissement entre pages (liste « Ajouter un produit » de N19.13 : produits de Paris 11e au lieu '
            'de ceux de Montreuil) ; aucun écran ne le montre faux',
    'Z100': 'accord des ventes en attente entre pages (« En attente (2) » → « En attente (0) » sur N19.14 : les deux ventes sont '
            'celles de Montreuil)',
    'Z251': 'accord d’un compteur avec une autre page (« À valider par le cabinet 5 » → « 6 » sur N10.11 : la liste de l’écran ne montre '
            'que les indemnités kilométriques, la tuile compte toute la société)',
}
IDS_DES_LOTS = {i for k in ('W1', 'W1b', 'W2', 'W3', 'W6') for x in AVANT['lots'][k] for i in x['ids']}
DONNEES_FIXES = {c['id'] for c in AVANT['changements'] if c['texte'].startswith('Données fixes · ') and c['id'] in IDS_DES_LOTS}
SORTES = collections.OrderedDict([
    ('accord des données d’exemple entre pages', sorted(ACCORD)),
    ('ligne de bande « Données fixes · … » qui ne fait que renvoyer aux données fixes (les données de l’écran restent dans '
     'nouveaux_ecrans et dans les textes de chaque état)', sorted(DONNEES_FIXES)),
])
RETIRES = set(ACCORD) | DONNEES_FIXES

# 4. renvois aux règles mis à jour
RENVOIS = [
    ('abonnements.md l. 33', 'abonnements-formules.md l. 36'),
    ('nouveau-piliqi.md l. 35 (zéro erreur, données d’exemple comprises)', 'nouveau-piliqi.md l. 41 (erreur visible sur un seul écran)'),
]


def renvois(s):
    for a, b in RENVOIS:
        s = s.replace(a, b)
    return s


ECRAN_INCHANGE = re.compile(r'^Ajout · ligne de bande seule : .*l’écran ne change pas')

# 3. ACH-MTR-2027-000092
Z332 = {'id': 'Z332', 'point': 'ACH92', 'etiquette': 'Changé',
        'texte': 'Changé · « Validée le 24/11/2027 » → « Validée le 01/12/2027 » : un achat « Facture à recevoir » se valide à la '
                 'réception de son bon de livraison, BL-4471 du 01/12/2027 (Q5.4, option a)',
        'regles': 'achats-et-stock.md l. 28 ; nouveau-piliqi.md l. 41 (erreur visible sur un seul écran)', 'erreurs': []}
PAGE_ACH92 = 'images-module-1d/images-module-05-E5.6-fiche-achat-a-recevoir.html'
JOINDRE = 'images-module-1d/images-module-05-E5.6-joindre-la-facture.html'


def bande(c):
    return '%s (%s)' % (c['texte'], c['regles'])


avant_lots = {k: (len(AVANT['lots'][k]), sum(len(x['changements']) for x in AVANT['lots'][k])) for k in GARDES}
sorties, retires_par_page = [], collections.defaultdict(list)
for k in GARDES:
    garde = []
    for x in P['lots'][k]:
        ids, chs = [], []
        for i, c in zip(x['ids'], x['changements']):
            if i in RETIRES:
                retires_par_page[x['page']].append(i)
                continue
            c = dict(c, texte=renvois(c['texte']), regles=renvois(c['regles']))
            c['bande'] = bande(c)
            ids.append(i)
            chs.append(c)
        if x['page'] == JOINDRE:
            ids.append('Z332')
            chs.append(dict(Z332, bande=bande(Z332)))
            x['points'] = x['points'] + ['ACH92']
        x['ids'], x['changements'] = ids, chs
        if all(ECRAN_INCHANGE.search(c['texte']) for c in chs) and chs:
            x['facon_texte'] = x['facon_texte'].replace('quatre images recapturées', 'images gardées : l’écran ne change pas '
                                                        '(nouveau-piliqi.md l. 41 : les images se refont pour un écran nouveau ou changé)')
        if not chs:
            sorties.append((k, x['page']))
            continue
        garde.append(x)
    if k == 'W1b':
        garde.append({
            'page': PAGE_ACH92,
            'compte': 'H. Perrin · Responsable de l’établissement · Montreuil · Croix-de-Chavaux (SAS Mobile Express)',
            'facon': 'part',
            'facon_texte': 'page à part existante de images-module-1d/, corrigée à sa place ; sa page d’origine '
                           '(images-module-05/E5.6-fiche-achat-a-recevoir.html) ne change pas ; quatre images recapturées',
            'points': ['ACH92'], 'ids': ['Z332'], 'changements': [dict(Z332, bande=bande(Z332))], 'lot': 'W1b'})
    P['lots'][k] = garde

# 2. W4 et W5 hors des lots
P['lots_remplaces_par_le_plan_des_abonnements'] = {k: P['lots'].pop(k) for k in REMPLACES}
pages_gardees = {x['page'] for k in GARDES for x in P['lots'][k]}
P['nouveaux_ecrans_remplaces'] = [n for n in P['nouveaux_ecrans'] if n['page'] not in pages_gardees]
P['nouveaux_ecrans'] = [dict(n, regles=renvois(n['regles'])) for n in P['nouveaux_ecrans'] if n['page'] in pages_gardees]
P['pages_a_part_a_creer'] = [x for x in P['pages_a_part_a_creer'] if x['page'] in pages_gardees]
P['ordre_des_lots'] = ['passe C du plan V (commit 7464d804)', 'W1', 'W1b', 'W2', 'W3', 'W6']
for k in REMPLACES:
    P['titres_des_lots'].pop(k, None)
P['titres_des_lots']['W6'] = 'Écrans nouveaux de la caisse, des charges et de la remise de fidélité (parties 6, 10 et 19)'

# changements distincts
ids_gardes = collections.Counter(i for k in GARDES for x in P['lots'][k] for i in x['ids'])
nouveaux_ch = []
for c in AVANT['changements']:
    if c['id'] in ids_gardes:
        nouveaux_ch.append(dict(c, texte=renvois(c['texte']), regles=renvois(c['regles']), pages=ids_gardes[c['id']]))
nouveaux_ch.append(dict(Z332, pages=ids_gardes['Z332']))
P['changements_remplaces_ou_retires'] = [c for c in AVANT['changements'] if c['id'] not in ids_gardes]
P['changements'] = nouveaux_ch
for pt in P['points'].values():
    pt['changements'] = [i for i in pt['changements'] if i in ids_gardes]
P['points']['ACH92'] = {'ligne': 'Achat ACH-MTR-2027-000092 validé avant son bon de livraison : achats-et-stock.md l. 28 '
                                 '(a-ajouter-au-plan-w.md)', 'changements': ['Z332'], 'sans_changement': ''}

# 6. QM140
q = P['questions']['QM140']
q['titre'] = '« Proposer depuis le stock bas » dans la Simple et l’Essentielle (N5.13)'
q['option_a'] = ('le lien « Proposer depuis le stock bas » n’est pas dans « Nouvelle commande », et aucune phrase ne le remplace. '
                 'L’état N5.13-proposer-depuis-le-stock-bas-formule-legere est illustratif : il montre la nouvelle commande d’une '
                 'société dans la Simple ou l’Essentielle, sans le lien (données fixes proposées W6). SAS Mobile Express reste dans '
                 'la Complète (l. 188).')
q['changements'] = [i for i in q['changements'] if i in ids_gardes]
for qq in P['questions'].values():
    for champ in ('option_a', 'titre'):
        if champ in qq and isinstance(qq[champ], str):
            qq[champ] = renvois(qq[champ])

apres_lots = {k: (len(P['lots'][k]), sum(len(x['changements']) for x in P['lots'][k])) for k in GARDES}
for k in GARDES:
    if apres_lots[k][0] > MAX_PAGES:
        raise SystemExit('lot %s : %d pages (au plus %d)' % (k, apres_lots[k][0], MAX_PAGES))
P['nombre_de_pages'] = sum(n for n, _ in apres_lots.values())


def partout(o):
    """Renvois mis à jour dans tout ce qui reste du plan (pages sœurs comprises), hors des parties remplacées ou retirées."""
    if isinstance(o, str):
        return renvois(o)
    if isinstance(o, list):
        return [partout(v) for v in o]
    if isinstance(o, dict):
        return {k: partout(v) for k, v in o.items()}
    return o


for cle in list(P):
    if cle not in ('lots_remplaces_par_le_plan_des_abonnements', 'changements_remplaces_ou_retires', 'nouveaux_ecrans_remplaces'):
        P[cle] = partout(P[cle])
P['reduction'] = {
    'date': '19/12/2026',
    'regle': 'nouveau-piliqi.md l. 41 (décision de l’éditeur du 19/12/2026)',
    'avant': {k: {'pages': a[0], 'changements': a[1]} for k, a in avant_lots.items()},
    'apres': {k: {'pages': a[0], 'changements': a[1]} for k, a in apres_lots.items()},
    'retires_par_sorte': {s: ids for s, ids in SORTES.items()},
    'pourquoi': ACCORD,
    'pages_sorties': [p for _, p in sorties],
    'ajoute': {'Z332': [JOINDRE, PAGE_ACH92]},
    'renvois_mis_a_jour': [{'avant': a, 'apres': b} for a, b in RENVOIS],
    'lots_remplaces': {'W4': 'AB1 à AB4 (etude-abonnements/plan.json)', 'W5': 'AB1 à AB4 (etude-abonnements/plan.json)'},
}
json.dump(P, open(ICI + 'plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- questions.txt, données fixes proposées
qt = open(ICI + 'questions.avant-reduction.txt', encoding='utf-8').read()
qt = qt.replace('### QM140 · « Proposer depuis le stock bas » dans la formule Légère (N5.13)', '### QM140 · ' + q['titre'], 1)
ancien_a = ('- **a (décision de Claude, option recommandée)** : le lien « Proposer depuis le stock bas » n’est pas dans « Nouvelle '
            'commande », et aucune phrase ne le remplace. L’état N5.13-proposer-depuis-le-stock-bas-formule-legere est illustratif : '
            'il montre la nouvelle commande sans le lien (données fixes proposées W6). SAS Mobile Express reste dans la Complète (l. 188).')
assert qt.count(ancien_a) == 1
qt = qt.replace(ancien_a, '- **a (décision de Claude, option recommandée)** : ' + q['option_a'])
qt = qt.replace('Dans le plan : N5.13 (lot W2), état -formule-legere ; changements Z140, Z135, Z141, Z142, Z137.',
                'Dans le plan : N5.13 (lot W2), état -formule-legere ; changements %s (Z137, ligne « Données fixes », retirée le '
                '19/12/2026).' % ', '.join(q['changements']))
qt = qt.replace('Les quantités proposées depuis le stock bas ne sont que dans l’Étendue et la Complète (abonnements.md l. 33).',
                'Les quantités proposées depuis le stock bas ne sont que dans l’Étendue et la Complète (abonnements-formules.md l. 24 et '
                'l. 36).')
ancien_154 = ('Dans le plan : E5.6-joindre-la-facture (lot W1b) ; E5.6-fiche-achat-a-recevoir sans changement ; E5.5-facture-a-recevoir '
              'et F20b.2-E5.5-facture-a-recevoir-piece sans le champ « Échéance » (lot W1b) ; changements Z068.')
assert qt.count(ancien_154) == 1
qt = qt.replace(ancien_154, 'Dans le plan : E5.6-joindre-la-facture (lot W1b) ; E5.6-fiche-achat-a-recevoir sans changement pour cette question '
                '(elle reçoit Z332, sa date de validation, ajouté le 19/12/2026, hors de cette question) ; E5.5-facture-a-recevoir et '
                'F20b.2-E5.5-facture-a-recevoir-piece sans le champ « Échéance » (lot W1b) ; changements Z068.')
entete = 'Chaque option a est la décision de Claude, option recommandée : le plan l’applique tout de suite. Une question de droit se tranche par la règle écrite.'
assert qt.count(entete) == 1
qt = qt.replace(entete, entete + '\n\nRéduction du 19/12/2026 (plan.md, « Réduction du 19/12/2026 ») : seules QM140 (W2), QM149 (W1, W1b), QM153 et QM154 '
                '(W1b) ont encore des changements dans les lots W ; QM148 et QM152 n’en ont aucun. QM141 à QM146 et QM151 sont celles des '
                'lots W4 et W5, remplacés par le plan des abonnements (etude-abonnements/) ; QM147 et QM150 vont avec leurs pages aux lots K '
                '(repris_par_les_lots_K de plan.json). Les lignes « Dans le plan » de ces questions-là sont celles de l’étude du 15/12/2026.', 1)
open(ICI + 'questions.txt', 'w', encoding='utf-8').write(qt)

df = open(ICI + 'donnees-fixes-proposees.avant-reduction.md', encoding='utf-8').read()
ancien = ('  - **N5.13-proposer-depuis-le-stock-bas-formule-legere** : la nouvelle commande de Montreuil telle qu\'elle serait si SAS '
          'Mobile Express était dans la Légère. Le lien « Proposer depuis le stock bas » n\'y est pas, et aucune phrase ne le remplace '
          '(QM140, `abonnements.md` l. 33 et l. 48). L\'état ne change pas la formule de la société (l. 188).')
assert df.count(ancien) == 1
df = df.replace(ancien, '  - **N5.13-proposer-depuis-le-stock-bas-formule-legere** : la nouvelle commande de Montreuil telle qu\'elle serait si '
                        'SAS Mobile Express était dans la Simple ou l\'Essentielle. Le lien « Proposer depuis le stock bas » n\'y est pas, et '
                        'aucune phrase ne le remplace (QM140, `abonnements-formules.md` l. 24, l. 36 et l. 42). L\'état ne change pas la '
                        'formule de la société, la Complète (l. 188).')
open(ICI + 'donnees-fixes-proposees.md', 'w', encoding='utf-8').write(df)

# ---------------------------------------------------------------- plan.md
md = open(ICI + 'plan.avant-reduction.md', encoding='utf-8').read()
c21a = ('| C21 | QL et formules | QL3 (semaines à venir), QL4 (quantités proposées) et QL8 (fidélité) ne sont que dans l’Étendue et la '
        'Complète (l. 33). | par la règle et la l. 188 : SAS Mobile Express est dans la Complète, donc ses écrans QL valent. L’état '
        'Légère de N5.13 est illustratif (QM140). En descendant, N24.10-descendre dit ce qui se coupe (Stripe, l. 35) et ce qui reste '
        '(l. 32). |')
assert md.count(c21a) == 1
md = md.replace(c21a, '| C21 | QL et formules | QL3 (semaines à venir), QL4 (quantités proposées) et QL8 (fidélité) ne sont que dans '
                      'l’Étendue et la Complète (abonnements-formules.md l. 36, qui remplace abonnements.md l. 33). | par la règle et la '
                      'l. 188 : SAS Mobile Express est dans la Complète, donc ses écrans QL valent. L’état Simple ou Essentielle de N5.13 '
                      'est illustratif (QM140). N24.10-descendre (W4) est abandonnée : ce qui se coupe en baissant se lit dans AB1, '
                      'N24.10-changer-votre-formule-sous-la-complete. |')
q10a = md[md.index('- **QM140** · '):]
q10a = q10a[:q10a.index('\n')]
md = md.replace(q10a, '- **QM140** · %s : a (décision de Claude, option recommandée) : %s' % (q['titre'], q['option_a']))

FACON = {'claude': 'page de Claude, à sa place', 'part': 'page à part existante', 'part-a-creer': 'page à part à créer',
         'part-passe-c': 'page à part créée par la passe C', 'cabinet': 'écran de l’espace du cabinet', 'copie': 'copie',
         'nouveau': 'écran nouveau', 'galerie': 'galerie'}


def lot_md(k):
    out = ['### %s · %s' % (k, P['titres_des_lots'][k]), '']
    for x in P['lots'][k]:
        out.append('- **`%s`** · %s · %s · points %s · ids %s' % (x['page'], x['compte'], x['facon_texte'], ', '.join(x['points']),
                                                                ', '.join(x['ids'])))
        for c in x['changements']:
            out.append('  - ' + c['bande'])
    return '\n'.join(out) + '\n'


debut = md.index('## 7. Détail par lot')
fin = md.index('## 8. Données fixes proposées')
sept = ['## 7. Détail par lot', '',
        'Réécrit par scripts/reduire_plan_w.py le 19/12/2026, après la réduction : chaque page du lot, puis chacune de ses lignes de '
        'bande, telles qu’elles s’ajoutent à la fin de la bande (texte du changement, puis ses règles entre parenthèses). Détail '
        'd’avant : plan.avant-reduction.md.', '']
for k in GARDES:
    sept.append(lot_md(k))
sept.append('### W4 et W5 · remplacés par le plan des abonnements\n\nW4 et W5 sont remplacés par les lots AB1 à AB4 de '
            'etude-abonnements/plan.json ; leurs pages sont rangées dans plan.json sous « lots_remplaces_par_le_plan_des_abonnements ».\n')
md = md[:debut] + '\n'.join(sept) + '\n' + md[fin:]

lignes = ['| Lot | Titre | Pages avant | Pages après | Changements avant | Changements après |', '|---|---|---|---|---|---|']
for k in GARDES:
    lignes.append('| %s | %s | %d | %d | %d | %d |' % (k, P['titres_des_lots'][k], avant_lots[k][0], apres_lots[k][0], avant_lots[k][1],
                                                        apres_lots[k][1]))
lignes.append('| | **Total** | %d | %d | %d | %d |' % (sum(a[0] for a in avant_lots.values()), P['nombre_de_pages'],
                                                      sum(a[1] for a in avant_lots.values()), sum(a[1] for a in apres_lots.values())))
retires_txt = []
for s, ids in SORTES.items():
    retires_txt.append('- %s : %d changements (%s).' % (s, len(ids), ', '.join(ids)))
for i, why in ACCORD.items():
    retires_txt.append('  - %s : %s.' % (i, why))
red = ['## Réduction du 19/12/2026 (à lire d’abord)', '',
       'Décision de l’éditeur du 19/12/2026 (nouveau-piliqi.md l. 41) : le zéro erreur vaut pour le code, pas pour la maquette. Dans '
       'la maquette ne se corrige que ce qui changerait le code (une règle, une fonction, un droit, une mention, une façon de calculer) '
       'ou une erreur visible sur un seul écran ; les données d’exemple ne s’accordent plus d’une page à l’autre. Le plan garde les '
       'fonctions QL, les règles, les droits, les mentions, les calculs, les écrans nouveaux et les erreurs visibles sur un seul écran. '
       'Plan d’avant : plan.avant-reduction.json et plan.avant-reduction.md. Script : scripts/reduire_plan_w.py.', '',
       '- Base du dessin : commit 7464d804 (passe C). Lots dans l’ordre : W1, W1b, W2, W3, puis W6. W2 vient après W1 : ses écrans '
       'nouveaux N5.13, N5.14, N5.15 et N7.12 partent de pages de W1, prises après leurs changements de W1. AB4 attend W3 (« Écrire à '
       'l’éditeur », SP10). W6 ne partage plus aucune page avec les lots K (repris par eux le 19/12/2026) ni avec les lots AB.',
       '- W4 et W5 sont remplacés par les lots AB1 à AB4 (etude-abonnements/plan.json) ; ils sortent des lots.', '',
       '\n'.join(lignes), '', 'Retirés :', '\n'.join(retires_txt),
       '- Pages sorties du plan, faute de changement restant : %s.' % (', '.join(p for _, p in sorties) or 'aucune'), '',
       'Ajouté : Z332, « Validée le 24/11/2027 » → « Validée le 01/12/2027 » sur les deux fiches de ACH-MTR-2027-000092 (W1b : '
       'images-module-1d/images-module-05-E5.6-joindre-la-facture.html, déjà au lot, et '
       'images-module-1d/images-module-05-E5.6-fiche-achat-a-recevoir.html, ajoutée). La fiche montre sur le même écran « Date du bon '
       'de livraison 01/12/2027 » et « Validée le 24/11/2027 », alors qu’un achat « Facture à recevoir » se valide à la réception, sur '
       'le bon de livraison (achats-et-stock.md l. 28) : erreur visible sur un seul écran, qui reste (a-ajouter-au-plan-w.md).', '',
       'Renvois mis à jour dans les changements gardés : « abonnements.md l. 33 » → « abonnements-formules.md l. 36 » (la ligne qui la '
       'remplace) ; « nouveau-piliqi.md l. 35 (zéro erreur, données d’exemple comprises) » → « nouveau-piliqi.md l. 41 (erreur visible '
       'sur un seul écran) » : sur un écran nouveau, ce qui reste de la page de départ et ne lui appartient pas se retire. Chaque '
       'changement a sa ligne de bande (« bande » dans plan.json). Pages dont l’écran ne change pas (F26.20, ligne de bande seule) : '
       'images gardées.', '',
       'Portés de etude-abonnements/a-ajouter-ailleurs.md, partie 1 : QM140 (titre et option a : la Simple et l’Essentielle), la puce '
       'N5.13 des données fixes proposées W6 et C21 (partie 4).', '']
i1 = md.index('## 1. Synthèse')
md = md[:i1] + '\n'.join(red) + '\n' + md[i1:].replace('## 1. Synthèse', '## 1. Synthèse (étude du 15/12/2026, avant la réduction)', 1)
open(ICI + 'plan.md', 'w', encoding='utf-8').write(md)

print('lots gardés :', ', '.join('%s %d→%d pages, %d→%d changements' % (k, avant_lots[k][0], apres_lots[k][0], avant_lots[k][1],
                                                                     apres_lots[k][1]) for k in GARDES))
print('retirés :', {s[:40]: len(ids) for s, ids in SORTES.items()}, '; pages sorties :', len(sorties))
print('pages : %d ; changements distincts : %d' % (P['nombre_de_pages'], len(P['changements'])))
