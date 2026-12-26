# Dessin du lot WCg. Relit chaque page dans avant/ et récrit la page et sa variante : relançable sans effet cumulé.
import csv, os, re, shutil, sys

SC = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = SC + 'maquette/maquette-et-cahier/en-cours/'
W = SC + 'etude-w20/travail/vague-c-dessin/WCg/'
TABLE = SC + 'etude-w20/travail/ecrans-vagues/vague-c-table.tsv'
sys.path.insert(0, W)
from regles import feuille, regles  # noqa: E402

PAGES = {r['page_vivante']: r['variantes_a_corriger'].split()
         for r in csv.DictReader(open(TABLE, encoding='utf8'), delimiter='\t')
         if r['lot'] == 'WCg' and r['sorte'] == 'corriger'}
assert len(PAGES) == 17

for p, v in PAGES.items():
    for q in [p] + v:
        c = W + 'avant/' + q
        if not os.path.exists(c):
            os.makedirs(os.path.dirname(c), exist_ok=True)
            shutil.copy2(EC + q, c)


def nom(debut):
    r = [p for p in PAGES if p.split('/')[1].startswith(debut)]
    assert len(r) == 1, (debut, r)
    return r[0]


def lire(p):
    return open(W + 'avant/' + p, encoding='utf8').read()


def modele(p):
    """Page d'un autre lot, lue seulement, jamais écrite."""
    return open(EC + p, encoding='utf8').read()


FAITES = set()


def ecrire(p, s):
    for q in [p] + PAGES[p]:
        FAITES.add(q)
        if open(EC + q, encoding='utf8').read() != s:  # une page inchangée garde sa date : ses images restent bonnes
            open(EC + q, 'w', encoding='utf8').write(s)
            print('écrite', q)


def sub(s, motif, neuf, n=1):
    r, k = re.subn(motif, lambda m: neuf, s, flags=re.S)
    assert k == n, (motif, k, n)
    return r


def txt(s, a, b, n=1):
    k = s.count(a)
    assert k == n, (a, k, n)
    return s.replace(a, b)


def morceau(s, motif, groupe=0):
    r = list(re.finditer(motif, s, flags=re.S))
    assert len(r) == 1, (motif, len(r))
    return r[0][groupe]


NAV = r'<nav\b[^>]*id="side".*?</nav>'
TETE = r'<header class="top">.*?</header>'
SVG = r'<svg\b(?:(?!</svg>).)*</svg>'


def dedans(s):
    """Le contenu de <main>, sans son enveloppe <div class="page-m1">."""
    m = morceau(s, r'<main\b[^>]*>(.*)</main>', 1)
    r = re.fullmatch(r'\s*<div class="page-m1[^"]*">(.*)</div>\s*', m, re.S)
    return r[1] if r else m


def sans_cadre(m):
    """Ôte les cadres de travail posés autour d'un élément."""
    return re.sub(r'class="ajout(?:-col|-ligne|-m)?(?: ajout--[\w-]+)*"', 'class=""', m)


# ---------------------------------------------------------------- briques communes
T0655 = lire(nom('R17.1-tva-trimestrielle'))
REF5 = modele('images-module-1d/REF-5-menu-expert-comptable-declare.html')
ASIDE = morceau(REF5, r'<aside class="annotation"[^>]*><p class="annotation__titre">.*?</p>')

H_CD = morceau(T0655, TETE)
N_CD = morceau(T0655, NAV)
H_JP = morceau(REF5, TETE)
N_REF5 = morceau(REF5, NAV)
assert '0719' not in N_CD


def choisir_menu(nav, motif):
    """Allume la seule entrée du menu qui contient motif."""
    nav = re.sub(r'<button class="ni on"', '<button class="ni"', nav)
    r = [m for m in re.finditer(r'<button class="ni"(?:(?!</button>).)*</button>', nav, re.S) if motif in m[0]]
    assert len(r) == 1, (motif, len(r))
    a = r[0].start()
    return nav[:a] + '<button class="ni on"' + nav[a + len('<button class="ni"'):]


def bande(lignes):
    assert 1 <= len(lignes) <= 5
    return ASIDE + '<ul class="annotation__liste">' + ''.join('<li>%s</li>' % l for l in lignes) + '</ul></aside>'


def poser(s, lignes):
    """Remplace la bande de la page, ou la pose avant la maquette."""
    motif = r'<aside class="annotation"(?:(?!</aside>).)*</aside>'
    if re.search(motif, s, re.S):
        return sub(s, motif, bande(lignes))
    return txt(s, '<div id="app">', bande(lignes) + '<div id="app">')


def composer(hote, titre, lignes, tete, nav, contenu, fenetre='', styles=''):
    """Le document de l'hôte (ses styles), avec la bande, la barre du haut, le menu et le contenu donnés."""
    head = hote[:hote.index('<body')]
    head = sub(head, r'<title>[^<]*</title>', '<title>%s</title>' % titre)
    if styles:
        i = head.rindex('</head>')
        head = head[:i] + '<style>' + styles + '</style>' + head[i:]
    inerte = ' inert' if fenetre else ''
    tete = tete.replace('<header class="top">', '<header class="top"%s>' % inerte)
    return (head + '<body data-sp="cab">' + bande(lignes) + '<div id="app">' + tete + '<div class="shell"%s>' % inerte + nav
            + '<div class="scrim"></div><main class="main" id="main"><div class="page-m1">' + contenu + '</div></main></div>'
            + fenetre + '</div></body></html>')


# En-tête d'un dossier du cabinet, pris sur le dossier 0655
FIL = morceau(T0655, r'<nav class="petit13" aria-label="Fil d’Ariane">.*?</nav>')
CARTE = morceau(T0655, r'<section class="carte"><div class="fiche13">.*?</section>')
PASTILLE = morceau(T0655, r'<div class="chips14"><span class="pastille.*?</span></div>')
ONGLETS = morceau(T0655, r'<div class="bloc-onglets13"><div class="filtres">.*?</div></div>')
BANDEAU = morceau(T0655, r'<div class="bandeau bandeau--gris">.*?</p></div></div>')
assert 'Tenue par mon expert-comptable' in BANDEAU


def onglets(actif, sans=(), base=ONGLETS):
    o = base.replace('filtre filtre--actif', 'filtre')
    for n in sans:
        o = txt(o, '<button class="filtre">%s</button>' % n, '')
    return txt(o, '<button class="filtre">%s</button>' % actif, '<button class="filtre filtre--actif">%s</button>' % actif)


def role(classe, nom_role, texte):
    return ('<p class="roles-ici13"><span>Votre rôle dans ce dossier :</span><span class="role13 role13--%s">%s</span>'
            '<span>%s</span></p>') % (classe, nom_role, texte)


def dossier_0655(actif, texte_role):
    return FIL + CARTE + PASTILLE + onglets(actif) + BANDEAU + role('sig', 'Signataire', texte_role)


# Dossier de l'expert-comptable déclaré : sans numéro, sans signataire, sans « Mission », sans rôle écrit
FIL_JP = '<nav class="petit13" aria-label="Fil d’Ariane"><a class="lien-discret" href="#">Mon dossier</a> › Troc Multimédia</nav>'
CARTE_JP = sub(CARTE, r'>0655</span>', '>TM</span>')
CARTE_JP = txt(CARTE_JP, '<div class="fiche13__ligne"><span>', '<div class="fiche13__ligne"><span>SIREN 006 679 310 · ')
CARTE_JP = sub(CARTE_JP, r'<span class="pile13">.*?</span></div></section>',
               '<span class="pile13"><span class="av13 av13--sig" title="Jean P.">JP</span></span></div></section>')
PASTILLE_JP = txt(PASTILLE, 'Lié depuis le 01/02/2027', 'Déclaré depuis le 15/02/2027')
NAV_DOSSIER = choisir_menu(N_REF5, 'SARL Troc Multimédia')


def dossier_jp(actif):
    return FIL_JP + CARTE_JP + PASTILLE_JP + onglets(actif, sans=('Mission',)) + BANDEAU


def icone(s, avant_texte):
    return morceau(s, r'(' + SVG + r')\s*' + avant_texte, 1)


# ---------------------------------------------------------------- « Accueil » de l'expert-comptable déclaré
def accueil():
    p = nom('images-module-14-N14.3')
    src = lire(p)
    cab = modele('images-module-1d/images-module-26b-F26.22-R13.1-accueil-proprietaire.html')
    info = re.search(r'<span class="liste13__icone liste13__icone--info">(' + SVG + r')</span>', cab, re.S)[1]
    danger = re.search(r'<span class="liste13__icone liste13__icone--(?:attention|danger)">(' + SVG + r')</span>', cab, re.S)[1]
    titre_ic = morceau(cab, r'<h2 class="carte__titre">(' + SVG + r')À faire', 1)

    def ligne(classe, ic, texte, geste):
        return ('<li><span class="liste13__icone liste13__icone--%s">%s</span><span class="liste13__texte"><span>%s</span></span>'
                '<span class="liste13__gestes"><a class="bouton bouton--secondaire" href="#">%s</a></span></li>') % (classe, ic, texte, geste)

    a_faire = [
        ligne('info', info, '<b>4 pièces</b> à traiter en novembre 2027', 'Ouvrir le suivi'),
        ligne('info', info, '<b>1 réponse reçue</b> du client à une question', 'Lire la réponse'),
        ligne('attention', danger, '<b>3 charges</b> attendent votre validation', 'Ouvrir les charges'),
        ligne('attention', danger, '<b>Crédit de TVA de départ</b> à vérifier', 'Ouvrir la TVA'),
        ligne('attention', danger, '<b>CA3 du 3e trimestre 2027</b> à noter', 'Noter la CA3'),
    ]

    def carte(titre, corps, compte=''):
        return ('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">%s%s</h2>%s</div>%s</section>'
                % (titre_ic if compte else '', titre, compte, corps))

    ancien = dedans(src)
    table = morceau(ancien, r'<div class="tw compact">.*?</table></div>')
    note = morceau(ancien, r'<p class="muted" style="margin-top:8px">.*?</p>')
    jauge = morceau(ancien, r'<div class="fait-s"><span>Pièces traitées.*?</div><div class="jauge-s">.*?</div>')
    contenu = ('<header class="entete-page"><div class="entete-page__titres"><div class="entete-page__titre"><h1 class="titre-nu">Accueil</h1></div>'
               '<p class="entete-page__sous-titre">Expert-comptable déclaré de SARL Troc Multimédia · Cabinet Voisin · vendredi 3 décembre 2027</p>'
               '</div></header><div class="pile-cartes13">'
               + carte('À faire', '<ul class="liste13">' + ''.join(a_faire) + '</ul>', '<span class="verif-compte">5</span>')
               + carte('Factures à encaisser', table + note)
               + carte('Pièces traitées', jauge)
               + '</div>')
    styles = regles(feuille(src), ['fait-s', 'jauge-s', 'compact'])
    ecrire(p, composer(cab, 'Accueil · expert-comptable déclaré', [
        '« Accueil » de l’expert-comptable déclaré, où il arrive : son « À faire » de sa seule société (cabinets.md l. 80).',
        'Ensuite les factures à encaisser de chaque établissement de la déclaration et la part traitée du mois, sans chiffre clé ni graphique (cabinets.md l. 80).',
        'Menu de l’expert-comptable déclaré dans l’espace comptable (ecrans.md l. 100).',
        'Aucune lettre de mission, qualité ni signataire ne bloque son travail (equipe-du-cabinet.md l. 81).',
    ], H_JP, choisir_menu(N_REF5, '>Accueil<'), contenu, styles=styles))


# ---------------------------------------------------------------- « Fiche » de l'expert-comptable déclaré
def fiche():
    p = nom('images-module-14-E14.4')
    src = lire(p)
    cab = modele('images-module-16/R16.2-fiche-collaboratrice.html')
    main = dedans(cab)
    identite = morceau(main, r'<section class="card"><div class="ch"><h3>Identité<details.*?</details></h3></div>')
    identite = txt(identite, 'Identité légale et réglages fiscaux communs d’un client lié : ils se lisent dans la société par le lien, avec « lu le 03/12/2027 ».',
                   'Identité légale, type d’activité et réglages fiscaux communs de la société : ils se lisent dans la société, avec « lu le 03/12/2027 ».')
    fiscalite = morceau(main, r'<section class="card"><div class="ch"><h3>Fiscalité</h3></div>.*?</section>')
    lignes = [
        ('Dénomination', '<b>SARL Troc Multimédia</b>'),
        ('Forme', 'SARL au capital de 8 000 €'),
        ('SIREN', '<span class="mono">006 679 310</span>'),
        ('Type d’activité', 'Entreprise'),
        ('Activité', '47.79H · Commerce de détail d’autres biens d’occasion'),
        ('Immatriculation', 'RCS Nantes'),
        ('N° TVA intracommunautaire', '<span class="mono">FR70006679310</span>'),
        ('Siège', '7 rue Talensac, 44000 Nantes'),
        ('Dirigeant', 'J. Masson, gérant'),
        ('Associés', 'J. Masson (100 %)'),
        ('Établissements', 'Nantes · Talensac'),
    ]
    identite += '<ul class="kv">' + ''.join('<li><span>%s</span><span>%s</span></li>' % x for x in lignes) + '</ul></section>'
    alerte = morceau(ASIDE, SVG)
    lecture = ('<div class="bandeau bandeau--gris">%s<div class="bandeau__corps"><p class="bandeau__titre">Lecture seule</p>'
               '<p class="bandeau__texte">Vous lisez l’identité légale, le type d’activité et les réglages fiscaux communs de la société : '
               'vous ne les changez pas. Aucune pièce d’identité de personne n’est lue ici.</p></div></div>') % alerte
    contenu = (dossier_jp('Fiche') + lecture
               + '<div class="ph2"><div><h2>Fiche du dossier</h2><p class="sub">Identité légale, type d’activité et réglages fiscaux communs, lus dans la société.</p></div></div>'
               + '<div class="grid g2">' + identite + fiscalite + '</div>')
    ecrire(p, composer(cab, 'Fiche · expert-comptable déclaré', [
        '« Fiche » du dossier de l’expert-comptable déclaré, en lecture seule : identité légale, type d’activité et réglages fiscaux communs (cabinets.md l. 79).',
        'Le même dossier que celui d’un cabinet lié, dans un seul espace comptable (cabinets.md l. 15).',
        'Sans numéro de dossier, signataire, lettre de mission ni onglet « Mission » (equipe-du-cabinet.md l. 81).',
    ], H_JP, NAV_DOSSIER, contenu))


# ---------------------------------------------------------------- onglet « TVA » : crédit de départ à vérifier
def contenu_credit():
    src = lire(nom('images-module-17-F17.4'))
    m = dedans(src)
    m = m[m.index('</header>') + len('</header>'):] if m.lstrip().startswith('<header class="ph">') else sub(m, r'<header class="ph">.*?</header>', '')
    m = sans_cadre(m)
    styles = regles(feuille(src), ['pc-credit-haut', 'piliqi-credit__message', 'piliqi-credit__titre', 'piliqi-credit__actions'])
    # au téléphone, la colonne « TVA » du tableau de la CA3 reste dans l'écran
    styles += '@media (max-width:520px){.t.ca3{font-size:12px}.t.ca3 th,.t.ca3 td{padding-left:4px;padding-right:4px;white-space:normal}.t.ca3 td.num,.t.ca3 th.num{white-space:nowrap}}'
    return m, styles


B_CREDIT = [
    'Onglet « TVA » du dossier 0655 SARL Troc Multimédia, vu par Claire D., signataire ; le même écran sert à l’expert-comptable déclaré (cabinets.md l. 15).',
    'Saisi par le propriétaire, le crédit de TVA de départ est « à vérifier » ; le comptable le confirme ou le corrige (prorata-et-credit-de-tva.md l. 45 ; prorata-et-credit-de-tva.md l. 43).',
    'La CA3 est préparée dans les tables de la société ; déposée hors de PILIQI, elle se note (declaration-de-tva.md l. 27).',
]
ROLE_TVA = 'arrête les comptes et clôture l’exercice'
NAV_0655 = choisir_menu(N_CD, '>0655<')


def credit():
    corps, styles = contenu_credit()
    contenu = dossier_0655('TVA', ROLE_TVA) + corps
    ecrire(nom('images-module-17-F17.4'),
           composer(T0655, 'TVA · crédit de départ à vérifier', B_CREDIT, H_CD, NAV_0655, contenu, styles=styles))


def fenetre(icone_titre, titre, sous, corps, pied):
    croix = morceau(lire(nom('R17.1-tva-noter-le-depot')), r'<button type="button" class="bouton-fermer" aria-label="Fermer">.*?</button>')
    return ('<div class="voile voile--centre"><section class="fenetre" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
            '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2>'
            '<p class="fenetre__sous-titre">%s</p></div>%s</div><div class="fenetre__corps">%s</div><div class="fenetre__pied">%s</div></section></div>'
            % (icone_titre, titre, sous, croix, corps, pied))


def champ(ident, libelle, valeur, aide='', suite=''):
    return ('<div class="champ"><label class="champ__libelle" for="%s">%s</label><input class="champ__saisie" id="%s" type="text" value="%s"%s>%s</div>'
            % (ident, libelle, ident, valeur, suite, '<p class="champ__aide">%s</p>' % aide if aide else ''))


def fenetre_credit():
    corps_page, styles = contenu_credit()
    depot = lire(nom('R17.1-tva-noter-le-depot'))
    enreg = morceau(depot, r'<a class="bouton bouton--principal" href="#">(' + SVG + r')Enregistrer la note</a>', 1)
    ic = morceau(depot, r'<span class="fenetre__icone">(' + SVG + r')</span>', 1)
    corps = ('<p class="fenetre__texte">Saisi par J. Masson (propriétaire) le 04/10/2027 : -600,00 €. Ce que vous saisissez naît vérifié ; '
             'le motif est obligatoire et s’inscrit au journal d’audit de la société.</p>'
             + champ('decl', 'Déclaration', '3e trimestre 2027', suite=' readonly')
             + champ('solde', 'Solde de la déclaration (€)', '-613,89', 'Négatif pour un crédit, 0,00 sans crédit. Un montant positif est refusé.', ' inputmode="decimal"')
             + '<div class="champ"><label class="champ__libelle" for="motif">Motif de la correction</label>'
               '<textarea class="champ__saisie" id="motif" rows="3" style="height:auto;padding-top:10px;padding-bottom:10px;resize:none">'
               'Ligne 27 de la CA3 déposée le 19/10/2027 : crédit à reporter de 613,89\xa0€.</textarea>'
               '<p class="champ__aide">Obligatoire : sans motif, le geste est refusé.</p></div>')
    pied = ('<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">%sEnregistrer la correction</a>' % enreg)
    contenu = dossier_0655('TVA', ROLE_TVA) + corps_page
    p = nom('N14.2-fenetre')
    ecrire(p, composer(depot, 'TVA · corriger le crédit de départ', [
        'Fenêtre « Corriger le crédit de TVA de départ », ouverte sur l’onglet « TVA » du dossier 0655 (cabinets.md l. 15).',
        'Le motif est obligatoire ; ce que le comptable saisit naît vérifié (prorata-et-credit-de-tva.md l. 43).',
    ], H_CD, NAV_0655, contenu,
        fenetre=fenetre(ic, 'Corriger le crédit de TVA de départ', 'SARL Troc Multimédia · 3e trimestre 2027', corps, pied), styles=styles))


# ---------------------------------------------------------------- onglet « Juridique » : fenêtre des réglages
def juridique():
    p = nom('N18.6-fenetre-modifier')
    src = lire(p)
    cab = modele('images-module-18/R18.3-juridique-associe-unique-dirigeant.html')
    f = morceau(src, r'<div class="voile voile--centre">.*?</section></div>')
    styles = regles(feuille(src), ['cond18'])
    ecrire(p, composer(cab, 'Juridique · modifier les réglages juridiques', [
        'Fenêtre « Modifier les réglages juridiques », ouverte sur l’onglet « Juridique » du dossier 0655 SARL Troc Multimédia (missions-du-cabinet.md l. 33).',
        'Sous le partage « juridique », le juriste ou le signataire du cabinet lié et l’expert-comptable déclaré les écrivent (missions-du-cabinet.md l. 33).',
        'Les deux comptables travaillent dans un seul espace (cabinets.md l. 15).',
    ], morceau(cab, TETE), morceau(cab, NAV), dedans(cab), fenetre=f, styles=styles))


# ---------------------------------------------------------------- onglet « Banque » : contre-passation
def contre_passer():
    p = nom('N11.1-fenetre')
    src = lire(p)
    cab = modele('images-module-16/N16.1-dossier-mobile-express-vu-ib-ines-b.html')
    mx = dedans(cab)
    fil = morceau(mx, r'<nav class="petit13" aria-label="Fil d’Ariane">.*?</nav>')
    carte = morceau(mx, r'<section class="carte"><div class="fiche13">.*?</section>')
    assert 'title="Claire D."' in carte
    pastille = morceau(mx, r'<div class="chips14"><span class="pastille.*?</span></div>')
    barre = morceau(mx, r'<div class="bloc-onglets13"><div class="filtres">.*?</div></div>')
    ancien = dedans(src)
    telecharger = morceau(ancien, r'<header class="fi-hd">.*?<div class="acts">(.*?)</div></header>', 1)
    phrase = morceau(ancien, r'<p class="phrase-grise">(Les relevés.*?)</p>', 1)
    corps = ancien[ancien.index('<div class="fi-stack">'):]
    contenu = (fil + carte + pastille + onglets('Banque', base=barre) + BANDEAU
               + role('chef', 'Cheffe de mission', 'fige les mois, valide les travaux d’inventaire et produit le FEC')
               + '<div class="ph2"><div><h2>Banque de la société</h2><p class="sub">%s</p></div>%s</div>' % (phrase, telecharger)
               + corps)
    f = morceau(src, r'<div class="voile voile--centre">.*?</section></div>')
    styles = regles(feuille(src), ['apercu', 'apercu--defile', 'apercu--ops', 'apercu--rembs', 'apercu__cell', 'apercu__raison', 'apercu__table',
                                   'lecture', 'lecture__libelle', 'lecture__valeur', 'lectures', 'phrase-grise', 'pile-m5'])
    ecrire(p, composer(cab, 'Banque · contre-passer l’affectation', [
        'Fenêtre « Contre-passer l’affectation », ouverte sur l’onglet « Banque » du dossier 0641 SAS Mobile Express, vu par Claire D., cheffe de mission.'
        ' Les deux comptables ont le même espace (cabinets.md l. 15).',
        'La barre d’onglets suit le rôle : ni « Paie et DSN » ni « Juridique » pour un chef de mission (missions-du-cabinet.md l. 15).',
    ], H_CD, choisir_menu(N_CD, '>0641<'), contenu, fenetre=f, styles=styles))


# ---------------------------------------------------------------- onglet « Échanges » : justificatifs
def vues_echanges(actif):
    b = ''.join('<span%s>%s</span>' % (' class="on"' if v == actif else '', v) for v in ('Échanges', 'Justificatifs'))
    return '<div class="chips14" aria-label="Vue de l’onglet « Échanges »">%s</div>' % b


ROLE_ECH = 'marque les pièces, valide les charges, prépare le ZIP'


def justificatifs():
    p = nom('N16.1-justificatifs')
    src = lire(p)
    cab = lire(nom('R15.1'))
    ancien = dedans(src)
    corps = ancien[ancien.index('<div class="fi-stack">'):]
    contenu = (dossier_0655('Échanges', ROLE_ECH) + vues_echanges('Justificatifs')
               + '<div class="ph2"><div><h2>Justificatifs</h2><p class="sub">Les dépôts de la société que vous lisez, mois par mois. '
                 'Leurs gestes se font depuis « Pièces ».</p></div></div>' + corps)
    ecrire(p, composer(cab, 'Échanges · justificatifs', [
        'Liste « Justificatifs » de l’onglet « Échanges » du dossier 0655 SARL Troc Multimédia, en lecture, pour les deux comptables (cabinets.md l. 15).',
        'Par mois, chaque dépôt « Nouveau » ou « Utilisé » se télécharge en pièce jointe ; ses gestes se font depuis « Pièces » (cabinet-hors-des-etablissements.md l. 38).',
    ], H_CD, NAV_0655, contenu, styles=regles(feuille(src), ['fgrid', 'fl', 'compact'])))


def echanges():
    p = nom('R15.1')
    s = lire(p)
    lignes = morceau(s, r'<p class="roles-ici13">.*?</p>')
    s = txt(s, lignes, lignes + vues_echanges('Échanges'))
    s = poser(s, ([
        'Onglet « Échanges » du dossier 0427 SAS Atelier Morel vu par Claire D. : le même pour les deux comptables (cabinets.md l. 15).',
        '« Justificatifs » ouvre la liste des dépôts de la société, mois par mois (cabinet-hors-des-etablissements.md l. 38).',
    ]))
    ecrire(p, s)


# ---------------------------------------------------------------- profil et double authentification du déclaré
# « Expert-comptable · SAS Maison Ferrand » tient en entier dans la barre du haut
LARGEUR_WHO = '.who-t small{max-width:none}'


def nav_marchetti():
    n = txt(N_REF5, '<span class="tav">CV</span><span style="min-width:0"><b>Cabinet Voisin</b>',
            '<span class="tav">SM</span><span style="min-width:0"><b>S. Marchetti</b>')
    n = txt(n, '>SARL Troc Multimédia<', '>SAS Maison Ferrand<')
    return n


def profil():
    p = nom('images-module-2b-P10')
    src = lire(p)
    service = lire(nom('N2-fenetre'))  # même page de profil
    fait = modele('images-module-2/N2-profil-expert-comptable-2fa-en-service.html')
    carte = morceau(fait, r'<section class="carte"><div class="carte__tete"><h2 class="carte__titre">' + SVG + r'Double authentification</h2>.*?</section>')
    carte = txt(carte, 'Double authentification : en service</span>', 'Double authentification : en service · obligatoire pour votre rôle</span>')
    carte = sub(carte, r'<span class="etat-securite__detail">.*?</span>', '<span class="etat-securite__detail">Codes de secours : 10 sur 10 disponibles.</span>')
    carte = sub(carte, r'<a class="bouton bouton--discret" href="#">Désactiver</a>', '')
    assert 'Désactiver' not in carte and service
    contenu = dedans(src)
    contenu = sub(contenu, r'<section class="carte"><div class="carte__tete"><h2 class="carte__titre">' + SVG + r'Double authentification</h2>.*?</section>', carte)
    contenu = txt(contenu, '<span class="avatar avatar--grand ">SM</span>', '<span class="avatar avatar--grand" style="background:var(--m1-accent-fond)">SM</span>')
    contenu = txt(contenu, 'Expert-comptable de la société · SAS Maison Ferrand', 'Expert-comptable déclaré · SAS Maison Ferrand')
    tete = morceau(src, TETE)
    tete = txt(tete, 'Administration de la société', 'Espace comptable')
    tete = txt(tete, 'av av-soc', 'av av-cab')
    classes = sorted({c for x in re.findall(r'class="([^"]*)"', contenu) for c in x.split()})
    hote = modele('images-module-1d/REF-5-menu-expert-comptable-declare.html')
    manquantes = [c for c in classes if not regles(feuille(hote), [c]) and regles(feuille(src), [c])]
    ecrire(p, composer(hote, 'Votre profil · expert-comptable déclaré', [
        'Profil de l’expert-comptable déclaré, dans l’espace comptable, avec son menu (ecrans.md l. 100).',
        'La double authentification est obligatoire pour son compte : elle ne se désactive pas (connexion-et-securite.md l. 34).',
    ], tete, nav_marchetti(), contenu, styles=LARGEUR_WHO + (regles(feuille(src), manquantes) if manquantes else '')))


def mise_en_service():
    p = nom('N2-fenetre')
    d5 = modele('images-module-2b/D5-2fa-obligatoire-v2.html')
    tete = morceau(d5, TETE)
    tete = txt(tete, 'Administration de la société', 'Espace comptable')
    tete = sub(tete, r'<button class="ib bell".*?</button>', '')
    tete = sub(tete, r'<button class="ib ham".*?</button>', '')
    tete = sub(tete, r'<button class="who".*?</button>',
               '<button class="who" aria-label="Menu du compte"><span class="av av-cab " title="S. Marchetti · Expert-comptable · SAS Maison Ferrand">SM</span>'
               '<span class="who-t"><b>S. Marchetti</b><small>Expert-comptable · SAS Maison Ferrand</small></span>%s</button>'
               % morceau(morceau(d5, TETE), r'<button class="who".*?(' + SVG + r')</button>', 1))
    main = morceau(d5, r'<main class="centre-simple" id="main">.*?</main>')
    main = txt(main, 'Votre rôle exige la double authentification</h1>', 'Votre rôle exige la double authentification.</h1>')
    main = sub(main, r'<p class="pub-sous-titre">.*?</p>',
               '<p class="pub-sous-titre">Vous lisez et tenez les comptes de la société qui vous a déclaré\xa0: la double authentification est obligatoire pour s’y connecter. '
               'Elle se met en service à votre première connexion.</p>')
    ref = modele('images-module-1d/REF-5-menu-expert-comptable-declare.html')
    head = ref[:ref.index('<body')]
    head = sub(head, r'<title>[^<]*</title>', '<title>Double authentification · expert-comptable déclaré</title>')
    head = txt(head, '</head>', '<style>' + LARGEUR_WHO + '</style></head>')
    ecrire(p, head + '<body data-sp="cab">' + bande([
        'Écran de mise en service à la première connexion de l’expert-comptable déclaré, avant toute autre page (connexion-et-securite.md l. 34).',
        'Elle y est obligatoire : elle ne se désactive pas, et la désactivation ne se montre pas (connexion-et-securite.md l. 34).',
    ]) + '<div id="app">' + tete + main + '</div></body></html>')


# ---------------------------------------------------------------- TVA du dossier 0719, 0655 et 0427
def noter_le_depot():
    p = nom('R17.1-tva-noter-le-depot')
    s = lire(p)
    s = sub(s, r'<span class="pastille pastille--info"><span class="pastille__point"></span>Invitation envoyée</span>',
            '<span class="pastille pastille--ok"><span class="pastille__point"></span>Lié depuis le 03/12/2027</span>')
    s = sub(s, r'<div class="bandeau bandeau--gris">(?:(?!</div>).)*?<p class="bandeau__titre">Client non lié</p><p class="bandeau__texte">[^<]*</p></div></div>', '')
    s = txt(s, '<button class="filtre">Pièces</button><button class="filtre">Charges</button>',
            '<button class="filtre">Pièces</button><button class="filtre">Ventes et achats</button><button class="filtre">Charges</button>')
    s = txt(s, '<p class="fenetre__sous-titre">Boulangerie des Quais · novembre 2027</p>',
            '<p class="fenetre__sous-titre">Boulangerie des Quais · CA3 déposée et payée hors de PILIQI</p>')
    montants = (champ('l26', 'Remboursement demandé (ligne 26)', '0 €')
                + champ('l27', 'Crédit à reporter (ligne 27)', '0 €')
                + champ('mt', 'TVA nette due (ligne 28)', '7 855 €', 'Montants de la CA3 déposée.'))
    s = sub(s, r'<div class="champ"><label class="champ__libelle" for="mt">.*?</p></div>', montants)
    s = poser(s, ([
        'Dossier 0719 SARL Boulangerie des Quais, lié : Claire D., signataire, note une CA3 déposée et payée hors de PILIQI (declaration-de-tva.md l. 27).',
        'La note dit la période, les lignes 26 et 27, la TVA nette due, la date du dépôt et l’accusé en pièce jointe (declaration-de-tva.md l. 52).',
        'La double authentification la confirme ; l’expert-comptable déclaré a la même fenêtre (declaration-de-tva.md l. 53 ; cabinets.md l. 15).',
    ]))
    ecrire(p, s)


def trimestrielle():
    p = nom('R17.1-tva-trimestrielle')
    s = lire(p)
    s = txt(s, 'Transmis par la plateforme agréée à partir des tickets Z de caisse.',
            'Transmis automatiquement par la plateforme agréée à partir des ventes de chaque journée.')
    s = poser(s, ([
        'CA3 trimestrielle du dossier 0655 SARL Troc Multimédia, avec la TVA sur la marge et les ventes dans l’Union (declaration-de-tva.md l. 27).',
        'L’e-reporting part des ventes de chaque journée, à la date de chaque vente (facture-electronique.md l. 100).',
        '« Tenue par mon expert-comptable » : ce seul comptable saisit, valide et clôture l’exercice (comptabilite.md l. 17).',
    ]))
    ecrire(p, s)


def teletransmise():
    p = nom('R17.1-tva-teletransmise')
    s = lire(p)
    s = txt(s, 'Déposée le 14/12/2027 et copiée dans la société : sa comptabilité en tire l’écriture de liquidation ; la copie lui reste à la fin du lien.',
            'Déposée le 14/12/2027 : la comptabilité de la société en tire l’écriture de liquidation.')
    assert 'Télétransmise par [partenaire EDI] au titre du mandat de Claire D., expert-comptable' in s
    s = poser(s, ([
        'CA3 de novembre du dossier 0427, télétransmise et accusée, vue par Paul R., chef de mission (declaration-de-tva.md l. 36).',
        'La page dit par qui elle est télétransmise et au titre du mandat du signataire, avec sa qualité vérifiée (declaration-de-tva.md l. 29).',
        'Le cabinet tient la comptabilité de la société cliente dans les tables de celle-ci (production-comptable-du-cabinet.md l. 16).',
    ]))
    ecrire(p, s)


# ---------------------------------------------------------------- échéancier
def echeanciers():
    for debut, ligne3 in (('E3.13', 'Sans jour de dépôt saisi par la société, la CA3 est « à la date de votre espace professionnel sur impots.gouv.fr » (declaration-de-tva.md l. 34).'),
                          ('F3.15', '')):
        p = nom(debut)
        s = lire(p)
        s = txt(s, 'Transmis automatiquement par la plateforme agréée à partir des Z de caisse',
                'Transmis automatiquement par la plateforme agréée à partir des ventes de chaque journée', 4)
        assert '0719' not in s[s.index('<body'):]
        s = s[:s.index('<body')] + sans_cadre(s[s.index('<body'):])
        if debut == 'E3.13':  # la mention de la ligne s'écrit comme les autres sous-titres
            m = morceau(s, r'<div class=""><span class="hp">([^<]*)</span></div>')
            s = txt(s, m, '<small style="display:block">%s</small>' % re.search(r'">([^<]*)</span>', m)[1])
        s = poser(s, ([
            'Échéancier du cabinet, sur ses dossiers, que la société ne voit pas (cabinets.md l. 16) : tous de clients liés, le 0388 compris (cabinets-suite.md l. 15).',
            'L’e-reporting part des ventes de chaque journée, à la date de chaque vente (facture-electronique.md l. 100).',
        ] + ([ligne3] if ligne3 else [])))
        ecrire(p, s)


# ---------------------------------------------------------------- versement de Stripe
# 5 paiements : commission 1,10 € (0,22 € TTC chacun), frais de Stripe 27,50 € ; retenue totale 28,60 €, net 1 391,46 €
def versement():
    def lignes_de(*postes):
        return ''.join('<span style="display:block">%s</span>' % x for x in postes)

    cadre = '<span class="ajout" style="display:block"><ul class="liste13">'
    for debut, avant, apres in (
        ('R23.2', ' → 511800 : paiements 1 420,06 € ; frais 28,60 € vers la charge de Stripe',
         lignes_de('5 paiements 1 420,06 € → 511800',
                   'Frais de Stripe 27,50 € vers la charge de Stripe',
                   'Commission PILIQI 1,10 € (0,22 € TTC par paiement) en 4711',
                   'Net versé 1 391,46 €')),
        ('F14.11a', ' · parts : 511800 1 420,06 € · frais 28,60 € → 627800 Commissions et frais du prestataire de paiement',
         lignes_de('5 paiements 1 420,06 € → 511800',
                   'Frais de Stripe 27,50 € → 627800 Commissions et frais du prestataire de paiement',
                   'Commission PILIQI 1,10 € (0,22 € TTC par paiement) → 4711',
                   'Net versé 1 391,46 € → 512000')),
    ):
        p = nom(debut)
        s = lire(p)
        apres = re.sub(r'(\d) (?=\d{3},\d\d|€)', lambda m: m[1] + '\xa0', apres)
        s = txt(s, avant, apres)
        s = txt(s, cadre, '')
        s = txt(s, '</li></ul></span>', '</li>')
        ic = [x for x in re.findall(r'<span class="liste13__icone liste13__icone--ok">(' + SVG + r')</span>', s, re.S)]
        assert ic
        vide = '<span class="liste13__icone liste13__icone--ok"></span>'
        s = txt(s, vide, vide.replace('></span>', '>' + ic[0] + '</span>'))
        s = s.replace('>À traiter<span class="filtre__nombre">', '>À affecter<span class="filtre__nombre">')
        s = s.replace('opérations à traiter · 50 par page', 'opérations à affecter · 50 par page')
        if debut == 'F14.11a':
            s = txt(s, '<button class="filtre">Banque</button>', '<button class="filtre filtre--actif">Banque</button>')
            item = morceau(s, r'<li><span class="liste13__icone liste13__icone--attention">(?:(?!</li>).)*?CB MARKETPLACE PRO 25/11(?:(?!</li>).)*?Motif : (?:(?!</li>).)*</li>')
            neuf = sub(item, r'<span class="mono16">26/11</span> · <b>CB MARKETPLACE PRO 25/11</b> · −642,50\s€',
                       '<span class="mono16">02/12</span> · <b>Commission PILIQI · VERS-5N8M-1202</b> · −1,10\xa0€')
            neuf = sub(neuf, r'<small>Motif : [^<]*</small>', '<small>Motif : Commission de PILIQI, facture attendue</small>')
            neuf = sub(neuf, r'<span class="liste13__gestes">.*?</span></li>', '</li>')
            s = txt(s, item, neuf + item)
            lignes = [
                'Versement de Stripe affecté : les paiements, les frais de Stripe et la commission de PILIQI, deux lignes distinctes, puis le net versé (integrations-et-paiement-en-ligne.md l. 48).',
                'La commission, 0,22 € TTC par paiement, attend sa facture du mois en 4711, à part des frais de Stripe (commission-paiement-en-ligne.md l. 22 et l. 35).',
                '« Tenue par mon expert-comptable » : ce seul comptable saisit, valide et clôture l’exercice (comptabilite.md l. 17).',
            ]
        else:
            lignes = [
                'Versement de Stripe à affecter : les paiements, les frais de Stripe et la commission de PILIQI, deux lignes distinctes, puis le net versé (integrations-et-paiement-en-ligne.md l. 48).',
                'Commission de 0,22 € TTC par paiement réussi, retenue par Stripe (commission-paiement-en-ligne.md l. 22), en attente en 4711 jusqu’à sa facture (commission-paiement-en-ligne.md l. 35).',
                '« Tenue par mon expert-comptable » : ce seul comptable saisit, valide et clôture l’exercice (comptabilite.md l. 17).',
            ]
        s = poser(s, (lignes))
        ecrire(p, s)


accueil()
fiche()
credit()
fenetre_credit()
juridique()
contre_passer()
justificatifs()
echanges()
profil()
mise_en_service()
noter_le_depot()
trimestrielle()
teletransmise()
echeanciers()
versement()
assert FAITES == {q for p, v in PAGES.items() for q in [p] + v}, FAITES ^ {q for p, v in PAGES.items() for q in [p] + v}
print('ok', len(FAITES), 'pages')
