# ------------------------------------------------------------------ réduction du plan K (décision de l'éditeur du 19/12/2026)
# Lu par faire_plan_caisses.py (exec), après les groupes. nouveau-piliqi.md l. 41 : le zéro erreur vaut pour le code, pas pour la maquette ;
# dans la maquette ne se corrige que ce qui changerait le code (règle, fonction, droit, mention, façon de calculer) ou une erreur visible sur
# un seul écran ; les données d'exemple ne s'accordent plus d'une page à l'autre. Restent donc :
#  (a) un total ou un compteur faux sur l'écran même : les erreurs que c-compteurs et c-totaux trouvent aujourd'hui, et celles de c-caisses
#      qui ne lisent qu'une page (compteur sous le plus grand numéro montré, contenu d'un Z, suite des tickets), avec ce qu'il faut à la même
#      page pour que sa liste tombe juste (lignes de la page 1, pied, barre, total de la liste, tuiles qui se partagent la liste) ;
#  (b) une règle, un calcul, un droit ou une mention faux à l'écran ; et les écrans et fonctions repris du lot W6 du plan W.
# Tout accord de montants d'exemple entre pages part : TVA de novembre recalculée (QM139), banque et 512, grands livres, balance, charges,
# e-reporting, clôtures du mois, remises, lignes de caisse refaites sur les données.
R['np41'] = 'nouveau-piliqi.md l. 41 (zéro erreur pour le code ; dans la maquette, une erreur visible sur un seul écran se corrige)'
R['dt34'] = 'declaration-de-tva.md l. 34 (échéance : jamais un jour fixe, « vers le JJ »)'
R['dt68'] = 'declaration-de-tva.md l. 68 à 71 (la CA3 s’arrondit à l’euro, ligne par ligne ; ses totaux sont les sommes des lignes arrondies)'
R['ct97'] = 'charges-et-tva.md l. 97 (l’estimation se montre avec les charges à valider)'
R['cp91'] = 'comptabilite.md l. 91 (relevés importés)'
R['e33b'] = 'ecrans.md l. 33 (une liste charge les lignes de sa période)'
R['ct133'] = ('charges-et-tva.md l. 133 (une prime d’assurance se propose sans TVA ; une ligne sans TVA ou à 0 % n’est jamais « mixte » et n’entre '
             'dans aucune régularisation du prorata ; décision de Claude, option recommandée, 19/12/2026)')
R['ct111'] = ('comptabilite.md l. 111 (l’échéance « TVA de [mois] (CA3) » montre la ligne 32 de la CA3 que le cabinet lié a préparée ; décision de '
             'Claude, option recommandée, 19/12/2026)')


def _avant_erreurs():
    """Pages où un contrôle d'aujourd'hui trouve une erreur que l'écran montre seul (une page d'origine compte aussi pour sa page à part de 1d)."""
    seul, contenu = set(), set()
    for k in ('compteurs', 'totaux', 'caisses'):
        for e in json.load(open(ICI + 'controles/resultats/avant/%s.json' % k, encoding='utf-8'))['erreurs']:
            if k == 'caisses' and e['regle'] not in ('compteur', 'contenu', 'suite'):
                continue
            pages = {e['page'], 'images-module-1d/' + e['page'].replace('/', '-')}
            seul |= pages
            if k == 'caisses' and e['regle'] == 'contenu':
                contenu |= pages
    return seul, contenu


SEUL, CONTENU = _avant_erreurs()
LISTES = {'clotures', 'ventes', 'paiements', 'registre', 'releves'}
# ------------------------------------------------------------------ option légère des listes (décision de Claude, option recommandée, 19/12/2026)
# Aucune ligne ne s'ajoute à une liste. Sur chaque liste, la période, les tuiles, l'onglet, le pied et le total suivent les seules lignes
# qu'elle montre : l'écran tombe juste par lui-même, comme si sa période n'avait que ces lignes (ecrans.md l. 106). Une ligne hors de la
# période choisie se retire. Le choix d'une option du filtre « Période » (ou la valeur du champ « Du » du registre) n'est pas un texte de
# l'écran : il s'écrit sans « → », et la porte des lots K le lit dans le code de la page (option « selected », attribut « value »).
R['e33l'] = 'ecrans.md l. 33 (une liste charge les lignes de sa période, le mois en cours au départ)'
R['e106'] = ('ecrans.md l. 106 (les tuiles suivent la période de la liste, jamais sa recherche ni ses filtres, et ne sont marquées choisies que si rien '
             'd’autre ne filtre la liste ; l’onglet actif, le pied et le total comptent toutes ses lignes filtrées de la période)')
R['c155'] = 'caisse-et-clotures.md l. 155 (registre signé : six suites, chacune numérotée sans trou)'
R['leg'] = 'option légère (décision de Claude, option recommandée, 19/12/2026 : aucune ligne ajoutée ; la liste tombe juste par ses seules lignes)'
DEBUT_7J = (2027, 11, 27)                 # « 7 derniers jours » au 03/12/2027 : du 27/11 au 03/12
MODES_P = r'(Carte bancaire|Espèces|Chèque|Virement|Prélèvement|Paiement en ligne|Titres-restaurant|Chèques-vacances)'
TUILE_CHOISIE = '<button aria-pressed="true" class="cx-tile on" data-a="lxt" data-k="" data-v="" type="button">'
TUILE_LIBRE = '<button aria-pressed="false" class="cx-tile" data-a="lxt" data-k="" data-v="" type="button">'


def _jour(s):
    return (int(s[6:10]), int(s[3:5]), int(s[:2]))


def _cts(mt):
    v = int(re.sub(r'\D', '', mt))
    return -v if mt.strip().startswith('−') else v


def _pl(n, un, plusieurs, aucun):
    return aucun if n == 0 else '%s %s' % (N(n), un if n == 1 else plusieurs)


def _periode(p, choix, note):
    p.ch.append(dict(texte='Changé · filtre « Période » : l’option choisie passe de « Toutes les dates » à « %s » (%s)' % (choix, note),
                     regles=rg('e106', 'e33l', 'leg'), erreurs=[]))


def _pied(p, n, note=''):
    return pied(p, n, n, rg('e106', 'leg'), ['c-compteurs', 'c-totaux'], note)


def _barre_une(p):
    p.paire(r'(?<=€ )(?:\d+ ){1,4}(?:… \d+ )?Suivant', lambda m: '1 Suivant', rg('e106', 'leg'), [], 'une seule page : la barre reste, « Suivant » grisé')


def _tuile_libre(p, note):
    """La tuile « tout » n'est plus marquée choisie quand autre chose filtre la liste (onglet, recherche) : ecrans.md l. 106."""
    brut = open(C.EC + p.source, encoding='utf-8').read()
    if TUILE_CHOISIE in brut:
        p.ch.append(dict(texte='Changé · « %s » → « %s » (%s)' % (TUILE_CHOISIE, TUILE_LIBRE, note), regles=rg('e106', 'leg'), erreurs=['c-totaux']))


def leger_clotures(p, orig):
    S = p.S
    rx = RX_ZT if re.search(r'Z-[A-Z]{3}-2027-\d{6} Journée', S) else RX_Z
    lignes = list(re.finditer(rx, S))
    garde = [m for m in lignes if _jour(m.group(3)) >= DEBUT_7J]
    hors = [m for m in lignes if _jour(m.group(3)) < DEBUT_7J]
    n = len(garde)
    _periode(p, '7 derniers jours', 'du 27/11 au 03/12/2027 : la liste montre les clôtures du %s au %s' % (garde[-1].group(3)[:5], garde[0].group(3)[:5]))
    p.retire([m.group(0) for m in hors], 'journées hors des 7 derniers jours', rg('e106', 'leg'), ['c-totaux'])
    p.paire(r'Clôtures \d+(?= Dernière)', lambda m: 'Clôtures %d' % n, rg('e106', 'leg'), ['c-totaux', 'c-caisses'],
            'la tuile compte les clôtures de la période, celles que la liste montre')
    auto = sum(1 for m in garde if m.group(8) == 'Automatique, à minuit')
    p.paire(r'Clôtures automatiques \d+', lambda m: 'Clôtures automatiques %d' % auto, rg('e106', 'leg'), [])
    dec = [m for m in garde if m.group(3).endswith('/12/2027')]
    p.paire(r'Ce mois-ci ' + MT + r' \d+ journées? clôturées?', lambda m: 'Ce mois-ci %s %s' % (
        E(sum(_cts(x.group(6)) for x in dec)), _pl(len(dec), 'journée clôturée', 'journées clôturées', 'Aucune journée clôturée')), rg('e106', 'leg'), [])
    _pied(p, n)
    p.paire(r'Total TTC : ' + MT, lambda m: 'Total TTC : %s' % E(sum(_cts(x.group(6)) for x in garde)), rg('e106', 'leg'), ['c-totaux'],
            'somme de la colonne « Total TTC » des %d clôtures montrées' % n)
    _barre_une(p)


RX_VENTE = re.compile(r'Brouillon Facture |(?:TK|FAC)-MTR-2027-\d{6} (?:Ticket|Facture) (\d\d/\d\d/\d{4})')


def _lignes_ventes(S):
    """[(sorte, date ou None, TTC, reste dû, statut « En retard »)] de la liste, du haut en bas."""
    fin = S.find('Affichage de')
    debuts = list(RX_VENTE.finditer(S))
    out = []
    for i, m in enumerate(debuts):
        seg = S[m.start():debuts[i + 1].start() if i + 1 < len(debuts) else fin]
        mts = re.findall(MT, seg)
        sorte = 'brouillon' if m.group(0).startswith('Brouillon') else ('ticket' if m.group(0).startswith('TK') else 'facture')
        out.append((sorte, m.group(1), _cts(mts[0]), _cts(mts[1]) if sorte != 'brouillon' and len(mts) > 1 else 0, ' En retard ' in seg))
    return out


def leger_ventes(p, orig):
    S = p.S
    ls = _lignes_ventes(S)
    if 'E9.3' in p.cible:
        # onglet « Factures » actif, période « Toutes les dates » : onglet, pied, total et tuiles tiennent déjà (12 factures, 13 278,46 €,
        # 7 ouvertes pour 7 727,32 €, 1 en retard) ; seule la tuile « Ventes » ne doit plus être marquée choisie
        _tuile_libre(p, 'l’onglet « Factures » filtre la liste : la tuile « Ventes 872 » ne se marque plus choisie ; « Affichage de 1 à 12 sur 12 résultats » '
                        'et le total comptent les lignes de l’onglet')
        return
    recherche = 'recherche' in p.cible
    nf = sum(1 for s in ls if s[0] in ('brouillon', 'facture'))
    nt = sum(1 for s in ls if s[0] == 'ticket')
    nb = sum(1 for s in ls if s[0] == 'brouillon')
    ouvertes = [s for s in ls if s[0] == 'facture' and s[3] > 0]
    retard = [s for s in ls if s[0] == 'facture' and s[4]]
    assert all(s[1] is None or s[1].endswith('/12/2027') for s in ls), p.cible
    _periode(p, 'Ce mois-ci', 'la liste montre des ventes du 02/12 et du 03/12/2027 et %s' % _pl(nb, 'brouillon', 'brouillons', 'aucun brouillon'))
    p.paire(r'Ventes \d[\d ]*? \d[\d ]*? factures? \d[\d ]*? tickets?', lambda m: 'Ventes %s %s · %s' % (
        N(nf + nt), _pl(nf, 'facture', 'factures', 'Aucune facture'), _pl(nt, 'ticket', 'tickets', 'Aucun ticket')), rg('e106', 'leg'), ['c-totaux', 'c-caisses'],
        'la tuile compte les ventes de la période%s' % (', avant la recherche' if recherche else ''))
    p.paire(r'À émettre \d+ \d+ brouillons? pas encore émis', lambda m: 'À émettre %d %s pas encore émis' % (nb, _pl(nb, 'brouillon', 'brouillons', 'Aucun brouillon')),
            rg('e106', 'leg'), [])
    p.paire(r'À encaisser ' + MT + r' \d+ factures? ouvertes?', lambda m: 'À encaisser %s %s' % (
        E(sum(s[3] for s in ouvertes)), _pl(len(ouvertes), 'facture ouverte', 'factures ouvertes', 'Aucune facture ouverte')), rg('e106', 'leg'), [])
    p.paire(r'En retard ' + MT + r' \d+ factures? échues?', lambda m: 'En retard %s %s' % (
        E(sum(s[3] for s in retard)), _pl(len(retard), 'facture échue', 'factures échues', 'Aucune facture échue')), rg('e106', 'leg'), [])
    if recherche:
        # la recherche « TK-MTR-2027-008192 » filtre la liste : onglet, retraits, pied, total et barre du plan gardés ; la tuile ne se marque plus choisie
        for ch in orig:
            tx = ch['texte']
            if tx.startswith(('Changé · « Tout ', 'Retiré · ', 'Changé · « Affichage', 'Changé · « Total TTC', 'Changé · « 1 2 … 35 Suivant')):
                p.ch.append(dict(ch, texte=tx.replace('les tuiles comptent tout l’établissement', 'les tuiles suivent la période, jamais la recherche'),
                                 regles=ch['regles'] + ' ; ' + rg('e106')))
        _tuile_libre(p, 'la recherche, visible dans son champ, filtre la liste : la tuile « Ventes » ne se marque plus choisie (QM125 a)')
        return
    p.paire(r'Tout \d+ Factures \d+ Tickets \d+', lambda m: 'Tout %s Factures %s Tickets %s' % (N(nf + nt), N(nf), N(nt)), rg('e106', 'leg'), ['c-compteurs'])
    _pied(p, len(ls))
    p.paire(r'Total TTC : ' + MT, lambda m: 'Total TTC : %s' % E(sum(s[2] for s in ls)), rg('e106', 'leg'), ['c-totaux'],
            'somme de la colonne « TTC » des %d lignes montrées, brouillons compris' % len(ls))
    _barre_une(p)


RX_PAIE = re.compile(r'(\d\d/\d\d/\d{4}) (?:(?!\d\d/\d\d/\d{4} ).)*? ' + MODES_P + r' (' + MT + r') ((?:TK|FAC)-MTR-2027-\d{6})')


def leger_paiements(p, orig):
    S = p.S
    ls = [(m.group(1), m.group(2), _cts(m.group(3))) for m in RX_PAIE.finditer(S)]
    n, tot = len(ls), sum(x[2] for x in ls)
    auj = [x for x in ls if x[0] == '03/12/2027']
    esp = [x for x in ls if x[1] == 'Espèces']
    corr = [x for x in ls if x[2] < 0]
    assert all(x[0].endswith('/12/2027') for x in ls), p.cible
    _periode(p, 'Ce mois-ci', 'la liste montre des paiements du 02/12 et du 03/12/2027')
    p.paire(r'Paiements \d[\d ]*? ' + MT + ' reçus', lambda m: 'Paiements %s %s reçus' % (N(n), E(tot)), rg('e106', 'leg'), ['c-totaux'],
            'la tuile compte les lignes de la période%s' % (', la contre-passation comprise' if corr else ''))
    p.paire(r'Aujourd’hui ' + MT + r' \d+ paiements?', lambda m: 'Aujourd’hui %s %s' % (E(sum(x[2] for x in auj)), _pl(len(auj), 'paiement', 'paiements', 'Aucun paiement')),
            rg('e106', 'leg'), [])
    p.paire(r'Espèces ' + MT + r' [\d ]*?\d paiements?', lambda m: 'Espèces %s %s' % (E(sum(x[2] for x in esp)), _pl(len(esp), 'paiement', 'paiements', 'Aucun paiement')),
            rg('e106', 'leg'), [])
    p.paire(r'Contre-passations \d+ (?:Aucune correction|\d+ corrections?)', lambda m: 'Contre-passations %d %s' % (
        len(corr), _pl(len(corr), 'correction', 'corrections', 'Aucune correction')), rg('e106', 'leg'), [])
    _pied(p, n)
    p.paire(r'Total : ' + MT, lambda m: 'Total : %s' % E(tot), rg('e106', 'leg'), ['c-totaux'], 'somme de la colonne « Montant » des %d lignes montrées' % n)
    _barre_une(p)


RX_REG = re.compile(r'(Paiements|Tickets|Clôtures|Événements|Factures|Avoirs) (?:Séquence )?(\d+) (?:Type ou code )?([A-Z_0-9]+) (?:Horodatage )?(\d\d/\d\d/\d{4}) à '
                    r'(\d\d:\d\d:\d\d) (?:Opérateur )?(Automatique|[A-Z]\. [A-Z][a-zé]+) (?:Document )?(\S+) (?:Signature )?(\S+) Afficher')


def leger_registre(p, orig):
    S = p.S
    ls = list(RX_REG.finditer(S))
    garde = [m for m in ls if m.group(4) == '03/12/2027']
    hors = [m for m in ls if m.group(4) != '03/12/2027']
    p.ch.append(dict(texte='Changé · le champ « Du » du filtre prend la valeur 03/12/2027 (il était vide) : la liste montre les enregistrements du 03/12/2027',
                     regles=rg('e106', 'e33l', 'leg'), erreurs=[]))
    p.retire([m.group(0) for m in hors], 'enregistrements d’avant le 03/12/2027, hors de la période du filtre', rg('e106', 'leg'), ['c-compteurs'])
    p.paire(RX_EV, lambda m: (m.group(0).replace(' %s ' % m.group(2), ' %s ' % N(EV[(m.group(3), m.group(4))]['sequence']), 1)
                              if (m.group(3), m.group(4)) in EV and m.group(4).startswith('03/12/2027') else None),
            rg('c155', 'caisse-et-clotures.md l. 47 (un Z chaque jour)', 'QM127 a'), ['c-caisses'],
            'chaque suite est numérotée sans trou depuis le 20/03/2027 : la suite des tickets suit leurs numéros (TK-MTR-2027-008192 est le 8 192e), '
            'celle des clôtures compte les 258 Z et les 9 clôtures du mois (mars à novembre) ; paiements : %s' % N(RG['chaines']['Paiements']))
    _pied(p, len(garde))
    p.retire(['Les 100 plus récents sur 1792 : affinez par la chaîne, la période ou le code.'],
             'la liste filtrée compte %d enregistrements, sous la limite des 100 plus récents' % len(garde), rg('e106', 'leg'), [])


RX_RLV = re.compile(r'(?:H\. Perrin|R\. Diallo|T\. Girard) \d\d/\d\d/\d{4} à \d\d:\d\d (?:\d\d/\d\d/\d{4} à \d\d:\d\d|—) ')


def leger_releves(p, orig):
    n = len(RX_RLV.findall(p.S))
    _pied(p, n, 'la journée du 02/12/2027 est choisie' if 'journee-cloturee' in p.cible else 'les lignes que la liste montre')


LEGER = dict(clotures=leger_clotures, ventes=leger_ventes, paiements=leger_paiements, registre=leger_registre, releves=leger_releves)


TVA_GARDEES = ('Changé · « août 2027 104 708 € 22 402 € 13 225 € 9 176 € »', 'Changé · « juillet 2027 114 453 € 24 487 € 14 259 € 10 227 € »',
               'Changé · « échéance le lundi 20 décembre 2027 »', 'Changé · « Échéance 20/12/2027 Dans 17 jours »')


def _euro(x):
    return N(x) + ' €'


def _ca3_en_euros(avant):
    """Lignes de la CA3 de F10.10 en euros, ligne par ligne ; 28 et 32 = 16 − 23 des lignes arrondies ; la note « dont la marge … » reste."""
    vals = list(re.finditer(r'\d{1,3}(?: \d{3})*,\d\d €', avant))
    arr = []
    for m in vals:
        c = int(m.group(0)[:-2].replace(' ', '').replace(',', ''))
        arr.append((c + 50) // 100)
    l16 = arr[[i for i, m in enumerate(vals) if avant[max(0, m.start() - 160):m.start()].rstrip().endswith('appartient à l’État.')][0]]
    l23 = arr[[i for i, m in enumerate(vals) if avant[max(0, m.start() - 40):m.start()].rstrip().endswith('Total de la TVA déductible')][0]]
    out, k = [], 0
    for i, m in enumerate(vals):
        out.append(avant[k:m.start()])
        avant_txt = avant[max(0, m.start() - 60):m.start()]
        if avant_txt.rstrip().endswith('occasions :'):
            out.append(m.group(0))
        elif avant_txt.rstrip().endswith(('TVA nette due', 'Prélevé sur le compte de la société à l’échéance.')):
            out.append(_euro(l16 - l23))
        else:
            out.append(_euro(arr[i]))
        k = m.end()
    out.append(avant[k:])
    return ''.join(out), l16 - l23


def reduire(p):
    gs = set(p.groupes)
    garde = []
    if gs & LISTES and p.cible in SEUL:
        orig, p.ch = p.ch, []
        LEGER[p.groupes[0]](p, orig)                                                # (a) option légère : la liste tombe juste par ses lignes
        garde, p.ch = p.ch, orig
    for ch in p.ch:
        t = ch['texte']
        if p.facon == 'nouveau' or 'plan W' in t:
            if 'TVA de novembre 17 018,00 €, la CA3 préparée par le cabinet lié' in t:
                ch = dict(ch, regles=ch['regles'] + ' ; ' + rg('ct111'))             # échéance « TVA de novembre (CA3) » = ligne 32 de la CA3 du cabinet
            garde.append(ch)                                                        # écrans et fonctions repris du lot W6
        elif 'prorata' in gs and ('Assurances Assurance Commerce Plus' in t or 'Total des régularisations' in t):
            garde.append(dict(ch, regles=rg('ct133') + ' ; ' + ch['regles']))      # (b) assurance hors du prorata (QM195)
        elif t.startswith(TVA_GARDEES):
            garde.append(ch)                                                        # (b) CA3 en euros (QM191) ; échéance « vers le » (l. 34)
        elif 'banque' in gs and 'CAMT.053 86 » → «' in t:
            garde.append(ch)                                                        # (a) période du relevé et opérations du 01/12 et du 02/12 sur le même écran
        elif 'z258' in gs and p.cible in CONTENU:
            garde.append(ch)                                                        # (a) contenu du Z ≠ son total, sur la fiche même
    q = rg('np41')
    for ch in p.ch:
        t = ch['texte']
        if t.startswith('Changé · « Avec les pièces en attente 16 309,03 € À payer 12 pièces pas encore validées »'):
            garde.append(dict(texte='Changé · « Avec les pièces en attente 16 309,03 € À payer 12 pièces pas encore validées » → « Avec les pièces en attente '
                                    '11 242,73 € À payer 12 pièces pas encore validées » (des pièces en attente n’ajoutent que de la TVA déductible : l’estimation avec '
                                    'elles ne dépasse jamais la TVA des écritures validées, 11 262,57 € sur le même écran ; 11 242,73 €, l’estimation de F10.3)',
                              regles=rg('ct97', 'np41'), erreurs=[]))
        elif t.startswith('Changé · « A1 Ventes et prestations de services Le total hors taxes de ce que la société a vendu') and 'F10.10' in p.cible:
            a = PAIRE.findall(t)[0][0]
            b, td = _ca3_en_euros(a)
            garde.append(dict(texte='Changé · « %s » → « %s » (la CA3 se déclare en euros, ligne par ligne ; 28 et 32 = 16 − 23 des lignes arrondies : %s)' % (a, b, _euro(td)),
                              regles=rg('dt68', 'np41'), erreurs=[]))
            garde.append(dict(texte='Changé · « Montant à payer 11 262,57 € » → « Montant à payer %s » (la CA3 se déclare en euros, la ligne 32 du même écran)' % _euro(td),
                              regles=rg('dt68', 'np41'), erreurs=[]))
    S = p.S
    m = re.search(r'Mois : Novembre 2027 Numéro Date Pièce Libellé Débit Crédit État [A-Z0-9-]+ \d{6} 03/12/2027', S)
    if m:
        garde.append(dict(texte='Changé · « Mois : Novembre 2027 » → « Mois : Décembre 2027 » (la liste montre des écritures du 03/12/2027 sous le mois choisi)',
                          regles=rg('e33b', 'np41'), erreurs=[]))
    if 'N23.10' in p.cible and '06/12/2027 VIR SEPA Stripe VERS-4K9D-1206 + 1 494,87 €' in S:
        garde.append(dict(texte='Ajout · en tête du tableau « Relevés importés », la ligne « 03/12/2027 – 06/12/2027 CAMT.053 1 S. Haddad 06/12/2027 » (la liste montre une '
                                'opération du 06/12/2027, qu’aucun relevé montré ne porte)', regles=rg('cp91', 'np41'), erreurs=[]))
        garde.append(dict(texte='Changé · « 6411 170 553,73 € au dernier relevé, le 02/12/2027 » → « 6411 172 048,60 € au dernier relevé, le 06/12/2027 » (le dernier relevé '
                                'est celui du 06/12 ; son opération, le versement de Stripe de 1 494,87 €, s’ajoute au solde du 02/12)', regles=rg('cp91', 'np41'), erreurs=[]))
    p.ch = garde
    w = [g for g in ('e62w',) if g in gs and g != p.groupes[0] and any('plan W' in c['texte'] for c in garde)]
    p.groupes = [p.groupes[0]] + w


TITRES_REDUITS = dict(z258='contenu du Z-MTR-2027-000258 sur sa fiche', ventes='liste des ventes : période, tuiles, onglet, pied et total de ses lignes',
                      paiements='liste des paiements : période, tuiles, pied et total de ses lignes', registre='registre de la caisse sécurisée : période, séquences et pied',
                      releves='relevés de caisse : pied de leurs lignes', clotures='listes des clôtures du jour : période, tuiles, pied et total de leurs lignes',
                      tva_l='CA3 en euros (lignes, juillet et août), échéance « vers le », estimation avec les pièces en attente',
                      e104='Trésorerie : onglets et ligne du plan W', banque='période du relevé de novembre et relevé du 06/12 sur N23.10',
                      dec512='mois de la liste des écritures du 03/12', prorata='prorata sans l’assurance')


PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')
for cib, p in PAGES.items():
    reduire(p)
