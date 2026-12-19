"""Plan à part des caisses de SAS Mobile Express : fabrique, page par page, les changements « texte d'avant » → « texte d'après ».

Chaque texte d'avant est pris tel quel sur l'écran de la page aujourd'hui (même lecture que etude-v/verif/porte-lot-v.py : bande
« annotation », scripts, styles, svg et title ôtés, balises lues comme des espaces, « · » lu comme un espace) ; chaque texte d'après
vient de donnees-caisses.json (scripts/generer_caisses.py). Écrit plan-brut.json (lu par ecrire_plan.py) et o-paires.txt."""
import html as H
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cibles as C  # noqa: E402

ICI = C.ICI
D = json.load(open(ICI + 'donnees-caisses.json', encoding='utf-8'))
M = D['montreuil']
LC, LV, LP, RG = M['liste_clotures'], M['liste_ventes'], M['liste_paiements'], M['registre']
ZN = {int(z['numero'][-6:]): z for z in M['jours']}
Z258 = M['z258']


# ------------------------------------------------------------------ lecture de l'écran (comme la porte des lots)
def ecran(rel):
    t = open(C.EC + rel, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<aside\b[^>]*\bclass="[^"]*annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = H.unescape(t).replace('\u202f', ' ').replace('\u00a0', ' ').replace('·', ' ')
    return re.sub(r'\s+', ' ', t).strip()


def sep(s):
    return re.sub(r'\s+', ' ', s.replace('·', ' ').replace('\u202f', ' ').replace('\u00a0', ' ')).strip()


# ------------------------------------------------------------------ montants
def E(c):
    s = '− ' if c < 0 else ''
    c = abs(c)
    return s + '{:,}'.format(c // 100).replace(',', ' ') + ',%02d €' % (c % 100)


def Eb(c):
    """Montant sans « € » (grands livres)."""
    return E(c)[:-2]


def N(x):
    return '{:,}'.format(x).replace(',', ' ')


def tva(c):
    return (c * 40 + 120) // 240 if c >= 0 else -((-c * 40 + 120) // 240)


def ht(c):
    return c - tva(c)


MT = r'−? ?\d{1,3}(?: \d{3})*,\d\d €'
MODES = {'CB': 'Carte bancaire', 'ESP': 'Espèces', 'CHQ': 'Chèque', 'VIR': 'Virement', 'EN_LIGNE': 'Paiement en ligne'}

R = dict(
    np35='nouveau-piliqi.md l. 35 (zéro erreur)', e17='ecrans.md l. 17 (écrans de la maquette unique gardés tels quels, complétés sans en retirer ni en changer une partie) ; nouveau-piliqi.md l. 35 (ils se vérifient par leur page à part de images-module-1d, que le code suit)',
    e33='ecrans.md l. 33 (une liste charge sa période, le mois en cours au départ ; une autre période ouvre une nouvelle page)', d36='developpement.md l. 36 (listes par pages)', d94='developpement.md l. 94 (grand livre, 50 lignes par page)',
    c27='charges-et-tva.md l. 27 (liste des charges, 50 par page)', l17='caisse-et-clotures.md l. 18 (ventes et encaissements d’une caisse personnelle au nom du vendeur ; muette sur les factures aux professionnels réglées par virement hors de la caisse, QM117 a)',
    l47='caisse-et-clotures.md l. 47 (un Z chaque jour, dimanches compris)', l49='caisse-et-clotures.md l. 49 (toutes les ventes et leurs règlements dans les clôtures et les grands totaux)',
    l51='caisse-et-clotures.md l. 51 (ventes aux particuliers par taux, leur net)', l52='caisse-et-clotures.md l. 52 (lignes sur la marge)',
    l53='caisse-et-clotures.md l. 53 (acomptes)', l54='caisse-et-clotures.md l. 54 (factures aux professionnels et leurs avoirs, à titre d’information)',
    l55='caisse-et-clotures.md l. 55 (débours, taxe de séjour, dépôts de garantie)', l57='caisse-et-clotures.md l. 57 (encaissements par mode, dans la clôture du jour de la saisie)',
    l58='caisse-et-clotures.md l. 58 (crédits d’avoir utilisés et remboursements)', l59='caisse-et-clotures.md l. 59 (grands totaux après le dernier document)',
    l65='caisse-et-clotures.md l. 65 (la clôture du mois ou de l’exercice additionne ses clôtures)', l68='caisse-et-clotures.md l. 68 (réel : avoirs en moins ; absolu : avoirs en plus)',
    l73='caisse-et-clotures.md l. 73 (crédits d’avoir utilisés, remboursements par mode)', l81='caisse-et-clotures.md l. 81 (aperçu de l’e-reporting)',
    p21='paiements-et-avoirs.md l. 21 (date de réception au plus tard le jour de la saisie)', dv27='documents-de-vente.md l. 27 (séries par établissement et par année)',
    i17='integrations-et-paiement-en-ligne.md l. 17 (Stripe accepté)',
    f112='donnees-fixes l. 112 (premières ventes le 20/03/2027, rang du Z)', f124='donnees-fixes l. 124 (série FAC-MTR-2027)', f125='donnees-fixes l. 125 (DEV et RAC)',
    f131='donnees-fixes l. 131 (AV-MTR-2027-000033 à 000041)', f144='donnees-fixes l. 144 (tickets de Paris 11e)', f146='donnees-fixes l. 146 (tickets du 27/11 au 03/12)',
    f149='donnees-fixes l. 149 (charges de novembre, grands livres)', f150='donnees-fixes l. 150 (grands totaux de Montreuil)', f170='donnees-fixes l. 170 (Stripe de Montreuil branché le 15/11/2027)',
    f194='donnees-fixes l. 194 (tickets 8184 à 8192)', qm91='QM91 a (extraits des charges et des grands livres)', qm95='QM95 a (sur une page à part, le nombre suit les lignes montrées)',
    qm96='QM96 a (plan à part des caisses)',
)


def rg(*k):
    return ' ; '.join(R[x] if x in R else x for x in k)


# ------------------------------------------------------------------ changements d'une page
class Page:
    def __init__(self, cible, source, facon, ftxt):
        self.cible, self.source, self.facon, self.ftxt = cible, source, facon, ftxt
        self.S = ecran(source)
        self.V = re.sub(r'\s+', ' ', T.get(source, {}).get('main', ''))
        self.ch = []
        self.groupes = []
        self.ecarts = []

    def paire(self, rx, f, regles, erreurs, note='', avant='Changé'):
        """Toutes les occurrences de rx à l'écran, chacune remplacée par f(m) ; une seule ligne de changement."""
        vues, pp = set(), []
        for m in re.finditer(rx, self.S):
            a = m.group(0)
            b = f(m)
            if b is None or sep(b) == sep(a) or a in vues:
                continue
            vues.add(a)
            pp.append((a, b))
        if pp:
            self.ch.append(dict(texte='%s · %s%s' % (avant, ' ; '.join('« %s » → « %s »' % x for x in pp), (' (%s)' % note) if note else ''),
                                regles=regles, erreurs=erreurs))
        return pp

    def fixe(self, a, b, regles, erreurs, note=''):
        if sep(a) == sep(b):
            return False
        if sep(a) not in self.S:
            self.ecarts.append(a)
            return False
        self.ch.append(dict(texte='Changé · « %s » → « %s »%s' % (a, b, (' (%s)' % note) if note else ''), regles=regles, erreurs=erreurs))
        return True

    def ajout(self, texte, regles, erreurs):
        self.ch.append(dict(texte='Ajout · ' + texte, regles=regles, erreurs=erreurs))

    def retire(self, elems, note, regles, erreurs):
        el = [x for x in elems if sep(x) in self.S]
        if el:
            self.ch.append(dict(texte='Retiré · %s → (%s)' % (' ; '.join('« %s »' % x for x in el), note), regles=regles, erreurs=erreurs))


def pied(p, n, total_lignes, regles, erreurs, note=''):
    """Pied « Affichage de 1 à n sur N résultats »."""
    nouveau = 'Affichage de 1 à %s sur %s résultat%s' % (N(n), N(total_lignes), 's' if total_lignes > 1 else '')
    return p.paire(r'Affichage de \d+ à \d+ sur [\d ]+? résultats?\b', lambda m: nouveau, regles, erreurs, note)


def barre(p, nb_pages, regles, erreurs):
    if nb_pages <= 1:
        return p.paire(r'(?<=€ )(?:\d+ )+(?:… \d+ )?Suivant', lambda m: None, regles, erreurs)
    nouveau = ('1 2 3 … %d Suivant' if nb_pages > 4 else ' '.join(str(i) for i in range(1, nb_pages + 1)) + ' Suivant') % nb_pages \
        if nb_pages > 4 else ' '.join(str(i) for i in range(1, nb_pages + 1)) + ' Suivant'
    pp = p.paire(r'(?<=€ )(?:\d+ ){1,4}(?:… \d+ )?Suivant', lambda m: (('1 2 … %d Suivant' % nb_pages) if '…' in m.group(0) and m.group(0).startswith('1 2 …')
                                                                      else nouveau), regles, erreurs)
    return pp


# ------------------------------------------------------------------ G1 · listes des clôtures du jour
RX_Z = (r'Z-([A-Z]{3})-2027-(\d{6}) (\d\d/\d\d/\d{4}) ((?:\d+ tickets?|Aucune vente)(?: \d+ factures?)?(?: \d+ acomptes?)?) (\d+) (' + MT + r') (' + MT
        + r') (Automatique, à minuit|[A-Z]\. [A-Z][a-zé]+)')
RX_ZT = (r'Z-([A-Z]{3})-2027-(\d{6}) Journée (\d\d/\d\d/\d{4}) Ventes ((?:\d+ tickets?|Aucune vente)(?: \d+ factures?)?(?: \d+ acomptes?)?) Avoirs (\d+) Total TTC ('
         + MT + r') Encaissé (' + MT + r') Clôturée par (Automatique, à minuit|[A-Z]\. [A-Z][a-zé]+)')
P1Z = {int(r['numero'][-6:]): r for r in LC['page1']}


def ligne_z(code, r, tel):
    if tel:
        return 'Z-%s-2027-%s Journée %s Ventes %s Avoirs %d Total TTC %s Encaissé %s Clôturée par %s' % (
            code, r['numero'][-6:], r['journee'], r['ventes'], r['avoirs'], E(r['total']), E(r['encaisse']), r['par'])
    return 'Z-%s-2027-%s %s %s %d %s %s %s' % (code, r['numero'][-6:], r['journee'], r['ventes'], r['avoirs'], E(r['total']), E(r['encaisse']), r['par'])


def g_clotures(p):
    S = p.S
    tel = 'Journée 02/12/2027 Ventes' in S or re.search(r'Z-[A-Z]{3}-2027-\d{6} Journée', S) is not None
    codes = set(re.findall(r'Z-([A-Z]{3})-2027-\d{6} (?:Journée )?\d\d/\d\d/\d{4}', S)) or {'MTR'}
    code = sorted(codes)[0]
    regz = rg('np35', 'l47', 'f112', 'qm96')
    p.paire(r'Clôtures \d+(?= Dernière)', lambda m: 'Clôtures %d' % LC['nombre'], regz, ['c-totaux', 'c-caisses'], 'un Z chaque jour depuis le 20/03/2027')
    p.paire(r'Ce mois-ci ' + MT + r' \d+ journées? clôturées?', lambda m: 'Ce mois-ci %s %d journées clôturées' % (E(LC['ce_mois']['montant']), LC['ce_mois']['journees']), regz, [])
    p.paire(r'Clôtures automatiques \d+', lambda m: 'Clôtures automatiques %d' % LC['automatiques'], rg('l47', 'qm96'), [])
    if 'liste-vide' in p.cible:
        p.ajout('option « Février 2027 » du filtre « Période », choisie : la liste vide montre une période sans clôture (la première vente de '
                'l’établissement est du 20/03/2027)', rg('np35', 'f112', 'QM118 a'), [])
        p.ajout('« Aucune clôture du jour sur cette période : la première vente de l’établissement date du 20/03/2027. » au-dessus du texte de la liste vide',
                rg('np35', 'QM118 a'), [])
        return
    vus = set()
    for rx in (RX_ZT, RX_Z):
        for m in re.finditer(rx, S):
            vus.add(int(m.group(2)))
    p.paire(RX_ZT if tel else RX_Z, lambda m: ligne_z(m.group(1), P1Z[int(m.group(2))], tel) if int(m.group(2)) in P1Z else None,
            rg('l49', 'l54', 'l57', 'f124', 'f131', 'QM115 a', 'QM116 a', 'QM117 a'), ['c-caisses'])
    manquent = [r for n, r in sorted(P1Z.items(), reverse=True) if n not in vus]
    if manquent:
        p.ajout('lignes de la page 1 qui manquent, à leur place du plus récent au plus ancien (montreuil.liste_clotures.page1) : '
                + ' ; '.join('« %s »' % ligne_z(code, r, tel) for r in manquent), rg('e33', 'd36', 'np35', 'QM118 a'), ['c-totaux'])
    pied(p, 25, LC['nombre'], rg('e33', 'd36', 'np35', 'QM118 a'), ['c-totaux', 'c-compteurs'])
    p.paire(r'Total TTC : ' + MT, lambda m: 'Total TTC : %s' % E(LC['total_ttc']), rg('l68', 'np35', 'QM118 a'), ['c-totaux'],
            'somme des 258 Z, égale au grand total réel du Z-MTR-2027-000258')
    barre(p, LC['pages'], rg('e33', 'd36'), [])
    if code != 'MTR':
        p.ch.append(dict(texte='Note · cette page montre l’histoire de caisse de Montreuil sous le code %s (QM119 a, état illustratif)' % code, regles=rg('QM119 a'), erreurs=[]))


# ------------------------------------------------------------------ G2 · listes des ventes
P1V = LV['page1']
FACT_TOTAL = LV['total_ttc'] - sum(z['tickets_rg'] + z['marge'] for z in M['jours'] if int(z['numero'][-6:]) <= 258) - 5970


def ligne_v(r):
    if r['numero'] == 'Brouillon':
        return 'Brouillon Facture %s Brouillon %s — — %s À émettre' % (r['client'], E(r['ttc']), r['cree_par'])
    return '%s %s %s %s %s %s %s — %s' % (r['numero'], r['sorte'], r['date'], r['client'], r['statut'], E(r['ttc']), E(r.get('reste', 0)), r['cree_par'])


def factures_page1():
    """Onglet « Factures » au 03/12 à 09:08 : deux brouillons, puis FAC-MTR-2027-000411 à 000389."""
    fx = {x['numero']: x for x in M['documents_fixes'] if x['sorte'] == 'facture'}
    ouv = {o[0]: o[1] for o in LV['a_encaisser']['factures']}
    out = [r for r in P1V if r['numero'] == 'Brouillon']
    for n in range(411, 388, -1):
        num = 'FAC-MTR-2027-%06d' % n
        x = fx.get(num)
        if not x:
            continue
        reste = ouv.get(num, 0)
        statut = 'Payée' if reste == 0 else ('Partiellement payée' if reste < x['ttc'] else 'Envoyée')
        out.append(dict(numero=num, sorte='Facture', date=x.get('date_txt', ''), client=x['client'], statut=statut, ttc=x['ttc'], reste=reste,
                        transmission='Déposée' if x['type'] == 'pro' else '— (e-reporting)', type=x['type']))
    return out[:25]


def g_ventes(p):
    S = p.S
    nb = LV['tuile_ventes']
    regt = rg('np35', 'qm95', 'f146', 'f124', 'QM118 a')
    recherche = 'recherche' in p.cible
    vide = 'liste-vide' in p.cible
    factures = 'Transmission' in S
    p.paire(r'Ventes 872 12 factures 860 tickets', lambda m: 'Ventes %s %s factures · %s tickets' % (N(nb), N(LV['factures']), N(LV['tickets'])), regt, ['c-totaux', 'c-caisses'])
    p.paire(r'À encaisser ' + MT + r' \d+ factures? ouvertes?', lambda m: 'À encaisser %s %d factures ouvertes' % (E(LV['a_encaisser']['montant']), LV['a_encaisser']['nombre']),
            rg('f124', 'np35'), [], 'factures ouvertes au 03/12 : ' + ', '.join(o[0][-3:] for o in LV['a_encaisser']['factures']))
    p.paire(r'En retard ' + MT + r' \d+ factures? échues?', lambda m: 'En retard %s %d factures échues' % (E(LV['en_retard']['montant']), LV['en_retard']['nombre']),
            rg('f124', 'np35'), [], 'FAC-MTR-2027-000384 (chèque rejeté) et 000391')
    if recherche:
        p.paire(r'Tout 872 Factures 12 Tickets 860', lambda m: 'Tout 1 Factures 0 Tickets 1', rg('np35', 'qm95', 'QM125 a'), ['c-compteurs'],
                'la recherche « TK-MTR-2027-008192 » filtre la liste : l’onglet actif compte ses lignes ; les tuiles comptent tout l’établissement')
        p.retire([ligne_v(r) for r in P1V if r['numero'] != 'TK-MTR-2027-008192'][:6], 'la recherche ne garde que le ticket cherché', rg('QM125 a'), ['c-compteurs'])
        pied(p, 1, 1, rg('np35', 'QM125 a'), ['c-totaux', 'c-compteurs'])
        p.paire(r'Total TTC : ' + MT, lambda m: 'Total TTC : 39,80 €', rg('np35'), ['c-totaux'])
        p.fixe('1 2 … 35 Suivant', '1 Suivant', rg('e17', 'e33', 'QM125 a'), [], 'une seule page : la barre reste, « Suivant » grisé')
        p.ch.append(dict(texte='Note · la tuile « Ventes » n’est plus marquée choisie : la recherche, visible dans son champ, fait le filtre (QM125 a)', regles=rg('QM125 a'), erreurs=['c-totaux']))
        return
    if vide:
        p.paire(r'Tout 872 Factures 12 Tickets 860', lambda m: 'Tout 0 Factures 0 Tickets 0', rg('np35', 'QM125 a'), ['c-compteurs'],
                'les onglets comptent la liste filtrée par la nature et la période')
        p.ajout('option « Mars 2027 » du filtre « Période », choisie : aucun reçu d’acompte en mars 2027 (RAC-MTR-2027-000001 est du 10/04/2027 ; '
                'RAC-MTR-2027-000008 à 000010 sont de novembre et décembre, l. 125)', rg('f125', 'QM125 a'), [])
        return
    if factures:
        fp = factures_page1()
        p.paire(r'Tout 872 Factures 12 Tickets 860', lambda m: 'Tout %s Factures %s Tickets %s' % (N(nb), N(LV['factures']), N(LV['tickets'])), regt, ['c-compteurs'],
                'l’onglet « Factures » est l’onglet actif de cette page : il compte ses lignes')
        vus = set(re.findall(r'FAC-MTR-2027-\d{6}', S))
        manq = [r for r in fp if r['numero'] != 'Brouillon' and r['numero'] not in vus]
        p.ajout('lignes de l’onglet « Factures » qui manquent, du plus récent au plus ancien (onglet actif ; « Transmission » : « Déposée » pour un professionnel, '
                '« — » pour un particulier, qui passe par l’e-reporting) : ' + ' ; '.join('« %s Facture %s %s %s %s %s %s »' % (
                    r['numero'], r['date'], r['client'], r['statut'], r['transmission'], E(r['ttc']), E(r['reste'])) for r in manq),
                rg('e33', 'f124', 'np35'), ['c-totaux'])
        p.retire(sorted(set(re.findall(r'FAC-MTR-2027-000(?:38[0-8]|3[0-7]\d) Facture [^€]+€ ' + MT, S))), 'au-delà des 25 lignes de la page 1', rg('e33'), [])
        pied(p, 25, LV['factures'], rg('e33', 'd36', 'np35'), ['c-totaux'])
        p.paire(r'Total TTC : ' + MT, lambda m: 'Total TTC : %s' % E(FACT_TOTAL), rg('np35'), ['c-totaux'], 'toutes les factures et les deux brouillons')
        p.paire(r'(?<=€ )(?:\d+ ){1,4}(?:… \d+ )?Suivant', lambda m: '1 2 … %d Suivant' % (-(-LV['factures'] // 25)), rg('e33'), [])
        if 'Suivant' not in S:
            p.ajout('barre « 1 2 … %d Suivant » sous le pied' % (-(-LV['factures'] // 25)), rg('e33'), [])
        return
    p.paire(r'Tout 872 Factures 12 Tickets 860', lambda m: 'Tout %s Factures %s Tickets %s' % (N(nb), N(LV['factures']), N(LV['tickets'])), regt, ['c-compteurs'])
    vus_num = set(re.findall(r'(?:TK|FAC)-MTR-2027-\d{6}', S))
    manq = [r for r in P1V if r['numero'] != 'Brouillon' and r['numero'] not in vus_num]
    if manq:
        p.ajout('lignes de la page 1 qui manquent, après celles qui y sont, du plus récent au plus ancien (montreuil.liste_ventes.page1 ; puces de la page gardées) : '
                + ' ; '.join('« %s »' % ligne_v(r) for r in manq), rg('e33', 'f146', 'f194', 'np35'), ['c-totaux'])
    pied(p, 25, LV['lignes'], rg('e33', 'd36', 'np35', 'QM118 a'), ['c-totaux', 'c-compteurs'])
    p.paire(r'Total TTC : ' + MT, lambda m: 'Total TTC : %s' % E(LV['total_ttc']), rg('np35', 'QM118 a'), ['c-totaux'], 'tickets, factures et les deux brouillons')
    p.paire(r'(?<=€ )(?:\d+ ){1,4}(?:… \d+ )?Suivant', lambda m: '1 2 … %d Suivant' % LV['pages'], rg('e33'), [])
    if 'Transformé' in S and 'Chèque impayé' in S:
        p.ajout('ligne de bande « Puces montrées à titre d’exemple : la transformation de TK-MTR-2027-008192 en facture (avec son avoir d’annulation) et le rejet du '
                'chèque de TK-MTR-2027-008190 viennent après l’heure de la liste, le 03/12/2027 à 09:08. »', rg('QM123 a', 'caisse-et-clotures.md l. 61'), [])


# ------------------------------------------------------------------ G3 · listes des paiements
def ligne_p(r):
    clo = 'En cours' if r['recu'].startswith('03/12') else 'Z-MTR-2027-000258' if r['recu'].startswith('02/12') else '—'
    return '%s %s %s %s %s %s %s %s' % (r['recu'][:10], r['client'], r['mode'], E(r['montant']), r['documents'], clo, r['reference'], r['par'])


def g_paiements(p):
    S = p.S
    stripe = 'F23.1' in p.cible
    nb = LP['nombre'] + (1 if stripe else 0)
    recus = LP['recus'] + (17706 if stripe else 0)
    note = 'suite Stripe (l. 131, QM120 a) : le paiement en ligne de FAC-MTR-2027-000394 du 02/12 à 14:05 compte' if stripe else ''
    p.paire(r'Paiements 864 ' + MT + ' reçus', lambda m: 'Paiements %s %s reçus' % (N(nb), E(recus)), rg('l57', 'np35'), ['c-totaux'], note)
    p.paire(r'Espèces ' + MT + r' \d+ paiements', lambda m: 'Espèces %s %s paiements' % (E(LP['especes']['montant']), N(LP['especes']['nombre'])), rg('l57'), [])
    vus = set(re.findall(r'(?:TK|FAC)-MTR-2027-\d{6}', S))
    lignes = list(LP['page1'])
    if stripe:
        lignes = [r for r in lignes] + [dict(recu='02/12/2027', client='SAS Nettoyage Pro Est', mode='Paiement en ligne', montant=17706, documents='FAC-MTR-2027-000394',
                                             reference='PS-7Q2F-0A91', par='Paiement en ligne (sans vendeur)', heure='14:05')]
        lignes = lignes[:25]
    manq = [r for r in lignes if r['documents'] not in vus]
    if manq:
        p.ajout('lignes de la page 1 qui manquent, du plus récent au plus ancien (montreuil.liste_paiements.page1) : ' + ' ; '.join('« %s »' % ligne_p(r) for r in manq),
                rg('e33', 'l57', 'np35'), ['c-totaux'])
    pied(p, 25, nb, rg('e33', 'd36', 'np35', 'QM118 a'), ['c-totaux'])
    p.paire(r'Total : ' + MT, lambda m: 'Total : %s' % E(recus), rg('np35'), ['c-totaux'])
    p.paire(r'(?<=€ )(?:\d+ ){1,4}(?:… \d+ )?Suivant', lambda m: '1 2 … %d Suivant' % (-(-nb // 25)), rg('e33'), [])


# ------------------------------------------------------------------ G4 · registre de la caisse sécurisée
RX_EV = (r'(Paiements|Tickets|Clôtures|Événements|Factures|Avoirs) (?:Séquence )?(\d+) (?:Type ou code )?([A-Z_]+) (?:Horodatage )?(\d\d/\d\d/\d{4} à \d\d:\d\d:\d\d) (?:Opérateur )?'
         r'(Automatique|[A-Z]\. [A-Z][a-zé]+)')
EV = {(x['code'], x['horodatage']): x for x in RG['page1']}


def g_registre(p):
    S = p.S
    if 'Chaîne Événements Du' in p.V:
        p.paire(r'NON_RESIDENT_DECLARE 02/12/2027 à 17:29:10 R\. Diallo TK-MTR-2027-008186', lambda m: m.group(0).replace('008186', '008187'), rg('f194', 'QM117 a', 'QM127 a'), ['c-caisses'],
                'à 17:29, R. Diallo encaisse TK-MTR-2027-008187 ; TK-MTR-2027-008186 est le ticket de H. Perrin de 17:02 (l. 194)')
        p.ajout('valeur « 02/12/2027 » dans le champ « Du » du filtre : la chaîne « Événements » compte 311 enregistrements ; la liste filtrée montre ceux du 02/12 '
                'et du 03/12 (307 à 311), et son pied « 1 à 5 sur 5 » reste juste', rg('np35', 'e33', 'QM127 a'), ['c-caisses'])
        return
    tel = 'Séquence' in S and 'Type ou code' in S and re.search(r'Séquence \d', S) is not None
    p.paire(RX_EV, lambda m: (m.group(0).replace(' %s ' % m.group(2), ' %s ' % N(EV[(m.group(3), m.group(4))]['sequence']), 1)
                              if (m.group(3), m.group(4)) in EV else None), rg('l47', 'caisse-et-clotures.md l. 76 (registre signé)', 'QM127 a'), ['c-caisses'],
            'séquences de chaque chaîne depuis le 20/03/2027 : %s tickets, %s paiements, %d clôtures signées (258 Z et 9 clôtures du mois)' % (
                N(RG['chaines']['Tickets']), N(RG['chaines']['Paiements']), RG['chaines']['Clotures']))
    vus = set((m.group(3), m.group(4)) for m in re.finditer(RX_EV, S))
    manq = [x for x in RG['page1'] if (x['code'], x['horodatage']) not in vus]
    if manq:
        p.ajout('événements de la page 1 qui manquent, du plus récent au plus ancien (montreuil.registre.page1) : ' + ' ; '.join(
            ('« %s Séquence %s Type ou code %s Horodatage %s Opérateur %s Document %s »' if tel else '« %s %s %s %s %s %s »') % (
                x['chaine'], N(x['sequence']), x['code'], x['horodatage'], x['operateur'], x['document']) for x in manq), rg('e33', 'np35'), ['c-compteurs'])
    pied(p, 25, 100, rg('e33', 'd36', 'np35'), ['c-compteurs'], 'la liste montre les 100 plus récents, 25 par page')
    p.ajout('barre « 1 2 3 4 Suivant » sous le pied', rg('e33'), [])
    p.paire(r'Les 100 plus récents sur \d+', lambda m: 'Les 100 plus récents sur %s' % N(RG['total_evenements']), rg('np35', 'QM127 a'), [])
    p.paire(r'enregistrement n° \d+', lambda m: 'enregistrement n° %s' % N(int(m.group(0).split()[-1]) + RG['chaines']['Paiements'] - 864), rg('np35'), [],
            'chaîne « Paiements », renumérotée comme ses séquences')


# ------------------------------------------------------------------ G5 · relevés de caisse
FERM = r'(Par le vendeur|Automatique, à la clôture de la journée|Fermée automatiquement à la clôture de la journée|Ouverte)'
RX_RL = (r'(H\. Perrin|R\. Diallo|T\. Girard) (\d\d/\d\d/\d{4}) à (\d\d:\d\d) (\d\d/\d\d/\d{4} à \d\d:\d\d|—) ' + FERM + r' (\d+) (' + MT + r') ((?:(?:CB|ESP|CHQ|VIR) '
         + MT + r' )+)(?:Total (' + MT + r') )?((?:.*? )??)(' + MT + r') (' + MT + r')(?= (?:H\. Perrin|R\. Diallo|T\. Girard) \d\d/\d\d/\d{4} à| Affichage|$)')


def ferme(x):
    return 'Automatique, à la clôture de la journée' if x.startswith('Fermée automatiquement') else x


def ligne_r(l, milieu='', ferm_page=None):
    md = ' '.join('%s %s' % (k, E(v)) for k, v in l['modes'].items() if v)
    tot = '' if l['fermeture'] == 'Ouverte' else ' Total %s' % E(l['encaisse'])
    fe = ferme(l['fermeture'])
    if ferm_page and ferme(ferm_page) == fe:
        fe = ferm_page
    return '%s %s %s %s %d %s %s%s %s%s %s' % (l['vendeur'], l['depuis'], l['jusqua'], fe, l['ventes'], E(l['ttc_vendu']), md, tot, milieu,
                                               E(l['credit']), E(l['reste_du']))


def _hors():
    """Par journée close montrée par les relevés (26/11 au 02/12), les encaissements du Z qui ne sont dans aucun relevé de vendeur, par mode
    (donnees-caisses.json : encaissements du Z moins ceux des relevés) ; du plus récent au plus ancien, comme la liste."""
    rel = {r['jour']: r for r in M['releves']}
    out = []
    for j in reversed(M['jours']):
        if j['date'] in rel and int(j['numero'][-6:]) <= 258:
            hm = {k: j['encaisse_modes'].get(k, 0) - sum(l['modes'].get(k, 0) for l in rel[j['date']]['lignes']) for k in ('CB', 'ESP', 'CHQ', 'VIR')}
            hm = {k: v for k, v in hm.items() if v}
            if hm:
                out.append((j['date'], hm))
    return out


HORS = _hors()


def g_releves(p):
    S = p.S
    lignes_page = {(m.group(1), m.group(2)): m for m in re.finditer(RX_RL, S)}
    vend = set(v for v, _ in lignes_page)
    garde = []
    if vend == {'T. Girard'}:
        tout = list(D['vincennes']['releves'])
        if ('T. Girard', '03/12/2027') in lignes_page:
            garde = [('T. Girard', '03/12/2027')]
            tout = tout[:6]
    else:
        tout = [l for r in M['releves'] for l in r['lignes']]
        if len(vend) == 1:
            tout = [l for l in tout if l['vendeur'] in vend]
    if 'journee-cloturee' in p.cible:
        tout = [l for l in tout if l['depuis'].startswith('02/12/2027')]
    cle = {(l['vendeur'], l['depuis'][:10]): l for l in tout}
    p.paire(RX_RL, lambda m: ligne_r(cle[(m.group(1), m.group(2))], m.group(10) or '', m.group(5)) if (m.group(1), m.group(2)) in cle else None,
            rg('l17', 'l49', 'l57', 'f124', 'f146', 'QM116 a', 'QM117 a'), ['c-caisses'],
            'ventes de chaque vendeur (tickets et factures aux particuliers) et leurs encaissements ; les autres colonnes de la ligne restent')
    manq = [l for l in tout if (l['vendeur'], l['depuis'][:10]) not in lignes_page]
    if manq:
        p.ajout('lignes qui manquent, à leur place (les journées du plus récent au plus ancien) : ' + ' ; '.join('« %s »' % ligne_r(l) for l in manq),
                rg('np35', 'f146', 'f194'), ['c-compteurs'])
    vieux = [m.group(0) for k2, m in lignes_page.items() if k2 not in cle and k2 not in garde]
    if vieux:
        p.retire(vieux, 'hors des sept dernières journées de vente de la liste', rg('np35'), ['c-compteurs'])
    n = len(tout) + len(garde)
    pied(p, n, n, rg('np35', 'e33'), ['c-compteurs'], 'la journée du 02/12/2027 est choisie' if 'journee-cloturee' in p.cible else '')
    # paiements saisis hors d'une caisse de vendeur (QM117 a) : virements, chèque d'une facture à un professionnel ; ils entrent dans la clôture
    # du jour, pas dans un relevé : une note sous la liste les montre, journée par journée, pour que les relevés et l'« Encaissé » du Z se recoupent
    if vend and vend <= {'H. Perrin', 'R. Diallo'}:
        h = [(j, hm) for j, hm in HORS if j in {l['depuis'][:10] for l in tout}]
        if h:
            p.ajout('note sous la liste des relevés : « Hors des caisses (paiements saisis hors d’une caisse de vendeur, comptés dans la clôture seulement) : %s »'
                    % ' ; '.join('%s %s Total %s' % (j, ' '.join('%s %s' % (k, E(v)) for k, v in hm.items()), E(sum(hm.values()))) for j, hm in h),
                    rg('l57', 'QM117 a'), ['c-caisses'])


# ------------------------------------------------------------------ G6 · fiche du Z-MTR-2027-000258
def pay_02():
    t = M['tickets_detailles']['02/12/2027']
    n = {k: sum(1 for x in t if x['mode'] == k) for k in ('CB', 'ESP', 'CHQ')}
    n['CB'] += 1  # FAC-MTR-2027-000411 réglée par carte à 16:30
    return n


def g_z258(p):
    z = Z258
    tk, fp = z['tickets'], z['factures_part']
    f_ht, f_tv = z['ventes_part_20']['ht'] - tk['ht'], z['ventes_part_20']['tva'] - tk['tva']
    a_ht, a_tv = ht(5900), tva(5900)
    regv = rg('l49', 'l51', 'l54', 'f124', 'f131', 'QM115 a', 'QM117 a')
    lab = lambda l, *vals: (re.escape(l) + r'(?: (?:' + MT + r'|\d+))+', l + ' ' + ' '.join(vals))
    rows = [
        lab('Tickets', '%d' % tk['nombre'], E(tk['ht']), E(tk['tva']), E(tk['ttc'])),
        lab('Factures', '%d' % fp['nombre'], E(f_ht), E(f_tv), E(fp['ttc'])),
        lab('Avoirs', '1', E(-a_ht), E(-a_tv), E(-5900)),
        lab('Total de la journée', '%d' % (tk['nombre'] + fp['nombre'] + 1), E(tk['ht'] + f_ht - a_ht), E(tk['tva'] + f_tv - a_tv), E(z['total'])),
        lab('Taux de 20 %', '%d' % (tk['nombre'] + fp['nombre']), E(z['ventes_part_20']['ht']), E(z['ventes_part_20']['tva']), E(z['ventes_part_20']['ttc'])),
        lab('Taux de 5,5 %', '0', E(0), E(0), E(0)),
        lab('Avoirs à 20 %', '0', E(0), E(0), E(0)),
        lab('Net des particuliers', '%d' % (tk['nombre'] + fp['nombre']), E(z['ventes_part_20']['ht']), E(z['ventes_part_20']['tva']), E(z['net'])),
        lab('Occasions (smartphones)', '0', E(0), E(0), E(0)),
        lab('Acomptes reçus, comptés à leur encaissement', '0', E(0)),
        lab('Débours', E(0)),
        lab('Dépôts de garantie reçus', E(0)),
        lab('Factures aux professionnels', '0', E(0), E(0), E(0)),
    ]
    for rx, b in rows:
        p.paire(r'(?<![\w’])' + rx, lambda m, b=b: b, regv, ['c-caisses'])
    n = pay_02()
    stripe = 'Paiement en ligne 1 0 177,06 €' in p.S
    for k in ('CB', 'ESP', 'CHQ'):
        p.paire(re.escape(MODES[k]) + r' \d+ \d+ ' + MT, lambda m, k=k: '%s %d 0 %s' % (MODES[k], n[k], E(z['encaissements'][k])), rg('l57', 'f146', 'f194'), ['c-caisses'])
    tot = z['encaisse_suite_stripe'] if stripe else z['encaisse']
    p.paire(r'(?<=€ )Total ' + MT + r'(?= (?:Paiements en ligne|Grands totaux|E-reporting de la journée))', lambda m: 'Total %s' % E(tot), rg('l57', 'l58'), ['c-caisses'],
            ('suite Stripe : 2 662,71 € et le paiement en ligne de 177,06 € (QM120 a)' if stripe else '23 tickets et FAC-MTR-2027-000411 ; AV-MTR-2027-000038 est un crédit, pas un encaissement'))
    if 'Factures aux professionnels' in p.S:
        p.ajout('ligne « Avoirs aux professionnels 1 %s %s %s » sous « Factures aux professionnels » (AV-MTR-2027-000038 sur FAC-MTR-2027-000408, l. 131)' % (
            E(-a_ht), E(-a_tv), E(-5900)), rg('l54', 'f131'), ['c-caisses'])
    if 'Carte bancaire' in p.S:
        p.ajout('ligne « Crédit d’avoir utilisé 59,00 € » sous le total des encaissements (AV-MTR-2027-000038 imputé sur FAC-MTR-2027-000408)', rg('l58', 'f131'), ['c-caisses'])
    p.paire(r'Grand total perpétuel absolu ?406 756,03 €', lambda m: 'Grand total perpétuel absolu %s' % E(z['absolu']), rg('l68', 'f131', 'f150', 'QM115 a'), ['c-caisses'],
            'réel + 2 × avoirs cumulés (2 096,40 €, dont AV-MTR-2027-000037 et 000038)')


def g_ereporting(p):
    er = M['ereporting_0212']
    p.paire(r'17 ventes aux particuliers Montant TTC net 1 640,00 €', lambda m: '%d ventes aux particuliers Montant TTC net %s' % (er['ventes_particuliers'], E(er['ttc'])),
            rg('l51', 'l81', 'f131'), ['c-caisses'], '23 tickets, FAC-MTR-2027-000410 et 000411 ; AV-MTR-2027-000038, à un professionnel, va à la facture électronique')
    t = sorted(M['tickets_detailles']['02/12/2027'], key=lambda x: x['heure'], reverse=True)[:6]
    old = [m.group(0) for m in re.finditer(r'(?:TK|FAC|AV)-MTR-2027-\d{6} \d\d:\d\d Client comptoir ' + MT, p.S)]
    pp = [(a, '%s %s %s %s' % (x['numero'], x['heure'], x['client'], E(x['ttc']))) for a, x in zip(old, t)]
    pp = [x for x in pp if x[0] != x[1]]
    if pp:
        p.ch.append(dict(texte='Changé · ' + ' ; '.join('« %s » → « %s »' % x for x in pp) + ' (les six documents les plus récents du 02/12 ; TK-MTR-2027-008163 à 008167 sont du 01/12, l. 146)',
                         regles=rg('f146', 'f194'), erreurs=['c-caisses']))
    p.paire(r'Afficher les \d+ autres', lambda m: 'Afficher les 20 autres', rg('np35'), [], '26 documents : 23 tickets, 2 factures, 1 avoir')


# ------------------------------------------------------------------ G7 · clôtures du mois et de l'exercice (N6.5)
def bloc_totaux(p, x, avoirs_pro_n):
    net, ap = x['net'], x['avoirs_part']
    p.paire(r'Tickets et factures à 20 % ' + MT + ' ' + MT + ' ' + MT, lambda m: 'Tickets et factures à 20 %% %s %s %s' % (E(net + ap), E(ht(net + ap)), E(tva(net + ap))),
            rg('l51', 'l65', 'f131'), ['c-caisses'])
    p.paire(r'Avoirs à 20 % ' + MT + ' ' + MT + ' ' + MT, lambda m: 'Avoirs à 20 %% %s %s %s' % (E(-ap), E(-ht(ap)), E(-tva(ap))), rg('l51', 'f131'), ['c-caisses'],
            'avoirs aux particuliers de la période (AV-MTR-2027-000001 à 000035) ; AV-MTR-2027-000036 est à un professionnel')
    p.paire(r'(?<=€ )Net ' + MT + ' ' + MT + ' ' + MT, lambda m: 'Net %s %s %s' % (E(net), E(ht(net + ap) - ht(ap)), E(tva(net + ap) - tva(ap))), rg('l51', 'l65'), ['c-caisses'])
    p.paire(r'Factures aux professionnels \(\d+\) ' + MT + ' ' + MT + ' ' + MT, lambda m: 'Factures aux professionnels (%d) %s %s %s' % (
        x['nb_factures_pro'], E(x['factures_pro']), E(ht(x['factures_pro'])), E(tva(x['factures_pro']))), rg('l54', 'l65', 'f124'), ['c-caisses'])
    if x['avoirs_pro']:
        p.ajout('ligne « Avoirs aux professionnels (%d) %s %s %s » sous « Factures aux professionnels »' % (avoirs_pro_n, E(-x['avoirs_pro']), E(-ht(x['avoirs_pro'])),
                                                                                                         E(-tva(x['avoirs_pro']))), rg('l54', 'f131'), ['c-caisses'])
    if x.get('marge'):
        p.ajout('ligne « Lignes sur la marge (occasions) TTC %s » sous les ventes aux particuliers' % E(x['marge']), rg('l52', 'l65'), ['c-caisses'])
    enc = x['encaisse']
    nb = 'Carte bancaire %s Espèces %s Chèque %s Virement %s%s Total %s' % (E(enc['CB']), E(enc['ESP']), E(enc['CHQ']), E(enc['VIR']),
                                                                         (' Paiement en ligne %s' % E(enc['EN_LIGNE'])) if enc.get('EN_LIGNE') else '', E(sum(enc.values())))
    p.paire(r'Carte bancaire ' + MT + r' Espèces ' + MT + r' Chèque ' + MT + r' Virement ' + MT + r' Total ' + MT, lambda m: nb, rg('l57', 'l65'), ['c-caisses'],
            'tous les encaissements de la période, factures aux professionnels comprises ; le total n’est pas le net des particuliers')
    p.paire(r'Ventes TTC, avoirs en moins ' + MT, lambda m: 'Ventes TTC, avoirs en moins %s' % E(x['reel_fin']), rg('l59', 'l68', 'f150'), ['c-caisses'])
    p.paire(r'Ventes en valeur absolue, avoirs en plus ' + MT, lambda m: 'Ventes en valeur absolue, avoirs en plus %s' % E(x['absolu_fin']), rg('l59', 'l68', 'f150'), ['c-caisses'])
    p.paire(r'Crédits d’avoir utilisés ' + MT, lambda m: 'Crédits d’avoir utilisés %s' % E(x['credits_fin']), rg('l73', 'f131', 'f150', 'QM122 a'), ['c-caisses'],
            'AV-MTR-2027-000036 (118,04 €) a été remboursé par virement, pas utilisé en crédit')
    p.ajout('ligne « Remboursements aux clients · virement %s » sous « Crédits d’avoir utilisés » (AV-MTR-2027-000036 remboursé le 26/11/2027, l. 131)' % E(x['rembourse_fin']['VIR']),
            rg('l73', 'f131'), ['c-caisses'])


def g_n65(p):
    S = p.S
    nom = p.cible.split('/')[-1]
    cm = M['clotures_du_mois']
    if 'fiche-d-un-mois' in nom:
        x = cm[8]
        bloc_totaux(p, x, 1)
        par = {int(j['numero'][-6:]): j['par'] for j in M['jours']}
        p.paire(r'Z-MTR-2027-(\d{6}) (\d\d/\d\d/\d{4}) (Automatique, à minuit|[A-Z]\. [A-Z][a-zé]+) Signée',
                lambda m: 'Z-MTR-2027-%s %s %s Signée' % (m.group(1), m.group(2), par[int(m.group(1))]), rg('np35', 'QM122 a'), ['c-caisses'],
                'comme les listes des clôtures du jour')
    elif 'fiche-d-un-exercice' in nom:
        x = M['exercice']
        bloc_totaux(p, x, 4)
        p.ch.append(dict(texte='Note · état illustratif au 02/01/2028 : décembre généré du 03/12 au 31/12 (QM122 a, QM123 a)', regles=rg('QM122 a', 'QM123 a'), erreurs=[]))
    elif 'fin-anticipee' in nom:
        x = M['fin_anticipee']
        bloc_totaux(p, x, 1)
    elif 'clotures-du-mois' in nom:
        p.paire(r'(CLM-MTR-2027-\d{6}) (\d\d/\d\d/\d{4}) au (\d\d/\d\d/\d{4}) (Z-MTR-2027-\d{6}) (Z-MTR-2027-\d{6}) (\d+) (' + MT + ') Signée',
                lambda m: next(('%s %s au %s %s %s %d %s Signée' % (c['numero'], m.group(2), m.group(3), c['premier'], c['dernier'], c['nb_z'], E(c['net']))
                                for c in cm if c['numero'] == m.group(1)), None), rg('l65', 'f112'), ['c-caisses'])
        vus = set(re.findall(r'CLM-MTR-2027-\d{6}', S))
        manq = [c for c in cm[:9] if c['numero'] not in vus]
        if manq:
            p.ajout('lignes des mois qui manquent, après CLM-MTR-2027-000004 : ' + ' ; '.join('« %s %s au %s %s %s %d %s Signée »' % (
                c['numero'], {'mars': '20/03/2027', 'avril': '01/04/2027', 'mai': '01/05/2027'}.get(c['mois'], ''),
                {'mars': '31/03/2027', 'avril': '30/04/2027', 'mai': '31/05/2027'}.get(c['mois'], ''), c['premier'], c['dernier'], c['nb_z'], E(c['net'])) for c in reversed(manq)),
                rg('l65', 'f112', 'np35'), ['c-caisses'])
    elif 'clotures-de-l-exercice' in nom:
        p.paire(r'CLM-MTR-2027-000010 287 ' + MT, lambda m: 'CLM-MTR-2027-000010 287 %s' % E(M['exercice']['net']), rg('l65', 'QM122 a'), ['c-caisses'],
                'TTC net de l’exercice, comme la colonne des mois')


# ------------------------------------------------------------------ G8 · remises de carte du 21/11 ; G9 · R23.1
REM = D['remises_carte_du_22_11']


def g_remises(p):
    p.paire(r'REMISE CB SEMAINE 3 TPE (VIN|MTR|PAR) \+' + MT, lambda m: 'REMISE CB 21/11 TPE %s +%s' % (m.group(1), E(REM[m.group(1)])), rg('l57', 'QM126 a'), ['c-caisses'],
            'remise de la carte bancaire de la clôture du 21/11/2027 de chaque établissement')
    p.paire(r'(Z-(VIN|MTR|PAR)-2027-000247 [^€]{0,80}? Comptabilisée )' + MT, lambda m: m.group(1) + E(REM[m.group(2)]), rg('l57', 'QM126 a'), ['c-caisses'])


def g_r231(p):
    p.paire(r'Z-MTR-2027-000228 Montreuil Croix-de-Chavaux ([^€]{0,40}?)284,00 € 1 635,00 € 129,00 € 2 048,00 €',
            lambda m: 'Z-MTR-2027-000228 Montreuil Croix-de-Chavaux %s284,00 € 1 635,00 € 0,00 € 1 919,00 €' % m.group(1), rg('f170', 'i17', 'QM124 a'), ['c-caisses'],
            'le compte Stripe de Montreuil n’est branché que le 15/11/2027 ; R14.1 montre le même Z à 1 919,00 €')
    if not p.ch:
        p.paire(r'129,00 € 2 048,00 €', lambda m: '0,00 € 1 919,00 €', rg('f170', 'i17', 'QM124 a'), ['c-caisses'],
                'ligne de Z-MTR-2027-000228 : le compte Stripe de Montreuil n’est branché que le 15/11/2027 ; R14.1 montre le même Z à 1 919,00 €')


# ------------------------------------------------------------------ G10 · charges de novembre ; G11 · grands livres
def g_charges(p):
    six = [x for x in D['charges_de_novembre_ajoutees'] if sep('N° %s' % x['numero']) not in p.S]
    if not six:
        return
    p.ajout('les %d charges de novembre qui manquent, prises de F4.12-charges-aide-du-fournisseur, chacune à sa place type par type (même ligne que les autres charges validées) : ' % len(six) + ' ; '.join(
        '« %s Pièce du %s %s N° %s %s %s %s %s Validée Validée par le cabinet »' % (x['type'], x['piece'], x['fournisseur'], x['numero'], x['origine'], x['etablissement'],
                                                                                     E(x['ttc']), E(x['tva'])) for x in six)
        + ' ; « Total du mois 14 charges chiffrées sur 15 16 104,70 € 2 508,29 € » ne change pas : il comptait déjà ces six charges', rg('f149', 'c27', 'qm91', 'QM121 a'), ['c-caisses'])


def g_gl411(p):
    g = D['grand_livre_411_opex']
    t = g['totaux']
    p.paire(r'Totaux de la période [\d ]+,\d\d [\d ]+,\d\d [\d ]+,\d\d D', lambda m: 'Totaux de la période %s %s %s D' % (Eb(t['debit']), Eb(t['credit']), Eb(t['solde'])),
            rg('d94', 'f124', 'f131', 'f149', 'QM121 a'), ['c-caisses'], 'somme des seize pièces de ce client sur la période')
    p.paire(r'Lignes 1 à \d+ sur 24', lambda m: 'Lignes 1 à 16 sur 16', rg('d94', 'f149'), ['c-caisses'])
    vus = set(re.findall(r'(?:FAC|PAI|AV|RBT)-[A-Z]{3}-2027-\d{6}', p.S))
    manq = [x for x in g['lignes'] if x['piece'] not in vus]
    p.ajout('lignes qui manquent, à leur date : ' + ' ; '.join('« %s %s %s %s %s %s %s D »' % (x['date'], x['numero'], x['piece'], x['libelle'], Eb(x['debit']) if x['debit'] else '–',
                                                                                             Eb(x['credit']) if x['credit'] else '–', Eb(x['solde'])) for x in manq),
            rg('d94', 'f124', 'f126' if 'f126' in R else 'donnees-fixes l. 126', 'f131'), ['c-caisses'])


def g_gl707(p):
    g = M['grand_livre_707']
    t = g['totaux']
    p.paire(r'Solde d’ouverture [\d ]+,\d\d C', lambda m: 'Solde d’ouverture %s C' % Eb(t['ouverture']), rg('d94', 'l49', 'QM121 a'), ['c-caisses'],
            'ventes de marchandises de Montreuil du 20/03 au 21/11/2027 : 60 % du HT des tickets, et le HT des factures (choix du plan)')
    p.paire(r'Totaux de la période [\d ]+,\d\d [\d ]+,\d\d [\d ]+,\d\d C', lambda m: 'Totaux de la période %s %s %s C' % (Eb(t['debit']), Eb(t['credit']), Eb(t['solde'])),
            rg('d94', 'QM121 a'), ['c-caisses'])
    p.paire(r'Lignes 1 à \d+ sur 23', lambda m: 'Lignes 1 à %d sur %d' % (t['lignes'], t['lignes']), rg('d94', 'f149'), ['c-caisses'])
    p.ch.append(dict(texte='Changé · les lignes du tableau deviennent, dans cet ordre (montreuil.grand_livre_707.lignes) : ' + ' ; '.join(
        '« %s %s %s %s %s %s %s C »' % (x['date'], x['journal'], x['piece'], x['libelle'], Eb(x['debit']) if x['debit'] else '–', Eb(x['credit']) if x['credit'] else '–', Eb(x['solde']))
        for x in g['lignes']), regles=rg('d94', 'l49', 'f124', 'f131'), erreurs=['c-caisses']))


# ------------------------------------------------------------------ G14 · e-reporting : catégories du 02/12 et liste des journées (QM128 a)
JER = [j for j in M['jours'] if int(j['numero'][-6:]) <= 258 and j['net_part'] > 0 and (j['date'][6:], j['date'][3:5]) >= ('2027', '09')]
NER = len(JER)
ER0112 = M['ereporting_0112']
ER_DESC = [dict(numero='ER-MTR-2027-%04d' % (i + 1), date=j['date'], ht=ER0112['ht'] if j['date'] == '01/12/2027' else ht(j['net_part']),
                tva=ER0112['tva'] if j['date'] == '01/12/2027' else tva(j['net_part'])) for i, j in enumerate(JER)][::-1]
TVA_ER = sum(x['tva'] for x in ER_DESC)
DEC_ER = [x for x in ER_DESC if x['date'][3:] == '12/2027']
BASE_HT = sum(x['ht'] for x in ER_DESC)
ER0212 = M['ereporting_0212']
TPS1 = (24826, 4964)
TLB1 = (ER0212['ht'] - TPS1[0], ER0212['tva'] - TPS1[1])
RX_ER = (r'(\d\d/\d\d/2027) (?:Numéro )?ER-MTR-2027-(\d{4}) (?:Base HT déclarée )?(' + MT + r') (?:TVA déclarée )?(' + MT + r') (?:Statut )?'
         r'(Déposée|Transmise|Aperçu, non transmis)')


def statut_er(date):
    return 'Transmise' if (int(date[3:5]), int(date[:2])) <= (11, 20) else 'Déposée'


def g_er_cat(p):
    p.paire(r'TLB1 20 % 1 966,48 € 393,33 €', lambda m: 'TLB1 20 %% %s %s' % (E(TLB1[0]), E(TLB1[1])), rg('l51', 'l81', 'QM128 a'), ['c-caisses'],
            'net des particuliers du Z-MTR-2027-000258 (%s HT) moins les prestations de services TPS1, gardées (248,26 € HT)' % E(ER0212['ht']))
    p.paire(r'Total déclaré 2 214,74 € HT 442,97 € de TVA', lambda m: 'Total déclaré %s HT · %s de TVA' % (E(ER0212['ht']), E(ER0212['tva'])),
            rg('l51', 'l81', 'QM128 a'), ['c-caisses'], '25 ventes aux particuliers, 2 716,71 € TTC, comme l’aperçu de la fiche du Z')
    p.paire(r'Total déclaré 2 406,41 € HT 451,30 € de TVA', lambda m: 'Total déclaré %s HT · %s de TVA' % (E(ER0212['ht'] + 15000 + 4167), E(ER0212['tva'] + 833)),
            rg('l51', 'l52', 'l81', 'QM128 a'), ['c-caisses'], 'TLB1 suit les ventes du jour ; l’exportation (TNT1) et la ligne d’occasion restent, voir erreurs sans issue')


def g_er_liste(p):
    rows = list(re.finditer(RX_ER, p.S))
    tel = re.search(r'Numéro ER-MTR', p.S) is not None
    m = re.search(r'Affichage de (\d+) à (\d+) sur 51 résultats', p.S)
    debut = 1 if (not m or m.group(1) == '1') else 26
    fin = min(debut + 24, NER)
    st_page = {r.group(1): r.group(5) for r in rows}
    un_seul = set(st_page.values()) if len(set(st_page.values())) == 1 else None

    def st(date):
        # au 03/12 à 09:08, chaque journée est déposée le lendemain à 00:05 (E9.2, E9.4) et transmise quand sa période est acceptée (jusqu'au 20/11)
        return statut_er(date)
    fmt = '%s Numéro %s Base HT déclarée %s TVA déclarée %s Statut %s' if tel else '%s %s %s %s %s'
    apres = ' '.join(fmt % (x['date'], x['numero'], E(x['ht']), E(x['tva']), st(x['date'])) for x in ER_DESC[debut - 1:fin])
    avant = p.S[rows[0].start():rows[-1].end()]
    p.fixe(avant, apres, rg('l51', 'l81', 'e33', 'np35', 'QM128 a'), ['c-caisses', 'c-compteurs'],
           'journées %d à %d des %d journées d’e-reporting de Montreuil (du 01/09/2027, date de l’obligation d’une PME, au 02/12/2027 ; une par journée avec des '
           'ventes aux particuliers, dimanche 21/11 compris) ; base : net des particuliers de chaque Z, plus la marge des lignes d’occasion ; statut : transmise jusqu’au 20/11, '
           'déposée ensuite (chaque journée est déposée le lendemain à 00:05 ; « Aperçu, non transmis » ne vaut plus au 03/12 à 09:08)' % (debut, fin, NER))
    if m:
        p.paire(r'Affichage de \d+ à \d+ sur 51 résultats', lambda m2: 'Affichage de %d à %d sur %d résultats' % (debut, fin, NER), rg('e33', 'np35'), ['c-compteurs'])
    p.paire(r'(?<=sur )51(?= résultats Base HT)', lambda m2: str(NER), rg('e33', 'np35', 'QM128 a'), ['c-compteurs']) if not m else None
    p.paire(r'Base HT : ' + MT, lambda m2: 'Base HT : %s' % E(BASE_HT), rg('l51', 'np35', 'QM128 a'), ['c-totaux', 'c-caisses'], 'somme des %d journées' % NER)
    p.paire(r'(?<=€ )1 2 3 Suivant', lambda m2: ' '.join(str(i) for i in range(1, -(-NER // 25) + 1)) + ' Suivant', rg('e33'), [],
            '%d journées, 25 par page%s' % (NER, ' ; la page 2 est la page montrée' if debut > 1 else ''))


def g_er_num(p):
    p.paire(r'ER-MTR-2027-0051', lambda m: 'ER-MTR-2027-%04d' % NER, rg('l81', 'QM128 a'), ['c-caisses'], 'la journée du 02/12 est la %de depuis le 01/09/2027' % NER)
    p.paire(r'SPDP-20271202-MTR-0051', lambda m: 'SPDP-20271202-MTR-%04d' % NER, rg('QM128 a'), [], 'référence de dépôt de la même journée')


# ------------------------------------------------------------------ G15 · grand livre 512 et balance (QM131 a)
CH6 = {x['numero']: x for x in D['charges_de_novembre_ajoutees']}
# règlements de novembre au 512 (N11.4, période du 01/11 au 03/12/2027) : le montant de la charge de F4.12
REG512 = [('000429', 'VIR-00073', 'Loyer Montreuil Croix-de-Chavaux', 456000, 348000, 'LOY-11-MTR, 3 480,00 € (F4.12)'),
          ('000430', 'VIR-00074', 'Loyer Vincennes Château', 372000, CH6['LOY-11-VIN']['ttc'], 'LOY-11-VIN, 3 960,00 € (F4.12)'),
          ('000431', 'VIR-00075', 'Assurance multirisque', 76000, CH6['ACP-2027-11-ME']['ttc'], 'ACP-2027-11-ME, 410,00 € (F4.12)'),
          ('000432', 'VIR-00076', 'Honoraires du cabinet comptable', 132000, 132000, 'FAC-CAB-2027-000293, 1 320,00 € (F4.12)')]
SOLDE_0428 = 16944374          # solde après la ligne 000428 (loyer de Paris 11e, 5 040,00 €, juste)
OUV_512, DEB_512, CRE_512 = 19616371, 12847386, 14044534
DELTA_512 = sum(new - old for _, _, _, old, new, _ in REG512)          # −1 190,00 € de crédits
DELTA_DEC = -119000                                                   # règlements de décembre du 03/12 (N11.2) : 4 560 → 3 480, 3 720 → 3 960, 760 → 410
R['f412'] = 'F4.12-charges-aide-du-fournisseur (les quinze charges de novembre, leur montant)'
R['qm131'] = 'QM131 a (règlements au 512 de novembre et de décembre égaux aux charges de F4.12 ; grand livre jusqu’au 03/12, relevé jusqu’au 02/12 : aucune page ne montre les deux soldes à une même date)'


def g_gl512(p):
    s_av = s_ap = SOLDE_0428
    for num, vir, lib, old, new, src in REG512:
        s_av -= old
        s_ap -= new
        p.fixe('04/11/2027 BQ01 %s %s Règlement de %s de novembre – %s %s D' % (num, vir, lib, Eb(old), Eb(s_av)),
               '04/11/2027 BQ01 %s %s Règlement de %s de novembre – %s %s D' % (num, vir, lib, Eb(new), Eb(s_ap)), rg('f412', 'qm131'), ['c-caisses'],
               ('règlement égal à la charge ' + src) if old != new else 'solde après les lignes refaites')
    p.fixe('Totaux de la période %s %s %s D' % (Eb(DEB_512), Eb(CRE_512), Eb(OUV_512 + DEB_512 - CRE_512)),
           'Totaux de la période %s %s %s D' % (Eb(DEB_512 + DTTC), Eb(CRE_512 + DELTA_512 + DELTA_DEC), Eb(OUV_512 + DEB_512 + DTTC - CRE_512 - DELTA_512 - DELTA_DEC)),
           rg('d94', 'qm131', 'QM139 a'), ['c-caisses'],
           'crédits de la période moins 2 380,00 € (règlements de novembre, et de décembre du 03/12 sur N11.2, égaux aux charges de F4.12) ; débits plus 34 056,00 € (ventes de novembre de Paris 11e et de Vincennes au niveau d’octobre, QM139 a, '
           'remises de carte, espèces et chèques déposés) ; solde au 03/12/2027, le même que la balance N11.5 au 03/12 ; écart avec le relevé du 02/12 : QM196')


# balance au 03/12 (N11.5) : l'écriture de chaque charge (613 ou 616, 44566 au crédit de 401) et son règlement (401 au crédit de 512) suivent F4.12
BAL = [('401 Fournisseurs – 12 500,00 1 081 431,31 1 108 114,23 – 39 182,92', '401 Fournisseurs – 12 500,00 1 079 051,31 1 105 734,23 – 39 182,92'),
       ('44566 TVA déductible sur autres biens et services 15 300,00 – 182 907,74 179 952,52 18 255,22 –',
        '44566 TVA déductible sur autres biens et services 15 300,00 – 182 627,74 179 952,52 17 975,22 –'),
       ('512 Banque 58 327,81 – 1 590 760,10 1 464 895,68 184 192,23 –', '512 Banque 58 327,81 – 1 590 760,10 1 462 515,68 186 572,23 –'),
       ('613 Locations – – 133 200,00 – 133 200,00 –', '613 Locations – – 131 800,00 – 131 800,00 –'),
       ('616 Primes d’assurance – – 9 120,00 – 9 120,00 –', '616 Primes d’assurance – – 8 420,00 – 8 420,00 –'),
       ('Totaux 303 587,41 303 587,41 6 531 688,85 6 531 688,85 1 634 278,20 1 634 278,20', 'Totaux 303 587,41 303 587,41 6 526 928,85 6 526 928,85 1 634 278,20 1 634 278,20')]


def g_n115(p):
    em = TN['ecart_modes']
    av = dict(PAR=colonne('PAR', TN['paris_avant']), VIN=colonne('VIN', TN['vincennes_avant']))
    d706 = sum(COLS[c][i] - av[c][i] for c in ('PAR', 'VIN') for i in (0, 1)) * 100
    d707 = DTTC - DTVA - d706
    assert d707 == sum(COLS[c][i] - av[c][i] for c in ('PAR', 'VIN') for i in (2, 4, 5)) * 100 and sum(COLS[c][3] - av[c][3] for c in ('PAR', 'VIN')) == 0
    voie = {'512 Banque': '512 Banque 58 327,81 – %s 1 462 515,68 %s –' % (Eb(159076010 + DTTC), Eb(18657223 + DTTC)),
            'Totaux': 'Totaux 303 587,41 303 587,41 %s %s %s %s' % (Eb(652692885 + 2 * DTTC), Eb(652692885 + 2 * DTTC), Eb(163427820 + DTTC), Eb(163427820 + DTTC))}
    for a, b in BAL:
        k = next((x for x in voie if a.startswith(x)), None)
        p.fixe(a, voie.get(k, b), rg('f412', 'qm131', 'QM139 a') if k else rg('f412', 'qm131'), ['c-caisses'],
               'loyers de novembre et de décembre de Montreuil (2 900,00 € HT au lieu de 3 800,00) et de Vincennes (3 300,00 au lieu de 3 100,00), '
               'assurance 410,00 € sans TVA (QM129 a), chaque mois : 613 −1 400,00 ; 44566 −280,00 ; 616 −700,00 ; 401 −2 380,00 au débit et au crédit ; 512 −2 380,00 au crédit'
               + (' ; ventes de novembre de Paris 11e et de Vincennes au niveau d’octobre (QM139 a) : 512 +34 056,00 au débit (dépôts et remises), '
                  'mouvements +68 112,00 de chaque côté (vente puis dépôt), soldes +34 056,00 ; écart avec le relevé du 02/12 : QM196' if k else ''))
    q = rg('l49', 'f112', 'QM139 a')
    nt = 'ventes de novembre de Paris 11e et de Vincennes au niveau d’octobre (QM139 a) : %s TTC de plus, %s de TVA, %s HT de services, %s HT de marchandises' % (
        E(DTTC), E(DTVA), E(d706), E(d707))
    for a, b in [('44571120 TVA collectée, métropole continentale, taux 20 % – 22 140,00 269 494,47 266 941,20 – 19 586,73',
                  '44571120 TVA collectée, métropole continentale, taux 20 %% – 22 140,00 269 494,47 %s – %s' % (Eb(26694120 + DTVA), Eb(1958673 + DTVA))),
                 ('5112 Chèques à encaisser – – 85 222,52 84 936,25 286,27 –', '5112 Chèques à encaisser – – %s %s 286,27 –' % (Eb(8522252 + em['CHQ']), Eb(8493625 + em['CHQ']))),
                 ('5115 Cartes bancaires à encaisser – – 1 080 126,71 1 072 969,70 7 157,01 –',
                  '5115 Cartes bancaires à encaisser – – %s %s 7 157,01 –' % (Eb(108012671 + em['CB']), Eb(107296970 + em['CB']))),
                 ('530 Caisse 1 800,00 – 303 616,58 301 517,20 3 899,38 –', '530 Caisse 1 800,00 – %s %s 3 899,38 –' % (Eb(30361658 + em['ESP']), Eb(30151720 + em['ESP']))),
                 ('706 Prestations de services – – – 293 640,50 – 293 640,50', '706 Prestations de services – – – %s – %s' % (Eb(29364050 + d706), Eb(29364050 + d706))),
                 ('707 Ventes de marchandises – – 613,25 1 045 729,78 – 1 045 116,53',
                  '707 Ventes de marchandises – – 613,25 %s – %s' % (Eb(104572978 + d707), Eb(104511653 + d707)))]:
        p.fixe(a, b, q, [], nt + ' ; espèces, cartes et chèques déposés à la banque avant le 03/12 (les remises de carte du 30/11 et les caisses du 03/12 ne changent pas) ; '
               'écart avec le relevé du 02/12 : QM196')


# ------------------------------------------------------------------ G16 · services encaissés le 02/12 (QM133 a) et journée du 01/12 (QM134 a)
TPS_0212 = (sum(TPS1), TPS1[1])        # 297,90 € TTC, dont 49,64 € : les services des tickets du 02/12, payés à la vente
R['fe56'] = 'facture-electronique.md l. 56 (paiements de particuliers pour des services, par jour d’encaissement)'
R['fe77'] = 'facture-electronique.md l. 76-78 (vente à 0 %, exportation)'
R['fe99'] = 'facture-electronique.md l. 98-99 (ligne sur la marge en TMA1, HT et base de la marge)'
R['fe17'] = 'facture-electronique.md l. 17 et l. 101 (émission et e-reporting d’une PME depuis le 01/09/2027 ; 7 salariés, données fixes l. 138)'


def g_services(p):
    n = 'services des tickets du 02/12 (TPS1 248,26 € HT, 49,64 € de TVA), payés à la vente ; FAC-MTR-2027-000411, payée ce jour-là, vend un bien'
    p.paire(r'20 % 561,60 € 93,60 €', lambda m: '20 %% %s %s' % (E(TPS_0212[0]), E(TPS_0212[1])), rg('fe56', 'QM133 a'), ['c-caisses'], n)
    p.paire(r'02/12/2027 561,60 € 93,60 €', lambda m: '02/12/2027 %s %s' % (E(TPS_0212[0]), E(TPS_0212[1])), rg('fe56', 'QM133 a'), ['c-caisses'], n)
    p.paire(r'Encaissements des prestations de services ?561,60 €', lambda m: 'Encaissements des prestations de services %s' % E(TPS_0212[0]), rg('fe56', 'QM133 a'), ['c-caisses'])
    p.paire(r'un seul total \(561,60 €\)', lambda m: 'un seul total (%s)' % E(TPS_0212[0]), rg('fe56', 'QM133 a'), [])


RANG_0112 = next(int(x['numero'][-4:]) for x in ER_DESC if x['date'] == '01/12/2027')


def g_er_var(p):
    v = ER0112
    q = rg('l51', 'l52', 'fe77', 'fe99', 'QM134 a')
    p.paire(r'E-reporting 02/12/2027 E-reporting du 02/12/2027', lambda m: 'E-reporting 01/12/2027 E-reporting du 01/12/2027', q, ['c-caisses'],
            'la journée du 01/12 (Z-MTR-2027-000257) a une exportation et une vente d’occasion ; celle du 02/12 (E9.2) n’en a pas')
    p.paire(r'Journée ?02/12/2027', lambda m: 'Journée 01/12/2027', q, ['c-caisses'])
    p.paire(r'ER-MTR-2027-0051', lambda m: 'ER-MTR-2027-%04d' % RANG_0112, q, ['c-caisses'], 'rang de la journée du 01/12 depuis le 01/09/2027')
    p.paire(r'SPDP-20271202-MTR-0051', lambda m: 'SPDP-20271201-MTR-%04d' % RANG_0112, q, [])
    p.paire(r'Déposée ?03/12/2027 à 00:05', lambda m: 'Déposée 02/12/2027 à 00:05', q, [])
    p.paire(r'Statut ?Aperçu, non transmis', lambda m: 'Statut Déposée', q, [], 'la journée du 01/12 est déposée le 02/12 à 00:05')
    p.paire(r'02/12/2027 TLB1 20 % 1 966,48 € 393,33 €', lambda m: '01/12/2027 TLB1 20 %% %s %s' % (E(v['TLB1'][0]), E(v['TLB1'][1])), q, ['c-caisses'],
            'net des particuliers du Z-257 moins l’exportation et les services')
    p.paire(r'02/12/2027 TPS1 20 % 248,26 € 49,64 €', lambda m: '01/12/2027 TPS1 20 %% %s %s' % (E(v['TPS1'][0]), E(v['TPS1'][1])), q + ' ; ' + R['fe56'], ['c-caisses'],
            'services du 01/12 : 353,90 € TTC encaissés au comptoir, comme la liste des paiements de E9.1')
    p.paire(r'02/12/2027 TNT1 0 % 150,00 €', lambda m: '01/12/2027 TNT1 0 % 150,00 €', q, ['c-caisses'], 'ticket exporté hors de l’Union par l’établissement')
    p.paire(r'02/12/2027 TMA1 20 % 41,67 € 8,33 €', lambda m: '01/12/2027 TMA1 20 % 41,67 € 8,33 €', q, ['c-caisses'], 'iPhone SE (2022) du rachat 2027-322 (l. 145), acheté 130,00 €, vendu 180,00 € : marge 50,00 €')
    p.paire(r'Total déclaré ?2 406,41 € HT ?·? ?451,30 € de TVA', lambda m: 'Total déclaré %s HT · %s de TVA' % (E(v['ht']), E(v['tva'])), q, ['c-caisses'])
    p.paire(r'Z-MTR-2027-0+258', lambda m: 'Z-MTR-2027-000257', q, ['c-caisses'])
    p.paire(r'Encaissements des prestations de services ?561,60 €', lambda m: 'Encaissements des prestations de services %s' % E(v['services_encaisses'][0]), q, ['c-caisses'])


def g_er_tuiles(p):
    q = rg('fe17', 'l81', 'QM128 a')
    p.paire(r'Journées préparées 51', lambda m: 'Journées préparées %d' % NER, q, ['c-compteurs'], 'journées du 01/09/2027 au 02/12/2027 qui ont des ventes aux particuliers')
    p.paire(r'Ce mois-ci 4 696,35 € de base HT ?·? ?939,28 € de TVA', lambda m: 'Ce mois-ci %s de base HT · %s de TVA' % (E(sum(x['ht'] for x in DEC_ER)), E(sum(x['tva'] for x in DEC_ER))),
            q, ['c-totaux'], 'journées du 01/12 et du 02/12')
    p.paire(r'TVA déclarée 15 545,43 € sur 77 723,42 € de base HT', lambda m: 'TVA déclarée %s sur %s de base HT' % (E(TVA_ER), E(BASE_HT)), q, ['c-totaux'],
            'somme des %d journées' % NER)


# ------------------------------------------------------------------ G17 · ventes de novembre de la société par nature et Z de novembre (QM132 a)
TN = D['tva_de_novembre']
OCCN = D['occasions_de_novembre']
NAT = ['Réparations (main-d’œuvre et pièces)', 'Services (transfert de données, configuration)', 'Ventes de téléphones neufs',
       'Ventes de téléphones d’occasion (régime de la marge) Régime de la marge : prix de vente moins TVA sur marge', 'Ventes d’accessoires', 'Ventes de pièces détachées']
PROP = dict(PAR=[11550, 1430, 29480, 8160, 1210], MTR=[9020, 990, 17600, 6160, 990], VIN=[6710, 770, 14300, 4730, 770])   # parts des natures de la page
def colonne(code, ttc_nov, ht_0=0):
    """HT de novembre d'un établissement par nature, en euros : ventes à 20 % réparties dans les proportions de la page, occasions sur la marge
    (prix moins TVA sur la marge), ventes à 0 % (FAC-MTR-2027-000398 et 000399, écrans de remplacement : pièces détachées)."""
    occ = [x for x in OCCN if x['etablissement'] == code]
    prix = sum(x['prix'] for x in occ)
    norm = ttc_nov - prix
    ht_e = (norm - tva(norm) + 50) // 100
    occ_e = (prix - sum(x['tva'] for x in occ) + 50) // 100
    c = repartir_e(ht_e, PROP[code])
    c[4] += ht_0 // 100
    return c[:3] + [occ_e] + c[3:]
def repartir_e(total, poids):
    s0 = sum(poids)
    out = [total * w // s0 for w in poids]
    for i in sorted(range(len(poids)), key=lambda i: -(total * poids[i] % s0))[:total - sum(out)]:
        out[i] += 1
    return out
COLS = dict(PAR=colonne('PAR', TN['paris']), MTR=colonne('MTR', TN['montreuil_20'], TN['montreuil_0']), VIN=colonne('VIN', TN['vincennes']))
def ee(n):
    return '{:,}'.format(n).replace(',', ' ') + ' €'
def tableau():
    l = ['%s %s %s %s %s' % (NAT[i], ee(COLS['PAR'][i]), ee(COLS['MTR'][i]), ee(COLS['VIN'][i]), ee(COLS['PAR'][i] + COLS['MTR'][i] + COLS['VIN'][i])) for i in range(6)]
    t = [sum(COLS[c]) for c in ('PAR', 'MTR', 'VIN')]
    return ' '.join(l) + ' Total %s %s %s %s' % (ee(t[0]), ee(t[1]), ee(t[2]), ee(sum(t)))
NOMS = dict(MTR='Montreuil · Croix-de-Chavaux', PAR='Paris 11e · Oberkampf', VIN='Vincennes · Château')
def zliste():
    out = []
    jm = {x['date']: x for x in M['jours']}
    for jj in range(30, 0, -1):
        dt = '%02d/11/2027' % jj
        for c in ('MTR', 'PAR', 'VIN'):
            tot = jm[dt]['total'] if c == 'MTR' else D['paris' if c == 'PAR' else 'vincennes']['jours'][dt]['total']
            rang = int(jm[dt]['numero'][-6:])
            st = {'Transmise': 'Transmis', 'Déposée': 'Déposé'}[statut_er(dt)] if tot else '—'   # le Z, au masculin comme la page ; journée sans vente : rien à déclarer (QM128 a)
            out.append('Z-%s-2027-%06d %s %s %s %s %s' % (c, rang, dt, NOMS[c], E(tot), st, 'Reçu · en cours' if jj >= 22 else 'Comptabilisé'))
    return out
ZL = zliste()


def g_f63(p):
    q = rg('l47', 'f112', 'f150', 'd36', 'QM132 a')
    p.paire(r'Réparations \(main-d’œuvre et pièces\) 11 550 €.*?Total 53 173 € 37 031 € 29 779 € 119 982 €', lambda m: tableau(), q, ['c-caisses'],
            'ventes hors taxes de novembre des trois établissements (données des caisses), réparties par nature dans les proportions de la page ; '
            'téléphones d’occasion : prix de vente moins TVA sur la marge, %d objets, tous à Vincennes (Paris 11e n’a pas « Objets d’occasion ») ; '
            'pièces détachées de Montreuil : 1 200,00 € à 0 %% (FAC-MTR-2027-000398 et 000399) compris' % len(OCCN))
    p.paire(r'Dont 6 Zs de fin de mois transmis et en cours de comptabilisation au cabinet\.', lambda m: 'Dont %d Z de novembre transmis et en cours de comptabilisation au cabinet.'
            % sum(1 for x in ZL if 'Reçu · en cours' in x), q, ['c-compteurs'], 'Z du 22/11 au 30/11 des trois établissements')
    p.paire(r'Z-11-5-MTR 30/11/2027.*?Z-11-1-VIN 07/11/2027 Vincennes ?·? ?Château 9 493,60 € Transmis Comptabilisé', lambda m: ' '.join(ZL[:25]), q, ['c-caisses', 'c-compteurs'],
            'un Z par jour et par établissement (l. 47, l. 112), totaux des données des caisses (l. 150 pour Montreuil) ; e-reporting transmis jusqu’au 20/11, déposé ensuite ; '
            '25 Z sur %d, par pages de 25' % len(ZL))
    p.ajout('sous la liste « Z de caisse de novembre » : « Lignes 1 à 25 sur %d » et « 1 2 3 4 Suivant » (developpement.md l. 36)' % len(ZL), q, ['c-compteurs'])



# ------------------------------------------------------------------ G18 · paiement de FAC-PAR-2027-000321 (QM137 a)
R['pa26'] = 'paiements-et-avoirs.md l. 26 (une vente de plus de 1 000,00 € TTC ne se paie pas en espèces, même en partie)'


def g_fac321(p):
    p.paire(r'(Place de marché en ligne 2 123,50 € 25/11/2027 )Espèces', lambda m: m.group(1) + 'Virement', rg('pa26', 'donnees-fixes l. 126', 'QM137 a'), [],
            'FAC-PAR-2027-000321 (2 123,50 € TTC) ne peut pas être payée en espèces ; la place de marché la règle par virement le 25/11/2027')


# ------------------------------------------------------------------ choix des pages
T = C.textes()
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'groupes_tva.py'), encoding='utf-8').read())
GROUPES = [
    ('clotures', g_clotures, lambda p, S: 'N6.5' not in p and 'CLOTURE_JOURNEE' not in S and (re.search(r'Clôtures \d+ Dernière', S) or re.search(RX_Z, S) or re.search(RX_ZT, S))),
    ('z258', g_z258, lambda p, S: '406 756,03' in S),
    ('ereporting', g_ereporting, lambda p, S: '17 ventes aux particuliers' in S),
    ('n65', g_n65, lambda p, S: '/N6.5-' in p),
    ('ventes', g_ventes, lambda p, S: 'Ventes 872' in S),
    ('paiements', g_paiements, lambda p, S: re.search(r'Paiements 864 ' + MT + ' reçus', S)),
    ('registre', g_registre, lambda p, S: 'CLOTURE_JOURNEE' in S or 'TICKET_EMIS' in S),
    ('releves', g_releves, lambda p, S: 'Crédit d’avoir Reste dû' in S and re.search(RX_RL, S)),
    ('remises', g_remises, lambda p, S: '9 765,84' in S),
    ('r231', g_r231, lambda p, S: '129,00 € 2 048,00 €' in S),
    ('charges', g_charges, lambda p, S: 'Total du mois 14 charges chiffrées sur 15' in S),
    ('gl411', g_gl411, lambda p, S: '411 Clients' in S and re.search(r'Lignes 1 à (?:10|6) sur 24', S)),
    ('gl707', g_gl707, lambda p, S: '707 Ventes de marchandises' in S and 'Lignes 1 à 7 sur 23' in S),
    ('er_cat', g_er_cat, lambda p, S: ('TLB1 20 % 1 966,48 €' in S or 'Total déclaré 2 214,74' in S) and 'TNT1 0 % 150,00' not in S),
    ('er_liste', g_er_liste, lambda p, S: re.search(RX_ER, S) is not None),
    ('er_num', g_er_num, lambda p, S: re.search(r'MTR-(?:2027-)?0051', S) is not None and re.search(RX_ER, S) is None and 'TNT1 0 % 150,00' not in S),
    ('gl512', g_gl512, lambda p, S: 'Règlement de Loyer Montreuil Croix-de-Chavaux de novembre – 4 560,00' in S),
    ('n115', g_n115, lambda p, S: '512 Banque 58 327,81' in S),
    ('services', g_services, lambda p, S: '561,60' in S and 'TNT1 0 % 150,00' not in S),
    ('er_var', g_er_var, lambda p, S: 'TNT1 0 % 150,00' in S and 'TMA1 20 % 41,67' in S),
    ('er_tuiles', g_er_tuiles, lambda p, S: 'Journées préparées 51' in S),
    ('f63', g_f63, lambda p, S: 'Total 53 173 € 37 031 € 29 779 € 119 982 €' in S),
    ('fac321', g_fac321, lambda p, S: 'Place de marché en ligne 2 123,50 € 25/11/2027 Espèces' in S),
] + GROUPES_TVA
EXCLUS = ('/depart-', 'essai-factures-recues/', 'site-public/')
PAGES = {}
for rel in sorted(T):
    if any(x in rel for x in EXCLUS):
        continue
    cib, fa, ftxt = C.cible(rel)
    if fa == 'copie':
        continue
    if cib != rel and cib in T:
        continue
    S = None
    for nom, f, test in GROUPES:
        if S is None:
            S = ecran(rel)
        if test(cib, S):
            if cib not in PAGES:
                PAGES[cib] = Page(cib, rel, fa, ftxt)
            PAGES[cib].groupes.append(nom)
for cib, (etat, cpt) in N107.items():
    PAGES[cib] = Page(cib, N107_DEP, 'nouveau', 'nouvel écran à créer depuis %s (recopiée, puis changée comme dit ; la page de départ prise après son changement '
                      'de ce plan) ; première ligne de bande « Nouvel écran · onglet “Semaines à venir” de la “Trésorerie” de SAS Mobile Express ; état “%s” », puis une '
                      'ligne par changement, chacune avec sa règle ; quatre images (clair et sombre, 1 280 et 390 px) ; repris du lot W6 du plan W' % (N107_DEP, etat))
    PAGES[cib].groupes.append('n107')
for cib, p in PAGES.items():
    for nom, f, test in GROUPES:
        if nom in p.groupes:
            f(p)
vides = sorted(c for c, p in PAGES.items() if not p.ch)
ECARTS = {c: p.ecarts for c, p in PAGES.items() if p.ecarts}
print('textes d’avant cherchés et absents :', sum(len(v) for v in ECARTS.values()))
for c, v in ECARTS.items():
    print('  ', c, '|', ' || '.join(x[:90] for x in v))
for c in vides:
    del PAGES[c]

# ------------------------------------------------------------------ vérification des paires (texte d'avant à l'écran, texte d'après différent)
PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')
problemes = []
for c, p in PAGES.items():
    for x in p.ch:
        if x['texte'].startswith(('Changé', 'Retiré')):
            for a, b in PAIRE.findall(x['texte']):
                if sep(a) not in p.S:
                    problemes.append((c, a))
assert not problemes, problemes[:5]

# ------------------------------------------------------------------ copies, lots
PLAN = {}
for c, p in PAGES.items():
    PLAN[c] = dict(page=c, compte=N107[c][1] if c in N107 else C.compte(c), facon=p.facon, facon_texte=p.ftxt, points=['K'], ids=[], changements=p.ch, groupes=p.groupes, source=p.source)
for src, cs in C.COPIES.items():
    if src in PLAN:
        for cp in cs:
            PLAN[cp] = dict(page=cp, compte=C.compte(cp), facon='copie', facon_texte='copie de %s, refaite depuis sa source par le script des copies ; quatre images recapturées' % src,
                            points=['K'], ids=[], changements=[dict(texte='Copie · refaite depuis %s' % src, regles='groupes_de_copies (pages-suivies.json)', erreurs=[])],
                            groupes=PLAN[src]['groupes'], source=cp)
ORDRE = [g[0] for g in GROUPES]
TITRES_G = dict(clotures='listes des clôtures du jour', z258='fiche du Z-MTR-2027-000258', ereporting='e-reporting du 02/12', n65='clôtures du mois et de l’exercice',
                ventes='liste des ventes', paiements='liste des paiements', registre='registre de la caisse sécurisée', releves='relevés de caisse',
                remises='remises de carte du 21/11', r231='journal des clôtures du cabinet', charges='charges de novembre', gl411='grand livre 411', gl707='grand livre 707',
                er_cat='catégories de l’e-reporting du 02/12', er_liste='liste des journées d’e-reporting', er_num='numéro de l’e-reporting du 02/12', gl512='grand livre 512 de novembre', n115='balance au 03/12', services='encaissements de services du 02/12',
                er_var='journée du 01/12 : exportation et occasion', er_tuiles='tuiles de l’e-reporting', f63='ventes de novembre par nature et Z de novembre', fac321='paiement de FAC-PAR-2027-000321')
TITRES_G.update(TITRES_TVA)
ANCIENS = json.load(open(ICI + 'plan-brut-K1-K4.json', encoding='utf-8'))['lots']
lots, cur, pris, k = {}, [], set(), len(ANCIENS) + 1
for lt, xs in ANCIENS.items():
    lots[lt] = [x['page'] for x in xs if x['page'] in PLAN]
    pris |= set(lots[lt])
for g in ORDRE:
    for c in sorted(PLAN):
        if c in pris or PLAN[c]['facon'] == 'copie' or PLAN[c]['groupes'][0] != g:
            continue
        fam = [c] + [x for x in C.COPIES.get(c, []) if x in PLAN and x not in pris]
        if len(cur) + len(fam) > 35:
            lots['K%d' % k] = cur
            k += 1
            cur = []
        cur += fam
        pris |= set(fam)
if cur:
    lots['K%d' % k] = cur
assert set(PLAN) == pris, set(PLAN) - pris
cid = 0
OUT, TITRES = {}, {}
for lt, ps in lots.items():
    OUT[lt] = []
    for c in ps:
        x = PLAN[c]
        x['ids'] = []
        for ch in x['changements']:
            cid += 1
            x['ids'].append('K%03d' % cid)
        x['lot'] = lt
        OUT[lt].append({k2: x[k2] for k2 in ('page', 'compte', 'facon', 'facon_texte', 'points', 'ids', 'changements', 'lot', 'groupes', 'source')})
    gs = []
    for c in ps:
        for g in PLAN[c]['groupes']:
            if g not in gs:
                gs.append(g)
    TITRES[lt] = ', '.join(TITRES_G[g] for g in gs)
json.dump(dict(lots=OUT, titres_des_lots=TITRES, ordre_des_lots=list(OUT), nombre_de_pages=len(PLAN), changements=cid, pages_sans_changement=vides),
          open(ICI + 'plan-brut.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(ICI + 'o-paires.txt', 'w', encoding='utf-8') as f:
    f.write('Paires du plan des caisses : %d pages, %d changements, %d lots ; chaque texte d’avant est à l’écran de sa page (vérifié)\n' % (len(PLAN), cid, len(OUT)))
    for lt, ps in OUT.items():
        f.write('\n== %s · %s (%d pages)\n' % (lt, TITRES[lt], len(ps)))
        for x in ps:
            f.write('\n%s [%s] %s\n' % (x['page'], x['facon'], ', '.join(x['groupes'])))
            for i, ch in zip(x['ids'], x['changements']):
                f.write('  %s %s\n' % (i, ch['texte'][:600] + (' […]' if len(ch['texte']) > 600 else '')))
    f.write('\nPages trouvées sans changement : %s\n' % ', '.join(vides))
print('pages', len(PLAN), 'changements', cid, {k2: len(v) for k2, v in OUT.items()})
print('sans changement', vides)
