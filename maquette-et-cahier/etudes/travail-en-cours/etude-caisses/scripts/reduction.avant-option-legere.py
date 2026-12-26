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
ACCORDS_DES_LISTES = re.compile(
    r'^Changé · « Z-[A-Z]{3}-2027-\d{6} |^Note · cette page montre l’histoire de caisse|^Changé · « (?:À encaisser|En retard) |^Ajout · ligne de bande « Puces montrées'
    r'|^Changé · « NON_RESIDENT_DECLARE|^Ajout · valeur « 02/12/2027 » dans le champ|^Changé · « [A-Z]\. [A-Z][a-zé]+ \d\d/\d\d/\d{4} à |^Ajout · note sous la liste des relevés')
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
    for ch in p.ch:
        t = ch['texte']
        if p.facon == 'nouveau' or 'plan W' in t:
            garde.append(ch)                                                        # écrans et fonctions repris du lot W6
        elif 'prorata' in gs and ('Assurances Assurance Commerce Plus' in t or 'Total des régularisations' in t):
            garde.append(ch)                                                        # (b) assurance hors du prorata (QM195)
        elif t.startswith(TVA_GARDEES):
            garde.append(ch)                                                        # (b) CA3 en euros (QM191) ; échéance « vers le » (l. 34)
        elif 'banque' in gs and 'CAMT.053 86 » → «' in t:
            garde.append(ch)                                                        # (a) période du relevé et opérations du 01/12 et du 02/12 sur le même écran
        elif 'z258' in gs and p.cible in CONTENU:
            garde.append(ch)                                                        # (a) contenu du Z ≠ son total, sur la fiche même
        elif gs & LISTES and p.cible in SEUL and not ACCORDS_DES_LISTES.search(t) and not t.startswith('Copie'):
            garde.append(ch)                                                        # (a) pied, tuiles, total et page 1 d'une liste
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


TITRES_REDUITS = dict(z258='contenu du Z-MTR-2027-000258 sur sa fiche', ventes='liste des ventes : tuiles, pied et page 1',
                      paiements='liste des paiements : tuiles, pied et page 1', registre='registre de la caisse sécurisée : séquences, pied et page 1',
                      releves='relevés de caisse : lignes que le pied compte', clotures='listes des clôtures du jour : tuile, pied, total et page 1',
                      tva_l='CA3 en euros (lignes, juillet et août), échéance « vers le », estimation avec les pièces en attente',
                      e104='Trésorerie : onglets et ligne du plan W', banque='période du relevé de novembre et relevé du 06/12 sur N23.10',
                      dec512='mois de la liste des écritures du 03/12', prorata='prorata sans l’assurance')


PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')
for cib, p in PAGES.items():
    reduire(p)
