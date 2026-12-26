"""Lecture des documents (numéros de série) sur les écrans : chaque fois qu'un numéro paraît avec sa date, son client,
son montant TTC, son type ou son état, une observation. Utilisé par registre.py, c-documents.py, c-ordre.py et c-dates.py.

Les lectures sont structurées (cellule d'un tableau lue par l'en-tête de sa colonne, paire libellé et valeur d'une fiche
dont le titre porte un seul numéro, phrase « <numéro> du <date> ») : jamais un montant ou une date pris au hasard dans
le texte.
"""
import re

import commun as c

# séries de PILIQI (documents-de-vente.md l. 28 à 33 ; caisse-et-clotures.md ; achats sans règle de série, l. 126 des données fixes)
NUM = re.compile(r'(?<![A-Z0-9-])(FAC|AV|TK|DEV|RAC|RP|RR|IND|ACC|CTR|Z|CLM|CLE|ACH|AVF|PAI|RES)-([A-Z0-9]{2,4})-(\d{4})-(\d{6})(?![\d-])')
TYPES = {'FAC': 'facture', 'AV': 'avoir', 'TK': 'ticket', 'DEV': 'devis', 'RAC': 'reçu d’acompte', 'RP': 'reçu de paiement',
         'RR': 'reçu de remboursement', 'IND': 'reçu d’indemnité', 'ACC': 'acceptation en ligne', 'CTR': 'contrat de location',
         'Z': 'ticket Z', 'CLM': 'clôture du mois', 'CLE': 'clôture de l’exercice', 'ACH': 'facture d’achat', 'AVF': 'avoir fournisseur',
         'PAI': 'paiement', 'RES': 'restitution'}
# mots du type montrés à l'écran (colonne « Type », titre d'une fiche)
MOTS_TYPE = [
    (r'^facture d.achat', 'ACH'), (r'^avoir fournisseur|^avoir du fournisseur', 'AVF'),
    (r'^facture( d.acompte| de situation| rectificative)?\b', 'FAC'), (r'^avoir\b', 'AV'), (r'^ticket z\b|^clôture du jour', 'Z'),
    (r'^ticket\b', 'TK'), (r'^devis\b', 'DEV'), (r'^reçu d.acompte', 'RAC'), (r'^reçu de paiement', 'RP'), (r'^contrat\b', 'CTR'),
]
SERIES_REGLEES = {'FAC', 'TK', 'AV', 'RP', 'RR', 'RAC', 'IND', 'ACC', 'DEV', 'CTR'}

H_DATE = re.compile(r'^(Date|Date facture|Date d.émission|Émise? le|Émis le|Créée? le|Créé le|Journée|Date du document)\s*[↓↑]?$', re.I)
H_NUM = re.compile(r'^(Numéro|N°|N° PILIQI|Facture|Devis|Avoir|Document|Ticket|Pièce|Contrat|Clôture|Clôture du jour|Clôture du mois|Reçu|Acompte|Fournisseur et n°)\s*[↓↑]?$', re.I)
H_TTC = re.compile(r'^(TTC|Total TTC|Montant TTC|Montant)\s*[↓↑]?$', re.I)
H_CLIENT = re.compile(r'^(Client|Tiers|Client ou tiers)\s*[↓↑]?$', re.I)
H_FOURN = re.compile(r'^(Fournisseur)\s*[↓↑]?$', re.I)
H_ETAT = re.compile(r'^(État|Statut|Etat)\s*[↓↑]?$', re.I)
H_TYPE = re.compile(r'^(Type|Nature)\s*[↓↑]?$', re.I)
# tableaux d'événements sur un document : leur date n'est pas celle du document
H_EVENEMENT = re.compile(r'^(Action|Auteur|Catégorie|Destinataire|Mode|Montant encaissé|Reçu le|Méthode|Instant|Signature|Séquence|Âge|'
                         r'Affectée à|Opérateur|Horodatage|Date et heure|Date \(heure de Paris\)|Payé|Imputé|Montant imputé|'
                         r'Documents réglés|Documents crédités|Facture d.achat|Débit|Crédit|Lettre|Solde|Échéance|Prochaine échéance|Retenue)', re.I)
DATE_DANS = re.compile(r'(?:Créée?|Créé|Émise?|Émis|Datée?)\s+le\s+(\d{2}/\d{2}/\d{4})')


def type_du_mot(s):
    s = c.ns(s).strip().lower()
    for rx, t in MOTS_TYPE:
        if re.search(rx, s):
            return t
    return None


def cle(m):
    return m.group(0)


def en_tetes(t, l):
    cols = t['cols']
    dl = l.get('dl') or []
    out = []
    for i in range(len(l['c'])):
        h = dl[i] if i < len(dl) and dl[i] else (cols[i] if i < len(cols) else '')
        out.append(c.ns(h).replace('↕', '').strip())
    return out


def date_de(s):
    m = c.DATE.search(c.ns(s))
    return '%02d/%s/%s' % (int(m.group(1)), m.group(2), m.group(3)) if m else None


# Une autre référence (bordereau « PABLO-2027-1182 », dossier…) écrite avant le numéro PILIQI dans la même cellule : le numéro est
# un document cité par la ligne, pas sa clé.
REF_AVANT = re.compile(r'(?<![A-Za-z0-9-])[A-Z]{2,}[A-Z0-9]*-\d{4}-\d+(?![\d-])')


def observations(page, v):
    """Liste d'observations {num, prefixe, code, annee, n, date, ttc, client, fournisseur, etat, etat_pastille, type_ecran, ou, texte}."""
    obs = []
    for ti, t in enumerate(v.get('tableaux', [])):
        cols = [c.ns(x).strip() for x in t['cols']]
        evenement = any(H_EVENEMENT.match(h) for h in cols if h)
        for li, l in enumerate(t['lignes']):
            cells = l['c']
            if len(cells) < 2:
                continue
            hs = en_tetes(t, l)
            prim = None
            for i, x in enumerate(cells):
                m = NUM.search(c.ns(x))
                if m:
                    prim = (i, m)
                    break
            if not prim:
                continue
            i0, m = prim
            lie = bool(REF_AVANT.search(c.ns(cells[i0])[:m.start()]))
            if i0 < len(hs) and hs[i0] and not H_NUM.match(hs[i0]):
                evenement = True  # le numéro n'est pas la clé de la ligne (aperçu, imputation…) : ni date ni montant lus
            elif lie:
                evenement = True  # le numéro suit une autre référence dans sa cellule (bordereau, dossier) : la ligne est celle de cette référence
            else:
                evenement = any(H_EVENEMENT.match(h) for h in cols if h)
            o = {'num': m.group(0), 'prefixe': m.group(1), 'code': m.group(2), 'annee': m.group(3), 'n': int(m.group(4)),
                 'ou': 'tableau %d, ligne %d' % (ti + 1, li + 1), 'texte': ' | '.join(cells)[:300], 'colonnes': hs, 'evenement': evenement,
                 'pastilles': l.get('p', [])}
            # date : colonne « Date », sinon « Créé le … » dans la cellule du numéro (pas dans un tableau d'événements)
            if not evenement:
                for i, h in enumerate(hs):
                    if H_DATE.match(h) and i != i0:
                        d = date_de(cells[i])
                        if d:
                            o['date'] = d
                            o['date_texte'] = cells[i]
                            break
                if 'date' not in o:
                    md = DATE_DANS.search(c.ns(cells[i0]))
                    if md:
                        o['date'] = md.group(1)
                        o['date_texte'] = cells[i0]
                for i, h in enumerate(hs):
                    if H_TTC.match(h) and i != i0:
                        mm = c.montants(cells[i]) or ([c.centimes(cells[i])] if c.centimes(cells[i]) is not None else [])
                        if mm:
                            o['ttc'] = mm[0]
                            o['ttc_texte'] = cells[i]
                            break
            for i, h in enumerate(hs):
                if lie:
                    break  # le client de la ligne est celui de la référence qui la mène, pas celui du document cité
                if H_CLIENT.match(h) and i != i0 and cells[i].strip() not in ('', '—', '–'):
                    o['client'] = c.ns(cells[i]).strip()
                    break
            for i, h in enumerate(hs):
                if H_FOURN.match(h) and i != i0 and cells[i].strip() not in ('', '—', '–'):
                    o['fournisseur'] = c.ns(cells[i]).strip()
                    break
            for i, h in enumerate(hs):
                if H_ETAT.match(h) and i != i0:
                    tx = c.ns(cells[i]).strip()
                    if not tx or tx in ('—', '–'):
                        break
                    ps = [p for p in l.get('p', []) if p[0] and tx.startswith(p[0])]
                    if ps:
                        o['etat'] = ps[0][0]
                        o['etat_pastille'] = ps[0][1]
                        o['etat_couleur'] = ps[0][2]
                    else:
                        o['etat'] = tx
                        o['etat_pastille'] = None
                    o['etat_cellule'] = tx
                    break
            for i, h in enumerate(hs):
                if H_TYPE.match(h) and i != i0:
                    tt = type_du_mot(cells[i])
                    if tt:
                        o['type_ecran'] = c.ns(cells[i]).strip()
                        o['type_prefixe_ecran'] = tt
                    break
            obs.append(o)
    # fiche : titre qui porte un seul numéro
    for h in v.get('h1', []):
        ms = list(NUM.finditer(c.ns(h)))
        if len(ms) != 1:
            continue
        m = ms[0]
        o = {'num': m.group(0), 'prefixe': m.group(1), 'code': m.group(2), 'annee': m.group(3), 'n': int(m.group(4)), 'ou': 'titre de la fiche',
             'texte': h[:200], 'evenement': False}
        tt = type_du_mot(h)
        if tt:
            o['type_ecran'] = h[:60]
            o['type_prefixe_ecran'] = tt
        for k, val in v.get('paires', []):
            k2 = c.ns(k).strip()
            if re.match(r'^(Date d.émission|Émise? le|Émis le|Date du document|Date de la facture|Date)$', k2, re.I) and 'date' not in o:
                d = date_de(val)
                if d:
                    o['date'] = d
                    o['date_texte'] = '%s : %s' % (k2, val)
            elif re.match(r'^(Client)$', k2, re.I) and 'client' not in o:
                o['client'] = c.ns(val).strip()[:120]
            elif re.match(r'^(Total TTC|Montant TTC|TTC)$', k2, re.I) and 'ttc' not in o:
                mm = c.montants(val)
                if mm:
                    o['ttc'] = mm[0]
                    o['ttc_texte'] = '%s : %s' % (k2, val)
        obs.append(o)
    # phrase « <numéro> du <date> »
    for m in re.finditer(NUM.pattern + r'\s+du\s+(\d{2}/\d{2}/\d{4})(?!\s+(?:au|à)\s+\d)', c.ns(v.get('ecran', ''))):
        obs.append({'num': m.group(0).split(' du ')[0].strip(), 'prefixe': m.group(1), 'code': m.group(2), 'annee': m.group(3), 'n': int(m.group(4)),
                    'ou': 'texte', 'texte': m.group(0), 'date': m.group(5), 'date_texte': m.group(0), 'evenement': False})
    return obs


MAUVAISES_FORMES = [
    (re.compile(r'(?<![A-Z0-9-])(FAC|AV|TK|DEV|RAC|RP|RR|IND|ACC|CTR)-([A-Z0-9]{2,4})-(\d{4})-(\d{1,5}|\d{7,})(?![\d-])'),
     'numéro sur six chiffres (« TK-MTR-2027-000123 »)', 'documents-de-vente.md l. 33'),
    (re.compile(r'(?<![A-Z0-9-])T-([A-Z]{3})-(\d{4})-(\d+)(?![\d-])'), 'préfixe « TK » des tickets, numéro sur six chiffres', 'documents-de-vente.md l. 29 et l. 33'),
    (re.compile(r'(?<![A-Z0-9-])Z-([A-Z0-9]{2,4})-(\d{4})-(\d{1,5}|\d{7,})(?![\d-])'), 'ticket Z numéroté dans l’année sur six chiffres', 'donnees-fixes-des-images.md l. 105'),
    (re.compile(r'(?<![A-Z0-9-])F20\d\d-0\d{3}(?![\d-])'), 'série « FAC-ATM-2027-… » sur six chiffres, jamais « F2027-0NNN »', 'donnees-fixes-des-images.md l. 122'),
    (re.compile(r'(?<![A-Z0-9-])FAC-LYS-'), 'factures d’honoraires numérotées « FAC-CAB-2027-… », jamais « FAC-LYS-… »', 'donnees-fixes-des-images.md l. 88'),
    (re.compile(r'(?<![A-Z0-9-])CE-\d'), 'aucun numéro « CE-… » n’existe', 'donnees-fixes-des-images.md l. 120'),
    (re.compile(r'(?<![A-Z0-9-])FA-2027-0912(?![\d-])'), '« FA-2027-0912 » n’existe pas', 'donnees-fixes-des-images.md l. 100'),
]
