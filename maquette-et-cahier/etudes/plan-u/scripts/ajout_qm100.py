"""QM100 (15/12/2026) : changements W273 à W277 du plan U, page par page, d'après le contrôle « établissements »
(controles/c-etablissements.py, résultat lu dans controles/essai-etab2.json) et le texte des pages (cache des vues).

Part de etude-u/plan.avant-W273.json (plan d'avant QM100) et réécrit etude-u/plan.json : on peut le relancer.
Chaque paire « a » → « b » n'est écrite que sur une page où « a » est à l'écran ; la ligne de bande demandée ne nomme que les
noms que la page montre. Les copies (façon « copie ») reçoivent le changement de leur source ; chaque page touchée reçoit le
point U17. Usage : python3 -I ajout_qm100.py
"""
import collections
import json
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
sys.path.insert(0, R + 'controles')
sys.argv = [sys.argv[0]]
import commun as c  # noqa: E402

P = json.load(open(R + 'etude-u/plan.avant-W273.json', encoding='utf-8'))
E = json.load(open(R + 'controles/essai-etab2.json', encoding='utf-8'))['erreurs']
pages_err = sorted({e['page'] for e in E})
lot_de = {x['page']: l for l, xs in P['lots'].items() for x in xs}
manq = [p for p in pages_err if p not in lot_de]
assert not manq, manq
V = c.vues(None, pages_err, quiet=True)
ecr = {p: c.ns(V[p]['ecran']) for p in pages_err}
ten = {p: ((V[p].get('tenant') or {}).get('nom') or '') for p in pages_err}

PAIRES_ME = [
    ('Mobile Express · Lyon LYO · Métropole', 'Mobile Express · Créteil · Soleil CRS · Métropole', 'L'),
    ('Mobile Express · Fort-de-France · Centre FDF · Martinique', 'Mobile Express · Saint-Denis · Centre SDE · La Réunion', 'F'),
    ('Mobile Express · Lyon est fermé', 'Mobile Express · Créteil · Soleil est fermé', 'L'),
    ('Mobile Express · Lyon 0 paiement', 'Mobile Express · Créteil · Soleil 0 paiement', 'L'),
    ('Territoire corrigé Fort-de-France · Centre', 'Territoire corrigé Saint-Denis · Centre', 'F'),
    ('L’établissement Fort-de-France · Centre est suspendu', 'L’établissement Saint-Denis · Centre est suspendu', 'F'),
]
REG_ME = 'donnees-fixes-des-images.md l. 174 (QM100), l. 26 et l. 170 ; m01.js l. 101 et l. 102'
REG_AM = ('donnees-fixes-des-images.md l. 174 (QM100) ; m01.js l. 93 ; abonnements.md l. 20 et l. 39 (un jour où la société est '
          'suspendue ne compte pas ; plus aucun jour après la résiliation) ; CLAUDE.md, « Produit »')


def bande(lettres):
    noms = []
    if 'L' in lettres:
        noms.append(('« Lyon »', '« Créteil · Soleil »'))
    if 'F' in lettres:
        noms.append(('« Fort-de-France · Centre »', '« Saint-Denis · Centre »'))
    if len(noms) == 1:
        return 'une ligne de bande nouvelle dit que %s, dans les lignes d’avant, se lit %s (QM100)' % noms[0]
    return ('une ligne de bande nouvelle dit que %s et %s, dans les lignes d’avant, se lisent %s et %s (QM100)'
            % (noms[0][0], noms[1][0], noms[0][1], noms[1][1]))


par_page = collections.defaultdict(list)  # page -> [(id, texte, règles)]
for p in pages_err:
    e = ecr[p]
    if 'ATELIER MOREL' in ten[p].upper():
        etat = 'résiliée le 30/11/2027' if ('resiliee' in p or 'reactiver' in p) else 'société suspendue'
        txt = ('Changé · le tableau « Ce mois-ci » d’Atelier Morel listait six établissements de SAS Mobile Express → la seule ligne '
               'de son établissement : « Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole » → « Atelier Morel · Grands Champs '
               'ATM · Métropole », avec « 0 jour · %s » ; les cinq autres lignes de SAS Mobile Express partent ; « Total HT prévu 245,00 € » → '
               '« Total HT prévu 0,00 € » ; « Total TTC prévu 278,57 € » → « Total TTC prévu 0,00 € », TVA 0,00 € ; une ligne de bande '
               'nouvelle dit que les établissements de SAS Mobile Express des lignes d’avant ne valent plus sur cette page (QM100)' % etat)
        assert 'Mobile Express · Montreuil · Croix-de-Chavaux MTR · Métropole' in e and 'Total HT prévu 245,00 €' in e and 'Total TTC prévu 278,57 €' in e, p
        par_page[p].append(('W275', txt, REG_AM))
        continue
    pr = [(a, b, k) for a, b, k in PAIRES_ME if a in e]
    assert pr, p
    if any(a.endswith('0 paiement') for a, b, k in pr):
        wid = 'W273'
    elif any(a.endswith('est fermé') for a, b, k in pr):
        wid = 'W276'
    elif any(a.startswith(('Territoire corrigé', 'L’établissement')) for a, b, k in pr):
        wid = 'W277'
    else:
        wid = 'W274'
    lettres = {k for a, b, k in pr}
    txt = ('Changé · ' + ' ; '.join('« %s » → « %s »' % (a, b) for a, b, k in pr)
           + ' ; ' + ' et '.join(x for x, k in (('LYO', 'L'), ('FDF', 'F')) if k in lettres)
           + (' sont des établissements' if len(lettres) == 2 else ' est un établissement') + ' de SAS Maison Ferrand ; ' + bande(lettres))
    par_page[p].append((wid, txt, REG_ME))

GEN = {
    'W273': ('Changé · sur N23.5, « Mobile Express · Lyon 0 paiement » → « Mobile Express · Créteil · Soleil 0 paiement » (compte Stripe propre « Coupé d’office ») ; une ligne de bande nouvelle dit que « Lyon » se lit « Créteil · Soleil »', REG_ME),
    'W274': ('Changé · pages de l’abonnement de SAS Mobile Express : « Mobile Express · Lyon LYO · Métropole » → « Mobile Express · Créteil · Soleil CRS · Métropole » ; « Mobile Express · Fort-de-France · Centre FDF · Martinique » → « Mobile Express · Saint-Denis · Centre SDE · La Réunion » (mêmes montants, TVA 8,5 %) ; seules les paires montrées par la page ; une ligne de bande nouvelle dit ce qui se lit autrement', REG_ME),
    'W275': ('Changé · pages de l’abonnement d’Atelier Morel (résiliée, suspendue, réactiver) : les six lignes de SAS Mobile Express → la seule ligne « Atelier Morel · Grands Champs ATM · Métropole », 0 jour, totaux 0,00 €', REG_AM),
    'W276': ('Changé · « Mobile Express · Lyon est fermé » → « Mobile Express · Créteil · Soleil est fermé » ; une ligne de bande nouvelle dit que « Lyon » se lit « Créteil · Soleil »', REG_ME),
    'W277': ('Changé · journal d’audit et e-mail de SAS Mobile Express : « Territoire corrigé Fort-de-France · Centre » → « Territoire corrigé Saint-Denis · Centre » ; « L’établissement Fort-de-France · Centre est suspendu » → « L’établissement Saint-Denis · Centre est suspendu » ; une ligne de bande nouvelle dit que « Fort-de-France · Centre » se lit « Saint-Denis · Centre »', REG_ME),
}
assert not any(w['id'] in GEN for w in P['changements'])
tout = {x['page']: x for xs in P['lots'].values() for x in xs}
compte = collections.Counter()


def donner(x, wid, txt, reg):
    x['ids'].append(wid)
    x['changements'].append({'texte': txt, 'regles': reg, 'erreurs': []})
    if 'U17' not in x['points']:
        x['points'].append('U17')
    compte[wid] += 1


for p, lst in par_page.items():
    for wid, txt, reg in lst:
        donner(tout[p], wid, txt, reg)
for pg, x in tout.items():
    if x['facon'] != 'copie':
        continue
    src = re.search(r'recopier depuis (\S+?\.html)', x['facon_texte']).group(1)
    for wid, txt, reg in par_page.get(src, []):
        assert lot_de[src] == lot_de[pg]
        donner(x, wid, txt, reg)
for wid in sorted(GEN):
    tx, rg = GEN[wid]
    P['changements'].append({'id': wid, 'point': 'U17', 'etiquette': 'Changé', 'texte': tx, 'regles': rg, 'pages': compte[wid], 'erreurs': []})
json.dump(P, open(R + 'etude-u/plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(dict(sorted(compte.items())), sum(compte.values()), 'pages ;', dict(collections.Counter(lot_de[p] for p in pages_err)))
