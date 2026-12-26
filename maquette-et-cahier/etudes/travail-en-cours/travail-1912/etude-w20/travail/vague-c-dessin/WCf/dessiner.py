# Dessin du lot WCf. Relit chaque page dans avant/ et récrit la page : relançable sans effet cumulé.
import csv, os, re, shutil
SC = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = SC + 'maquette/maquette-et-cahier/en-cours/'
W = SC + 'etude-w20/travail/vague-c-dessin/WCf/'
TABLE = SC + 'etude-w20/travail/ecrans-vagues/vague-c-table.tsv'
PAGES = [r['page_vivante'] for r in csv.DictReader(open(TABLE, encoding='utf8'), delimiter='\t')
         if r['lot'] == 'WCf' and r['sorte'] == 'corriger']
assert len(PAGES) == 20

for p in PAGES:
    c = W + 'avant/' + p
    if not os.path.exists(c):
        os.makedirs(os.path.dirname(c), exist_ok=True)
        shutil.copy2(EC + p, c)


def nom(debut):
    r = [p for p in PAGES if p.split('/')[1].startswith(debut)]
    assert len(r) == 1, (debut, r)
    return r[0]


def lire(p):
    return open(W + 'avant/' + p, encoding='utf8').read()


def ecrire(p, s):
    # seulement si le contenu change : une page récrite à l'identique garderait ses images périmées
    if open(EC + p, encoding='utf8').read() != s:
        open(EC + p, 'w', encoding='utf8').write(s)
        print('écrite', p)


def sub(s, motif, neuf, n=1):
    """Remplacement par expression, exactement n fois."""
    r, k = re.subn(motif, lambda m: neuf, s, flags=re.S)
    assert k == n, (motif, k, n)
    return r


def txt(s, a, b, n=1):
    k = s.count(a)
    assert k == n, (a, k, n)
    return s.replace(a, b)


def morceau(s, motif):
    r = re.findall(motif, s, flags=re.S)
    assert len(r) == 1, (motif, len(r))
    return r[0]


MAIN = r'<main\b[^>]*>.*?</main>'
NAV = r'<nav\b[^>]*id="side".*?</nav>'


ASIDE = re.findall(r'<aside class="annotation"[^>]*><p class="annotation__titre">.*?</p>', open(W + 'avant/' + [p for p in PAGES if '/Q16.2' in p][0], encoding='utf8').read(), flags=re.S)
assert len(ASIDE) == 1


def bande(s, lignes):
    """La bande, en tête de page ; elle remplace celle qui y est."""
    assert 1 <= len(lignes) <= 5
    bloc = ASIDE[0] + '<ul class="annotation__liste">' + ''.join('<li>%s</li>' % l for l in lignes) + '</ul></aside>'
    if '<aside class="annotation"' in s:
        return sub(s, r'<aside class="annotation"(?:(?!</aside>).)*</aside>', bloc)
    return txt(s, '<div id="app">', bloc + '<div id="app">')


def titre(s, t):
    return sub(s, r'<title>[^<]*</title>', '<title>%s</title>' % t)


# ---------------------------------------------------------------- fiches d'un membre
def contenu_fiche(main, dossier):
    main = txt(main, 'Identité légale et réglages fiscaux communs d’un client lié : ils', 'Identité légale et réglages fiscaux communs du client : ils')
    main = txt(main, 'la liaison Piliqi', 'la liaison PILIQI')
    main = txt(main, 'Relié depuis le ', 'Lié depuis le ')
    # seul le propriétaire met fin à un lien
    main = sub(main, r'<div class="gestes13"><a [^>]*>(?:<svg\b(?:(?!</svg>).)*</svg>)?\s*Mettre fin au lien</a></div>', '')
    if dossier == '0427':
        main = sub(main, r'Importés par le cabinet[^<]*«\s*Importer un relevé\s*»\s*\(N16\.4\)', 'Partagés par la société (banque en lecture seule)')
        main = txt(main, 'Plan standard du cabinet, tenu par le cabinet', 'Plan de la société, tenu par PILIQI')
        main = txt(main, 'Déposée par le cabinet (le 15 tombe un samedi)', 'À déposer avant le 17/01 (le 15 tombe un samedi) · PILIQI ne paie rien')
    return main


R_PAUL = nom('F14.11a')
R_INES = nom('F18.2-R16.2')
NAV_PAUL = morceau(lire(nom('F26.22-R16.2')), NAV)
NAV_INES = morceau(lire(R_INES), NAV)
MAIN_PAUL = contenu_fiche(morceau(lire(R_PAUL), MAIN), '0427')
MAIN_INES = contenu_fiche(morceau(lire(R_INES), MAIN), '0655')

B_PAUL = [
    'Fiche du dossier 0427 SAS Atelier Morel vue par Paul R., chef de mission : menu d’un membre et onglets de son rôle, sans « Paie et DSN » ni « Juridique » (ecrans.md l. 100 ; missions-du-cabinet.md l. 15).',
    'Identité et réglages fiscaux communs lus dans la société par le lien (isolation-cabinets.md l. 20) ; le plan de comptes est celui de la société (production-comptable-du-cabinet.md l. 18).',
    'PILIQI ne paie aucune DSN (missions-du-cabinet.md l. 30) ; « Mettre fin au lien » est un geste du propriétaire du cabinet, absent chez un membre (cabinets.md l. 43).',
]
B_INES = [
    'Fiche du dossier 0655 SARL Troc Multimédia vue par Inès B., collaboratrice comptable : ses seuls dossiers au menu, les onglets de son rôle (ecrans.md l. 100 ; missions-du-cabinet.md l. 15).',
    'Identité et réglages fiscaux communs lus dans la société par le lien (isolation-cabinets.md l. 20) ; la comptabilité est tenue dans les tables de la société (production-comptable-du-cabinet.md l. 16).',
    'PILIQI ne paie aucune DSN (missions-du-cabinet.md l. 30) ; « Mettre fin au lien » est un geste du propriétaire du cabinet, absent chez un membre (cabinets.md l. 43).',
]


def poser_fiche(p, nav, main, lignes):
    s = lire(p)
    s = sub(s, NAV, nav)
    s = sub(s, MAIN, main)
    return bande(s, lignes)


def entrees_palette(s, lignes):
    b = ''.join('<button class="pr%s" data-a="palrun"><b>%s</b><small>%s</small></button>'
                % (' on' if i == 0 else '', e, g) for i, (e, g) in enumerate(lignes))
    return sub(s, r'<div class="palres" id="palres">(?:(?!</div>).)*</div>', '<div class="palres" id="palres">%s</div>' % b)


def palette(proprietaire):
    ici, cab = 'Cabinet Exemple', 'Cabinet · Cabinet Exemple'
    haut = ['Accueil', 'Dossiers'] + (['Invitations et demandes', 'Inviter un client'] if proprietaire else []) \
        + ['Portefeuille', 'Juridique', 'Échéancier', 'Messagerie']
    bas = ['Membres et équipes', 'Identité du cabinet'] + (['Méthodes du cabinet'] if proprietaire else []) \
        + ['Vérification', 'Télécharger les documents', 'Honoraires à facturer', 'Mon temps', 'Journal des dossiers'] \
        + (['Journal d’audit', 'Données personnelles', 'Abonnement', 'Assistance de PILIQI'] if proprietaire else []) \
        + ['Veille et mises à jour']
    return [(e, ici) for e in haut] + [(e, cab) for e in bas]


def fiches():
    for p in (nom('F14.11a'), nom('F26.22-R16.2')):
        ecrire(p, poser_fiche(p, NAV_PAUL, MAIN_PAUL, B_PAUL))
    for p in (R_INES, nom('F26.22-F26.2')):
        s = poser_fiche(p, NAV_INES, MAIN_INES, B_INES)
        if p == R_INES:
            s = titre(s, 'Fiche · collaboratrice comptable')
        ecrire(p, s)


def cloches():
    for qui, nav, main, base in (('paul', NAV_PAUL, MAIN_PAUL, B_PAUL), ('ines', NAV_INES, MAIN_INES, B_INES)):
        p = nom('N26.2-cloche-ouverte-avec-sa-carte-vue-' + ('paul-r' if qui == 'paul' else 'ines-b'))
        ecrire(p, poser_fiche(p, nav, main, [
            'La notification arrivée se montre en carte, avec son titre, son texte, « Voir » et une croix (ecrans.md l. 48).'] + base))


def menus_compte():
    for qui, nav, main, base in (('paul-r', NAV_PAUL, MAIN_PAUL, B_PAUL), ('ines-b', NAV_INES, MAIN_INES, B_INES)):
        p = nom('N26.2-menu-compte-ouvert-vu-' + qui)
        ecrire(p, poser_fiche(p, nav, main, [
            'Menu du compte ouvert au-dessus de la fiche, avec les entrées communes aux trois espaces (ecrans.md l. 74).'] + base))


def palettes():
    for qui, nav, main, base in (('paul-r', NAV_PAUL, MAIN_PAUL, B_PAUL), ('ines-b', NAV_INES, MAIN_INES, B_INES)):
        p = nom('N26.2-palette-ctrl-k-ouverte-vue-' + qui)
        s = poser_fiche(p, nav, main, [
            'Palette Ctrl K : les écrans du menu d’un membre, permis à son compte, sans appel au serveur ni recherche de fiches (ecrans.md l. 69 et l. 100).'] + base)
        ecrire(p, entrees_palette(s, palette(False)))
    p = nom('N26.2-palette-ctrl-k-ouverte-vue-claire')
    s = lire(p)
    s = txt(s, 'Relié depuis le ', 'Lié depuis le ')
    s = txt(s, 'la liaison Piliqi', 'la liaison PILIQI')
    s = entrees_palette(s, palette(True))
    ecrire(p, bande(s, [
        'Palette Ctrl K du propriétaire du cabinet : les écrans de son menu, sans appel au serveur ni recherche de fiches (ecrans.md l. 69 et l. 100).',
        '« Invitations et demandes » et « Inviter un client » ne sont proposés qu’à lui (cabinets.md l. 43).',
        'Derrière, la fiche du dossier 0702 SAS Maison Ferrand, lié (cabinets-suite.md l. 15).']))


# ---------------------------------------------------------------- synthèse
def synthese():
    p = nom('Q16.2')
    s = lire(p)
    s = sub(s, r'<section class="question16" role="note">(?:(?!</section>).)*</section>', '')
    s = txt(s, '</span></div></div></div><section class="carte"><div class="carte__tete">',
            '</span></div></div></div><p class="petit13">Lues dans les soldes de la comptabilité de la société, quel que soit qui la tient.</p>'
            '<section class="carte"><div class="carte__tete">')
    s = sub(s, r'32\s148,00\s€', '31\u202f732,20\u00a0€')
    s = sub(s, r'Selon la comptabilité du dossier au 03/12/2027\s?; lu dans les soldes, jamais en additionnant les écritures \(F16\.7\)\.',
            'Selon la comptabilité de la société au 03/12/2027\u00a0; lu dans les soldes, jamais en additionnant les écritures.')
    s = titre(s, 'Synthèse du dossier · tuiles et chiffre d’affaires par mois')
    ecrire(p, bande(s, [
        'Synthèse du dossier 0427 vue par Paul R., chef de mission : les onglets de son rôle (missions-du-cabinet.md l. 15).',
        'Tuiles et chiffre d’affaires par mois lus dans les soldes de la comptabilité de la société (production-comptable-du-cabinet.md l. 16).',
        'Ce ne sont pas les chiffres clés ni les graphiques du tableau de bord du client, que le comptable ne voit pas (cabinet-hors-des-etablissements.md l. 22).']))


# ---------------------------------------------------------------- dossier 0388, déclaration contrôlée
def dossier_0388(s):
    s = sub(s, r'<span class="pastille pastille--attention"><span class="pastille__point"></span>Demande reçue</span>',
            '<span class="pastille pastille--ok"><span class="pastille__point"></span>Lié depuis le 03/12/2027</span>')
    return sub(s, r'<div class="bandeau bandeau--gris">(?:(?!</div>).)*?<p class="bandeau__titre">Client non lié</p><p class="bandeau__texte">[^<]*</p></div></div>', '')


B_0388 = 'Dossier 0388 Dr A. K., lié depuis le 03/12/2027 : un cabinet ne travaille qu’avec ses clients liés (cabinets-suite.md l. 15).'
B_BARRE = 'Barre d’un dossier à la déclaration contrôlée, avec « Recettes et dépenses » et la déclaration (missions-du-cabinet.md l. 15).'
EUR = lambda v: v.replace(' ', '\u202f') + '\u00a0€'


def recettes():
    p = nom('R16.4')
    s = dossier_0388(lire(p))
    coche = morceau(s, r'<li><span class="liste13__icone">(<svg\b(?:(?!</svg>).)*</svg>)</span><span class="liste13__texte"><span><b>Honoraires')
    info = morceau(s, r'<div class="alerte alerte--info" role="status">(<svg\b(?:(?!</svg>).)*</svg>)')
    titre_carte = morceau(s, r'<div class="carte__tete"><h2 class="carte__titre">(?:(?!</div>).)*?Recettes et dépenses<details.*?</details></h2></div>')
    icone_titre = morceau(titre_carte, r'<h2 class="carte__titre">(<svg\b(?:(?!</svg>).)*</svg>)')
    phrase = morceau(s, r'<div class="alerte alerte--info" role="status">.*?</div></div>')
    REC = 'Honoraires et recettes (2035, ligne AA)'
    COT, LOY = 'Cotisations sociales : Urssaf, CARMF', 'Loyers et charges locatives'

    def ligne(date, libelle, mode, montant, categorie, geste):
        icone = coche if geste == 'validee' else info
        if geste == 'validee':
            etat = '<span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Validée</span>'
        elif geste == 'valider':
            etat = '<a class="bouton bouton--principal bouton--petit" href="#">Valider</a>'
        else:
            etat = '<a class="bouton bouton--secondaire bouton--petit" href="#">Choisir la catégorie</a>'
        return ('<li><span class="liste13__icone%s">%s</span><span class="liste13__texte"><span><b>%s</b></span>'
                '<small>%s · %s</small><small>%s</small></span><span class="rd-droite"><b>%s</b>%s</span></li>') % (
            ' liste13__icone--ok' if geste == 'validee' else '', icone, libelle, date, mode, categorie, montant, etat)

    credit = 'Crédit · libellé masqué'
    a_classer = [
        ligne('24/11/2027', 'CB ELECTROMENAGER ET HIFI', 'Carte bancaire', EUR('−349,00'), 'Aucune catégorie proposée', 'choisir'),
        ligne('26/11/2027', 'CB LIBRAIRIE MEDICALE', 'Carte bancaire', EUR('−64,00'), 'Proposée : Frais divers de gestion', 'valider'),
        ligne('22/11/2027', 'PRLV TELEPHONE ET INTERNET', 'Prélèvement', EUR('−59,90'), 'Proposée : Frais divers de gestion', 'valider'),
        ligne('18/11/2027', 'CB FOURNITURES MEDICALES PRO', 'Carte bancaire', EUR('−128,40'), 'Proposée : Fournitures et consommables', 'valider'),
    ]
    classees = [
        ligne('30/11/2027', 'FRAIS BANCAIRES', 'Prélèvement', EUR('−12,00'), 'Frais financiers', 'validee'),
        ligne('27/11/2027', credit, 'Carte bancaire', EUR('620,00'), REC, 'validee'),
        ligne('24/11/2027', credit, 'Virement', EUR('498,20'), REC, 'validee'),
        ligne('23/11/2027', credit, 'Virement', EUR('2 004,60'), REC, 'validee'),
        ligne('20/11/2027', credit, 'Carte bancaire', EUR('571,00'), REC, 'validee'),
        ligne('12/11/2027', 'PRLV ASSURANCE RCP MEDECIN', 'Prélèvement', EUR('−102,00'), 'Frais divers de gestion', 'validee'),
        ligne('05/11/2027', 'PRLV URSSAF PRATICIENS', 'Prélèvement', EUR('−1 452,00'), COT, 'validee'),
        ligne('05/11/2027', 'PRLV LOYER CABINET MEDICAL', 'Prélèvement', EUR('−950,00'), LOY, 'validee'),
    ]
    pile = ('<style>.rd-droite{display:grid;justify-items:end;align-content:center;gap:6px;text-align:right;white-space:nowrap;font-size:14px}'
            '@media (max-width:520px){.liste13>li>.rd-droite{grid-column:2/-1;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;text-align:left}}</style>'
            '<div class="pile-cartes13"><section class="carte">' + titre_carte +
            '<p class="petit13">Les lignes viennent de la banque que le Dr A. K. partage. Chaque opération reçoit une catégorie de la déclaration 2035, proposée par PILIQI, que vous validez.</p>'
            '<div class="chips14"><span>312 recettes classées sur 312</span><span>184 dépenses classées sur 188</span><span class="on">4 à classer</span></div>'
            + phrase + '</section>'
            '<section class="carte"><div class="carte__tete"><h2 class="carte__titre">' + icone_titre + 'À classer · 4</h2></div>'
            '<ul class="liste13">' + ''.join(a_classer) + '</ul></section>'
            '<section class="carte"><div class="carte__tete"><h2 class="carte__titre">' + icone_titre + 'Dernières opérations classées</h2></div>'
            '<ul class="liste13">' + ''.join(classees) + '</ul>'
            '<div class="gestes13"><a class="bouton bouton--secondaire" href="#">Toutes les opérations de 2027</a></div></section></div>')
    s = sub(s, r'<div class="pile-cartes13">.*</section></div>(?=</div></main>)', pile)
    s = titre(s, 'Recettes et dépenses · dossier 0388 (déclaration contrôlée)')
    ecrire(p, bande(s, [
        B_0388,
        B_BARRE,
        'Les lignes viennent du partage de la banque ; PILIQI propose, un rôle qui valide classe ; un crédit ne garde que sa date, son montant et son mode (production-comptable-du-cabinet.md l. 27).']))


def controles():
    p = nom('R17.2')
    ecrire(p, bande(dossier_0388(lire(p)), [
        'Contrôles du dossier vus par Paul R., chef de mission, sur les recettes et les dépenses classées (production-comptable-du-cabinet.md l. 27).',
        B_0388, B_BARRE]))


def declarations():
    for suffixe in ('a-preparer', 'preparee', 'noter-le-depot', 'deposee-et-notee'):
        p = nom('R17.3-declaration-2035-' + suffixe)
        s = dossier_0388(lire(p))
        if 'n’a pas encore relié' in s:
            s = sub(s, r'<div class="bandeau bandeau--gris">(?:(?!</div>).)*?<p class="bandeau__titre">Le Dr A\. K\. n’a pas encore relié son espace PILIQI</p>'
                       r'<p class="bandeau__texte">[^<]*</p></div></div><div class="gestes13"><a [^>]*>(?:(?!</a>).)*?Inviter le Dr A\. K\. à relier son espace</a></div>', '')
        s = txt(s, 'tirés du document des immobilisations du dossier', 'tirés du document des immobilisations de la société')
        if suffixe == 'deposee-et-notee':
            s = sub(s, r' \(production-comptable-du-cabinet\.md l\.\s38\)', '')
        ecrire(p, bande(s, [
            'Déclaration 2035 vue par Paul R., chef de mission, préparée depuis « Recettes et dépenses » (production-comptable-du-cabinet.md l. 27).',
            B_0388,
            B_BARRE,
            'PILIQI ne la transmet pas : le dépôt fait hors de PILIQI se note, avec son accusé en pièce (production-comptable-du-cabinet.md l. 39).']))


# ---------------------------------------------------------------- journal des dossiers
def journaux():
    for p, qui in ((nom('R16.7'), 'le propriétaire lit tous les dossiers'),
                   (nom('F26.22-R16.7'), 'Paul R. ne lit que les dossiers où il a un rôle')):
        s = lire(p)
        li = r'<li>(?:(?!</li>).)*?préparé l’invitation à relier l’espace PILIQI(?:(?!</li>).)*</li>'
        ancienne = morceau(s, li)
        neuve = ancienne
        neuve = sub(neuve, r'title="Paul R\.[^"]*">PR<', 'title="Claire D. · Expert-comptable associée">CD<')
        neuve = sub(neuve, r'<b>Paul R\.</b> a ouvert le dossier 2027 et préparé l’invitation à relier l’espace PILIQI',
                    '<b>Claire D.</b> a accepté la demande de rattachement du client : le dossier est né')
        neuve = sub(neuve, r'29/11 à 17:45', '03/12 à 08:10')
        s = txt(s, ancienne, '')
        premier = morceau(s, r'<main\b(?:(?!<li>).)*<li>')
        s = txt(s, premier, premier[:-4] + neuve + '<li>')
        ecrire(p, bande(s, [
            'Journal des dossiers : les gestes de l’équipe et les événements du lien, pour une période bornée, 50 lignes par page ; %s (equipe-du-cabinet.md l. 53).' % qui,
            'La demande de rattachement du 0388 est acceptée par le propriétaire du cabinet, seul à pouvoir le faire (cabinets.md l. 43).']))


fiches()
cloches()
menus_compte()
palettes()
synthese()
recettes()
controles()
declarations()
journaux()
print('ok')
