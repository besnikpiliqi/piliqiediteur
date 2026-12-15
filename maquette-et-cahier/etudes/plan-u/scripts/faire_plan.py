"""Plan U : chaque erreur du lancement U0 et chaque point laissé par le plan T reçoit son issue ; ce script écrit
etude-u/plan.json et etude-u/erreurs-U0.json, et vérifie que le texte d'avant « → » de chaque changement est à l'écran.

Usage : python3 -I faire_plan.py
Entrées : controles/resultats/2026-12-14-U0/<sorte>.json, controles/pages-suivies.json, la maquette (dossier de travail).
Issues : « changement » (dans plan.json), « question » (QM95 à QM98, plan.md) ; les erreurs d'une question restent listées
dans plan.json sous « questions » avec leur identifiant.
"""
import collections
import hashlib
import html
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
RES = R + 'controles/resultats/2026-12-14-U0/'
SORTES = ['documents', 'personnes', 'dossiers', 'compteurs', 'calculs', 'ordre', 'etats', 'identifiants', 'dates']
ABR = {'documents': 'DOC', 'personnes': 'PER', 'dossiers': 'DOS', 'compteurs': 'CPT', 'calculs': 'CAL', 'ordre': 'ORD', 'etats': 'ETA',
       'identifiants': 'IDE', 'dates': 'DAT'}
MU_DOSSIERS = {'images-module-1', 'images-module-2', 'images-module-2b', 'images-module-2c', 'images-module-2d', 'images-remises-p1-p2'}
DF = 'donnees-fixes-des-images.md'
POINTS = collections.OrderedDict([
    ('U01', 'Lettres de l’avatar du sélecteur (données fixes l. 156, QM92)'),
    ('U02', 'Couleur des pastilles d’état (tableau des états, données fixes l. 160, QM94)'),
    ('U03', 'Mots d’état écrits sans pastille (ecrans.md l. 65, tableau des états)'),
    ('U04', 'Note de frais « À valider » (données fixes l. 160)'),
    ('U05', 'SIRET, SIREN et n° de TVA du registre'),
    ('U06', 'SIREN fictifs à clé juste, graphies et écriture du sélecteur'),
    ('U07', 'Chantiers de Rennes en 2027 (données fixes l. 157 et l. 158, QM93)'),
    ('U08', 'Documents : numéros, dates, montants et clients (données fixes l. 124, l. 153, l. 154, l. 167)'),
    ('U09', 'Faits datés après le jour des images (données fixes l. 163 à l. 165)'),
    ('U10', 'Compteurs des listes'),
    ('U11', 'Ordre des listes'),
    ('U12', 'Rôles des personnes'),
    ('U13', 'Paie et honoraires des dossiers (données fixes l. 81, l. 137, l. 139, l. 168)'),
    ('U14', 'Transferts entre établissements retirés (achats-et-stock.md l. 119)'),
    ('U15', 'Points laissés par le plan T'),
    ('U16', 'API, jetons et webhooks retirés (api-et-webhooks.md l. 21, décision de l’éditeur du 15/12/2026)'),
    ('U17', 'Paiement en ligne avec Stripe, carte seule, compte de la société (integrations-et-paiement-en-ligne.md l. 17 à l. 22, QP1 à QP3)'),
])


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u202f', ' ').replace('\u00a0', ' ')).strip()


def ecran_txt(rel):
    """Texte de l'écran : page sans sa bande, sans scripts, styles ni icônes ; les choix des listes déroulantes compris."""
    t = open(EC + rel, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ns(html.unescape(t))


def bande_txt(rel):
    t = open(EC + rel, encoding='utf-8', errors='replace').read()
    m = re.search(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>(.*?)</aside>', t, flags=re.S)
    return ns(html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1)))) if m else ''


# ------------------------------------------------------------------ erreurs et identifiants
def id_erreur(sorte, e):
    h = hashlib.sha1('|'.join([e['page'], e.get('genre', ''), e.get('ecran', ''), e.get('attendu', '')]).encode()).hexdigest()
    return '%s-%s' % (ABR[sorte], h[:6])


ERR = collections.OrderedDict()
for s in SORTES:
    j = json.load(open(RES + s + '.json', encoding='utf-8'))
    for e in j['erreurs']:
        i = id_erreur(s, e)
        k = i
        n = 2
        while k in ERR:
            k = '%s-%d' % (i, n)
            n += 1
        ERR[k] = dict(e, sorte=s, id=k)
PS = json.load(open(R + 'etude-u/pages-suivies-U0.json', encoding='utf-8'))  # copie du lancement U0 (une porte réécrit controles/pages-suivies.json)
SUIV = {x['page']: x for x in PS['suivies']}
ECART = {x['page']: x for x in PS['ecartees']}
COPIES = {g['source']: g['copies'] for g in PS['groupes_de_copies']}
REG = json.load(open(R + 'controles/registre.json', encoding='utf-8'))
TABLE = REG['etats']['mots']


def table(mot):
    return TABLE.get(mot) or TABLE.get(mot[:1].upper() + mot[1:]) or next((v for k, v in TABLE.items() if k.lower() == mot.lower()), None)


CLASSE = {'vert': 'verte (`fi-badge success`, ou la classe verte de la page)', 'orange': 'orange (`fi-badge warning`, ou la classe orange de la page)',
          'rouge': 'rouge (`fi-badge danger`, ou la classe rouge de la page)', 'bleu': 'bleue (`fi-badge info`, ou la classe bleue de la page)',
          'neutre': 'grise (`fi-badge gray`, ou la classe neutre de la page)'}
SRC_TAB = 'ecrans.md l. 65 ; etude-u/etats-et-couleurs.md (QM94) ; donnees-fixes-des-images.md l. 160'


# ------------------------------------------------------------------ cible de chaque page
def est_mu(rel):
    d, b = rel.split('/', 1)
    return (re.match(r'E\d', b) is not None or d in MU_DOSSIERS) and (SUIV.get(rel) or {}).get('espace') != 'Espace du cabinet'


def cible(rel):
    """(page du plan, façon, texte de la façon, page d'origine) d'une page suivie qui change."""
    d, b = rel.split('/', 1)
    sp = (SUIV.get(rel) or {}).get('espace')
    if d == 'images-module-1d':
        return rel, 'part', 'page à part existante de 1d : corriger à sa place ; la page d’origine ne change pas ; quatre images recapturées', None
    if d == 'images-module-1c':
        return rel, 'claude', 'page de 1c (corrigée par Claude) : corriger à sa place, quatre images recapturées', None
    if est_mu(rel):
        pa = 'images-module-1d/%s-%s' % (d, b)
        if os.path.exists(EC + pa):
            return pa, 'part', 'page à part existante de 1d : corriger à sa place ; la page d’origine ne change pas ; quatre images recapturées', None
        return pa, 'part', ('page à part à créer dans 1d depuis %s (écran de la maquette unique gardé tel quel, nouveau-piliqi.md « Zéro erreur ») : '
                            'la recopier, première ligne de bande « Correction proposée », puis les lignes de sa bande telles quelles, puis les '
                            'nouvelles ; la page d’origine ne change pas ; quatre images' % rel), rel
    if sp == 'Espace du cabinet':
        return rel, 'cabinet', 'à sa place (écran de l’espace du cabinet, modernisé à sa place), quatre images recapturées', None
    return rel, 'claude', 'à sa place (page de Claude), quatre images recapturées', None


# ------------------------------------------------------------------ changements
CH = collections.defaultdict(list)    # page du plan → [ {point, etiquette, texte, regles, erreurs} ]
QUESTIONS = collections.defaultdict(list)  # QM → [id d'erreur]
CONFORMES = []
ORIGINE = {}
FACON = {}


def ajoute(rel, point, etiquette, texte, regles, erreurs):
    pg, fa, ft, orig = cible(rel)
    FACON[pg] = (fa, ft)
    if orig:
        ORIGINE[pg] = orig
    for x in CH[pg]:
        if x['texte'] == '%s · %s' % (etiquette, texte):
            for i in erreurs:
                if i not in x['erreurs']:
                    x['erreurs'].append(i)
            return
    CH[pg].append({'point': point, 'etiquette': etiquette, 'texte': '%s · %s' % (etiquette, texte), 'regles': regles, 'erreurs': list(erreurs)})


def q(cle, texte):
    return '« %s »' % ns(texte)


par_page = collections.defaultdict(lambda: collections.defaultdict(list))
for i, e in ERR.items():
    par_page[e['page']][(e['sorte'], e['genre'])].append(e)

# ---- U01 avatars
for i, e in ERR.items():
    if e['sorte'] == 'identifiants' and e['genre'] == 'sélecteur avatar':
        m = re.match(r'sélecteur : (.+) / avatar (\S+)', e['ecran'])
        a = re.search(r'avatar « (\S+) »', e['attendu'])
        ajoute(e['page'], 'U01', 'Changé', 'avatar du sélecteur « %s » → « %s » (%s : %s)' % (m.group(2), a.group(1), m.group(1), e['attendu'].split('(', 1)[1].rstrip(')')),
               'donnees-fixes-des-images.md l. 156 (QM92)', [i])

# ---- U05 et U06 identifiants
IDENT = {
    'SIRET 005 569 900 67341': ('U05', 'SIRET 005 569 900 00029', 'SIRET de Montreuil · Croix-de-Chavaux (MTR)'),
    'SIREN 009 900 028': ('U05', 'SIREN 001 122 332', 'SIREN de SAS Atelier Morel, dossier 0427'),
    '000 996 538': ('U05', '009 900 119', 'SIREN de Cabinet Exemple'),
    'SIREN 527 340 910': ('U06', 'SIREN 005 273 412', 'SIREN fictif de Garage Lemoine (donnees-fixes-des-images.md l. 167)'),
    'SIREN 402 118 530': ('U06', 'SIREN 004 021 192', 'SIREN fictif d’Atelier du Port (donnees-fixes-des-images.md l. 167)'),
    'Fort-de-France Martinique': ('U06', 'Fort-de-France · Martinique', 'nom de l’établissement FDF de SAS Maison Ferrand (m01.js l. 102)'),
    'SIREN 009900119': ('U06', 'SIREN 009 900 119', 'écriture du sélecteur, comme sur toutes les autres pages'),
}
FOURN_CAB = {
    'FR67002898831': ('00289883118175', 'FR67002898831'),
    'FR87008085557': ('00808555768411', 'FR87008085557'),
}
for i, e in ERR.items():
    if e['sorte'] != 'identifiants' or e['genre'] == 'sélecteur avatar':
        continue
    if e['genre'] == 'TVA du registre':
        siret, tva = FOURN_CAB[e['numero']]
        ajoute(e['page'], 'U05', 'Changé', 'fournisseur Cabinet Exemple : « %s » → « 00990011900018 » ; « %s » → « FR36009900119 » (SIRET de Cabinet Exemple · Lyon 2e, '
               'son établissement qui facture, et n° de TVA de la société)' % (siret, tva),
               'société CAB (m01.js l. 84 et l. 85, SIREN 009 900 119) et établissement CAB (m01.js l. 107, SIRET 00990011900018) ; donnees-fixes-des-images.md l. 114', [i])
        continue
    for avant, (pt, apres, pourquoi) in IDENT.items():
        if avant in ns(e['ecran']):
            ajoute(e['page'], pt, 'Changé', '« %s » → « %s » (%s)' % (avant, apres, pourquoi), e['source'] + ('' if 'l. 167' not in pourquoi else ' ; donnees-fixes-des-images.md l. 167'), [i])
            break
    else:
        raise SystemExit('identifiant sans changement : %s %s' % (e['page'], e['ecran'][:80]))

# ---- U02, U03, U04 états
for i, e in ERR.items():
    if e['sorte'] != 'etats':
        continue
    mot = e.get('etat')
    t = table(mot) or {}
    partie = str((SUIV.get(e['page']) or {}).get('partie'))
    if e['genre'] == 'couleur':
        avant = re.match(r'« (.+) » en (\S+)', e['ecran'])
        ajoute(e['page'], 'U02', 'Changé', 'pastille « %s », en %s → en %s, sa couleur dans tout PILIQI (%s)' % (mot, avant.group(2), t['couleur'], t.get('sens', '')),
               SRC_TAB, [i])
    elif e['genre'] == 'mot':
        nv = t['nouveau']
        cn = table(nv)['couleur']
        pourquoi = {'Déposée': 'une note de frais déposée par un salarié et pas encore validée est « À valider »',
                    'Échue': 'une ouverture arrivée à son terme, ou une demande d’assistance pas prise dans les sept jours, n’est plus valable : '
                             '« Expirée », comme ailleurs ; « Échue » reste le mot de la retenue de garantie à encaisser'}[mot]
        ajoute(e['page'], 'U04', 'Changé', 'pastille « %s » → « %s », dans sa pastille %s : %s' % (mot, nv, CLASSE[cn], pourquoi), SRC_TAB, [i])
    elif e['genre'] == 'sans pastille':
        col = re.search(r'colonne « ([^»]+) »', e['ou']).group(1)
        if t.get('nouveau') and partie in t.get('parties_nouveau', []):
            nv = t['nouveau']
            ajoute(e['page'], 'U03', 'Changé', 'colonne « %s » : « %s », écrit sans pastille (%d ligne%s) → « %s », dans sa pastille %s' % (
                col, mot, e['lignes'], 's' if e['lignes'] > 1 else '', nv, CLASSE[table(nv)['couleur']]), SRC_TAB, [i])
        else:
            ajoute(e['page'], 'U03', 'Changé', 'colonne « %s » : « %s », écrit sans pastille (%d ligne%s) → le même mot dans sa pastille %s' % (
                col, mot, e['lignes'], 's' if e['lignes'] > 1 else '', CLASSE[t['couleur']]), SRC_TAB, [i])
    else:
        raise SystemExit('genre d’état inconnu : %s' % e['genre'])

for p, txt in [('images-module-25/N25.11-etat-expiree.html', '« Échue Non prise dans les sept jours · le 01/12/2027 » → « Expirée Non prise dans les sept jours · le 01/12/2027 »'),
               ('images-module-25/N25.19-assistance-echue.html', '« Accès échu » → « Accès expiré » ; « Échue le 01/12/2027 » → « Expirée le 01/12/2027 »')]:
    ajoute(p, 'U04', 'Changé', txt + ' (même mot que la pastille)', SRC_TAB, [])

# ---- U07 chantiers de Rennes (paires lues dans l'écran de chaque page)
RENNES_NUM = [('DEV-RRN-2026-000040', 'DEV-RRN-2027-000050'), ('DEV-RRN-2026-000064', 'DEV-RRN-2027-000051'), ('DEV-RRN-2026-000058', 'DEV-RRN-2027-000053'),
              ('DEV-RRN-2026-000071', 'DEV-RRN-2027-000054'), ('FAC-RRN-2026-000163', 'FAC-RRN-2027-000041'), ('FAC-RRN-2026-000177', 'FAC-RRN-2027-000047'),
              ('FAC-RRN-2026-000188', 'FAC-RRN-2027-000044'), ('DEC-2026-31877', 'DEC-2027-48120')]
RENNES_DATES = [  # (avant, après) : chaque date n'appartient qu'à un chantier de Rennes
    ('du 01/01/2026 au 31/12/2026', 'du 01/01/2027 au 31/12/2027'),
    ('07/01/2026', '22/03/2027'), ('19/01/2026', '29/03/2027'), ('15/03/2026', '26/04/2027'), ('15/03/2027', '26/04/2028'), ('16/03/2027', '27/04/2028'),
    ('20/01/2026', '25/03/2027'), ('09/02/2026', '12/04/2027'), ('05/11/2026', '05/05/2027'), ('05/11/2027', '05/05/2028'),
    ('11/02/2026', '24/03/2027'), ('23/02/2026', '05/04/2027'), ('10/09/2026', '30/04/2027'), ('10/09/2027', '30/04/2028'),
    ('02/03/2026', '29/03/2027'), ('16/03/2026', '19/04/2027'), ('12/11/2026', '12/05/2027'), ('12/11/2027', '12/05/2028'),
    ('30/10/2026', '03/05/2027'), ('29/11/2026', '02/06/2027'), ('20/11/2026', '20/05/2027'),
]
# États du 03/12/2027 (pages qui ne sont pas illustratives, l. 157) : aucune retenue de ces chantiers n'est échue ni soldée.
RENNES_ETATS_0312 = [
    ('15 000,00 € 15 000,00 € 750,00 € 15/03/2026 Soldé', '15 000,00 € 14 250,00 € 750,00 € 26/04/2027 Réceptionné'),
    ('Retenues échues 1 940,00 €', 'Retenues échues 0,00 €'),
    ('Retenues à encaisser 4 870,00 €', 'Retenues à encaisser 5 140,00 €'),
    ('échue depuis le 05/11/2027', 'due le 05/05/2028'),
    ('Situation Échue', 'Situation Pas encore due'),
]
ILLU_RENNES = re.compile(r'(N8\.4-chantier-retenue-echue|N8\.4-chantier-solde|N8\.4-chantier-noter-une-opposition-apres-l-echeance|N8\.6-|E8\.4-fiche-facture-retenue-echue)')
pages_rennes = sorted({e['page'] for e in ERR.values() if (e['sorte'] == 'documents' and e['genre'] == 'numéro remplacé' and 'RRN' in e.get('numero', ''))
                       or (e['sorte'] == 'dates' and 'RRN-2026' in e['ecran'])})
for p in pages_rennes:
    ids = [i for i, e in ERR.items() if e['page'] == p and ((e['sorte'] == 'documents' and e['genre'] == 'numéro remplacé' and 'RRN' in e.get('numero', ''))
                                                              or (e['sorte'] == 'dates' and 'RRN-2026' in e['ecran']))]
    e_txt = ecran_txt(p)
    paires = [(a, b) for a, b in RENNES_NUM if a in e_txt]
    ajoute(p, 'U07', 'Données fixes', ' ; '.join('« %s » → « %s »' % x for x in paires) + ' (numéros de 2027 des chantiers de Rennes)',
           'donnees-fixes-des-images.md l. 157 (QM93) ; inscription-et-verification.md l. 48 (aucune opération commerciale réelle avant la validation)', ids)
    dates = [(a, b) for a, b in RENNES_DATES if a in e_txt]
    if not ILLU_RENNES.search(p) and RENNES_ETATS_0312[0][0] in e_txt:
        dates = [(a, b) for a, b in dates if a != '15/03/2026' or e_txt.count('15/03/2026') > 1]
    if dates:
        jour = '16/05/2028, jour illustratif de la l. 158' if ILLU_RENNES.search(p) else '03/12/2027'
        ajoute(p, 'U07', 'Données fixes', ' ; '.join('« %s » → « %s »' % x for x in dates) + ' (dates des chantiers de Rennes en 2027 ; écran du %s)' % jour,
               'donnees-fixes-des-images.md l. 157 et l. 158 (QM93) ; hebergement-chantiers-location.md l. 97', [])
    if not ILLU_RENNES.search(p):
        etats = [(a, b) for a, b in RENNES_ETATS_0312 if a in e_txt]
        if etats:
            ajoute(p, 'U07', 'Données fixes', ' ; '.join('« %s » → « %s »' % x for x in etats) + ' (au 03/12/2027, aucune retenue de ces chantiers n’est échue '
                   'ni soldée ; la retenue de M. Kerven, pas encore due, n’est pas encore payée ; celle de Mme Dubreuil, sous opposition, n’est plus « à '
                   'encaisser » ; à encaisser : 600,00 + 1 240,00 + 1 850,00 + 700,00 + 750,00 = 5 140,00 €)',
                   'donnees-fixes-des-images.md l. 157 (QM93) ; hebergement-chantiers-location.md l. 97 et l. 98', [])
E810 = 'images-module-08/E8.10-tableau-de-bord-chantiers.html'
ajoute(E810, 'U07', 'Retiré', 'la carte « Retenue de garantie échue : à encaisser. (2) » de « À faire » → aucune carte (au 03/12/2027, aucune retenue de Rennes '
       'n’est échue) ; « Tout 11 » → « Tout 10 » ; « En attente 7 » → « En attente 6 »',
       'donnees-fixes-des-images.md l. 157 (QM93) ; tableau-de-bord.md l. 39 (jamais avant son échéance)', [])
ajoute(E810, 'U07', 'Données fixes', '« Retenues à encaisser 4 870,00 € dont 1 940,00 € échues » → « Retenues à encaisser 5 140,00 € dont 0,00 € échues » '
       '(même compte que la liste des chantiers N8.3 corrigée)', 'donnees-fixes-des-images.md l. 157 (QM93) ; hebergement-chantiers-location.md l. 97 et l. 98', [])

# ---- U08 autres documents
for i, e in ERR.items():
    if e['sorte'] != 'documents' or i in {x for v in CH.values() for c in v for x in c['erreurs']}:
        continue
    num = e.get('numero', '')
    if num == 'ACH-MTR-2027-000091':
        ajoute(e['page'], 'U08', 'Retiré', 'le numéro « ACH-MTR-2027-000091 » de la ligne du brouillon de SCI Oberkampf (F24282, 276,91 €) → cellule « Numéro » vide, '
               'comme la ligne du brouillon de Distrimobile France : une facture d’achat prend son numéro à sa validation ; ACH-MTR-2027-000091 est la '
               'facture validée de Shenzhen Accessoires Ltd du 05/11/2027', 'achats-et-stock.md l. 108 ; donnees-fixes-des-images.md l. 153', [i])
    elif num == 'AVF-MTR-2027-000008':
        ajoute(e['page'], 'U08', 'Données fixes', '« 26/11/2027 Avoir fournisseur AVF-MTR-2027-000008 -1 » → « 26/11/2027 Ticket TK-MTR-2027-008098 -1 » (l’avoir '
               'AVF-MTR-2027-000008 est du 26/10/2027 et ne touche pas ce produit)', 'donnees-fixes-des-images.md l. 154', [i])
    elif num == 'FAC-MTR-2027-000391':
        ajoute(e['page'], 'U08', 'Données fixes', '« FAC-MTR-2027-000391 du 22/10/2027 » → « FAC-MTR-2027-000391 du 23/10/2027 »', 'donnees-fixes-des-images.md l. 124', [i])
    elif num == 'FAC-MTR-2027-000385':
        if 'en-retard' in e['page']:
            ajoute(e['page'], 'U08', 'Données fixes', '« FAC-MTR-2027-000385 » → « FAC-MTR-2027-000262 », à chaque mention ; « Émise le 29/10/2027 à 10:40 » → « Émise le '
                   '06/07/2027 à 10:40 » (l’export à Sunrise Trading Ltd sans preuve de sortie ; FAC-MTR-2027-000385 est d’Opérateur Mobile Exemple)',
                   'donnees-fixes-des-images.md l. 124 et l. 167 ; territoires-et-ventes-hors-de-france.md l. 85', [i])
        else:
            ajoute(e['page'], 'U08', 'Données fixes', '« FAC-MTR-2027-000385 » → « FAC-MTR-2027-000399 », à chaque mention ; « Émise le 15/11/2027 à 10:40 » → « Émise le '
                   '30/11/2027 à 10:40 » (l’export à Sunrise Trading Ltd ; FAC-MTR-2027-000385 est d’Opérateur Mobile Exemple)',
                   'donnees-fixes-des-images.md l. 124 et l. 167', [i])
    elif num.startswith('TK-VGO-2027-0077'):
        pass  # traité avec l'ordre (U08, ci-dessous)
    elif num == 'FAC-RRN-2027-000124':
        pass
    else:
        raise SystemExit('document sans changement : %s %s' % (e['page'], num))

# Tickets de Vannes (l. 167) : documents « numéro remplacé » et ordre « série (registre) »
vgo = [i for i, e in ERR.items() if 'TK-VGO-2027-0077' in e.get('numero', '') + e.get('ecran', '') or ('TK-VGO-2027-005198' in e.get('ecran', '') and e['sorte'] == 'ordre')]
for p in sorted({ERR[i]['page'] for i in vgo if 'E8.11' in ERR[i]['page']}):
    ajoute(p, 'U08', 'Données fixes', ' ; '.join('« TK-VGO-2027-0077%02d » → « TK-VGO-2027-0047%02d »' % (k, k) for k in range(36, 42))
           + ' (tickets du 01/11/2027 de Vannes · Hôtel du Golfe, à leur place dans la série ; l’erreur d’ordre de E8.4-fiche-ticket-sejour, '
             'TK-VGO-2027-005198 du 30/11/2027, vient d’eux et part avec eux)', 'documents-de-vente.md l. 27 ; donnees-fixes-des-images.md l. 167', vgo)
rrn124 = [i for i, e in ERR.items() if 'FAC-RRN-2027-000124' in e.get('numero', '') + e.get('ecran', '') + e.get('attendu', '')]
for p in sorted({ERR[i]['page'] for i in rrn124 if 'E8.4-fiche-facture-chantier' not in ERR[i]['page']}):
    ajoute(p, 'U08', 'Données fixes', '« FAC-RRN-2027-000124 SCI Les Lilas 17/09/2027 » → « FAC-RRN-2027-000124 SCI Les Lilas 14/09/2027 » (avant FAC-RRN-2027-000131 '
           'du 15/09/2027 ; l’erreur d’ordre de E8.4-fiche-facture-chantier vient de cette date et part avec elle)',
           'documents-de-vente.md l. 27 ; donnees-fixes-des-images.md l. 167', [i for i in rrn124 if ERR[i]['page'] == p] +
           [i for i in rrn124 if 'E8.4-fiche-facture-chantier' in ERR[i]['page']])

# ---- U09 dates
DATES = {
    'E6.6-releves-aucune-caisse': ('« personne n’a vendu ni encaissé le 05/12/2027 » → « personne n’a vendu ni encaissé le 28/11/2027 » (le dimanche 28/11/2027, '
                                   'dont le Z est à zéro), avec la journée choisie dans l’écran', 'donnees-fixes-des-images.md l. 112 et l. 165'),
    'N18.6-expert-comptable-distribution-et-2777': ('« Payé le 15/12/2027 » → « Payé le 03/12/2027 » ; « 2777 déposée le 12/01/2028 » → « 2777 déposée le 03/12/2027 »',
                                                    'donnees-fixes-des-images.md l. 164'),
    'R18.2-paie-et-dsn-etablissements-employeurs': ('« Déposée le 10/12/2027 » → « À déposer avant le 15/12/2027 » (DSN de novembre de Montreuil, préparée, pas encore déposée '
                                                    'au 03/12/2027)', 'donnees-fixes-des-images.md l. 163'),
    'R18.2-paie-et-dsn-proprietaire-sans-role': ('« Déposée le 10/12/2027 » → « À déposer avant le 15/12/2027 » (DSN de novembre de Montreuil, pas encore déposée au '
                                                 '03/12/2027)', 'donnees-fixes-des-images.md l. 163'),
    'N21.11-pieces-d-un-salarie-': ('« Déposée le 10/12/2027 » → « À déposer avant le 15/12/2027 » (DSN de novembre de Vincennes, pas encore déposée au 03/12/2027)',
                                    'donnees-fixes-des-images.md l. 163'),
    'R21.2-222-paie-et-dsn-pieces-d-un-salarie': ('« Déposée le 10/12/2027 » → « À déposer avant le 15/12/2027 » (DSN de novembre de Vincennes, pas encore déposée au '
                                                  '03/12/2027)', 'donnees-fixes-des-images.md l. 163'),
    'EM24.7-email-societe-de-nouveau-active': ('« Paiement reçu le 06/12/2027 » → « Paiement reçu le 03/12/2027 »', 'donnees-fixes-des-images.md l. 165'),
    'EM25.6-email-la-procedure-est-arretee-par-une-opposition': ('« E-mail envoyé le 05/12/2027 » → « E-mail envoyé le 03/12/2027 », et la date de l’opposition au '
                                                                 '03/12/2027', 'donnees-fixes-des-images.md l. 165'),
    'EM25.9-email-l-etablissement-est-suspendu': ('« E-mail envoyé le 11/12/2027 » → « E-mail envoyé le 03/12/2027 »', 'donnees-fixes-des-images.md l. 165'),
    'EM25.9-email-votre-societe-est-suspendue-par-l-editeur': ('« E-mail envoyé le 11/12/2027 » → « E-mail envoyé le 03/12/2027 », comme N25.10 (« depuis le 03/12/2027 »)',
                                                                'donnees-fixes-des-images.md l. 165'),
}
for i, e in ERR.items():
    if e['sorte'] != 'dates' or 'RRN-2026' in e['ecran']:
        continue
    for k, (texte, regles) in DATES.items():
        if k in e['page']:
            ajoute(e['page'], 'U09', 'Données fixes', texte, regles, [i])
            break
    else:
        raise SystemExit('date sans changement : %s' % e['page'])

# ---- U10 compteurs
CAISSE = re.compile(r'(E6\.2-|F6\.12-|E6\.6-|F6\.14-|F6\.8-|N6\.10-|E8\.9-|E6\.8-)')
for i, e in ERR.items():
    if e['sorte'] != 'compteurs':
        continue
    p = e['page']
    if CAISSE.search(p):
        QUESTIONS['QM96'].append(i)
        continue
    m = re.match(r'(Affichage de 1 à (\d+) sur (\d+)) ; lignes montrées : (\d+)', e['ecran'])
    mu = p.startswith('images-module-1d/') or est_mu(p)
    regles = 'ecrans.md l. 65 (une liste annonce ce qu’elle montre)' + (' ; QM95, option a (le nombre du compteur d’un écran de la maquette unique suit ses lignes)' if mu else '')
    if m:
        n = int(m.group(4))
        ajoute(p, 'U10', 'Changé', '« %s » → « Affichage de 1 à %d sur %d » : le compteur compte les %d lignes de la liste (à recompter par script sur la page corrigée)'
               % (m.group(1), n, n, n), regles, [i])
        continue
    m = re.match(r'« (Tous) » (\d+) ; lignes montrées : (\d+)', e['ecran'])
    if m:
        ajoute(p, 'U10', 'Changé', 'onglet « %s %s » → « %s %s » : l’onglet compte les %s lignes de la liste entière' % (m.group(1), m.group(2), m.group(1), m.group(3), m.group(3)),
               regles, [i])
        continue
    raise SystemExit('compteur sans changement : %s %s' % (p, e['ecran']))

# ---- U11 ordre
for p, gs in par_page.items():
    es = gs.get(('ordre', 'liste'), [])
    if not es:
        continue
    ids = [x['id'] for x in es]
    if 'F23.1' in p:
        ajoute(p, 'U11', 'Changé', 'liste des paiements remise dans l’ordre de sa flèche « Reçu le », du plus récent au plus ancien : la ligne « TK-MTR-2027-008191 » '
               'du 03/12/2027 monte au-dessus des lignes du 02/12/2027 ; chaque ligne garde ses chiffres (affichage seul)', 'ecrans.md (une liste suit l’ordre qu’elle annonce)', ids)
        continue
    rangs = []
    for x in es:
        m = re.match(r'(\d\d/\d\d/\d{4} \d\d:\d\d) puis (\d\d/\d\d/\d{4} \d\d:\d\d) \(ligne (\d+) : [^|]+\| [^|]+\| ([^|]+?) \|', x['ecran'])
        rangs.append('« %s » (%s, ligne %s)' % (m.group(2), ns(m.group(4)), m.group(3)))
    ajoute(p, 'U11', 'Changé', 'journal remis dans l’ordre des dates, du plus récent au plus ancien, comme il l’annonce : ' + ' ; '.join(rangs)
           + ' → chaque ligne à la place de sa date et de son heure ; les lignes gardent leurs textes (affichage seul)',
           'ecrans.md (une liste suit l’ordre qu’elle annonce) ; QM95, option a (les lignes ajoutées à un écran de la maquette unique se rangent à leur place)', ids)

# ---- U12 personnes
for i, e in ERR.items():
    if e['sorte'] != 'personnes':
        continue
    if 'E9.14' in e['page']:
        ajoute(e['page'], 'U12', 'Données fixes', '« expert-comptable : Claire D. · chef de mission : Paul R. » → « expert-comptable : Paul R. · cheffe de mission : Claire D. » '
               '(dossier 0641 : Paul R. signataire, Claire D. cheffe de mission)', 'donnees-fixes-des-images.md l. 66 et l. 139 ; R13.4-equipes-des-dossiers', [i])
    elif 'carte « Votre équipe' in e['ecran']:
        ajoute(e['page'], 'U12', 'Données fixes', '« CD Claire D. Expert-comptable signataire · propriétaire du cabinet PR Paul R. Chef de mission » → « PR Paul R. '
               'Expert-comptable signataire CD Claire D. Cheffe de mission · propriétaire du cabinet » (dossier 0641 : Paul R. signataire, Claire D. cheffe '
               'de mission)', 'donnees-fixes-des-images.md l. 66 et l. 139 ; R13.4-equipes-des-dossiers', [i])
    elif 'Claire D. · Expert-comptable associée' in e['ecran']:
        ajoute(e['page'], 'U12', 'Changé', 'en-tête du compte : « CD Claire D. Expert-comptable associée » → « CD Claire D. Propriétaire du cabinet », comme sur les '
               'autres écrans de l’espace du cabinet (rôle de son compte)', 'm01.js l. 143 ; donnees-fixes-des-images.md l. 47', [i])
    else:
        raise SystemExit('personne sans changement : %s' % e['page'])

# ---- U13 dossiers
PAIE_0641 = ('« Paie confiée à un prestataire extérieur : le cabinet comptabilise chaque mois le journal de paie reçu. » → « Paie tenue par le cabinet, '
             'comptabilisée chaque mois par lui. »')
for i, e in ERR.items():
    if e['sorte'] != 'dossiers':
        continue
    p, t = e['page'], ns(e['ecran'])
    if 'Paie confiée à un prestataire extérieur' in t:
        ajoute(p, 'U13', 'Données fixes', PAIE_0641, 'donnees-fixes-des-images.md l. 81, l. 137 et l. 139 ; missions-du-cabinet.md l. 28', [i])
        ajoute(p, 'U13', 'Ajout', 'carte « Votre équipe au cabinet » : « SV Sarah V. Gestionnaire de paie », après « ML Marc L. Juriste » (Sarah V. tient la paie du '
               'dossier 0641)', 'donnees-fixes-des-images.md l. 66, l. 81 et l. 139', [])
    elif 'journal de paie du prestataire' in t:
        dos = e.get('dossier')
        ajoute(p, 'U13', 'Données fixes', '« journal de paie du prestataire » → « journal de paie du cabinet » (dossier %s : paie tenue par le cabinet)' % dos,
               'donnees-fixes-des-images.md l. 81 et l. 137', [i])
    elif 'R17.4' in p:
        ajoute(p, 'U13', 'Données fixes', 'bloc « Lettre de mission » : « Honoraires 890,00 € HT par mois (comptabilité, paie, juridique) 890,00 € » → « Honoraires '
               '220,00 € HT par mois (recettes et dépenses, déclaration 2035, aide à la déclaration de revenus) 220,00 € », comme « Lettre 2027 … Honoraires '
               '220,00 € HT par mois » du même écran (dossier 0388, sans salarié, sans paie)', 'donnees-fixes-des-images.md l. 168 (QM98)', [i])
    elif 'R16.1' in p:
        ajoute(p, 'U13', 'Données fixes', '« 180 € HT par mois (forfait annuel de 2 160 €) » → « 220 € HT par mois (forfait annuel de 2 640 €) »',
               'donnees-fixes-des-images.md l. 168 (QM98)', [i])
    else:
        raise SystemExit('dossier sans changement : %s %s' % (p, t[:80]))

# ---- U14 transferts (achats-et-stock.md l. 119)
TRF = 'achats-et-stock.md l. 119 (Q19.2 bis) ; societe-et-etablissements.md l. 96'
RETIREES = ['images-module-19/N19.4-transfert-sortie.html', 'images-module-19/N19.9-entree-transfert.html',
            'images-module-19/N19.9-entree-transfert-produit-inconnu.html', 'images-module-19/N19.9-entree-transfert-territoire-non-coche.html',
            'images-module-19/N19.9-entree-transfert-validee.html']
LIGNE_LISEZMOI = ('- Pages retirées (achats-et-stock.md l. 119, Q19.2 bis) : ' + ', '.join('`%s`' % x.split('/')[-1] for x in RETIREES)
                  + ' : PILIQI ne fait aucun transfert de marchandises entre établissements ; ces pages restent dans le dossier, ne se suivent plus et ne se codent pas.')
for p in RETIREES:
    FACON[p] = ('retiree', 'page retirée : elle ne se redessine pas et ne se supprime pas ; la ligne « - Pages retirées … » s’écrit à la fin de '
                'images-module-19/LISEZMOI.md (plan U, point U14), et pages.py l’écarte dès qu’elle est écrite')
    head = re.search(r'(Sortie de transfert|Reçu d’un autre établissement de la société)', ecran_txt(p)).group(1)
    CH[p].append({'point': 'U14', 'etiquette': 'Retiré', 'texte': 'Retiré · page retirée : « %s » et tout son écran (fiche de transfert entre établissements) → '
                  'aucun écran ne la remplace ; la page reste dans le dossier, marquée retirée par la ligne de LISEZMOI du point U14' % head,
                  'regles': TRF, 'erreurs': [i for i, e in ERR.items() if e['page'] == p]})
for p in ['images-module-19/E19.2-fiche-produit-mouvements.html']:
    ajoute(p, 'U14', 'Retiré', 'la ligne « 02/11/2027 Transfert n° TRF-MTR-2027-0001 · reçu d’un autre établissement de la société +4 H. Perrin 33 9,7800 € 322,74 € » '
           '→ aucune ligne : la liste finit au don du 09/11/2027 (la quantité d’avant, 33, reste celle des mouvements plus anciens)', TRF, [])
for p in ['images-module-19/E19.2-fiche-produit-sans-valeur.html']:
    ajoute(p, 'U14', 'Retiré', 'la ligne « 02/11/2027 Transfert n° TRF-MTR-2027-0001 · reçu d’un autre établissement de la société +4 H. Perrin 33 » → aucune ligne : '
           'la liste finit au don du 09/11/2027', TRF, [])
for p in ['images-module-19/N19.1-comptages-et-casses.html', 'images-module-19/N19.1-comptages-et-casses-lecture-seule.html',
          'images-module-19/N19.1-comptages-et-casses-sans-valeur.html']:
    ajoute(p, 'U14', 'Retiré', 'le choix « Transfert » du filtre « Nature » (« Toutes Comptage Casse Transfert ») → « Toutes Comptage Casse »', TRF, [])
for p in sorted(x for x in SUIV if re.match(r'images-module-19/N19\.4-casse-', x)):
    if 'Casse Transfert' in ecran_txt(p):
        ajoute(p, 'U14', 'Retiré', 'le choix « Transfert » de la liste « Nature » (« Casse Transfert ») → seule « Casse » reste (une fiche de casse ne devient jamais un '
               'transfert)', TRF, [])
for p, a, b in [('images-module-19/F19.2-bandeau-inventaire.html', 'vos fiches de comptage, de casse et de transfert', 'vos fiches de comptage et de casse'),
                ('images-module-19/F19.2-stock-actuel-fiche.html', 'vos fiches de comptage, de casse et de transfert', 'vos fiches de comptage et de casse'),
                ('images-module-1d/images-module-19-E19.6-telecharger-les-documents-etablissement.html', 'chaque fiche de comptage, de casse et de transfert validée',
                 'chaque fiche de comptage et de casse validée'),
                ('images-module-1d/images-module-19-E19.6-telecharger-les-documents-societe.html', 'chaque fiche de comptage, de casse et de transfert validée',
                 'chaque fiche de comptage et de casse validée')]:
    ajoute(p, 'U14', 'Retiré', '« %s » → « %s »' % (a, b), TRF, [])
GALERIE = 'images-module-19/index.html'
FACON[GALERIE] = ('galerie', 'galerie du dossier (pas un écran, aucune image) : corriger à sa place')
CH[GALERIE].append({'point': 'U14', 'etiquette': 'Retiré', 'texte': 'Retiré · l’entrée « N19.9 · Entrée d’un transfert » du sommaire, la section de N19.9 et la carte de '
                    'N19.4-transfert-sortie, avec leurs images → aucune entrée ; « de casse, de don et de transfert » → « de casse et de don » ; une phrase dit que les '
                    'pages retirées restent dans le dossier (LISEZMOI)', 'regles': TRF, 'erreurs': []})
for p in [x for x in list(CH) if any(c['point'] == 'U14' for c in CH[x]) and x != GALERIE and x not in RETIREES]:
    src = ORIGINE.get(p, p)
    if re.search(r'(?i)transfert|Q19\.2', bande_txt(src)):
        CH[p].append({'point': 'U14', 'etiquette': 'Ajout', 'texte': 'Ajout · à la fin de la bande, une ligne dit que le transfert entre établissements des lignes '
                      'd’avant (Q19.2 a) ne vaut plus : PILIQI n’en fait aucun ; les lignes d’avant ne sont pas réécrites', 'regles': TRF, 'erreurs': []})

# ---- U15 points laissés par le plan T
for p in ['images-module-18/N18.1-expert-comptable-deposer-les-pieces-de-paie.html', 'images-module-1d/images-module-18-N18.1-expert-comptable-deposer-les-pieces-de-paie.html']:
    if p in SUIV and 'la paie se fait dans le logiciel du cabinet' in ecran_txt(p):
        ajoute(p, 'U15', 'Données fixes', '« la paie se fait dans le logiciel du cabinet » → « la paie se fait chez le prestataire de paie » (état sans cabinet lié, où '
               'Jean P. est l’expert-comptable déclaré)', 'donnees-fixes-des-images.md l. 83 et l. 141 (QM85, option a)', [])
for p in ['images-module-13/N13.4-comptabilite-remise-du-fec.html', 'images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-ecritures.html',
          'images-module-17/F17.12-N13.4-comptabilite-remise-du-fec.html', 'images-module-17/F17.12-N13.4-comptabilite-tenue-par-le-cabinet-ecritures.html']:
    if p in SUIV and 'Aucun FEC remis à ce jour' in ecran_txt(p):
        ajoute(p, 'U15', 'Changé', '« Aucun FEC remis à ce jour : l’exercice 2026 a été tenu dans PILIQI » : bouton avec l’icône de téléchargement et son lien → texte '
               'd’information, sans icône ni lien (rien ne se télécharge) (affichage seul)',
               'production-comptable-du-cabinet.md l. 24 (seul un FEC remis se lit et se télécharge) ; donnees-fixes-des-images.md l. 147 ; affichage seul', [])
for p in ['images-module-16/F16.16-comptabilite-assistant.html', 'images-module-16/R16.5-ecritures-brouillards.html',
          'images-module-17/F17.12-F16.16-comptabilite-assistant.html']:
    if p in SUIV:
        ajoute(p, 'U15', 'Ajout', 'à la fin de la bande, une ligne dit que la ligne d’avant de V21 (plan T) cite `consignes-dessin-s.md`, qui n’est pas une règle : '
               'l’ordre de la liste est un choix d’affichage seul, aucune règle ne change ; la ligne d’avant n’est pas réécrite',
               'affichage seul, aucune règle ne change (comptabilite.md l. 25 ne fixe aucun ordre)', [])
for p in ['images-module-16/R16.2-fiche-collaboratrice.html', 'images-module-18/F18.2-R16.2-fiche-collaboratrice.html']:
    if p in SUIV:
        ajoute(p, 'U15', 'Ajout', 'à la fin de la bande, une ligne dit que la ligne d’avant de V26 (plan T) cite aussi `consignes-dessin-s.md`, qui n’est pas une '
               'règle : ce qui vaut est `equipe-du-cabinet.md` l. 30 (une CA3 ne part qu’après l’accord du client) ; la ligne d’avant n’est pas réécrite',
               'equipe-du-cabinet.md l. 30', [])
for p in ['images-module-1d/images-module-04-E4.3-fiche-client-verifications-vies.html']:
    if p in SUIV:
        ajoute(p, 'U15', 'Ajout', 'à la fin de la bande, une ligne dit que la ligne d’avant de V22 (plan T) cite `consignes-dessin-s.md`, qui n’est pas une règle : '
               'le n° FR07005569900 vient de m01.js l. 69 et de donnees-fixes-des-images.md l. 142 ; la ligne d’avant n’est pas réécrite',
               'm01.js l. 69 ; donnees-fixes-des-images.md l. 142', [])
for p in ['images-module-06/F6.16-fiche-cloture-numero-sur-six-chiffres.html', 'images-module-06/F6.9-fiche-cloture-pour-information.html',
          'images-module-1d/images-module-06-E6.7-fiche-cloture-contenu.html', 'images-module-1d/images-module-06-E6.7-fiche-cloture-documents-et-ereporting.html',
          'images-module-1d/images-module-09-E9.4-fiche-d-une-cloture.html', 'images-module-23/F23.1-cloture-du-jour-paiement-en-ligne.html']:
    if p in SUIV:
        ajoute(p, 'U15', 'Ajout', 'à la fin de la bande, une ligne dit que les grands totaux du Z du jour suivent `caisse-et-clotures.md` l. 59 et l. 67 (grands '
               'totaux perpétuels après le dernier document du Z), et non la l. 65 (clôture d’un exercice) que cite la ligne d’avant de V47 ; la ligne d’avant '
               'n’est pas réécrite', 'caisse-et-clotures.md l. 59 et l. 67', [])

# ---- U16 API, webhooks et jetons retirés (décisions de l'éditeur du 15/12/2026)
API = 'api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35'
RX_RET_API = re.compile(r'^(images-module-22/(?:N22|R22|EM22|E22)\.|images-module-1[cd]/images-module-22-(?:N22|R22|EM22|E22)\.)')
TOUTES_PAGES = [x['page'] for x in PS['suivies']] + [x['page'] for x in PS['ecartees']]
# E22.9-tableau-de-bord-d-un-etablissement-a-faire n'a rien de l'API à l'écran (son « À faire » ne montre aucun jeton) : elle reste, sa bande seule change.
GARDEES_22 = re.compile(r'E22\.9-tableau-de-bord-d-un-etablissement-a-faire\.html$')
RET_API = sorted(p for p in TOUTES_PAGES if RX_RET_API.match(p) and not p.split('/')[-1].startswith('depart-') and not GARDEES_22.search(p))
TETE_API = re.compile(r'(API et webhooks|Console de l’API|Documentation de l’API v1|Vos jetons de l’API|Votre jeton de l’API|Webhook désactivé|'
                      r'Un jeton de l’API a été créé|jetons, adresses et gestes de l’API|[Jj]etons? de l’API|Saisie par l’API|Jetons Webhooks)')
RET_TXT = {}
for p in RET_API:
    m = TETE_API.search(ecran_txt(p))
    if not m:
        raise SystemExit('page de l’API sans texte de l’API à l’écran : ' + p)
    RET_TXT[p] = m.group(1)


def retirer(p, point, regles, quoi, tete):
    """Page retirée : une seule entrée « Retiré · page retirée », qui reprend les erreurs de la page et des changements prévus avant."""
    errs = [i for i, e in ERR.items() if e['page'] == p]
    for pg in [x for x in list(CH) if x == p or ORIGINE.get(x) == p]:
        for c in CH[pg]:
            errs += [i for i in c['erreurs'] if i not in errs]
        if pg != p:
            del CH[pg]
            FACON.pop(pg, None)
            ORIGINE.pop(pg, None)
    FACON[p] = ('retiree', 'page retirée : elle ne se redessine pas et ne se supprime pas ; la ligne « - Pages retirées … » qui la nomme s’écrit dans '
                'un LISEZMOI de son dossier (plan U, point %s), et pages.py l’écarte dès qu’elle est écrite' % point)
    CH[p] = [{'point': point, 'etiquette': 'Retiré', 'texte': 'Retiré · page retirée : « %s » et tout son écran (%s) → aucun écran ne la remplace ; la page '
              'reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point %s' % (tete, quoi, point), 'regles': regles, 'erreurs': errs}]


for p in RET_API:
    retirer(p, 'U16', API, 'API publique, jetons ou webhooks, que l’éditeur ne retient pas', RET_TXT[p])
RETIREES_TOUTES = set(RETIREES) | set(RET_API)

MENU_API = ('l’entrée « API et webhooks » du menu → aucune entrée (les autres entrées gardent leur ordre) ; partout où l’écran la nomme encore '
            '(texte d’une page de référence d’un menu), elle s’ôte aussi')
SOURCE_API = [('Toutes Saisie manuelle Récupérée automatiquement (API) Créée par le livre de police',
               'Toutes Saisie manuelle Reçue par la plateforme agréée Créée par le livre de police'),
              ('ACH-MTR-2027-000087 Récupérée par API', 'ACH-MTR-2027-000087 Reçue par la plateforme agréée')]
REG_SOURCE = (API + ' ; facture-electronique.md l. 39 (import d’une facture reçue) ; comme F22.1-E9.6-factures-d-achat-recue-par-la-plateforme-agreee ; '
              'donnees-fixes-des-images.md l. 169')
for p in SUIV:
    if p in RETIREES_TOUTES or p.startswith('site-public/'):
        continue
    e = ecran_txt(p)
    if 'API et webhooks' in e:
        ajoute(p, 'U16', 'Retiré', MENU_API, API, [])
    for a, b in SOURCE_API:
        if a in e:
            ajoute(p, 'U16', 'Changé', '« %s » → « %s »' % (a, b), REG_SOURCE, [])
    m = re.search(r'(\S+ \S+), jetons de l’API et adresses de webhook, (acceptations des conditions)', e)
    if m:
        ajoute(p, 'U16', 'Retiré', '« %s, jetons de l’API et adresses de webhook, %s » → « %s, %s » (le fichier de « Télécharger mes données » ne liste plus '
               'de jeton ni d’adresse de webhook)' % (m.group(1), m.group(2), m.group(1), m.group(2)), API + ' ; connexion-et-securite.md l. 62', [])
# Bande : une ligne dit que l'API n'est plus retenue, sur chaque page qui change ou dont la bande parle de l'API
RX_BANDE_API = re.compile(r'\bAPI\b|[Ww]ebhook|Q22\.\d|jetons? de l.API')
LIGNE_API = ('Ajout · à la fin de la bande, une ligne dit que l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026, Q22.1 close) : '
             'ce que les lignes d’avant disent de l’API, de ses jetons, de ses webhooks ou de api-et-webhooks.md ne vaut plus ; FAC-MTR-2027-000412 est émise '
             'à l’écran et ACH-MTR-2027-000087 est reçue par la plateforme agréée (données fixes l. 169) ; les lignes d’avant ne sont pas réécrites')
for p in SUIV:
    if p in RETIREES_TOUTES or p.startswith('site-public/'):
        continue
    if RX_BANDE_API.search(bande_txt(p)):
        ajoute(p, 'U16', 'Ajout', LIGNE_API[len('Ajout · '):], API + ' ; donnees-fixes-des-images.md l. 169', [])
# Galeries
GAL_API = {'images-module-22/index.html': ('l’entrée et la carte de chaque page retirée du dossier (N22, R22, EM22 et E22), avec leurs images, et les titres de '
                                           'sections qui restent vides → aucune entrée ; une phrase dit que l’éditeur ne retient pas l’API (15/12/2026) et que les '
                                           'pages retirées restent dans le dossier (LISEZMOI)'),
           'images-module-1c/index.html': ('les entrées et les cartes des trois copies retirées (images-module-22-N22.1-api-et-webhooks-compte-sans-acces, '
                                           '-N22.1-api-et-webhooks-vue-de-l-administrateur, -N22.3-creer-un-jeton-administrateur-365-jours) et de leurs pages '
                                           'de départ → aucune entrée ; une phrase dit que ces copies sont retirées (LISEZMOI)'),
           'images-module-09/index.html': ('dans la description de E9.6, la valeur « Récupérée automatiquement (API) » de la colonne « Origine » → aucune : '
                                           'l’origine d’une facture reçue se lit « Reçue par la plateforme agréée »')}
for g, t in GAL_API.items():
    FACON[g] = ('galerie', 'galerie du dossier (pas un écran, aucune image) : corriger à sa place')
    CH[g].append({'point': 'U16', 'etiquette': 'Retiré', 'texte': 'Retiré · ' + t, 'regles': API, 'erreurs': []})
n_avant = len(re.findall(r'href="(?!depart-)[^"/]+\.html"', open(EC + 'images-module-22/index.html', encoding='utf-8').read()))
liens_22 = set(re.findall(r'href="((?!depart-)[^"/]+\.html)"', open(EC + 'images-module-22/index.html', encoding='utf-8').read()))
reste_22 = sorted(x for x in liens_22 if 'images-module-22/' + x not in RETIREES_TOUTES)
m86 = re.search(r'(\d+) pages, chacune en mode clair et sombre', ecran_txt('images-module-22/index.html'))
if m86:
    CH['images-module-22/index.html'].append({'point': 'U16', 'etiquette': 'Changé', 'texte': 'Changé · « %s pages, chacune en mode clair et sombre » → « %d pages, '
                                              'chacune en mode clair et sombre » (les %d pages qui restent : %s)' % (
                                                  m86.group(1), len(reste_22), len(reste_22), ', '.join(x[:-5] for x in reste_22)),
                                              'regles': API, 'erreurs': []})

# ---- U17 Stripe (décision de l'éditeur du 15/12/2026 ; QP1 à QP3)
STR = 'integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170'
STRIPE_PAIRES = [
    ('PF Compte chez Prestataire de paiement (fictif)', 'ST Compte chez Stripe'),
    ('PF Prestataire de paiement (fictif)', 'ST Stripe'),
    ('par carte, depuis leur banque ou par PayPal', 'par carte bancaire, Apple Pay et Google Pay compris'),
    ('Carte bancaire Depuis ma banque PayPal', 'Carte bancaire Apple Pay Google Pay'),
    ('pay.prestataire-fictif.example', 'checkout.stripe.com'),
    ('page du prestataire, pas de PILIQI', 'page de Stripe, pas de PILIQI'),
    ('cette page est celle du prestataire', 'cette page est celle de Stripe'),
    ('Identifiant chez le prestataire', 'Identifiant chez Stripe'),
    ('Titulaire lu chez le prestataire', 'Titulaire lu chez Stripe'),
    ('Accès retiré chez le prestataire', 'Accès retiré chez Stripe'),
    ('Banque : versements du prestataire', 'Banque : versements de Stripe'),
    ('Versements du prestataire à affecter', 'Versements de Stripe à affecter'),
    ('versements du prestataire à affecter', 'versements de Stripe à affecter'),
    ('versement du prestataire à affecter', 'versement de Stripe à affecter'),
    ('versement du prestataire affecté', 'versement de Stripe affecté'),
    ('opération : versement du prestataire', 'opération : versement de Stripe'),
    ('Versement du prestataire de paiement en ligne', 'Versement de Stripe'),
    ('vers la charge du prestataire', 'vers la charge de Stripe'),
    ('saisi la charge du prestataire', 'saisi la charge de Stripe'),
    ('Notification du prestataire gardée', 'Notification de Stripe gardée'),
    ('Retour du prestataire : paiement', 'Retour de Stripe : paiement'),
    ('Référence du prestataire', 'Référence de Stripe'),
    ('(contestation chez le prestataire)', '(contestation chez Stripe)'),
    ('Votre prestataire vous dit', 'Stripe vous dit'),
    ('le prestataire a signalé', 'Stripe a signalé'),
    ('Le prestataire l’a signalé', 'Stripe l’a signalé'),
    ('tant que le prestataire ne l’a pas confirmé', 'tant que Stripe ne l’a pas confirmé'),
    ('remboursez-le chez votre prestataire', 'remboursez-le chez Stripe'),
]
NOM_FICTIF = 'Prestataire de paiement (fictif)'
# Le prestataire d'encaissement de l'éditeur (Q24.4, ouverte) reste fictif : N24.3, N24.9, EM24 ne changent pas.
HORS_STRIPE = re.compile(r'^images-module-24/(N24\.3|N24\.9|EM24)|^images-module-1d/images-module-24-(N24\.3|N24\.9|EM24)')
RX_PREST = re.compile(r'[Pp]restataire|PayPal|depuis (?:leur|sa|votre|ma|la) banque|Depuis ma banque|prestataire-fictif')
EXCL_PREST = re.compile(r'prestataire de paie|paie du prestataire|prestataire extérieur|prestataire établi|\[nom du prestataire\]|le prestataire porte|'
                        r'prestataires? (?:de|d.)(?! paiement)|prestataire d.encaissement|Prestataire d.encaissement|prestataire irlandais|un prestataire hors|'
                        r'confiée à un prestataire|Mention du prestataire|paie depuis sa banque|prestataire, compt')
STRIPE_PAGES = []
RESIDUS = []
for p in list(SUIV) + [x['page'] for x in PS['ecartees'] if x['raison'] == 'pas un écran']:
    if p in RETIREES_TOUTES or p.startswith('site-public/') or HORS_STRIPE.search(p) or not os.path.exists(EC + p):
        continue
    e = ecran_txt(p)
    reste = e
    trouve = False
    for a, b in STRIPE_PAIRES:
        if a in reste:
            trouve = True
            if p.endswith('index.html'):
                continue
            ajoute(p, 'U17', 'Changé', '« %s » → « %s »' % (a, b), STR, [])
            reste = reste.replace(a, b)
    if NOM_FICTIF in reste:
        trouve = True
        if not p.endswith('index.html'):
            ajoute(p, 'U17', 'Changé', '« %s » → « Stripe », partout où l’écran le nomme encore (%d fois)' % (NOM_FICTIF, reste.count(NOM_FICTIF)), STR, [])
        reste = reste.replace(NOM_FICTIF, 'Stripe')
    if re.search(r'\bPF Mobile Express', reste):
        trouve = True
        ajoute(p, 'U17', 'Changé', 'l’avatar « PF » de chaque compte de paiement en ligne → « ST »', STR + ' ; donnees-fixes-des-images.md l. 156', [])
        reste = re.sub(r'\bPF (?=Mobile Express)', 'ST ', reste)
    if trouve:
        STRIPE_PAGES.append(p)
    for m in RX_PREST.finditer(reste):
        w = reste[max(0, m.start() - 60):m.end() + 60]
        if not EXCL_PREST.search(w) and not p.endswith('index.html'):
            RESIDUS.append('%s : %s' % (p, w))
GAL_23 = 'images-module-23/index.html'
FACON[GAL_23] = ('galerie', 'galerie du dossier (pas un écran, aucune image) : corriger à sa place')
CH[GAL_23].append({'point': 'U17', 'etiquette': 'Changé', 'texte': 'Changé · « page du prestataire fictif » → « page de Stripe » ; « Page du prestataire de '
                   'paiement (fictif) » → « Page de Stripe » ; « La page du prestataire fictif, où le client paie. » → « La page de Stripe, où le client paie. »',
                   'regles': STR, 'erreurs': []})
CH[GAL_23].append({'point': 'U17', 'etiquette': 'Ajout', 'texte': 'Ajout · les entrées et les cartes des six nouveaux écrans du compte Stripe de la société '
                   '(N23.8 à N23.10), chacune avec ses quatre images, après celles de N23.7', 'regles': 'integrations-et-paiement-en-ligne.md l. 19 à l. 22 et l. 73 (QP1)',
                   'erreurs': []})
# N23.5 « Intégrations » : le compte Stripe de la société en tête
for p in ['images-module-23/N23.5-integrations-proprietaire.html', 'images-module-23/N23.5-integrations-administrateur.html']:
    ajoute(p, 'U17', 'Changé', '« PA Paiement en ligne Chaque établissement, l’état de son compte et ce qui n’est pas encore versé. » → « ST Paiement en ligne Le compte '
           'Stripe de la société, dont se sert chaque établissement qui n’a pas son propre compte, puis chaque établissement qui a le sien. »',
           'integrations-et-paiement-en-ligne.md l. 19 (QP1) ; donnees-fixes-des-images.md l. 170', [])
    if p.endswith('-administrateur.html'):
        ouvrir = ('sans « Ouvrir », comme les lignes des établissements : A. Bernard, administrateur de tous les établissements, lit la carte, et seul '
                  'le propriétaire ouvre la page d’un compte')
        regles_n235 = 'integrations-et-paiement-en-ligne.md l. 19 et l. 20 (QP1), l. 29 (le propriétaire seul) et l. 70 ; donnees-fixes-des-images.md l. 170'
    else:
        ouvrir = 'avec « Ouvrir » (vers N23.8-compte-de-la-societe-branche)'
        regles_n235 = 'integrations-et-paiement-en-ligne.md l. 19 et l. 20 (QP1) ; donnees-fixes-des-images.md l. 170'
    ajoute(p, 'U17', 'Ajout', 'en tête de la carte « Paiement en ligne », la ligne « ST Compte Stripe de la société · acct_…4K9D · Se servent de ce compte : Paris '
           '11e · Oberkampf, Rennes · Rénovation et les autres établissements sans compte propre · 0 paiement pas encore versé · Branché » ' + ouvrir +
           ' ; sous chaque ligne d’établissement d’avant, « Son propre compte »', regles_n235, [])
# Bande : une ligne dit que le prestataire est Stripe, sur chaque page qui change ou dont la bande attend encore Q23.1
RX_BANDE_STR = re.compile(r'Q23\.1\b|[Pp]restataire de paiement|prestataire fictif|PayPal|depuis (?:sa|leur|ma) banque')
LIGNE_STR = ('à la fin de la bande, une ligne dit que l’éditeur accepte Stripe (décision du 15/12/2026, Q23.1 close) : « le prestataire » et « Prestataire '
             'de paiement (fictif) » des lignes d’avant sont Stripe ; sa page ne propose que la carte bancaire, Apple Pay et Google Pay compris (QP2), ni le '
             'paiement depuis la banque ni PayPal ; les lignes d’avant ne sont pas réécrites')
for p in SUIV:
    if p in RETIREES_TOUTES or p.startswith('site-public/') or HORS_STRIPE.search(p):
        continue
    b = bande_txt(p)
    if RX_BANDE_STR.search(b) and (p in STRIPE_PAGES or re.search(r'Q23\.1\b[^.;]{0,40}attente', b)):
        ajoute(p, 'U17', 'Ajout', LIGNE_STR, STR, [])

# Nouveaux écrans du compte Stripe de la société (QP1 ; integrations-et-paiement-en-ligne.md l. 19 à l. 22 et l. 73)
QP1 = 'integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99)'
EN_TETE_SOC = ('Changé · l’espace « Établissement » → « Administration de la société » ; le sélecteur « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR » → '
               '« MO MOBILE EXPRESS SIREN 005 569 900 » ; le menu de l’établissement → le menu de l’espace de la société, « Intégrations » ouvert, comme sur '
               'N23.5-integrations-proprietaire')
INTRO = ('Changé · « Vos clients paient vos factures en ligne, par carte, depuis leur banque ou par PayPal. L’argent va directement sur le compte de Mobile Express '
         '· Montreuil · Croix-de-Chavaux chez Prestataire de paiement (fictif) : PILIQI ne le touche jamais et ne prend rien dessus. » → « Vos clients paient vos '
         'factures en ligne, par carte bancaire, Apple Pay et Google Pay compris. L’argent va directement sur le compte Stripe de SAS Mobile Express : PILIQI ne '
         'le touche jamais et ne prend rien dessus. »')
FRAIS = 'Changé · « Prestataire de paiement (fictif) vous facture ses frais » → « Stripe vous facture ses frais »'
LISTE_ETAB = ('Ajout · sous la carte du compte, la liste « Établissements » : Paris 11e · Oberkampf et Rennes · Rénovation « Se sert du compte de la société » ; '
              'Montreuil · Croix-de-Chavaux, Mobile Express · Vincennes et Mobile Express · Lyon « Son propre compte » (espace de la société, vu par le '
              'propriétaire, qui a accès à tous les établissements)')
NOUVEAUX = [
    ('images-module-23/N23.8-compte-de-la-societe-non-branche.html', 'images-module-23/N23.1-compte-non-branche.html',
     'page « Compte Stripe de la société » de l’espace de la société, ouverte depuis « Intégrations », vue par S. Haddad, propriétaire ; état d’avant le '
     '22/11/2027, jour où le compte de la société se branche (données fixes l. 170)',
     ['Changé · le titre de la page (balise title) → « Compte Stripe de la société : non branché »', EN_TETE_SOC, INTRO, FRAIS,
      'Changé · « PF Compte chez Prestataire de paiement (fictif) » → « ST Compte Stripe de la société »',
      'Changé · « Compte de Mobile Express · Montreuil · Croix-de-Chavaux, au nom de SAS Mobile Express » → « Compte de SAS Mobile Express, pour chaque '
      'établissement qui n’a pas son propre compte »',
      'Changé · « Brancher le compte de Mobile Express · Montreuil · Croix-de-Chavaux » → « Brancher le compte de la société »',
      LISTE_ETAB.replace('« Se sert du compte de la société »', '« Se servira du compte de la société »')]),
    ('images-module-23/N23.8-fenetre-brancher-le-compte-de-la-societe.html', 'images-module-23/N23.6-fenetre-brancher-le-compte.html',
     'fenêtre « Brancher le compte de la société », ouverte sur N23.8-compte-de-la-societe-non-branche par S. Haddad, propriétaire',
     ['Changé · la page derrière la fenêtre → celle de N23.8-compte-de-la-societe-non-branche (en-tête, espace « Administration de la société », menu de la '
      'société, carte « ST Compte Stripe de la société »)',
      'Changé · « Brancher le compte Mobile Express · Montreuil · Croix-de-Chavaux » → « Brancher le compte Stripe de SAS Mobile Express »',
      'Changé · « Vous allez sur le site de Prestataire de paiement (fictif) pour autoriser PILIQI à créer des pages de paiement sur le compte de Mobile Express · '
      'Montreuil · Croix-de-Chavaux. » → « Vous allez sur le site de Stripe pour autoriser PILIQI à créer des pages de paiement sur le compte de SAS Mobile '
      'Express. Chaque établissement qui n’a pas son propre compte s’en servira. »',
      'Changé · « PILIQI ne verra jamais votre mot de passe chez Prestataire de paiement (fictif). » → « PILIQI ne verra jamais votre mot de passe chez Stripe. »',
      'Changé · « Continuer vers Prestataire de paiement (fictif) » → « Continuer vers Stripe »']),
    ('images-module-23/N23.8-compte-de-la-societe-branche.html', 'images-module-23/N23.1-compte-branche.html',
     'page « Compte Stripe de la société » de l’espace de la société, branché, vue par S. Haddad, propriétaire',
     ['Changé · le titre de la page (balise title) → « Compte Stripe de la société : branché »', EN_TETE_SOC, INTRO, FRAIS,
      'Changé · « PF Compte chez Prestataire de paiement (fictif) » → « ST Compte Stripe de la société »',
      'Changé · « Compte de Mobile Express · Montreuil · Croix-de-Chavaux, au nom de SAS Mobile Express » → « Compte de SAS Mobile Express, pour chaque '
      'établissement qui n’a pas son propre compte »',
      'Changé · « Identifiant chez le prestataire acct_…7Q2F » → « Identifiant chez Stripe acct_…4K9D »',
      'Changé · « Titulaire lu chez le prestataire » → « Titulaire lu chez Stripe »',
      'Changé · « Branché le 15/11/2027 à 09:02 par S. Haddad » → « Branché le 22/11/2027 à 10:05 par S. Haddad »',
      'Changé · « Dernière notification reçue 03/12/2027 à 08:47 » → « Dernière notification reçue 02/12/2027 à 16:41 »', LISTE_ETAB]),
    ('images-module-23/N23.8-fenetre-couper-le-compte-de-la-societe.html', 'images-module-23/N23.6-fenetre-couper-le-compte.html',
     'fenêtre « Couper le compte de la société », ouverte sur N23.8-compte-de-la-societe-branche par S. Haddad, propriétaire',
     ['Changé · la page derrière la fenêtre → celle de N23.8-compte-de-la-societe-branche',
      'Changé · « Couper le compte Mobile Express · Montreuil · Croix-de-Chavaux » → « Couper le compte Stripe de la société »',
      'Changé · « Les liens ouverts se ferment et aucun nouveau ne s’ouvre. » → « Les liens ouverts de tous les établissements qui se servent de ce compte '
      'se ferment (Paris 11e · Oberkampf, Rennes · Rénovation) et aucun nouveau ne s’ouvre. Les établissements qui ont leur propre compte le gardent. »']),
    ('images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe.html', 'images-module-23/N23.1-compte-branche.html',
     'page « Paiement en ligne » de Paris 11e · Oberkampf, qui se sert du compte Stripe de la société, vue par S. Haddad, propriétaire ; aucun texte ne dit que '
     'le compte sert à d’autres établissements (l. 21)',
     ['Changé · le titre de la page (balise title) → « Paiement en ligne : compte de la société »',
      'Changé · « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR » → « PA Paris 11e · Oberkampf MOBILE EXPRESS · PAR »',
      'Changé · « Paiement en ligne Mobile Express · Montreuil · Croix-de-Chavaux » → « Paiement en ligne Mobile Express · Paris 11e · Oberkampf »',
      INTRO, FRAIS,
      'Retiré · les onglets « Compte Notifications Versements » → aucun onglet : les notifications et les versements du compte de la société se lisent dans '
      'l’espace de la société (l. 21 et l. 72)',
      'Changé · « PF Compte chez Prestataire de paiement (fictif) » → « ST Compte chez Stripe »',
      'Changé · « Compte de Mobile Express · Montreuil · Croix-de-Chavaux, au nom de SAS Mobile Express » → « Compte de la société SAS Mobile Express, branché '
      'dans Intégrations de l’espace de la société »',
      'Changé · « Identifiant chez le prestataire acct_…7Q2F » → « Identifiant chez Stripe acct_…4K9D »',
      'Changé · « Titulaire lu chez le prestataire » → « Titulaire lu chez Stripe »',
      'Changé · « Branché le 15/11/2027 à 09:02 par S. Haddad » → « Branché le 22/11/2027 à 10:05 par S. Haddad »',
      'Retiré · « Dernière notification reçue 03/12/2027 à 08:47 » → aucune ligne (une notification du compte de la société peut venir d’un autre '
      'établissement)',
      'Changé · « Changer le secret des notifications Couper le compte » → « Brancher un autre compte pour cet établissement » (propriétaire seul ; le compte '
      'de la société se coupe à Intégrations)']),
    ('images-module-23/N23.10-banque-versement-du-compte-de-la-societe.html', 'images-module-23/E23.7-banque-versements-du-prestataire.html',
     '« Banque » de la société, vue par S. Haddad, propriétaire, le 06/12/2027 (état illustratif, données fixes l. 170) : un versement du compte de la société '
     'avec ses paiements établissement par établissement ; le reste de l’écran garde les chiffres du 03/12/2027 (E23.7)',
     ['Changé · le titre de la page (balise title) → « Banque : versement du compte Stripe de la société »',
      'Changé · « 2 versements du prestataire à affecter. » → « 3 versements de Stripe à affecter. »',
      'Changé · « Versements du prestataire à affecter » → « Versements de Stripe à affecter »',
      'Ajout · en tête de la carte, la ligne « VERS-4K9D-1206 Compte de la société · 06/12/2027 1 518,40 € 0,00 € 23,53 € 1 494,87 € Affecter », et sous elle '
      'ses paiements établissement par établissement : « Paris 11e · Oberkampf 2 paiements 318,40 € » ; « Rennes · Rénovation 1 paiement 1 200,00 € »',
      'Ajout · en tête des opérations, « 06/12/2027 VIR SEPA Stripe · VERS-4K9D-1206 + 1 494,87 € À affecter – Affecter »',
      'Changé · « VIR SEPA Prestataire de paiement (fictif) » → « VIR SEPA Stripe » (deux fois)']),
]
NOUVEAUX_ECRANS = []
for pg, depart, quoi, chs in NOUVEAUX:
    FACON[pg] = ('nouveau', 'nouvel écran à créer depuis %s (recopié, puis changé comme dit ; la page de départ ne change pas) ; première ligne de bande '
                 '« Nouvel écran · %s », puis une ligne par changement, chacune avec sa règle ; quatre images' % (depart, quoi))
    ORIGINE[pg] = depart
    NOUVEAUX_ECRANS.append({'page': pg, 'depart': depart, 'ce_qui_se_montre': quoi})
    CH[pg].append({'point': 'U17', 'etiquette': 'Ajout', 'texte': 'Ajout · nouvel écran : %s' % quoi, 'regles': QP1, 'erreurs': []})
    for t in chs:
        CH[pg].append({'point': 'U17', 'etiquette': t.split(' · ', 1)[0], 'texte': t, 'regles': QP1, 'erreurs': []})


# ------------------------------------------------------------------ copies (même lot, juste après leur source)
def copies_de(pg):
    """Copies identiques d'une page du plan : celles de sa source suivie (page d'origine pour une page à part à créer)."""
    if FACON.get(pg, ('',))[0] in ('nouveau', 'retiree'):
        return []   # un nouvel écran n'a pas de copie ; la copie d'une page retirée est elle-même retirée (son entrée à elle)
    src = ORIGINE.get(pg, pg)
    return [c for c in COPIES.get(src, []) if c != pg and c not in RETIREES_TOUTES] + (
        [c for c in COPIES.get(pg, []) if c != pg and c not in RETIREES_TOUTES] if src != pg else [])


# ------------------------------------------------------------------ vérification : le texte d'avant « → » est à l'écran
def avant_fleches(texte):
    """Textes entre guillemets qui précèdent chaque « → », dans le même segment (le segment commence après « → » ou « ; »)."""
    out = []
    corps = texte.split(' · ', 1)[1] if ' · ' in texte else texte
    morceaux = corps.split('→')
    for k, m in enumerate(morceaux[:-1]):
        seg = re.split(r' ; ', m)[-1] if k else m
        seg = seg.split('»', 1)[1] if k and seg.count('»') > seg.count('«') else seg
        out += [ns(x) for x in re.findall(r'«\s*([^«»]+?)\s*»', seg)]
    return out


problemes = []
for pg, chs in CH.items():
    src = ORIGINE.get(pg, pg)
    e = ecran_txt(src)
    for c in chs:
        if not re.match(r'^(Changé|Retiré|Ajout|Données fixes) · ', c['texte']):
            problemes.append('%s : étiquette « %s »' % (pg, c['texte'][:30]))
        if c['texte'].startswith('Ajout · à la fin de la bande'):
            continue
        for a in avant_fleches(c['texte']):
            if a not in e:
                problemes.append('%s : « %s » pas à l’écran' % (pg, a[:90]))

# ------------------------------------------------------------------ catalogue W, lots
ordre_point = list(POINTS)
cat = collections.OrderedDict()
for pg in sorted(CH, key=lambda x: (min(ordre_point.index(c['point']) for c in CH[x]), x)):
    for c in CH[pg]:
        cat.setdefault(c['texte'], {'point': c['point'], 'etiquette': c['etiquette'], 'regles': c['regles'], 'pages': [], 'erreurs': []})
        k = cat[c['texte']]
        k['pages'].append(pg)
        k['erreurs'] += [i for i in c['erreurs'] if i not in k['erreurs']]
WID = {}
for n, t in enumerate(cat, 1):
    WID[t] = 'W%02d' % n if n < 100 else 'W%d' % n


def compte(pg):
    src = ORIGINE.get(pg, pg)
    x = SUIV.get(src) or {}
    return x.get('compte', '') or '—'


unites = []
deja = set()
for pg in sorted(CH, key=lambda x: (min(ordre_point.index(c['point']) for c in CH[x]), (SUIV.get(ORIGINE.get(x, x)) or {}).get('partie') or 0, x)):
    if pg in deja:
        continue
    fa, ft = FACON[pg]
    if fa == 'retiree' and any(pg in cs and s in CH and FACON[s][0] == 'retiree' for s, cs in COPIES.items()):
        continue   # copie d'une page retirée : elle suit sa source, dans son lot
    u = [{'page': pg, 'compte': compte(pg), 'facon': fa, 'facon_texte': ft, 'points': sorted({c['point'] for c in CH[pg]}),
          'ids': [WID[c['texte']] for c in CH[pg]], 'changements': [{'texte': c['texte'], 'regles': c['regles'], 'erreurs': c['erreurs']} for c in CH[pg]]}]
    deja.add(pg)
    for cp in copies_de(pg):
        if cp in deja:
            continue
        u.append({'page': cp, 'compte': compte(pg), 'facon': 'copie',
                  'facon_texte': 'copie : recopier depuis %s une fois corrigée (même lot, après elle), avec ses quatre images WebP' % pg,
                  'points': u[0]['points'], 'ids': u[0]['ids'],
                  'changements': [{'texte': c['texte'], 'regles': c['regles'], 'erreurs': []} for c in CH[pg]]})
        deja.add(cp)
    if fa == 'retiree':   # une page retirée et ses copies (retirées aussi) vont dans le même lot, à la suite
        for cp in COPIES.get(pg, []):
            if cp in CH and cp not in deja:
                u.append({'page': cp, 'compte': compte(cp), 'facon': FACON[cp][0], 'facon_texte': FACON[cp][1], 'points': sorted({c['point'] for c in CH[cp]}),
                          'ids': [WID[c['texte']] for c in CH[cp]],
                          'changements': [{'texte': c['texte'], 'regles': c['regles'], 'erreurs': c['erreurs']} for c in CH[cp]]})
                deja.add(cp)
    unites.append(u)
lots = collections.OrderedDict()
cur, n = [], 1
NOUVELLE_PORTEE = ordre_point.index('U16')   # les pages qui n'entrent au plan que par U16 ou U17 ont leurs propres lots
for u in unites:
    if len(u) > 35:
        raise SystemExit('unité de plus de 35 pages : %s' % u[0]['page'])
    neuve = min(ordre_point.index(pt) for pt in u[0]['points']) >= NOUVELLE_PORTEE
    vieille = any(min(ordre_point.index(pt) for pt in x['points']) < NOUVELLE_PORTEE for x in cur)
    if len(cur) + len(u) > 35 or (neuve and vieille):
        lots['U%d' % n] = cur
        n += 1
        cur = []
    cur += u
if cur:
    lots['U%d' % n] = cur
for k, xs in lots.items():
    for x in xs:
        x['lot'] = k
toutes = [x['page'] for xs in lots.values() for x in xs]
assert len(toutes) == len(set(toutes)), 'page dans deux lots'
catalogue = [{'id': WID[t], 'point': v['point'], 'etiquette': v['etiquette'], 'texte': t, 'regles': v['regles'], 'pages': len(v['pages']),
              'erreurs': v['erreurs']} for t, v in cat.items()]
couvertes = {i for v in cat.values() for i in v['erreurs']}
en_question = {i for v in QUESTIONS.values() for i in v}
sans_issue = [i for i in ERR if i not in couvertes and i not in en_question]
# Lignes « - Pages retirées » : une par dossier et par lot (pages.py les lit dans tout LISEZMOI*.md du dossier)
POURQUOI_RET = {'U14': ('achats-et-stock.md l. 119, Q19.2 bis', 'PILIQI ne fait aucun transfert de marchandises entre établissements'),
                'U16': ('api-et-webhooks.md l. 21 ; outillage.md l. 30', 'l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026)')}
lignes_ret = collections.OrderedDict()
for k, xs in lots.items():
    par = collections.OrderedDict()
    for x in xs:
        if x['facon'] != 'retiree':
            continue
        d, b = x['page'].split('/', 1)
        f = '%s/%s' % (d, 'LISEZMOI-ECH-%s.md' % k if d == 'images-module-1d' else 'LISEZMOI.md')
        par.setdefault((f, x['points'][0]), []).append(b)
    for (f, pt), noms in par.items():
        src, pq = POURQUOI_RET[pt]
        lignes_ret.setdefault(k, collections.OrderedDict())[f] = ('- Pages retirées (%s) : %s : %s ; ces pages restent dans le dossier, ne se suivent plus et '
                                                                 'ne se codent pas.' % (src, ', '.join('`%s`' % b for b in noms), pq))
for k, xs in lots.items():
    for x in xs:
        if x['facon'] == 'retiree':
            d = x['page'].split('/')[0]
            f = next(f for f in lignes_ret[k] if f.startswith(d + '/'))
            x['facon_texte'] = x['facon_texte'] + ' ; ligne à écrire dans %s : voir « lignes_lisezmoi_pages_retirees » (lot %s)' % (f, k)
plan = {'base': 'f521a7a1 + dossier de travail de l’étude U (résultats controles/resultats/2026-12-14-U0)', 'lots': lots, 'nombre_de_pages': len(toutes),
        'changements': catalogue, 'questions': {k: v for k, v in QUESTIONS.items()}, 'pages_retirees': sorted(RETIREES_TOUTES), 'ligne_lisezmoi_pages_retirees': LIGNE_LISEZMOI, 'lignes_lisezmoi_pages_retirees': lignes_ret,
        'nouveaux_ecrans': NOUVEAUX_ECRANS,
        'erreurs_sans_issue': sans_issue}
json.dump(plan, open(R + 'etude-u/plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(ERR, open(R + 'etude-u/erreurs-U0.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
fa = collections.Counter(x['facon'] for xs in lots.values() for x in xs)
print('erreurs', len(ERR), '; couvertes par un changement', len(couvertes), '; en question', len(en_question), '; sans issue', len(sans_issue))
print('pages', len(toutes), '; lots', len(lots), '; façons', dict(fa), '; changements W', len(catalogue))
print('vérification du texte d’avant « → » :', len(problemes), 'problème(s)')
for x in problemes:
    print('  ', x)
print('mentions du prestataire non couvertes :', len(RESIDUS))
for x in RESIDUS:
    print('  ', x[:220])
api_reste = [p for p in SUIV if p not in RETIREES_TOUTES and not p.startswith('site-public/') and re.search(r'\bAPI\b|[Ww]ebhook', ecran_txt(p))
             and not any(c['point'] == 'U16' for c in CH.get(cible(p)[0], []) + CH.get(p, []))]
print('pages avec l’API à l’écran sans changement U16 :', len(api_reste))
for x in api_reste:
    print('  ', x)
print('pages par point :', dict(collections.Counter(pt for xs in lots.values() for x in xs for pt in x['points'])))
print('lots :', ', '.join('%s %d' % (k, len(v)) for k, v in lots.items()))
