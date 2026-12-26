"""Table des recouvrements des lots d'écrans W27i, W28, W29 (recalé), carte, W30 lot 1 et W30 lot 2, page vivante
par page vivante, avec la vague où chaque page se redessine une seule fois (celle de sa dernière dépendance).

Lancer : python3 -I ecrans-vagues/outils/recouvrements.py
Lit (sans rien y écrire) : l'arbre du commit 9e5a6807 (ecrans-vagues/arbre-9e5a6807), w29-releve/menus.json,
w29-releve/releve-recale.tsv, lots/W27i.json, lots/W28a-d.json, W28/etude-ecrans.json, carte/releve-ecrans.json,
carte/consignes-ecrans.md, W30-cabinet-gratuit-commission/releve-ecrans.tsv, releve-ecrans.md,
releve-ecrans-cabinet.tsv et releve-ecrans-cabinet.md.
Écrit : ecrans-vagues/recouvrements.tsv, recouvrements.md, recouvrements-lignes.tsv (chaque ligne d'entrée et
où elle tombe), trous-du-releve-w30.md, ecrans-nouveaux.tsv.

Règle des pages vivantes : la page vivante d'un écran est sa copie du dossier images-module-1d, sinon celle de
images-module-1c, sinon l'original ; une autre variante se corrige aussi si son texte visible (sans la bande
d'annotation) est le même que celui de la page vivante, sinon elle est figée. Les copies depart-* ne se touchent
jamais.

Vagues (décision de Claude) : C si la page est de l'espace du cabinet ou vue par un membre du cabinet ou par
l'expert-comptable déclaré, ou touchée par W28 ou W30 lot 2 ; sinon B si la carte ou W30 lot 1 la touchent ;
sinon A.
"""
import csv
import collections
import json
import os
import re
import sys

TRAVAIL = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
LOTS = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/'
EV = TRAVAIL + 'ecrans-vagues/'
EC = EV + 'arbre-9e5a6807/maquette-et-cahier/en-cours/'
W30 = TRAVAIL + 'W30-cabinet-gratuit-commission/'
sys.path.insert(0, TRAVAIL + 'W27/archi')
from norm import visible  # noqa: E402

ORDRE_LOTS = ['W27i', 'W28', 'W29', 'carte', 'W30-lot1', 'W30-lot2']

# ---------------------------------------------------------------- arbre, variantes, texte visible
FICHIERS = set()
for racine, _, noms in os.walk(EC):
    for nom in noms:
        FICHIERS.add(os.path.relpath(os.path.join(racine, nom), EC))
DOSSIERS = sorted({f.split('/', 1)[0] for f in FICHIERS if '/' in f}, key=len, reverse=True)
COPIES = ('images-module-1c', 'images-module-1d')

_TEXTE = {}


def texte(chemin):
    if chemin not in _TEXTE:
        with open(EC + chemin, encoding='utf-8', errors='replace') as f:
            _TEXTE[chemin] = visible(f.read())
    return _TEXTE[chemin]


def normaliser(chemin):
    chemin = chemin.strip().strip('`')
    i = chemin.find('en-cours/')
    if i >= 0:
        chemin = chemin[i + len('en-cours/'):]
    return chemin


def original(chemin):
    """Chemin de l'original d'une page (pour une copie 1c ou 1d), ou la page elle-même."""
    d, b = chemin.split('/', 1) if '/' in chemin else ('', chemin)
    if d in COPIES:
        for dossier in DOSSIERS:
            if dossier in COPIES:
                continue
            if b.startswith(dossier + '-'):
                return dossier + '/' + b[len(dossier) + 1:]
    return chemin


def variantes(orig):
    d, b = orig.split('/', 1) if '/' in orig else ('', orig)
    out = []
    if orig in FICHIERS:
        out.append(orig)
    if d not in COPIES:
        for c in COPIES:
            p = c + '/' + d + '-' + b
            if p in FICHIERS:
                out.append(p)
    return out


def est_depart(chemin):
    return chemin.rsplit('/', 1)[-1].startswith('depart-')


_GROUPE = {}


def groupe(chemin):
    """(vivante, à corriger, figées) pour une page ; None si la page n'est pas dans l'arbre."""
    orig = original(chemin)
    if orig in _GROUPE:
        return _GROUPE[orig]
    v = [p for p in variantes(orig) if not est_depart(p)]
    if not v:
        _GROUPE[orig] = None
        return None
    vive = v[-1]
    corr, fig = [], []
    for p in v[:-1]:
        (corr if texte(p) == texte(vive) else fig).append(p)
    _GROUPE[orig] = (vive, sorted(corr), sorted(fig))
    return _GROUPE[orig]


# ---------------------------------------------------------------- qui regarde
with open(EV + 'w29-releve/menus.json', encoding='utf-8') as f:
    MENUS = {d['f']: d for d in json.load(f)}

ROLE_CABINET = re.compile(r'cabinet|expert-comptable|chef de mission|juriste', re.I)


def meta(chemin):
    return MENUS.get(chemin, {})


def vue_cabinet(chemin):
    """Raison pour laquelle la page est de l'espace du cabinet ou vue par lui, sinon ''."""
    m = meta(chemin)
    bctx = (m.get('bctx') or [''])[0] if m.get('bctx') else ''
    who = m.get('who') or ['', '']
    role = who[1] if len(who) > 1 else ''
    ten = ' '.join(m.get('ten') or [])
    if bctx in ('Espace du cabinet', 'Expert-comptable déclaré'):
        return 'contexte « %s »' % bctx
    if ROLE_CABINET.search(role.split('·')[0]):
        return 'vue par « %s »' % role
    if 'Cabinet Exemple' in role or 'CABINET' in ten:
        return 'panneau ou espace de Cabinet Exemple (%s)' % (role or ten)
    if not bctx and re.search(r'cabinet|expert-comptable', chemin, re.I):
        return 'page sans menu qui s\'adresse à un cabinet (%s)' % chemin.rsplit('/', 1)[-1]
    return ''


def menu_de(chemin):
    m = meta(chemin)
    bctx = (m.get('bctx') or [''])[0] if m.get('bctx') else ''
    return {
        'Établissement': 'menu de l\'établissement',
        'Administration de la société': 'menu de l\'espace de la société',
        'Espace du cabinet': 'menu de l\'espace du cabinet',
        'Expert-comptable déclaré': 'menu de l\'expert-comptable déclaré',
        'Espace de l\'éditeur': 'menu de l\'espace de l\'éditeur',
        'Espace de l\'éditeur · lecture seule': 'menu de l\'espace de l\'éditeur',
        'Espace client (proposé)': 'menu de l\'espace client',
    }.get(bctx, 'sans menu')


def propre(s):
    return re.sub(r'\s+', ' ', str(s or '')).strip()


# ---------------------------------------------------------------- lignes d'entrée
LIGNES = []  # dict(lot, sous_lot, chemin, changement, sorte, figees_du_lot)
NOUVEAUX = []  # dict(lot, id, ecran, depart, vague, raison)


def ajouter(lot, sous, chemin, changement, sorte, figees=None):
    LIGNES.append({'lot': lot, 'sous': sous, 'brut': chemin, 'chemin': normaliser(chemin),
                   'changement': propre(changement), 'sorte': sorte,
                   'figees_du_lot': [normaliser(x) for x in (figees or [])]})


# W27i
with open(LOTS + 'W27i.json', encoding='utf-8') as f:
    d = json.load(f)
for p in d.get('pages_a_corriger', []):
    ajouter('W27i', p['id'], p['chemin'], p.get('ce_qui_change'), 'corriger', p.get('figees'))
for p in d.get('exclus', []):
    ajouter('W27i', 'exclus', p['chemin'], p.get('raison'), 'figée par le lot')

# W28
dans_w28 = set()
for s in ('W28a', 'W28b', 'W28c', 'W28d'):
    with open(LOTS + s + '.json', encoding='utf-8') as f:
        d = json.load(f)
    for p in d.get('pages_a_corriger', []):
        ajouter('W28', p['id'], p['chemin'], p.get('ce_qui_change'), 'corriger', p.get('figees'))
        dans_w28.add(normaliser(p['chemin']))
    for p in d.get('pages_a_retirer', []):
        ajouter('W28', s + ' retrait', p['chemin'], p.get('raison'), 'retirer')
        dans_w28.add(normaliser(p['chemin']))
    att = d.get('en_attente') or {}
    for p in att.get('pages', []) if isinstance(att, dict) else []:
        chemin = p if isinstance(p, str) else p.get('chemin', '')
        ajouter('W28', s + ' en attente', chemin, att.get('raison'), 'attend l\'abonnement du cabinet')
        dans_w28.add(normaliser(chemin))
    for e in d.get('ecrans', []):
        NOUVEAUX.append({'lot': 'W28', 'id': e['id'], 'ecran': propre(e.get('ecran'))[:300],
                         'depart': propre(e.get('depart')), 'page': propre(e.get('page_nouvelle'))})
with open(TRAVAIL + 'W28/etude-ecrans.json', encoding='utf-8') as f:
    d = json.load(f)
for p in d.get('existants', []):
    c = normaliser(p['page'])
    if c not in dans_w28:
        ajouter('W28', 'étude hors lot', c, p.get('changement'), 'corriger (étude W28, hors des lots W28a-d)')

# W29 recalé
with open(EV + 'w29-releve/releve-recale.tsv', encoding='utf-8') as f:
    for r in list(csv.DictReader(f, delimiter='\t')):
        st = r['statut']
        sorte = {'à faire': 'corriger', 'à retirer': 'retirer', 'à faire avec W28 (cabinet)': 'corriger',
                 'hors vague (API refusée)': 'hors vague'}.get(st, 'depart' if st.startswith('exclu') else st)
        ajouter('W29', 'nature ' + r['nature'], r['chemin'], r['changement'], sorte)

# carte : page list from releve-ecrans.json, change text from consignes-ecrans.md
with open(TRAVAIL + 'carte/releve-ecrans.json', encoding='utf-8') as f:
    carte = json.load(f)
consigne = {}
section = ''
section_de = {}
with open(TRAVAIL + 'carte/consignes-ecrans.md', encoding='utf-8') as f:
    for ligne in f:
        if ligne.startswith('## '):
            section = ligne[3:].strip()
            continue
        m = re.match(r'- `([^`]+\.html)`\s*(?::\s*(.*))?$', ligne.rstrip('\n'))
        if m:
            c = normaliser(m.group(1))
            consigne.setdefault(c, []).append(propre(m.group(2) or ''))
            section_de.setdefault(c, section)
json_actions = {normaliser(e['chemin']): e for e in carte['ecrans']}
for c, e in json_actions.items():
    sec = section_de.get(c, '')
    txt = ' ; '.join(x for x in consigne.get(c, []) if x) or propre(e.get('changement'))
    if 'Paiement par lien' in txt and ('20 €' in txt or '20 € HT' in txt):
        txt += ' [prix de « Paiement par lien » dépassé par W30 lot 1 : la fonction passe dans le forfait]'
    # consignes-ecrans.md l'emporte sur l'action du relevé : une page « aucun changement » à qui les consignes
    # donnent un changement (N24.9 ×5, N25.18-statistiques-jour, N24.11-societe-invitee-par-son-cabinet) se corrige.
    if sec.startswith('Pages sans changement') or (e['action'] == 'aucun changement'
                                                    and not any(consigne.get(c, []))):
        ajouter('carte', 'aucun changement', c, txt, 'sans changement')
    elif sec.startswith('Pages qui attendent') or e['action'] == 'attend W28':
        ajouter('carte', 'attend W28', c, txt or 'attend la page de l\'abonnement du cabinet',
                'attend l\'abonnement du cabinet')
    else:
        ajouter('carte', sec.split(' · ')[0] if sec else 'relevé', c, txt, 'corriger')
for c in consigne:
    if c not in json_actions:
        sec = section_de.get(c, '')
        sorte = 'sans changement' if sec.startswith('Pages sans changement') else (
            'attend l\'abonnement du cabinet' if sec.startswith('Pages qui attendent') else 'corriger')
        ajouter('carte', (sec.split(' · ')[0] if sec else 'consignes') + ' (consignes seules)', c,
                ' ; '.join(x for x in consigne[c] if x), sorte)
for v in carte.get('autres_versions', []):
    for old in v.get('anciennes_versions_gardees_telles_quelles', []):
        ajouter('carte', 'ancienne version gardée', old, 'gardée telle quelle par la carte (version courante : %s)'
                % v.get('version_courante'), 'figée par le lot')
for e in carte.get('ecrans_nouveaux', []):
    NOUVEAUX.append({'lot': 'carte', 'id': e['id'], 'ecran': propre(e.get('nom')),
                     'depart': propre(e.get('depart')), 'page': propre(e.get('remplace'))})

# conditions du relevé de W30 lot 1 levées par W30-cabinet-gratuit-commission/decisions-de-claude.md (les huit
# points d'argent acceptés par l'éditeur le 24/12, Q1 à Q13, C12, « PO6 à PO15 : options a retenues »)
LEVEES_W30 = {
    '[conditionnel] liste « Factures de PILIQI »': (
        'corriger', 'condition levée : une facture des commissions à part, chaque mois (point 5 accepté) ; elle '
                    's\'ajoute à la liste'),
    '[conditionnel] au choix « Cabinet d’expertise comptable »': (
        'corriger', 'condition levée : le cabinet a PILIQI gratuit, sans condition (décision de l\'éditeur) ; '
                    'annoncer la gratuité sans condition et, au même endroit, la commission de 0,20 € HT par '
                    'paiement en ligne (C12)'),
    '[conditionnel] dire « PILIQI gratuit pour un cabinet »': (
        'corriger', 'condition levée : gratuité sans condition ; dire au même endroit la commission de 0,20 € HT '
                    'par paiement en ligne (C12)'),
    '[conditionnel] facture vue par l’éditeur': (
        'sans changement', 'condition levée : la facture des commissions vue par l\'éditeur est l\'écran nouveau '
                           'M19 ; cette page ne change pas'),
    '[conditionnel] avoir de PILIQI : doit aussi corriger une facture de commissions': (
        'sans changement', 'condition levée : la commission est gardée en cas de remboursement ou de contestation, '
                           'aucun avoir à faire (point 4 accepté) ; cette page ne change pas'),
}
# W30 lot 1
with open(W30 + 'releve-ecrans.tsv', encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        g = r['groupe']
        if g == 'c':
            ajouter('W30-lot1', 'groupe c', r['chemin'], r['changement'], 'remplacé par W30 lot 2')
        elif any(r['changement'].startswith(k) for k in LEVEES_W30):
            k = [k for k in LEVEES_W30 if r['changement'].startswith(k)][0]
            sorte_l, note_l = LEVEES_W30[k]
            if g == 'c' and sorte_l == 'corriger':
                sorte_l = 'remplacé par W30 lot 2'
            ajouter('W30-lot1', 'groupe ' + g, r['chemin'], r['changement'] + ' [' + note_l + ']', sorte_l)
        elif r['changement'].startswith('[conditionnel] fenêtre « Lien de paiement » en refus'):
            # decisions-de-claude.md de W30, Q1 : le coût ne s'annonce jamais dans la fenêtre du lien ni dans
            # l'envoi ; la condition tombe, la page ne change pas.
            ajouter('W30-lot1', 'groupe ' + g, r['chemin'], r['changement'] + ' [condition levée par W30 '
                    'decisions-de-claude.md Q1 : jamais de coût dans la fenêtre du lien ; sans changement]',
                    'sans changement')
        elif r['changement'].startswith('[conditionnel] page « Intégrations »'):
            ajouter('W30-lot1', 'groupe ' + g, r['chemin'], r['changement'] + ' [condition levée par W30 '
                    'decisions-de-claude.md Q1 : le coût s\'annonce sur la page « Intégrations » ; à faire]',
                    'corriger')
        else:
            sorte = 'corriger (conditionnel)' if r['changement'].startswith('[conditionnel]') else 'corriger'
            ajouter('W30-lot1', 'groupe ' + g, r['chemin'], r['changement'], sorte)
W30_CARTE_CHANGE = {}  # écrans nouveaux de la carte que W30 lot 1 change ou supprime (table de releve-ecrans.md)
with open(W30 + 'releve-ecrans.md', encoding='utf-8') as f:
    titre_m = ''
    for ligne in f:
        ligne = ligne.rstrip('\n')
        if ligne.startswith('### '):
            titre_m = ligne[4:].strip()
            continue
        if ligne.startswith('## '):
            titre_m = ''
            continue
        m = re.match(r'- (M\d+)\. (.*)$', ligne)
        if m:
            NOUVEAUX.append({'lot': 'W30-lot1', 'id': m.group(1), 'ecran': propre(m.group(2))[:300], 'depart': '',
                             'page': '', 'titre': titre_m})
        m = re.match(r'\| (C\d+[a-z]?)\b([^|]*)\| (.*) \|$', ligne)
        if m:
            change_w30 = propre(m.group(3))
            # « C13 premières étapes, C14 invitation du cabinet, C17 … » : une ligne pour plusieurs écrans
            for idc in re.findall(r'\b(C\d+[a-z]?)\b', m.group(1) + m.group(2)):
                W30_CARTE_CHANGE[idc] = change_w30

# W30 lot 2
with open(W30 + 'releve-ecrans-cabinet.tsv', encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        ch = r['changement']
        if ch.startswith('GARDER'):
            sorte = 'sans changement'
        elif ch.startswith('RETIRER'):
            sorte = 'retirer'
        else:
            sorte = 'corriger'
        ajouter('W30-lot2', 'groupe ' + r['groupe'], r['chemin'], ch, sorte)
with open(W30 + 'releve-ecrans-cabinet.md', encoding='utf-8') as f:
    dans = False
    n = 0
    for ligne in f:
        if ligne.startswith('## '):
            dans = ligne.startswith('## Écrans qui manquent')
            continue
        m = re.match(r'- \(([a-f])\) (.*)$', ligne.rstrip('\n'))
        if dans and m:
            n += 1
            NOUVEAUX.append({'lot': 'W30-lot2', 'id': 'cab-%s%d' % (m.group(1), n), 'ecran': propre(m.group(2))[:300],
                             'depart': '', 'page': ''})

# ---------------------------------------------------------------- répartition de chaque ligne
PAGES = collections.OrderedDict()  # vivante -> info
RETIREES = collections.defaultdict(list)
FIGEES_VISEES = []  # (vivante, lot, variante figée visée par une ligne du lot)
SORT = collections.Counter()
SORT_PAR_LOT = collections.defaultdict(collections.Counter)
lignes_sortie = []

LOT2_CHEMINS = {l['chemin'] for l in LIGNES if l['lot'] == 'W30-lot2'}
for L in LIGNES:
    if L['sorte'] == 'remplacé par W30 lot 2' and L['chemin'] not in LOT2_CHEMINS and L['chemin'] in FICHIERS:
        L['sorte'] = 'corriger (groupe c de W30 lot 1, absent du relevé de W30 lot 2)'
for L in LIGNES:
    c = L['chemin']
    lot = L['lot']
    ou = ''
    vive = ''
    if not c.endswith('.html'):
        ou = 'fichier, pas une page'
    elif L['sorte'] == 'depart' or est_depart(c):
        ou = 'depart (jamais touchée)'
    elif c not in FICHIERS:
        ou = 'introuvable dans l\'arbre 9e5a6807'
    elif L['sorte'] == 'retirer':
        ou = 'retirée'
        RETIREES[c].append(lot)
    elif L['sorte'] == 'sans changement':
        ou = 'sans changement'
    elif L['sorte'] == 'hors vague':
        ou = 'hors vague (API refusée)'
    elif L['sorte'] == 'remplacé par W30 lot 2':
        ou = 'remplacée par le relevé de W30 lot 2'
    else:
        g = groupe(c)
        if g is None:
            ou = 'introuvable dans l\'arbre 9e5a6807'
        else:
            vive, corr, fig = g
            if L['sorte'] == 'figée par le lot':
                ou = 'figée par le lot'
            elif c == vive:
                ou = 'page vivante'
            elif c in corr:
                ou = 'variante à corriger'
            else:
                ou = 'variante figée'
            if ou == 'variante figée':
                FIGEES_VISEES.append((vive, lot, c))
            elif ou != 'figée par le lot':
                info = PAGES.setdefault(vive, {'corr': corr, 'fig': fig, 'lots': collections.OrderedDict(),
                                               'notes': [], 'sortes': set()})
                txt = L['changement']
                info['lots'].setdefault(lot, [])
                if txt and txt not in info['lots'][lot]:
                    info['lots'][lot].append(txt)
                info['sortes'].add((lot, L['sorte'], L['sous']))
                lf = {x for x in L['figees_du_lot'] if not est_depart(x)}
                if lf and lf != set(fig):
                    info['notes'].append('%s : figées du lot %s, figées calculées %s'
                                         % (lot, sorted(lf), sorted(fig) or 'aucune'))
    SORT[ou] += 1
    SORT_PAR_LOT[lot][ou] += 1
    lignes_sortie.append([lot, L['sous'], c, ou, vive, L['sorte'], L['changement']])

# une ligne qui vise une variante figée ne change pas la page vivante : on dit si la page vivante a sa propre
# ligne du même lot (elle se corrige par elle) ou non (elle n'a pas besoin du changement, son texte diffère)
FIGEES_NOTES = []
for vive, lot, c in FIGEES_VISEES:
    if vive in PAGES and lot in PAGES[vive]['lots']:
        n = ('%s vise aussi la variante figée %s : elle ne se corrige pas ; la page vivante a sa propre ligne de %s'
             % (lot, c, lot))
        PAGES[vive]['notes'].append(n)
    else:
        n = ('%s vise la variante figée %s : elle ne se corrige pas ; la page vivante %s n\'a pas de ligne de %s, '
             'son texte diffère : elle n\'a pas besoin de ce changement' % (lot, c, vive, lot))
        if vive in PAGES:
            PAGES[vive]['notes'].append(n)
    FIGEES_NOTES.append((vive, n))

# une page qu'un lot retire ne se redessine pas : le retrait l'emporte (pages-retirees.tsv)
RETRAIT_L_EMPORTE = []
for c in list(RETIREES):
    g = groupe(c) if c in FICHIERS else None
    if g and g[0] in PAGES:
        info = PAGES.pop(g[0])
        RETRAIT_L_EMPORTE.append((g[0], RETIREES[c], c, sorted(info['lots'])))

# ---------------------------------------------------------------- menus et vagues
RE_MENU = re.compile(r'\bmenu\b|\bentrée\b', re.I)
RE_THEME_B = re.compile(r'Paiement par lien|[Cc]ommission|Stockage|place des documents|Go compris|place pleine|'
                        r'[Aa]bonnement|formule (?:Complète|Étendue|Simple|Essentielle)|0,20 € HT')


def menus_touches(vive, info):
    out = []
    for lot, txts in info['lots'].items():
        for t in txts:
            if lot == 'W29' and '« Caisse » ajouté en tête du groupe « Ventes »' in t:
                out.append('W29 : « Caisse » en tête de « Ventes » (%s)' % menu_de(vive))
            elif lot == 'W29' and re.search(r'« Caisse » ôté du menu|sans « Caisse »', t):
                out.append('W29 : « Caisse » ôtée (%s)' % menu_de(vive))
            elif RE_MENU.search(re.sub(r'\[aussi W29[^\]]*\]', ' ', t)):
                out.append('%s : %s' % (lot, menu_de(vive)))
    return sorted(set(out))


def vague(vive, info):
    lots = set(info['lots'])
    sortes = info['sortes']
    cab = vue_cabinet(vive)
    raisons = []
    if cab:
        raisons.append(cab)
    if 'W28' in lots:
        raisons.append('touchée par W28')
    if 'W30-lot2' in lots:
        raisons.append('touchée par W30 lot 2')
    if any(s[1] == 'attend l\'abonnement du cabinet' for s in sortes):
        raisons.append('attend la page de l\'abonnement du cabinet')
    if any(s[1].startswith('corriger (groupe c') for s in sortes):
        raisons.append('groupe c (cabinet) de W30 lot 1, absent du relevé de W30 lot 2')
    if raisons:
        return 'C', ' ; '.join(raisons)
    rb = []
    if 'carte' in lots:
        rb.append('touchée par la carte')
    if 'W30-lot1' in lots:
        rb.append('touchée par W30 lot 1')
    if rb:
        return 'B', ' ; '.join(rb)
    seuls = ', '.join(sorted(lots))
    return 'A', 'touchée seulement par %s, sans carte, abonnement, paiement par lien, commission, place des ' \
                'documents ni cabinet' % seuls


# pages de la vague A dont le texte nomme un thème de la vague B, relues une à une : sans lien avec la carte
VERIFIES = {
    'images-module-09/N9.4-importer-en-charge-type.html':
        '« Abonnements et logiciels » est un type de charge de la liste, pas l\'abonnement à PILIQI',
    'images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite.html':
        '« Abonnement, octobre 2027 » est une ligne de la facture d\'électricité reçue, pas l\'abonnement à PILIQI',
    'images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite-en-litige.html':
        '« Abonnement, novembre 2027 » est une ligne de la facture d\'électricité reçue, pas l\'abonnement à PILIQI',
    'site-public/SP3-facture-electronique.html':
        'entrée « Abonnements » de la navigation du site, que la carte ne change pas sur cette page',
}
TABLE = []
for vive, info in PAGES.items():
    v, raison = vague(vive, info)
    mt = menus_touches(vive, info)
    lots = [l for l in ORDRE_LOTS if l in info['lots']]
    chang = ' || '.join('%s : %s' % (l, ' | '.join(info['lots'][l]) or '(sans texte)') for l in lots)
    a_verifier = ''
    if v == 'A':
        t = texte(vive)
        nav = meta(vive).get('nav') or []
        for e in nav:
            t = t.replace(' ' + e + ' ', ' ')
        hits = sorted({m.group(0) for m in RE_THEME_B.finditer(t)})
        if hits and vive in VERIFIES:
            a_verifier = 'vérifié, reste en A : ' + VERIFIES[vive]
        elif hits:
            a_verifier = 'thème de la vague B dans le texte (à vérifier) : ' + ', '.join(hits)
    notes = list(dict.fromkeys(info['notes']))
    if a_verifier:
        notes.append(a_verifier)
    who = meta(vive).get('who') or ['', '']
    TABLE.append({'vive': vive, 'corr': info['corr'], 'fig': info['fig'], 'lots': lots, 'chang': chang,
                  'menus': mt, 'vague': v, 'raison': raison, 'notes': notes,
                  'compte': who[1] if len(who) > 1 else ''})

ordre_v = {'A': 0, 'B': 1, 'C': 2}
TABLE.sort(key=lambda r: (ordre_v[r['vague']], r['vive']))
with open(EV + 'recouvrements.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['page_vivante', 'variantes_a_corriger', 'variantes_figees', 'lots', 'changement_de_chaque_lot',
                'menus_touches', 'vague', 'raison', 'compte_qui_regarde', 'notes'])
    for r in TABLE:
        w.writerow([r['vive'], ' ; '.join(r['corr']), ' ; '.join(r['fig']), ', '.join(r['lots']), r['chang'],
                    ' ; '.join(r['menus']), r['vague'], r['raison'], r['compte'], ' ; '.join(r['notes'])])
with open(EV + 'recouvrements-lignes.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['lot', 'sous_lot', 'chemin', 'ou_elle_tombe', 'page_vivante', 'sorte', 'changement'])
    w.writerows(lignes_sortie)

# écrans qui manquent de W30 lot 1 que ses décisions (decisions-de-claude.md) rendent sans objet ou changent
M_SANS_OBJET = {
    'M3': 'la commission est retenue par Stripe et la facture du mois est déjà réglée : ni impayé ni relance '
          '(point 1 accepté)',
    'M5': 'le coût ne s\'annonce jamais dans la fenêtre du lien ni dans l\'envoi (Q1)',
    'M6': 'la commission est gardée en cas de remboursement ou de contestation, aucun avoir (point 4 accepté)',
    'M8': 'le cabinet a PILIQI gratuit sans condition : pas d\'état « gratuité pas encore acquise »',
    'M9': 'gratuité sans condition : rien à acquérir ni à confirmer',
    'M10': 'gratuité sans condition : elle ne se perd pas',
    'M15': 'un client hors de PILIQI n\'a rien dans PILIQI (décision du 23/12, option A ; PO4 tranché par W29)',
}
M_AJUSTES = {
    'M11': 'sans condition : ligne d\'abonnement sans prix ni moyen de paiement, commissions, « Quitter PILIQI » '
           'au lieu de « Résilier » (K5)',
    'M16': 'sans l\'état « rendue » (la commission est gardée, point 4 accepté)',
    'M19': 'sans avoir pour un remboursement ou une contestation (point 4 accepté)',
    'M20': 'possible : la commission suit le prix gardé douze mois et le préavis de trois mois (point 6 accepté)',
}
# nouveaux écrans et leur vague
for e in NOUVEAUX:
    if e['lot'] in ('W28', 'W30-lot2'):
        e['vague'], e['raison'] = 'C', 'écran nouveau de %s (cabinet)' % e['lot']
    elif e['lot'] == 'W30-lot1' and e.get('titre', '').startswith('Cabinet'):
        # groupe c de W30 lot 1 : le relevé du cabinet (W30 lot 2) le reprend ; dessiné avec la vague C
        e['vague'], e['raison'] = 'C', 'écran nouveau du groupe « %s » de W30 lot 1, repris avec W30 lot 2' % e['titre']
    elif e['lot'] == 'W30-lot1' and e.get('titre', '').startswith('Espace de l'):
        e['vague'], e['raison'] = 'B', 'écran nouveau de l\'espace de l\'éditeur (W30 lot 1, groupe « %s »)' % e['titre']
    else:
        dep = normaliser(e['depart']) if e['depart'].endswith('.html') else ''
        cab = vue_cabinet(dep) if dep in MENUS else ''
        if not cab and re.search(r'Dossier d.un client|espace du cabinet|vue du cabinet', e['ecran'] + ' ' + e['depart']):
            cab = 'écran du dossier d\'un client, vu par le cabinet'
        if cab:
            e['vague'], e['raison'] = 'C', cab
        else:
            e['vague'], e['raison'] = 'B', 'écran nouveau de %s' % e['lot'] + (
                ' (groupe « %s »)' % e['titre'] if e.get('titre') else '')
    e['w30'] = ''
    e['dessin'] = 'à dessiner'
    if e['lot'] == 'W30-lot1' and e['id'] in M_SANS_OBJET:
        e['dessin'] = 'ne se dessine pas : ' + M_SANS_OBJET[e['id']]
    elif e['lot'] == 'W30-lot1' and e['id'] in M_AJUSTES:
        e['dessin'] = 'à dessiner, ' + M_AJUSTES[e['id']]
    if e['lot'] == 'carte' and e['id'] in W30_CARTE_CHANGE:
        ch = W30_CARTE_CHANGE[e['id']]
        if ch.startswith('à supprimer'):
            e['w30'] = 'à supprimer par W30 lot 1 (ne se dessine pas)'
            e['dessin'] = 'ne se dessine pas : W30 lot 1 le supprime (« Paiement par lien » est au forfait)'
        else:
            e['w30'] = 'contenu changé par W30 lot 1 : ' + ch
with open(EV + 'ecrans-nouveaux.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['lot', 'id', 'ecran', 'depart', 'page_nouvelle_ou_remplacee', 'vague', 'raison', 'w30_lot1',
                'dessin'])
    for e in NOUVEAUX:
        w.writerow([e['lot'], e['id'], e['ecran'], e['depart'], e['page'], e['vague'], e['raison'], e['w30'],
                    e['dessin']])

# ---------------------------------------------------------------- comptes et rapport
par_lot = collections.Counter()
par_lot_vague = collections.defaultdict(collections.Counter)
for r in TABLE:
    for l in r['lots']:
        par_lot[l] += 1
        par_lot_vague[l][r['vague']] += 1
par_vague = collections.Counter(r['vague'] for r in TABLE)
multi = [r for r in TABLE if len(r['lots']) > 1]
combi = collections.Counter(', '.join(r['lots']) for r in multi)
conflits_menu = [r for r in TABLE if any(m.startswith('W29 : « Caisse » en tête') for m in r['menus'])
                 and any(m.startswith(('carte', 'W30-lot1')) for m in r['menus'])]
w29_et_b = [r for r in TABLE if 'W29' in r['lots'] and ('carte' in r['lots'] or 'W30-lot1' in r['lots'])]
avertir = [r for r in TABLE if any(n.startswith('thème de la vague B') for n in r['notes'])]
fig_lot = [r for r in TABLE if any(': figées du lot' in n for n in r['notes'])]
groupe_c = {normaliser(l['chemin']) for l in LIGNES if l['lot'] == 'W30-lot1' and l['sorte'] == 'remplacé par W30 lot 2'}
dans_lot2 = {normaliser(l['chemin']) for l in LIGNES if l['lot'] == 'W30-lot2'}
c_hors_lot2 = sorted(c for c in groupe_c if c not in dans_lot2)
nv = collections.Counter((e['lot'], e['vague']) for e in NOUVEAUX if e['dessin'].startswith('à dessiner'))
nv_vides = [e for e in NOUVEAUX if not e['dessin'].startswith('à dessiner')]
with open(EV + 'recouvrements.md', 'w', encoding='utf-8') as f:
    f.write('# Recouvrements des lots d\'écrans et vagues de dessin\n\n')
    f.write('Script : `ecrans-vagues/outils/recouvrements.py` (python3 -I). Arbre lu : commit 9e5a6807 de la '
            'maquette (`ecrans-vagues/arbre-9e5a6807`). Règles lues : commit 84734c3d.\n\n')
    f.write('## Règle appliquée\n\n')
    f.write('- Page vivante : la copie de images-module-1d, sinon celle de images-module-1c, sinon l\'original. Une '
            'autre variante se corrige aussi si son texte visible, sans la bande d\'annotation, est celui de la '
            'page vivante ; sinon elle est figée. Les copies depart-* ne se touchent jamais.\n')
    f.write('- Chaque page se redessine une seule fois, dans la vague de sa dernière dépendance (décision de '
            'Claude) :\n')
    f.write('  - C : page de l\'espace du cabinet, ou vue par un membre du cabinet ou par l\'expert-comptable '
            'déclaré (contexte du menu, compte qui regarde, panneau de Cabinet Exemple), ou touchée par W28 ou '
            'W30 lot 2, ou qui attend la page de l\'abonnement du cabinet ; après le commit des règles de W30 '
            'lot 2.\n')
    f.write('  - B : sinon, page touchée par la carte ou par W30 lot 1 (abonnement, « Paiement par lien », '
            'commission, « Stockage » et place des documents) ; après le commit des règles de W30 lot 1.\n')
    f.write('  - A : sinon (W27i et W29 seuls) ; maintenant.\n')
    f.write('- Lignes sans changement (carte « aucun changement », « GARDER » de W30 lot 2), retraits, copies '
            'depart-*, page de l\'API refusée et groupe c de W30 lot 1 (remplacé par le relevé du cabinet) ne '
            'font pas de ligne dans la table.\n')
    f.write('- Le détecteur de thèmes de la vague B (« Paiement par lien », commission, « Stockage », place, '
            'abonnement, formule, 0,20 € HT) ne range rien : il marque seulement « à vérifier » les pages de la '
            'vague A dont le texte, menu ôté, en parle.\n\n')
    f.write('## Comptes\n\n')
    f.write('- Pages vivantes à redessiner : %d (A %d, B %d, C %d).\n' % (
        len(TABLE), par_vague['A'], par_vague['B'], par_vague['C']))
    f.write('- Variantes à corriger avec leur page vivante : %d ; variantes figées : %d.\n' % (
        sum(len(r['corr']) for r in TABLE), sum(len(r['fig']) for r in TABLE)))
    f.write('- Pages vivantes dans plusieurs lots : %d.\n\n' % len(multi))
    f.write('| Lot | Pages vivantes | A | B | C |\n|---|---|---|---|---|\n')
    for l in ORDRE_LOTS:
        f.write('| %s | %d | %d | %d | %d |\n' % (l, par_lot[l], par_lot_vague[l]['A'], par_lot_vague[l]['B'],
                                                  par_lot_vague[l]['C']))
    f.write('\n## Où tombe chaque ligne d\'entrée (contrôle de conservation)\n\n')
    f.write('Chaque ligne d\'un lot tombe dans une seule case ; détail : `recouvrements-lignes.tsv`.\n\n')
    cases = sorted(SORT)
    f.write('| Lot | Lignes | ' + ' | '.join(cases) + ' |\n|' + '---|' * (len(cases) + 2) + '\n')
    for l in ORDRE_LOTS:
        tot = sum(SORT_PAR_LOT[l].values())
        f.write('| %s | %d | ' % (l, tot) + ' | '.join(str(SORT_PAR_LOT[l][c]) for c in cases) + ' |\n')
    f.write('\nLignes de l\'étude W28 hors des lots W28a à W28d (`W28/etude-ecrans.json`, « existants » que les '
            'lots ne reprennent pas), gardées dans W28 et marquées « étude hors lot » :\n\n')
    for l in lignes_sortie:
        if l[0] == 'W28' and l[1] == 'étude hors lot':
            f.write('- `%s` : %s\n' % (l[2], l[3]))
    f.write('\n## Pages dans plusieurs lots\n\n')
    for k, v in combi.most_common():
        f.write('- %s : %d\n' % (k, v))
    f.write('\n')
    for r in multi:
        f.write('- `%s` : %s → vague %s\n' % (r['vive'], ', '.join(r['lots']), r['vague']))
    f.write('\n## Menus : W29 et la carte ou W30 lot 1\n\n')
    f.write('W29 met « Caisse » en tête de « Ventes » du menu du propriétaire ; la carte et W30 lot 1 changent '
            'les entrées liées aux fonctions (« Paiement en ligne » avec « Paiement par lien », « Charges », '
            '« Cabinet comptable »). Une page où les deux changent son menu se redessine une fois, en vague B '
            '(ou C si le cabinet la voit).\n\n')
    f.write('- Pages où W29 et la carte ou W30 lot 1 touchent la même page : %d.\n' % len(w29_et_b))
    for r in w29_et_b:
        f.write('  - `%s` (%s) : vague %s ; menus : %s\n' % (r['vive'], ', '.join(r['lots']), r['vague'],
                                                           ' ; '.join(r['menus']) or 'aucun'))
    f.write('- Dont pages où les deux changent le menu : %d.\n' % len(conflits_menu))
    for r in conflits_menu:
        f.write('  - `%s` : %s\n' % (r['vive'], ' ; '.join(r['menus'])))
    f.write('\n## Écrans nouveaux par lot et leur vague\n\n')
    f.write('Écrans à dessiner : %d.\n\n' % sum(nv.values()))
    for (l, v), k in sorted(nv.items()):
        f.write('- %s, vague %s : %d\n' % (l, v, k))
    f.write('\nÉcrans nouveaux qui ne se dessinent pas : %d.\n\n' % len(nv_vides))
    for e in nv_vides:
        f.write('- %s %s (%s) : %s\n' % (e['lot'], e['id'], e['ecran'][:70], e['dessin'][len('ne se dessine pas : '):]))
    ajustes = [e for e in NOUVEAUX if e['dessin'].startswith('à dessiner, ')]
    f.write('\nÉcrans nouveaux de W30 lot 1 dont ses décisions changent le contenu : %d.\n\n' % len(ajustes))
    for e in ajustes:
        f.write('- %s : %s\n' % (e['id'], e['dessin'][len('à dessiner, '):]))
    w30c = [e for e in NOUVEAUX if e.get('w30')]
    f.write('\nÉcrans nouveaux de la carte que W30 lot 1 change (table « Écrans nouveaux de la carte » de son '
            'relevé, colonne `w30_lot1`) : %d.\n\n' % len(w30c))
    for e in w30c:
        f.write('- %s (%s) : %s\n' % (e['id'], e['ecran'][:80], e['w30']))
    f.write('\nDétail : `ecrans-nouveaux.tsv`.\n\n')
    f.write('## À vérifier\n\n')
    verifiees = [r for r in TABLE if any(n.startswith('vérifié, reste en A') for n in r['notes'])]
    f.write('- Pages de la vague A dont le texte nomme un thème de la vague B, relues une à une et laissées en A : '
            '%d.\n' % len(verifiees))
    for r in verifiees:
        f.write('  - `%s` : %s\n' % (r['vive'], [n for n in r['notes'] if n.startswith('vérifié')][0][len(
            'vérifié, reste en A : '):]))
    f.write('- Pages de la vague A dont le texte parle d\'un thème de la vague B, encore à vérifier : %d.\n'
            % len(avertir))
    for r in avertir:
        f.write('  - `%s` : %s\n' % (r['vive'], [n for n in r['notes'] if n.startswith('thème')][0]))
    f.write('- Pages dont les figées d\'un lot diffèrent des figées calculées sur 9e5a6807 : %d.\n' % len(fig_lot))
    for r in fig_lot:
        f.write('  - `%s` : %s\n' % (r['vive'], ' ; '.join(n for n in r['notes'] if ': figées du lot' in n)))
    f.write('- Lignes qui visent une variante figée (texte différent de la page vivante) : %d.\n' % len(FIGEES_NOTES))
    for vive, n in FIGEES_NOTES:
        f.write('  - %s\n' % n)
    f.write('- Pages vivantes qu\'un lot change et qu\'un autre retire (le retrait l\'emporte, hors de la table, '
            'voir `pages-retirees.tsv`) : %d.\n' % len(RETRAIT_L_EMPORTE))
    for vive, par, c, lots in RETRAIT_L_EMPORTE:
        f.write('  - `%s` : retirée par %s (%s) ; changée par %s\n' % (vive, ', '.join(par), c, ', '.join(lots)))
    f.write('- Pages du groupe c de W30 lot 1 absentes du relevé de W30 lot 2 : %d.\n' % len(c_hors_lot2))
    for c in c_hors_lot2:
        f.write('  - `%s`\n' % c)
    intro = [l for l in lignes_sortie if l[3] == 'introuvable dans l\'arbre 9e5a6807']
    f.write('- Lignes introuvables dans l\'arbre 9e5a6807 (pages d\'étude hors de la maquette) : %d.\n' % len(intro))
    for l in intro:
        f.write('  - %s %s `%s`\n' % (l[0], l[1], l[2]))
print('pages', len(TABLE), dict(par_vague), 'multi', len(multi), 'lots', dict(par_lot))
for l in ORDRE_LOTS:
    print(l, sum(SORT_PAR_LOT[l].values()), dict(SORT_PAR_LOT[l]))
print('nouveaux', dict(nv), 'ne se dessinent pas', len(nv_vides))
