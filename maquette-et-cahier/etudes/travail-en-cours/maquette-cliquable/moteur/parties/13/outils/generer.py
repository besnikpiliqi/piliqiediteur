import sys, json, re
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import meme_compte, norm
R = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'
inv = json.load(open(R + '13/inventaire.json'))
glob_ = json.load(open(R + '_global.json'))
P = {p['page']: p for p in inv['pages']}

# contexte (texte du bloc) de chaque élément
ctxs = {}
for ligne in open(R + '13/outils/contexte.txt', encoding='utf-8').read().split('\n'):
    m = re.match(r'(\S+) #(\d+) \[(\w+)\] «(.*?)» :: (.*)$', ligne)
    if m:
        ctxs[(m.group(1), int(m.group(2)))] = m.group(5)

def pg(cible, raison, proche=False):
    d = {'decision': 'page', 'cible': cible, 'raison': raison}
    if proche:
        d['au_plus_proche'] = True
    return d
def hors(cible, raison):
    return {'decision': 'hors', 'cible_hors': cible, 'raison': raison}
def dessiner(ecran, raison, classe='maquette'):
    return {'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison, 'classe': classe}
def affichage(raison):
    return {'decision': 'affichage', 'raison': raison}

# ----------------------------------------------------------------- menu
PREF13 = ['R13.1-accueil-proprietaire', 'R13.3', 'N13.2-dossier', 'N13.4-comptabilite-tenue-dans-piliqi',
          'N13.4-comptabilite-tenue-par-le-cabinet-comptes', 'N13.4-comptabilite-assistant', 'N13.4', 'N13.2', 'R13', 'N13', 'Q13']
PREFAUTRE = ['R16.1', 'R14.1', 'R15.1', 'R17.1', 'R16.', 'R17.', 'R18.', 'R14', 'R15', 'N16', 'N17', 'N18']

EXACT = ['R13.1-accueil-proprietaire', 'R13.4-membres', 'R13.3-dossiers-proprietaire', 'R13.6-journal-d-audit', 'R13.5-identite-du-cabinet']

def classer(pages, prefs):
    for x in EXACT:
        if x in pages:
            return x
    for pref in prefs:
        for x in pages:
            if x.startswith(pref):
                return x
    return pages[0]

def menu_cible(p, lab):
    """(partie, page) d'une entrée de menu pour le compte de la page p, ou None."""
    L = lab
    c13, cautre = [], []
    for k, v in glob_.items():
        if not meme_compte(v['compte'], p['compte']):
            continue
        if not v['menu_actif'] or norm(v['menu_actif'][0]) != norm(L):
            continue
        if v['a_fenetre']:
            continue
        if v['partie'] == '13':
            c13.append(v['page'])
        elif v['partie'] in ('14', '15', '16', '17', '18', '03', '09', '2c', '21', '26', '25', '19', '20', '1c', '23', '24', '10', '11', '12'):
            cautre.append(k)
    c13 = [x for x in c13 if x != p['page']]
    if c13:
        return ('13', classer(c13, PREF13))
    if cautre:
        k = classer([x.split(':', 1)[1] for x in cautre], PREFAUTRE)
        return ('x', [x for x in cautre if x.endswith(':' + k)][0])
    return None

def menu(p, e):
    lab = e['libelle']
    l = lab.lower()
    if l.startswith('règles fiscales'):
        return hors('03:E3.4-veille-du-cabinet-versions', 'veille et mises à jour du cabinet, dessinée en partie 03')
    if l == 'nouveau dossier':
        return pg('R13.3-nouveau-dossier', 'entrée « Nouveau dossier » du menu du propriétaire : la fenêtre de création')
    if l.startswith('ca cabinet exemple'):
        cible = menu_cible(p, 'Accueil')
        nom = 'accueil du cabinet'
    elif l == 'portefeuille':
        cible = menu_cible(p, 'Dossiers')
        nom = 'portefeuille = la liste des dossiers (décision des parties 25 et 26)'
    else:
        cible = menu_cible(p, lab)
        nom = lab
    if cible is None:
        return dessiner(f"Page « {'Accueil' if l.startswith('ca cabinet') else ('Dossiers' if l == 'portefeuille' else lab)} » vue par {p['compte'].split(' Membre')[0]}",
                        f"aucune page d'aucune partie ne montre « {nom} » pour ce compte (règle 7 : même compte)")
    if cible[0] == '13':
        return pg(cible[1], f"{nom} : la page de la partie pour le même compte (règle 7)")
    return hors(cible[1], f"{nom} : écran du même compte dessiné dans une autre partie")

# ----------------------------------------------------------------- contenu
def code_de(ctx):
    m = re.search(r'\b(0\d{3})\b', ctx)
    return m.group(1) if m else None

ECH = {'0427': '15:R15.1-echanges-du-dossier', '0512': '15:R15.1-echanges-consultation', '0633': '15:R15.1-echanges-sans-echange',
       '0702': '15:R15.1-echanges-proprietaire-en-lecture', '0388': '15:R15.1-echanges-dossier-non-relie', '0731': '15:R15.1-echanges-lien-termine'}
PIECES = {'0427': '16:R16.3-pieces-tenue-par-mon-cabinet', '0655': '16:R16.3-pieces-tenue-dans-piliqi', '0702': '16:R16.3-pieces-sans-signataire'}
BANQUE = {'0427': '16:R16.4-banque-tenue-par-mon-cabinet', '0512': '16:R16.4-banque-non-partagee'}
CHARGES = {'0633': '14:R14.2-charges-collaboratrice', '0702': '14:R14.2-charges-sans-signataire', '0641': '14:R14.2-charges-sans-report-du-credit'}
TVA = {'0702': '17:R17.1-tva-sans-signataire', '0512': '17:R17.1-tva-societe-suspendue', '0731': '17:R17.1-tva-lien-termine', '0655': '17:R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union'}
SYNTH = {'0427': '16:R16.1-synthese-tenue-par-mon-cabinet', '0512': '16:R16.1-synthese-lien-insuffisant', '0641': '16:R16.1-synthese-tenue-hors-de-piliqi',
         '0655': '16:R16.1-synthese-tenue-dans-piliqi', '0633': '16:R16.1-synthese-societe-suspendue'}

LIGNE_VOS_CLIENTS = re.compile(r'^(0\d{3}) .*?\b\d{3} \d{3} \d{3}\b')


RANGEES = {}


def rangee(page, i):
    """Texte de la ligne de tableau (<tr>) qui porte l'élément i de la page, ou '' (lot W24 : une case du tableau
    « Vos clients » dont le texte voisin ne nomme pas le dossier)."""
    if page not in RANGEES:
        from bs4 import BeautifulSoup
        from commun import corps_seul, extraire
        src = json.load(open(R + '13/sources.json'))
        els = extraire(BeautifulSoup(corps_seul(open(src[page], encoding='utf-8').read()), 'html.parser'))
        RANGEES[page] = [norm(e['el'].find_parent('tr').get_text(' ')) if e['el'].find_parent('tr') else '' for e in els]
    t = RANGEES[page]
    return t[i] if 0 <= i < len(t) else ''


def ligne_vos_clients(ctx):
    """Code du dossier si le texte est celui d'une ligne du tableau « Vos clients » / « Mes dossiers » (lot W24 : code, nom,
    SIREN, état, période, pièces, factures à encaisser, charges à valider, date, rôle), sinon None."""
    m = LIGNE_VOS_CLIENTS.match(ctx)
    return m.group(1) if m else None


def ouvrir(p, e, ctx):
    c = code_de(ctx)
    cl = ctx.lower()
    nom = p['page']
    pc = p['compte']
    if ligne_vos_clients(ctx):
        # « Ouvrir » au bout d'une ligne du tableau des dossiers : le dossier lui-même, comme son nom en tête de ligne
        d = dossier_ligne(p, c)
        if d is not None:
            return d
    if 'accès suspendu' in cl:
        return hors('16:R16.1-synthese-societe-suspendue', 'dossier dont l’accès est suspendu : la synthèse « société suspendue », partie 16')
    if 'dossier non lié' in cl:
        if c == '0388':
            return pg('R13.3-dossier-equipe-proposee', 'dossier 0388 : la fiche du dossier du Dr A. K. (même compte, état « équipe proposée »)', True)
        return hors('16:R16.1-synthese-client-non-lie', 'dossier non lié : la synthèse d’un client non lié, partie 16 (dessinée pour le Dr A. K.)')
    if 'pièces à traiter' in cl:
        if 'saisie au brouillard' in cl:
            return hors('14:R14.1-role-assistante', 'pièces à traiter vues par l’assistante, partie 14')
        return hors(PIECES.get(c, '14:R14.1-suivi-des-pieces'), f'pièces du dossier {c} : suivi des pièces, partie 14 ou 16')
    if 'opérations bancaires' in cl:
        if c == '0633':
            return pg('N13.4-comptabilite-tenue-par-le-cabinet-banque', 'les 16 opérations de la banque de Lebrun Mobile : l’écran « Banque » du dossier (compte d’une collaboratrice, même côté)')
        return hors(BANQUE.get(c, '16:R16.4-banque-tenue-dans-piliqi'), f'opérations bancaires du dossier {c} : écran « Banque », partie 16')
    if 'charges à valider' in cl:
        return hors(CHARGES.get(c, '14:R14.2-charges-collaboratrice'), f'charges du dossier {c} : écran « Charges », partie 14')
    if 'préparer la tva' in cl:
        return hors(TVA.get(c, '17:R17.1-tva-a-preparer'), f'TVA du dossier {c} à préparer : partie 17')
    if 'crédit de tva' in cl:
        return hors('14:E14.2-tva-credit-a-verifier', 'crédit de TVA de départ à vérifier : écran de TVA (vue de l’expert-comptable déclaré), partie 14 ; page à relier')
    if 'partage de la banque' in cl:
        return hors('16:R16.4-banque-non-partagee', 'proposer le partage de la banque de l’Hôtel des Tilleuls : écran « Banque · non partagée », partie 16')
    if 'approbation des comptes' in cl:
        return hors('18:R18.3-juridique-fenetre-programmer', 'programmer l’approbation des comptes : fenêtre de la partie 18')
    if 'dsn' in cl:
        if c == '0702':
            return hors('18:N18.2-cabinet-dossier-sans-signataire', 'DSN d’un dossier sans signataire : partie 18')
        return hors('18:R18.2-paie-et-dsn-dsn-a-deposer', 'DSN de novembre à déposer : partie 18')
    if 'inviter le dr a. k.' in cl:
        return pg('R13.3-dossier-equipe-proposee', 'inviter le Dr A. K. : la fiche de son dossier (même compte, sans la fenêtre d’invitation dessinée pour lui)', True)
    if 'inventaire de fin d’exercice' in cl:
        return hors('17:N17.1-cloture-etape-3-inventaire-et-extournes', 'inventaire de fin d’exercice : étape 3 de la clôture, partie 17')
    if 'lettre' in cl and 'mission' in cl:
        return hors('17:R17.4-mission-signataire-lettre-a-signer', 'lettre de mission à signer : partie 17')
    if 'clôture définitive' in cl:
        return hors('17:N17.1-cloture-etape-6-cloture-definitive', 'clôture définitive : étape 6 de la clôture, partie 17')
    if 'vigilance' in cl:
        return hors(None, 'vigilance à revoir : écran de la vigilance d’un dossier, dessiné dans une autre partie (page non retrouvée)')
    if 'boulangerie des quais' in cl and 'siren' not in cl.split('expire')[0][-40:] or "l’invitation à boulangerie" in cl:
        return pg('R13.3-inviter-sur-piliqi', 'invitation à la Boulangerie des Quais : la fiche du dossier 0719 avec la fenêtre « Inviter sur PILIQI »')
    if 'garage dubois' in cl:
        return pg('R13.3-inviter-sur-piliqi', 'invitation non activée de Garage Dubois : même fenêtre « Inviter sur PILIQI » que celle de la Boulangerie des Quais (autre dossier)', True)
    if 'siren' in cl:  # ligne d'un dossier
        return dossier_ligne(p, c)
    return None

def dossier_ligne(p, c):
    pc = p['compte']
    cd = pc.startswith('CD')
    if c == '0388':
        return pg('R13.3-dossier-equipe-proposee', 'dossier 0388 (Dr A. K., demande de lien reçue) : sa fiche, même dossier')
    if c == '0731':
        return pg('R13.3-dossier-lien-termine', 'dossier 0731 (Café Rivoli, lien terminé) : sa fiche, même dossier')
    if c == '0702':
        if pc.startswith('CD'):
            return pg('N13.2-dossier-sans-signataire-proprietaire', 'dossier 0702 (Maison Ferrand, sans signataire) : sa fiche vue par la propriétaire')
        if pc.startswith('PR'):
            return pg('N13.2-dossier-sans-signataire-membre', 'dossier 0702 (Maison Ferrand, sans signataire) : sa fiche vue par Paul R.')
        if pc.startswith('SV'):
            return hors('18:N18.2-cabinet-dossier-sans-signataire', 'dossier 0702 vu par l’assistante et gestionnaire de paie, partie 18')
        return pg('N13.2-dossier-sans-signataire-membre', 'dossier 0702 : sa fiche vue par un membre du cabinet (Paul R., autre compte du même côté)')
    if c == '0719':
        return pg('R13.3-inviter-sur-piliqi', 'dossier 0719 (Boulangerie des Quais, invitation envoyée) : sa fiche avec la fenêtre « Inviter sur PILIQI », seul état dessiné')
    if c == '0633':
        if cd:
            return pg('R13.3-mettre-fin-au-lien', 'dossier 0633 (Lebrun Mobile) : sa fiche vue par la propriétaire, dessinée avec la fenêtre « Mettre fin au lien » (aucune page sans fenêtre)')
        if pc.startswith('IB'):
            return pg('N13.4-comptabilite-tenue-par-le-cabinet-comptes', 'dossier 0633 vu par Inès B. : l’écran du dossier (onglet Comptabilité)')
        return pg('N13.4-comptabilite-tenue-dans-piliqi', 'dossier 0633 (Lebrun Mobile) : l’écran du dossier vu par Paul R. (onglet Comptabilité)')
    if c == '0427' and pc.startswith('SV'):
        return pg('N13.4-comptabilite-assistant-brouillard', 'dossier 0427 vu par l’assistante : son écran (onglet Comptabilité)')
    if c in ('0641', '0655') and pc.startswith('SV'):
        return hors({'0641': '18:R18.2-paie-et-dsn-aucune-paie', '0655': '18:N18.1-cabinet-deposer-les-pieces-de-paie'}[c], f'dossier {c} vu par l’assistante et gestionnaire de paie, partie 18')
    if c in SYNTH:
        return hors(SYNTH[c], f'dossier {c} : sa synthèse, partie 16 (dessinée pour un autre compte du cabinet)')
    return None

def fermer(p, e):
    pa = p['page']
    t = {
        'R13.3-inviter-limite-du-jour': ('R13.3-dossiers-proprietaire', True, 'la fiche du dossier 0719 n’est dessinée qu’avec la fenêtre : la liste des dossiers, qui montre son invitation'),
        'R13.3-inviter-sur-piliqi': ('R13.3-dossiers-proprietaire', True, 'la fiche du dossier 0719 n’est dessinée qu’avec la fenêtre : la liste des dossiers, qui montre son invitation'),
        'R13.3-mettre-fin-au-lien': ('R13.3-dossiers-proprietaire', True, 'la fiche du dossier 0633 n’est dessinée qu’avec la fenêtre : la liste des dossiers'),
        'R13.3-nouveau-dossier': ('R13.3-dossiers-proprietaire', False, 'la liste des dossiers sous la fenêtre'),
        'R13.4-designer-responsable': ('R13.4-membres', False, 'la liste des membres sous la fenêtre'),
        'R13.4-nouveau-membre': ('R13.4-membres', False, 'la liste des membres sous la fenêtre'),
        'E13.1-liaison-et-partage-code-de-double-authentification': ('E13.1-liaison-et-partage-cabinet-lie', False, 'la page « Liaison et partage » sous la fenêtre (même compte)'),
        'E13.2-ajouter-une-personne': ('E13.2-cabinet-comptable-expert-comptable-declare', False, 'la page « Cabinet comptable » sous la fenêtre (même compte)'),
        'E13.2-declarer-un-autre-expert-comptable': ('E13.2-cabinet-comptable-cabinet-lie-verifie', False, 'la page « Cabinet comptable » sous la fenêtre (même compte)'),
        'E13.2-designer-un-autre-cabinet': ('E13.2-cabinet-comptable-cabinet-lie-verifie', False, 'la page « Cabinet comptable » sous la fenêtre (même compte)'),
        'E13.2-fin-du-lien': ('E13.2-cabinet-comptable-cabinet-lie-verifie', False, 'la page « Cabinet comptable » sous la fenêtre (même compte)'),
        'N13.1-declarer-la-qualite': ('N13.1-fiche-d-un-membre', True, 'la fiche de Sarah V. n’est dessinée qu’avec la fenêtre : la fiche d’un autre membre, sans fenêtre'),
        'N13.2-equipe-du-dossier': ('R13.4-equipes-des-dossiers', False, 'la liste des équipes sous la fenêtre'),
        'N13.2-equipe-du-dossier-deja-un-signataire': ('R13.4-equipes-des-dossiers', False, 'la liste des équipes sous la fenêtre'),
        'N13.2-equipe-du-dossier-qualite-perdue': ('R13.4-equipes-des-dossiers', False, 'la liste des équipes sous la fenêtre'),
        'N13.3-retirer-un-membre': ('N13.1-fiche-d-un-membre', False, 'la fiche de Paul R. sous la fenêtre'),
        'N13.4-comptabilite-double-authentification': ('N13.4-comptabilite-tenue-dans-piliqi', False, 'l’écran du dossier sous la fenêtre (même compte)'),
        'N13.4-comptabilite-remise-du-fec': ('N13.4-comptabilite-tenue-par-le-cabinet-ecritures', False, 'l’écran des écritures du dossier sous la fenêtre (même compte)'),
    }.get(pa)
    if not t:
        return None
    return pg(t[0], t[2], t[1])

def contenu(p, e):
    pa, i, lab = p['page'], e['i'], e['libelle']
    cle = e['cle']
    ctx = ctxs.get((pa, i), '')
    k = cle.split('|', 2)
    lib = k[1]
    if e['zone'] == 'fenetre' and lib in ('fermer', 'annuler'):
        return fermer(p, e)
    # --- clés fixes
    if cle == 'contenu|nouveau dossier|':
        return pg('R13.3-nouveau-dossier', 'créer un dossier : la fenêtre « Nouveau dossier » (même compte)')
    if cle == 'contenu|choisir le régime de tva|':
        return hors(None, 'choix du régime de TVA du cabinet, dans l’administration de la société du cabinet : écran de l’espace de la société, page non retrouvée')
    if cle == 'contenu|répondre|':
        return hors(None, 'réponse à une demande dans l’administration de la société du cabinet : écran de l’espace de la société, page non retrouvée')
    if cle == 'contenu|voir la vérification|':
        return hors('2c:VC5-code-en-attente', 'code d’activité du cabinet en cours de contrôle : « Vérification du cabinet · code d’activité en attente », partie 2c')
    if cle == 'contenu|membres et équipes|':
        return pg('R13.4-membres', 'carte « Créez vos membres » : la liste des membres (même compte)')
    if cle == 'contenu|ouvrir|':
        return ouvrir(p, e, ctx)
    # --- lot W24 : titres des étapes « Vos étapes » de l'accueil de la propriétaire (W24k)
    verif = '2c:VC5-code-en-attente' if pa == 'R13.1-accueil-cabinet-non-actif' else '2c:VC2-verification-cabinet-verifiee'
    etat_verif = 'code d’activité en attente' if pa == 'R13.1-accueil-cabinet-non-actif' else 'vérifié'
    if lab in ('Saisir le code du courrier recommandé', 'Faire contrôler votre code d’activité (69.20Y ou 69.20Z)',
               'Faire vérifier votre inscription au tableau de l’Ordre'):
        return hors(verif, f'étape « {lab} » : la vérification du cabinet dans son état ({etat_verif}), partie 2c')
    if lab == 'Créer vos membres et déclarer vos experts-comptables':
        return pg('R13.4-membres', 'étape « Créer vos membres » : la liste des membres (même compte)')
    if lab == 'Inviter vos clients':
        if pa in ('R13.1-accueil-cabinet-non-actif', 'R13.1-accueil-sans-dossier'):
            return pg('R13.3-dossiers-vide', 'étape « Inviter vos clients » : la liste des dossiers, vide, d’où un client s’invite depuis son dossier (même compte)')
        return pg('R13.3-dossiers-proprietaire', 'étape « Inviter vos clients » : la liste des dossiers, d’où un client s’invite depuis son dossier (même compte)')
    if lab == 'Composer l’équipe de chaque dossier':
        return pg('R13.4-equipes-des-dossiers', 'étape « Composer l’équipe de chaque dossier » : les équipes des dossiers (même compte)')
    if lab == 'Votre TVA avant PILIQI : avez-vous un crédit de TVA ?':
        return hors(None, 'crédit de TVA de départ du cabinet, dans l’administration de la société du cabinet : écran de l’espace de la société, page non retrouvée')
    # --- lot W24 : cellules du tableau « Vos clients » / « Mes dossiers »
    if re.match(r'^\d+ charges? à valider$', lab) and not ligne_vos_clients(ctx):
        ctx = rangee(pa, i)
    if re.match(r'^\d+ charges? à valider$', lab) and ligne_vos_clients(ctx):
        c = code_de(ctx)
        return hors(CHARGES.get(c, '14:R14.2-charges-collaboratrice'), f'charges à valider du dossier {c} : écran « Charges » du dossier, partie 14')
    if lab == 'Crédit de TVA de départ à vérifier' and not ligne_vos_clients(ctx):
        ctx = rangee(pa, i)
    if lab == 'Crédit de TVA de départ à vérifier' and ligne_vos_clients(ctx):
        return hors('14:E14.2-tva-credit-a-verifier', 'crédit de TVA de départ à vérifier : écran de TVA (vue de l’expert-comptable déclaré), partie 14')
    if cle == 'contenu|ouvrir l’administration de la société|':
        return hors(None, 'administration de la société du cabinet : écran de l’espace de la société (autre côté du compte), page non retrouvée')
    if cle == 'contenu|ouvrir les échanges|':
        c = code_de(ctx)
        return hors(ECH.get(c, '15:R15.1-echanges-du-dossier'), f'échanges du dossier {c} : écran de la partie 15')
    if cle == 'contenu|composer l’équipe|':
        if '0702' in ctx or pa == 'N13.2-dossier-sans-signataire-proprietaire':
            return pg('N13.2-equipe-du-dossier', 'composer l’équipe du dossier 0702 (Maison Ferrand) : la fenêtre « Équipe du dossier »')
        return pg('N13.2-equipe-du-dossier', 'composer l’équipe d’un dossier : la fenêtre « Équipe du dossier », dessinée pour le dossier 0702 (autre dossier)', True)
    if cle == 'contenu|accepter|':
        return dessiner('Dossier du Dr A. K. après l’acceptation de sa demande de lien', 'aucune page ne montre l’état après acceptation de la demande de lien (même décision qu’en partie 17)')
    if cle == 'contenu|refuser|':
        return dessiner('Dossier du Dr A. K. après le refus de sa demande de lien', 'aucune page ne montre l’état après refus de la demande de lien (même décision qu’en partie 17)')
    if cle == 'contenu|voir la fiche|':
        return pg('N13.1-fiche-d-un-membre', 'fiche de Sarah V. : seule la fiche de Paul R. est dessinée sans fenêtre (autre membre)', True)
    if cle == 'contenu|noter la date|':
        return dessiner('Fenêtre « Noter la date de fin de la relation » avec un client dont le lien est terminé', 'aucune page ne montre cette fenêtre')
    if cle == 'contenu|échéancier|':
        return hors('03:E3.13-echeancier-sans-jour-de-depot', 'échéancier du cabinet : écran de la partie 03 (même cible que l’entrée de menu)')
    if cle == 'contenu|ouvrir le dossier|':
        return pg('N13.2-dossier-sans-signataire-membre', 'dossier 0702 sans signataire : sa fiche vue par Paul R. (même compte)')
    if cle == 'contenu|valider cette équipe|':
        return dessiner('Dossier du Dr A. K. après la validation de son équipe proposée', 'aucune page ne montre le dossier une fois l’équipe proposée validée', 'code')
    if cle == 'contenu|reprendre l’équipe de atelier morel|':
        return pg('N13.2-equipe-du-dossier', 'reprendre l’équipe d’un autre dossier : la fenêtre « Équipe du dossier » avec le choix « Reprendre l’équipe de Atelier Morel » (dessinée pour le dossier 0702)', True)
    if cle == 'contenu|retirer|':
        if pa.startswith('E13.2'):
            return dessiner('Retrait d’une personne de l’expert-comptable déclaré (confirmation)', 'aucune page ne montre la confirmation ni la liste après le retrait')
        return dessiner('Retrait d’une invitation envoyée par le cabinet (confirmation)', 'aucune page ne montre ce résultat (même décision qu’en partie 24)')
    if cle == 'contenu|inviter sur piliqi|':
        return pg(pa, 'le bouton ouvre la fenêtre « Inviter sur PILIQI » : c’est la page elle-même')
    if cle == 'fenetre|afficher le mot de passe|' or cle == 'contenu|afficher le mot de passe|':
        return affichage('affiche ou masque le mot de passe saisi : aucun appel au serveur')
    if cle == 'fenetre|envoyer l’invitation|':
        return pg('R13.3-dossiers-proprietaire', 'invitation envoyée : la liste des dossiers montre la ligne « Invitation envoyée » de la Boulangerie des Quais', True)
    if cle == 'contenu|mettre fin au lien|':
        return pg('R13.3-mettre-fin-au-lien', 'mettre fin au lien du dossier 0633 : la fenêtre de confirmation, même dossier')
    if cle == 'fenetre|mettre fin au lien|':
        if pa == 'R13.3-mettre-fin-au-lien':
            return pg('R13.3-dossier-lien-termine', 'lien terminé : la fiche d’un dossier dont le lien est terminé (dessinée pour le Café Rivoli, autre dossier)', True)
        return hors('16:E16.1-comptabilite-fin-du-lien', 'fin du lien côté société : « Comptabilité · fin du lien », dessinée en partie 16 pour une autre société (même côté)')
    if cle == 'fenetre|créer le dossier|':
        return pg('R13.3-dossiers-proprietaire', 'dossier créé : la liste des dossiers (le nouveau dossier non lié n’a pas de page dessinée)', True)
    if cle == 'contenu|nouveau membre|':
        return pg('R13.4-nouveau-membre', 'créer un membre : la fenêtre « Nouveau membre »')
    if cle == 'contenu|fiche|':
        nom = ctx[:30]
        if nom.startswith('PR'):
            return pg('N13.1-fiche-d-un-membre', 'fiche de Paul R.')
        if nom.startswith('LG'):
            return pg('N13.1-fiche-membre-sans-role', 'fiche de L. Garnier, membre sans rôle')
        if nom.startswith('RB'):
            return pg('N13.1-fiche-membre-retire', 'fiche de R. Blanc, membre retiré')
        if nom.startswith('IB'):
            return pg('N13.1-fiche-membre-suspendu', 'fiche d’Inès B. (dessinée suspendue ; la liste la montre en service)', True)
        return pg('N13.1-fiche-d-un-membre', 'fiche d’un membre sans page propre (' + nom[:2] + ') : la fiche de Paul R., autre membre', True)
    if cle == 'contenu|désigner|':
        return pg('R13.4-designer-responsable', 'désigner le responsable du dispositif anti-blanchiment : la fenêtre')
    if cle == 'fenetre|désigner|':
        return pg('R13.4-membres', 'responsable désigné : la liste des membres', True)
    if cle == 'contenu|membres|':
        return pg('R13.4-membres', 'onglet « Membres » de Membres et équipes')
    if cle == 'contenu|équipe du dossier|':
        if '0702' in ctx:
            return pg('N13.2-equipe-du-dossier', 'équipe du dossier 0702 : la fenêtre « Équipe du dossier »')
        return pg('N13.2-equipe-du-dossier', 'équipe d’un dossier : la fenêtre « Équipe du dossier », dessinée pour le dossier 0702 (autre dossier)', True)
    if cle == 'fenetre|créer le membre|':
        return pg('N13.1-fiche-membre-sans-role', 'membre créé : sa fiche « sans rôle, à mettre en service »', True)
    if cle == 'contenu|voir la vérification du cabinet|':
        if p['compte'].startswith('PR'):
            return hors('2c:VC7-membre-verifiee', 'vérification du cabinet vue par un membre, partie 2c')
        return hors('2c:VC2-verification-cabinet-verifiee', 'vérification du cabinet : « Vérification du cabinet · vérifié », partie 2c')
    if cle == 'contenu|gérer dans l’administration|':
        return hors(None, 'gestion des établissements du cabinet dans l’administration de la société : écran de l’espace de la société, page non retrouvée')
    if cle == 'contenu|enregistrer|':
        if pa == 'R13.5-identite-du-cabinet':
            return pg(pa, 'enregistrer l’identité : la même page, enregistrée')
        if pa.startswith('E13.2') and pa not in ('E13.2-ajouter-une-personne', 'E13.2-cabinet-comptable-expert-comptable-declare') or pa.startswith('F13.'):
            return pg('F13.19-code-avant-enregistrer-et-fin-du-lien', 'enregistrer les cases : le code de double authentification d’abord (même compte)')
        return pg('F13.19-code-avant-enregistrer-et-fin-du-lien', 'enregistrer les cases : le code de double authentification d’abord (page dessinée pour N. Lebrun, autre compte de société)')
    if cle == 'contenu|télécharger la période (csv)|':
        return affichage('télécharge un fichier CSV : aucun autre écran (même décision qu’en parties 09 et 25)')
    if cle == 'fenetre|confirmer|':
        return pg('E13.1-liaison-et-partage-cabinet-lie', 'partage modifié : la page « Liaison et partage » (même compte)', True)
    if cle == 'contenu|déclarer un autre expert-comptable|cabdecl':
        return pg('E13.2-declarer-un-autre-expert-comptable', 'déclarer un autre expert-comptable : la fenêtre ' + ('(même compte)' if p['compte'].startswith('NL') else '(dessinée pour N. Lebrun, autre compte de société)'))
    if cle == 'contenu|envoyer un nouveau lien|':
        return dessiner('Nouveau lien envoyé à une personne de l’expert-comptable déclaré (confirmation)', 'aucune page ne montre ce résultat')
    if cle == 'contenu|corriger l’adresse|':
        return dessiner('Fenêtre « Corriger l’adresse » d’une personne invitée par l’expert-comptable déclaré', 'aucune page ne montre cette fenêtre')
    if cle == 'contenu|suspendre|':
        if pa.startswith('E13.2'):
            return dessiner('Suspension d’une personne de l’expert-comptable déclaré (confirmation)', 'aucune page ne montre ce résultat')
        return pg('N13.1-fiche-membre-suspendu', 'suspendre un membre : la fiche d’un membre suspendu (Inès B.)', True)
    if cle == 'contenu|réactiver|':
        if pa.startswith('E13.2'):
            return dessiner('Réactivation d’une personne de l’expert-comptable déclaré (confirmation)', 'aucune page ne montre ce résultat')
        return pg('N13.1-fiche-d-un-membre', 'réactiver un membre : la fiche d’un membre en service (Paul R.)', True)
    if cle == 'contenu|réintégrer|':
        return dessiner('Réintégration d’une personne retirée de l’expert-comptable déclaré (confirmation)', 'aucune page ne montre ce résultat')
    if cle == 'contenu|ajouter une personne|':
        return pg('E13.2-ajouter-une-personne', 'ajouter une personne à l’expert-comptable déclaré : la fenêtre (même compte)')
    if cle == 'contenu|l’inviter à créer son espace|cabinv':
        return dessiner('Fenêtre « Inviter son expert-comptable à créer son espace PILIQI »', 'aucune page ne montre cette fenêtre', 'code')
    if cle == 'fenetre|envoyer le lien|':
        return pg('E13.2-cabinet-comptable-expert-comptable-declare', 'lien envoyé : la liste des personnes montre « Lien envoyé le 02/12/2027 » (même compte)', True)
    if cle == 'contenu|mettre fin au lien|cabfin':
        return pg('E13.2-fin-du-lien', 'mettre fin au lien avec le cabinet : la fenêtre de confirmation (même compte)')
    if cle == 'fenetre|déclarer|' and pa.startswith('N13.1'):
        return pg('N13.1-fiche-d-un-membre', 'qualité déclarée : la fiche d’un membre, dessinée pour Paul R. (autre membre ; la fiche de Sarah V. n’est dessinée qu’avec la fenêtre)', True)
    if cle == 'fenetre|déclarer|':
        return pg('E13.2-cabinet-comptable-expert-comptable-declare', 'expert-comptable déclaré : la page « Cabinet comptable » avec un expert-comptable déclaré (dessinée pour J. Masson, autre compte de société)')
    if cle == 'fenetre|désigner ce cabinet|':
        return dessiner('Page « Cabinet comptable » après la désignation d’un autre cabinet (Cabinet Voisin lié)', 'aucune page ne montre le cabinet changé')
    if cle == 'contenu|retour aux membres|':
        return pg('R13.4-membres', 'retour à la liste des membres')
    if cle == 'contenu|changer la qualité|':
        return pg('N13.1-declarer-la-qualite', 'changer la qualité : la fenêtre « Déclarer la qualité » (dessinée pour Sarah V.)', pa != 'N13.1-declarer-la-qualite' and True)
    if cle == 'contenu|redonner l’accès|':
        return dessiner('Fenêtre « Redonner l’accès » à un membre (en présence du membre)', 'aucune page ne montre cette fenêtre')
    if cle == 'contenu|retirer du cabinet|':
        return pg('N13.3-retirer-un-membre', 'retirer un membre : la fenêtre « Retirer un membre » où l’on nomme les remplaçants')
    if cle == 'fenetre|retirer du cabinet|':
        return pg('N13.1-fiche-membre-retire', 'membre retiré : sa fiche « retiré »', True)
    if cle == 'contenu|l’administration de la société, page « comptes »|':
        return hors(None, 'transmission de la propriété : page « Comptes » de l’administration de la société du cabinet, espace de la société, page non retrouvée')
    if cle == 'contenu|déclarer la qualité|':
        return pg('N13.1-declarer-la-qualite', 'déclarer la qualité : la fenêtre « Déclarer la qualité » (dessinée pour Sarah V.)', True)
    if cle == 'contenu|réintégrer, sans rôle|':
        return pg('N13.1-fiche-membre-sans-role', 'membre réintégré sans rôle : la fiche d’un membre sans rôle (L. Garnier)', True)
    if cle == 'contenu|composer des équipes|':
        return pg('R13.4-equipes-des-dossiers', 'composer des équipes : l’onglet « Équipes des dossiers »')
    if cle == 'contenu|retour à l’accueil|':
        return pg('R13.2-accueil-membre-sans-role', 'retour à l’accueil du même compte (L. Garnier)')
    if cle == 'fenetre|me désigner signataire|':
        return pg('R13.4-equipes-des-dossiers', 'signataire désigné : la liste des équipes (le dossier 0702 y a alors un signataire)', True)
    if cle == 'fenetre|reprendre l’équipe de atelier morel|':
        return pg('R13.4-equipes-des-dossiers', 'équipe reprise : la liste des équipes', True)
    if cle == 'fenetre|enregistrer l’équipe|':
        return pg('R13.4-equipes-des-dossiers', 'équipe enregistrée : la liste des équipes', True)
    if cle == 'contenu|dossiers|':
        return pg('R13.3-dossiers-proprietaire' if p['compte'].startswith('CD') else 'R13.3-dossiers-membre', 'fil d’Ariane « Dossiers » : la liste des dossiers' + ('' if p['compte'].startswith('CD') else ' (dessinée pour Inès B. ; page propre non dessinée)'), not (p['compte'].startswith('CD') or p['compte'].startswith('IB')))
    if cle == 'contenu|saisir au brouillard|' or cle == 'contenu|saisir une écriture|' or cle == 'contenu|nouvelle écriture|':
        return hors('16:N16.2-saisie-ecriture-prete', 'saisir une écriture : la fenêtre de saisie, partie 16')
    if cle == 'contenu|afficher de plus|':
        return affichage('« Afficher … de plus » déplie la liste dans la même page (aucun appel au serveur)')
    if cle == 'contenu|figer novembre|':
        return hors('11:N11.2-mois-fige-de-lui-meme', 'novembre figé : l’écran des écritures avec un mois figé, partie 11 (autre compte du même côté de la maquette : société)')
    if cle == 'contenu|télécharger le livre-journal|':
        return hors('16:N16.5-edition-livre-journal', 'livre-journal de novembre : l’édition du dossier, partie 16')
    if cle == 'contenu|produire le fec|':
        return pg('N13.4-comptabilite-double-authentification', 'produire le FEC : la fenêtre « Produire le FEC · double authentification » (PR, dossier 0633)', p['compte'][:2] != 'PR')
    if cle == 'fenetre|produire le fec|':
        return affichage('télécharge le FEC une fois le code saisi : un fichier, aucun autre écran')
    if cle == 'contenu|fichier des écritures|':
        return affichage('télécharge le fichier des écritures : un fichier, aucun autre écran')
    if cle == 'contenu|produire et remettre le fec|':
        return pg('N13.4-comptabilite-remise-du-fec', 'produire et remettre le FEC : la fenêtre « Remettre le FEC à la société »')
    if cle == 'fenetre|produire et remettre le fec|':
        return hors('16:E16.1-comptabilite-fec-remis', 'FEC remis : « Comptabilité · FEC remis », la même société vue de l’autre côté, partie 16')
    if cle == 'contenu|valider les propositions prêtes|' or cle == 'contenu|valider|':
        return dessiner('Banque du dossier après la validation des propositions (opérations rapprochées)', 'aucune page ne montre l’état après validation d’une proposition')
    if cle == 'contenu|affecter|':
        return hors('16:F16.12-affecter-mettre-en-attente', 'affecter une opération : la fenêtre « Affecter une opération », dessinée en partie 16 pour une autre société')
    if cle == 'contenu|voir la pièce|':
        return hors('14:R14.1-piece-et-questions', 'pièce d’une opération : « Suivi des pièces · pièce et questions », partie 14')
    if cle == 'contenu|demander au client|':
        return hors('15:N15.2-nouvelle-demande', 'demander une pièce au client : la fenêtre « Nouvelle demande au client », partie 15')
    if cle == 'contenu|corriger|':
        if 'rapprochement' in ctx.lower():
            return pg('N13.4-comptabilite-tenue-par-le-cabinet-banque', 'écart du rapprochement : l’écran « Banque » du dossier (même compte)')
        if 'pièces reçues' in ctx.lower():
            return hors('16:R16.3-pieces-tenue-par-mon-cabinet', 'pièces à valider : l’écran « Pièces » du dossier, partie 16')
        return hors(None, 'livre de police : rachat à corriger, écran du livre de police dessiné dans une autre partie (page non retrouvée)')
    # --- pages publiques de l'invitation
    if cle == 'contenu|p piliqi|':
        return hors('2:C1-connexion', 'logo : l’entrée du logiciel (écran de connexion), partie 2')
    if cle == 'contenu|se connecter|' or cle == 'contenu|me connecter|':
        return hors('2b:C1-connexion-v2', 'connexion : la page de connexion du logiciel, partie 2b')
    if cle == 'contenu|politique de confidentialité|':
        return hors('2b:N10-politique-de-confidentialite', 'politique de confidentialité : page publique, partie 2b')
    if cle == 'contenu|mentions légales|':
        return hors('2b:N9-mentions-legales', 'mentions légales : page publique, partie 2b')
    if cle == 'contenu|conditions générales d’utilisation|':
        return hors('2b:N11-conditions-generales', 'conditions générales : page publique, partie 2b')
    if cle == 'contenu|aide|':
        return hors('2b:N13-aide-et-contact', 'aide et contact : page publique, partie 2b')
    if cle == 'contenu|continuer|':
        return pg('N13.5-invitation-du-cabinet-votre-abonnement-commence', 'étape 2 de l’invitation : « Votre abonnement commence »')
    if cle == 'contenu|refuser l’invitation|':
        return dessiner('Invitation du cabinet refusée par le client (confirmation)', 'aucune page ne montre ce résultat')
    if cle == 'contenu|télécharger (pdf)|':
        return affichage('télécharge le PDF des conditions générales : un fichier, aucun autre écran')
    if cle == 'contenu|accepter l’invitation|':
        return hors('2c:VS2-verification-invitation-cabinet', 'invitation acceptée : « Vérification de la société · validée par l’invitation d’un cabinet », partie 2c')
    if cle == 'contenu|retour|':
        return pg('N13.5-invitation-du-cabinet', 'retour à l’étape 1 de l’invitation')
    if cle == 'contenu|j’ai lu|':
        return pg('R13.2-accueil-membre-sans-role', 'rappel lu : l’accueil de L. Garnier, même compte')
    return None

# ----------------------------------------------------------------- boucle
elements = []
manque = []
for p in inv['pages']:
    for e in p['elements']:
        if e['decision']['etat'] == 'decide':
            continue
        if e['zone'] == 'menu':
            d = menu(p, e)
        else:
            d = contenu(p, e)
        if d is None:
            manque.append((p['page'], e['i'], e['libelle'], e['cle']))
            continue
        d = dict(d)
        d['page'] = p['page']; d['index'] = e['i']; d['libelle'] = e['libelle']
        elements.append(d)
print('décidés', len(elements), 'manquants', len(manque))
for m in manque: print(m)
json.dump({'partie': '13', 'commencer': 'R13.1-accueil-proprietaire', 'regles': [], 'elements': elements},
          open(R + '13/decisions.json', 'w'), ensure_ascii=False, indent=1)
