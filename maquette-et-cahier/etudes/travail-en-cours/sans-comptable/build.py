"""Sept écrans de la maquette : la comptabilité tenue par la société, sans comptable.
Lancer : cd R && python3 -I sans-comptable/build.py"""
import re

B = 'maquette/maquette-et-cahier/en-cours/'
OUT = 'sans-comptable/'
def lire(p): return open(p, encoding='utf-8').read()

S_BANQUE = lire(B + 'images-module-11/N11.7-banque-operations-a-affecter.html')
S_ECR = lire(B + 'images-module-11/N11.2-ecritures.html')
S_EI = lire(B + 'images-module-11/N11.17-page-cloture-exercice-menu-entrepreneur-individu.html')
S_SAS = lire('is-societe/images-module-10-N10.12-impots-et-taxes-a-estimer.html')
S_PIECES = lire(B + 'images-module-16/R16.3-pieces-tenue-dans-piliqi.html')
S_MODELE = lire(B + 'images-module-16/N16.11-fenetre-ecriture-depuis-un-modele.html')
S_EDIT = lire(B + 'images-module-16/N16.5-editions-du-dossier.html')
S_2035 = lire(B + 'images-module-17/R17.3-declaration-2035-preparee.html')

def style(page, ident):
    m = re.findall(r'<style id="%s">.*?</style>' % ident, page, re.S)
    assert len(m) == 1, ident
    return re.sub(r'/\*.*?\*/', '', m[0], flags=re.S)

AJOUT = '''<style id="sans-comptable">
.nsep{height:1px}
.gestes-sc{display:flex;flex-wrap:wrap;gap:8px}
.piece16 .gestes-sc{grid-column:1/-1;margin-top:8px}
.champs-sc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:12px 0}
.champs-sc .champ{display:flex;flex-direction:column;justify-content:space-between}
.age-sc .tab13__tete{align-items:end}
.age-sc .monnaie14{white-space:nowrap}
.gestes-regle{flex-wrap:nowrap;gap:6px}
.gestes-regle .bouton{padding-left:10px;padding-right:10px}
.regles-sc .tab13__tete,.regles-sc .tab13__ligne{column-gap:10px}
.fenetre .m22-ligne{padding-top:6px;padding-bottom:6px}
.fenetre .m22-pile{gap:4px}
.fenetre .ligne-sc{grid-template-columns:minmax(0,1fr) 90px 180px}
@media (max-width:760px){.fenetre .ligne-sc{grid-template-columns:minmax(0,1fr) 72px}.fenetre .ligne-sc>:nth-child(3){grid-column:1/-1}}
@media (max-width:760px){.age-sc .tab13__ligne>div,.tab-sc .tab13__ligne>div{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.age-sc .tab13__ligne>div:first-child::before{content:none}
.tab-sc .tab13__ligne>div:nth-child(2){justify-content:flex-start}}
.fenetre .m22-grille2 .champ{align-content:start;align-self:start}
.fenetre .m22-grille2 .champ__libelle{display:block;margin:0 0 6px;min-height:0}
.apercu--ecritures .apercu__table{width:100%!important;min-width:0!important;table-layout:auto}
.apercu--ecritures .apercu__table th,.apercu--ecritures .apercu__table td{padding:8px 5px!important;font-size:12.5px;white-space:normal!important;overflow-wrap:anywhere}
.apercu--ecritures .apercu__table td.num,.apercu--ecritures .apercu__table .nombre-fixe,.apercu--ecritures .apercu__table td:nth-child(2),.apercu--ecritures .pastille{overflow-wrap:normal;white-space:nowrap!important}
@media (min-width:761px){.apercu--ecritures .apercu__table .ec-ligne>td:nth-child(1),.apercu--ecritures .apercu__table .ec-ligne>td:nth-child(3),.apercu--ecritures .apercu__table .ec-ligne a{white-space:nowrap!important;overflow-wrap:normal}}
.apercu--ecritures .apercu__table td[colspan="7"],.apercu--ecritures .apercu__table--lignes td[colspan="2"]{white-space:normal!important}
.apercu--ecritures .ecriture-lignes{padding-left:8px;padding-right:8px;margin:0;overflow:visible}
@media (max-width:760px){.apercu--ecritures table,.apercu--ecritures tbody,.apercu--ecritures tr,.apercu--ecritures td{display:block!important;width:auto!important;min-width:0!important}
.apercu--ecritures thead{display:none!important}
.apercu--ecritures tr{padding:6px 6px;border-bottom:1px solid rgba(128,128,128,.25)}
.apercu--ecritures .apercu__table td{border:0!important;padding:1px 4px!important;text-align:left!important}
.apercu--ecritures .ecriture-lignes{padding:0}
.apercu--ecritures .ec-ligne>td:nth-child(5)::before,.apercu--ecritures .apercu__table--lignes td.num:nth-child(3)::before{content:"Débit : "!important}
.apercu--ecritures .ec-ligne>td:nth-child(6)::before,.apercu--ecritures .apercu__table--lignes td.num:nth-child(4)::before{content:"Crédit : "!important}
.apercu--ecritures .apercu__table--lignes td:nth-child(5)::before{content:"Lettre : "!important}
.apercu--ecritures .ligne-total td.num:nth-child(2)::before{content:"Débit : "!important}
.apercu--ecritures .ligne-total td.num:nth-child(3)::before{content:"Crédit : "!important}
.apercu--ecritures .ligne-total td:last-child:empty{display:none}
.apercu.apercu--defile.apercu--ecritures .apercu__table td.num::before,.apercu.apercu--defile.apercu--ecritures .apercu__table--lignes td:nth-child(5)::before{display:inline!important;margin-right:4px}}
.sous-titre-sc{margin:18px 0 8px;font-size:15px}
@media (max-width:760px){.champs-sc{grid-template-columns:1fr}}
</style>'''

def tete(titre):
    h = S_BANQUE[:S_BANQUE.index('<body')]
    assert h.count('<style id="module-2">') == 1
    h = h.replace('<style id="module-2">', style(S_PIECES, 'module-1') + '<style id="module-2">')
    plus = style(S_MODELE, 'module-16') + style(S_2035, 'module-17') + AJOUT
    h = h.replace('</head>', plus + '</head>')
    h, n = re.subn(r'<title>.*?</title>', '<title>%s</title>' % titre, h); assert n == 1
    h = re.sub(r'<meta content="[^"]*" name="description"/?>', '<meta content="%s · société" name="description"/>' % titre, h)
    h = re.sub(r'<meta name="description" content="[^"]*"/?>', '<meta name="description" content="%s · société">' % titre, h)
    return h

# ---------------------------------------------------------------- icônes reprises des pages
def svg_avant(page, texte):
    """Le dessin qui précède immédiatement le texte donné."""
    i = page.index(texte, page.index('<main'))
    j = page.rindex('<svg', 0, i)
    k = page.index('</svg>', j) + 6
    return page[j:k]
I_TITRE = svg_avant(S_2035, 'Rubriques de la 2035')
I_DOC = svg_avant(S_2035, 'Déclaration 2035 des revenus 2027</h2>')
I_DEPOT = svg_avant(S_2035, 'Noter le dépôt</a>')
I_DL = svg_avant(S_2035, 'Télécharger (PDF et tableur)')
I_ECLAIR = svg_avant(S_PIECES, 'Pièces du mois')
I_PIECE = svg_avant(S_PIECES, 'Pièces à traiter')
I_AUTO = re.search(r'liste13__icone--ok">(<svg.*?</svg>)', S_PIECES, re.S).group(1)
def i_bouton(page, t): return svg_avant(page, t + '</a>')
I_CHARGE = i_bouton(S_PIECES, 'Importer en charge')
I_JOINDRE = i_bouton(S_PIECES, 'Joindre à une écriture')
I_CLASSER = i_bouton(S_PIECES, 'Classer sans écriture')
I_PLUS = i_bouton(S_ECR, 'Saisir une écriture')
I_PRINT = svg_avant(S_EDIT, 'Éditions du dossier')
def bouton(t, ico='', p=False):
    return '<a class="bouton bouton--%s" href="#">%s%s</a>' % ('principal' if p else 'secondaire', ico, t)
def carte(titre, ico, corps, extra=''):
    return ('<section class="carte%s"><div class="carte__tete"><h2 class="carte__titre">%s%s</h2></div>%s</section>'
            % (extra, ico, titre, corps))
def pastille(t, ton='ok'):
    return '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span>' % (ton, t)
def entete(titre, actions=''):
    a = '<div class="acts">%s</div>' % actions if actions else ''
    return '<header class="fi-hd"><div class="tt"><h1>%s</h1></div>%s</header>' % (titre, a)
def page_(corps):
    return '<main class="main" id="main"><div class="page-m1 nouveau-ecran">%s</div></main>' % corps
def fil(parent, ici):
    return ('<nav class="petit13" aria-label="Fil d’Ariane" style="margin-bottom:10px">'
            '<a class="lien-discret" href="#">%s</a> › %s</nav>' % (parent, ici))

# ---------------------------------------------------------------- menus
def un(t, a, b):
    assert t.count(a) == 1, a
    return t.replace(a, b)

def menu(base, courant):
    """Barre du haut et menu de côté : « Pièces » ajoutée, entrée courante allumée."""
    t = base[base.index('<body'):base.index('<main')]
    t = t.replace(' class="p26-tronque"', '').replace(' aria-current="page"', '').replace('class="ni on"', 'class="ni"')
    gabarit = re.search(r'<button class="ni"(?:(?!</button>).)*?<span class="nl">Écritures</span></button>', t, re.S)
    assert gabarit
    trombone = re.sub(r'(<svg[^>]*>).*?(</svg>)',
        r'\1<path stroke-linecap="round" stroke-linejoin="round" d="m18.4 12.7-7.7 7.7a4.5 4.5 0 0 1-6.4-6.4l10.4-10.4a3 3 0 1 1 4.3 4.3L8.6 18.3a1.5 1.5 0 0 1-2.1-2.1l7.8-7.8"/>\2',
        gabarit.group(), flags=re.S).replace('>Écritures<', '>Pièces<')
    i = t.rindex('<button class="ni"', 0, t.index('<span class="nl">Écritures</span>'))
    t = t[:i] + trombone + t[i:]
    fin = t.index('<span class="nl">%s</span>' % courant)
    j = t.rindex('<button class="ni"', 0, fin)
    return t[:j] + '<button aria-current="page" class="ni on"' + t[j + len('<button class="ni"'):]

# ---------------------------------------------------------------- écriture française et montants
def typo(frag):
    def t(x):
        x = x.replace("'", '’')
        x = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u202f', x)
        x = re.sub(r' (?=[€%:;?»])', '\u00a0', x)
        return x.replace('« ', '«\u00a0').replace('n° ', 'n°\u00a0')
    morceaux = re.split(r'(<svg.*?</svg>)', frag, flags=re.S)
    for k in range(0, len(morceaux), 2):
        m = re.sub(r'>([^<]+)<', lambda m: '>' + t(m[1]) + '<', morceaux[k])
        morceaux[k] = re.sub(r'value="([^"]*)"', lambda m: 'value="' + t(m[1]) + '"', m)
    return ''.join(morceaux)

def c(txt):
    """« 4 872,82 » → centimes."""
    e, d = txt.replace(' ', '').split(',')
    return int(e) * 100 + int(d)
def f(v):
    signe = '− ' if v < 0 else ''
    v = abs(v)
    return signe + '{:,}'.format(v // 100).replace(',', ' ') + ',%02d' % (v % 100)
def eur(v): return f(v) + ' €'

def ecrire(nom, titre, base, courant, main, apres=''):
    t = menu(base, courant)
    html = tete(titre) + t + main + '</div>' + apres + '</div></body></html>'
    assert 'Annotation de maquette' not in html[html.index('<body'):]
    open(OUT + nom + '.html', 'w', encoding='utf-8').write(html)

# ================================================================ 1 et 2 · déclaration 2035
RECETTES = c('18 500,00')
DEPENSES = [('Fournitures administratives', 'Compte 6064', c('1 112,40')),
            ('Primes d’assurance', 'Compte 616', c('480,00')),
            ('Logiciels et redevances', 'Compte 651', c('719,88'))]
AMORT = c('833,00')  # total de la dotation 2027 du registre des immobilisations
TOTAL_DEP = sum(d[2] for d in DEPENSES) + AMORT
BENEF = RECETTES - TOTAL_DEP
assert TOTAL_DEP == c('3 145,28') and BENEF == c('15 354,72')

ECHEANCE = 'Échéance : date légale : le deuxième jour ouvré qui suit le 1er mai, à confirmer au calendrier fiscal 2028.'
PHRASE = ('PILIQI prépare la 2035 depuis vos écritures validées ; vous la déposez dans votre espace professionnel '
          'ou par un partenaire, puis vous notez le dépôt.')
def l17(t, s, d): return '<div class="ligne17"><span>%s<small>%s</small></span><span class="ligne17__droite">%s</span></div>' % (t, s, d)
def carte_2035(prete):
    etat = (l17('État', 'Préparée le 30/03/2028 par A. Marchal, depuis vos écritures validées de 2027', pastille('Préparée', 'info'))
            if prete else
            l17('État', 'Exercice du 01/01/2027 au 31/12/2027 · régime de la déclaration contrôlée', pastille('À préparer', 'attention')))
    gestes = (bouton('Noter le dépôt', I_DEPOT, True) + bouton('Télécharger (PDF et tableur)', I_DL)
              if prete else '<a class="bouton bouton--principal" href="#">%sPréparer la 2035</a>' % I_DOC)
    return carte('Déclaration 2035 des revenus 2027', I_DOC,
                 etat + '<p class="note17 note17--inf">%s</p><p class="phrase-grise">%s</p><div class="gestes13">%s</div>' % (ECHEANCE, PHRASE, gestes))

m1 = page_(entete('Comptes annuels et liasse') + '<div class="fi-stack"><div class="pile-m5">' + carte_2035(False) + '</div></div>')

rub = l17('Recettes encaissées', 'Montants hors taxes, à la date de l’encaissement', '<b>%s</b>' % eur(RECETTES))
for t, s, v in DEPENSES:
    rub += l17(t, 'Dépense · ' + s, '<b>%s</b>' % eur(v))
rub += l17('Amortissements', 'Annexe 2035-B · tirés du registre des immobilisations', '<b>%s</b>' % eur(AMORT))
rub += l17('Total des dépenses', 'Dépenses et amortissements', '<b>%s</b>' % eur(TOTAL_DEP))
rub += l17('Bénéfice', 'Recettes − dépenses : bénéfice imposable', '<b>%s</b>' % eur(BENEF))
def champ(i, lib, aide):
    return ('<div class="champ"><label class="champ__libelle" for="%s">%s (€)</label>'
            '<input class="champ__saisie" id="%s" name="%s" type="text" inputmode="decimal" placeholder="0,00" autocomplete="off">'
            '<p class="champ__aide">%s</p></div>' % (i, lib, i, i, aide))
cases = ('<p class="phrase-grise">Cases que PILIQI ne sait pas remplir. Saisissez celles qui vous concernent.</p><div class="champs-sc" style="grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr))">'
         + champ('deficits', 'Déficits reportables', 'Des années précédentes')
         + champ('reintegrations', 'Réintégrations', 'Ce qui n’est pas déductible')
         + champ('plusvalues', 'Plus-values', 'Ventes de biens professionnels')
         + champ('voiture', 'Voiture au barème kilométrique', 'Si vous l’avez choisi pour l’année, à la place de vos frais réels')
         + '</div><div class="gestes13">' + bouton('Enregistrer les cases') + '</div>')
m2 = page_(entete('Comptes annuels et liasse') + '<div class="fi-stack"><div class="pile-m5">' + carte_2035(True)
           + carte('Rubriques de la 2035 et de ses annexes', I_TITRE, rub)
           + carte('Cases à saisir', I_DOC, cases) + '</div></div>')
ecrire('images-module-11-N11.21-declaration-2035-a-preparer', 'Comptes annuels et liasse', S_EI, 'Clôture de l’exercice', typo(m1))
ecrire('images-module-11-N11.21-declaration-2035-preparee', 'Comptes annuels et liasse', S_EI, 'Clôture de l’exercice', typo(m2))

# ================================================================ 3 · pièces
HT, TVA = c('300,00'), c('60,00'); TTC = HT + TVA
assert TVA * 5 == HT
def piece(t, s, montant, puce='', gestes='', on=False):
    return ('<li class="piece16%s"><span><span class="piece16__titre">%s</span><span class="piece16__sous">%s</span></span>'
            '<span class="piece16__montant">%s</span>%s%s</li>'
            % (' on' if on else '', t, s, montant,
               '<span class="piece16__puces">%s</span>' % puce if puce else '',
               '<span class="gestes-sc">%s</span>' % gestes if gestes else ''))
liste = ('<ul class="pieces16">'
    + piece('Clim Services CS-2027-448', '29/11 · Facture électronique reçue, pas encore importée', eur(TTC), pastille('Charge possible', 'info'), on=True)
    + piece('Autoroutes de l’Est · télépéage', '27/11 · Justificatif déposé', eur(c('191,80')))
    + piece('Fournitures Bureau Express', '30/11 · Justificatif déposé', eur(c('200,00')))
    + piece('Écart de comptage · Paris 11e · Oberkampf', '29/11 · Clôture de caisse : il manque 5,00 € en espèces', eur(-c('5,00')),
            pastille('Caisse', 'neutre'), '<a class="bouton bouton--secondaire" href="#">%sSaisir l’écriture</a>' % I_PLUS)
    + '</ul>')
def apercu(l, v): return '<div class="apercu16__ligne"><span>%s</span><span>%s</span></div>' % (l, v)
def lig(cpt, lib, sous, d, cr):
    def m(v): return '<span class="monnaie14">%s</span>' % eur(v) if v else '<span class="monnaie14 gris14">–</span>'
    s = '<span class="petit13">%s</span>' % sous if sous else ''
    return ('<div class="tab13__ligne" role="row"><div data-l="Compte" role="cell"><span class="mono13" style="font-weight:600">%s</span></div>'
            '<div data-l="Libellé du compte" role="cell"><span><b style="font-weight:600">%s</b>%s</span></div>'
            '<div data-l="Débit" role="cell">%s</div><div data-l="Crédit" role="cell">%s</div></div>' % (cpt, lib, s, m(d), m(cr)))
lignes = [('615', 'Entretien et réparations', '', HT, 0),
          ('44566', 'TVA déductible sur autres biens et services', '', TVA, 0),
          ('401', 'Fournisseurs', 'Clim Services', 0, TTC)]
deb, cre = sum(l[3] for l in lignes), sum(l[4] for l in lignes); assert deb == cre
tab = ('<div class="tab13 tab14 tab-sc" style="--cols:56px minmax(0,1fr) 92px 92px" role="table"><div class="tab13__tete" role="row">'
       '<span role="columnheader">Compte</span><span role="columnheader">Libellé du compte</span><span role="columnheader" class="r">Débit</span>'
       '<span role="columnheader" class="r">Crédit</span></div>' + ''.join(lig(*l) for l in lignes)
       + '<div class="tab13__ligne tab13__ligne--grise" role="row"><div role="cell"></div><div role="cell"><b>Totaux</b></div>'
       '<div data-l="Débit" role="cell"><b class="monnaie14">%s</b></div><div data-l="Crédit" role="cell"><b class="monnaie14">%s</b></div></div></div>' % (eur(deb), eur(cre)))
choisie = ('<div class="apercu16"><b>Clim Services · facture n° CS-2027-448</b>' + apercu('Date', '29/11/2027 · échéance 29/12/2027')
    + apercu('Désignation', 'Entretien de la climatisation des trois boutiques') + apercu('Total HT', eur(HT))
    + apercu('TVA 20 %', eur(TVA)) + apercu('Total TTC', eur(TTC)) + '</div>'
    + '<h3 class="carte__titre sous-titre-sc">Écriture de la charge</h3>' + tab
    + '<div class="gestes13" style="margin-top:14px">' + bouton('Créer une charge', I_CHARGE, True) + bouton('Joindre à une écriture', I_JOINDRE)
    + bouton('Joindre à une opération de banque', I_JOINDRE) + bouton('Classer sans écriture', I_CLASSER)
    + '</div><p class="phrase-grise">« Classer sans écriture » demande un motif écrit.</p>')
mois = ('<ul class="liste13"><li><span class="liste13__icone liste13__icone--ok">%s</span><span class="liste13__texte">'
        '<span>642 documents de PILIQI comptabilisés d’eux-mêmes ce mois</span><small>Factures, tickets et clôtures de caisse, paiements, '
        'avoirs, factures d’achat, charges validées : ils ont leur écriture.</small></span><span class="liste13__gestes">'
        '<a class="lien-discret" href="#">Voir les écritures</a></span></li></ul>' % I_AUTO)
filtres = ('<div class="barre-outils"><div class="filtres"><button class="filtre filtre--actif">À traiter<span class="filtre__nombre">4</span></button>'
           '<button class="filtre">Classées<span class="filtre__nombre">6</span></button><button class="filtre">Toutes<span class="filtre__nombre">10</span></button></div>'
           + re.search(r'<span class="select13">.*?</svg></span>', S_PIECES, re.S).group()
           + re.search(r'<label class="champ-recherche">.*?</label>', S_PIECES, re.S).group() + '</div>')
m3 = page_(entete('Pièces') + '<div class="pile-cartes13">' + filtres + carte('Pièces du mois', I_ECLAIR, mois)
           + '<div class="cols16">' + carte('Pièces à traiter', I_PIECE, liste) + carte('Pièce sélectionnée', I_DOC, choisie) + '</div></div>')
ecrire('images-module-11-N11.22-pieces-de-la-comptabilite', 'Pièces', S_SAS, 'Pièces', typo(m3))

# ================================================================ 4 · écriture depuis un modèle
fond = S_ECR[S_ECR.index('<main'):S_ECR.index('</main>') + 7]
fond = un(fond, 'Saisir une écriture</a>', 'Saisir une écriture</a>' + bouton('Depuis un modèle', I_DOC) + bouton('Modèles d’écritures'))
fond = un(fond, 'Honoraires du cabinet comptable de décembre', 'Honoraires juridiques de décembre')
BRUT, PATRON, NET = c('16 780,00'), c('6 530,00'), c('13 090,00')
ORG = BRUT + PATRON - NET
assert ORG == c('10 220,00')
def ml(cpt, lib, sens, droite):
    return ('<div class="m22-ligne ligne-sc"><div><span class="champ__libelle">Compte</span>'
            '<div><b style="font-weight:600" class="mono13">%s</b> <span class="petit13" style="display:inline">%s</span></div></div>'
            '<div><span class="champ__libelle">Sens</span><div>%s</div></div>%s</div>' % (cpt, lib, sens, droite))
def saisir(i, v):
    return ('<div class="champ"><label class="champ__libelle" for="m%s">Montant à saisir</label>'
            '<input class="champ__saisie" id="m%s" name="m%s" type="text" value="%s" autocomplete="off"></div>' % (i, i, i, f(v)))
equilibre = '<div><span class="champ__libelle">Montant · équilibre</span><div class="m22-nombre" style="padding-top:8px"><b>%s</b></div></div>' % eur(ORG)
fen = S_MODELE[S_MODELE.index('<div class="voile'):S_MODELE.index('<div class="fenetre__corps">')]
fen = un(fen, 'Dossier 0427 · SAS Atelier Morel', 'SAS Mobile Express')
corps = ('<div class="fenetre__corps"><p class="petit13">L’écriture naît au brouillard : elle ne se valide qu’avec sa pièce. '
    'Le modèle ne change aucune écriture déjà créée.</p><div class="m22-grille2">'
    '<div class="champ"><label class="champ__libelle" for="mo-mod">Modèle</label><select class="champ__saisie" id="mo-mod" name="mo-mod">'
    '<option selected>Salaires du mois</option><option>Loyer du mois</option><option>Cotisation annuelle</option></select>'
    '<p class="champ__aide">Les modèles actifs de la société.</p></div>'
    '<div class="champ"><label class="champ__libelle" for="mo-date">Date</label><input class="champ__saisie" id="mo-date" name="mo-date" type="text" value="30/11/2027" autocomplete="off">'
    '<p class="champ__aide">D’un mois ouvert de l’exercice.</p></div>'
    '<div class="champ"><label class="champ__libelle" for="mo-jr">Journal</label><select class="champ__saisie" id="mo-jr" name="mo-jr"><option selected>OD</option><option>IN</option></select></div>'
    '<div class="champ"><label class="champ__libelle" for="mo-lib">Libellé</label><input class="champ__saisie" id="mo-lib" name="mo-lib" type="text" value="Salaires de novembre" autocomplete="off">'
    '<p class="champ__aide">Repris du modèle ; vous pouvez le changer.</p></div></div><div class="m22-pile">'
    + ml('641', 'Rémunérations du personnel', 'Débit', saisir(1, BRUT))
    + ml('645', 'Charges de sécurité sociale et de prévoyance', 'Débit', saisir(2, PATRON))
    + ml('421', 'Personnel, rémunérations dues', 'Crédit', saisir(3, NET))
    + ml('431', 'Sécurité sociale', 'Crédit', equilibre)
    + '</div><div class="m22-total"><b>Débit %s · Crédit %s · équilibrée.</b></div></div>' % (eur(BRUT + PATRON), eur(NET + ORG)))
pied = S_MODELE[S_MODELE.index('<div class="fenetre__pied">'):S_MODELE.index('</body>')]
pied = pied[:pied.index('</section></div>') + len('</section></div>')]
ecrire('images-module-11-N11.23-ecriture-depuis-un-modele', 'Écritures', S_SAS, 'Écritures', fond, typo(fen + corps + pied))

# ================================================================ 5 · modèles d'écritures
def table(cols, tetes, rangees, extra=''):
    h = ''.join('<span role="columnheader"%s>%s</span>' % (' class="r"' if r else '', t) for t, r in tetes)
    corps = ''
    for k, cellules in enumerate(rangees):
        corps += '<div class="tab13__ligne" role="row">' + ''.join(
            '<div data-l="%s" role="cell">%s</div>' % (tetes[i][0], v) for i, v in enumerate(cellules)) + '</div>'
    return ('<div class="tab13 tab14%s" style="--cols:%s" role="table"><div class="tab13__tete" role="row">%s</div>%s</div>' % (extra, cols, h, corps))
def nom(t, s=''): return '<span><b style="font-weight:600">%s</b>%s</span>' % (t, '<span class="petit13">%s</span>' % s if s else '')
def lignes_m(*l): return '<span>%s</span>' % ''.join('<span class="petit13" style="display:block">%s</span>' % x for x in l)
def gestes(*g): return '<span class="gestes-sc gestes-regle">%s</span>' % ''.join(bouton(x) for x in g)
modeles = [
    [nom('Salaires du mois', 'Salaires et charges du mois'), 'OD',
     lignes_m('641 au débit · à saisir', '645 au débit · à saisir', '421 au crédit · à saisir', '431 au crédit · équilibre'),
     pastille('Actif'), gestes('Utiliser', 'Changer', 'Désactiver')],
    [nom('Loyer du mois', 'Loyer et TVA du mois'), 'OD',
     lignes_m('613 au débit · %s' % eur(c('3 100,00')), '44566 au débit · %s' % eur(c('620,00')), '401 au crédit · équilibre'),
     pastille('Actif'), gestes('Utiliser', 'Changer', 'Désactiver')],
    [nom('Cotisation annuelle', 'Cotisation à l’organisation professionnelle'), 'OD',
     lignes_m('6281 au débit · à saisir', '512 au crédit · équilibre'),
     pastille('Actif'), gestes('Utiliser', 'Changer', 'Désactiver')],
    [nom('Intérêts d’emprunt', 'Intérêts courus à la clôture'), 'IN',
     lignes_m('661 au débit · à saisir', '1688 au crédit · équilibre'),
     pastille('Désactivé', 'neutre'), gestes('Changer', 'Réactiver')]]
assert c('620,00') * 5 == c('3 100,00')
m5 = page_(fil('Écritures', 'Modèles d’écritures')
    + entete('Modèles d’écritures', '<a class="bouton bouton--principal" href="#">%sNouveau modèle</a>' % I_PLUS)
    + '<div class="fi-stack"><div class="pile-m5">' + carte('Les modèles de la société', I_DOC,
      '<p class="phrase-grise">Un modèle prépare une écriture au brouillard quand vous l’utilisez : aucune écriture ne naît toute seule.</p>'
      + table('minmax(0,1.25fr) 60px minmax(0,1.35fr) 104px 290px',
              [('Nom', False), ('Journal', False), ('Lignes', False), ('État', False), ('Gestes', False)], modeles))
    + '</div></div>')
ecrire('images-module-11-N11.23-modeles-d-ecritures', 'Modèles d’écritures', S_SAS, 'Écritures', typo(m5))

# ================================================================ 6 · règles d'affectation
regles = [('Cotisations Urssaf', 'Débit', 'URSSAF', '—', '431 Sécurité sociale', True),
          ('Salaires versés', 'Débit', 'SALAIRE', '—', '421 Personnel, rémunérations dues', True),
          ('TVA payée', 'Débit', 'DGFIP · TVA', '—', '44551 TVA à décaisser', True),
          ('Frais bancaires', 'Débit', 'FRAIS', 'entre %s et %s' % (eur(c('1,00')), eur(c('60,00'))), '627 Services bancaires', True),
          ('Assurance', 'Débit', 'ASSURANCE', '—', '616 Primes d’assurance', False)]
rg = []
def fleche(signe, libelle):
    return '<a class="bouton bouton--secondaire" href="#" aria-label="%s" title="%s">%s</a>' % (libelle, libelle, signe)
for i, (n, sens, texte, montant, compte, actif) in enumerate(regles):
    g = ((fleche('↑', 'Monter') if i else fleche('↑', 'Monter').replace('<a ', '<a style="visibility:hidden" '))
         + (fleche('↓', 'Descendre') if i < len(regles) - 1 else fleche('↓', 'Descendre').replace('<a ', '<a style="visibility:hidden" '))
         + bouton('Changer') + bouton('Désactiver' if actif else 'Réactiver'))
    cond = sens if montant == '—' else sens + ' · ' + montant
    rg.append([str(i + 1), nom(n), '<span><span class="mono13">%s</span><span class="petit13">%s</span></span>' % (texte, cond), compte,
               pastille('Active') if actif else pastille('Désactivée', 'neutre'), '<span class="gestes-sc gestes-regle">%s</span>' % g])
m6 = page_(fil('Banque', 'Règles d’affectation')
    + entete('Règles d’affectation', '<a class="bouton bouton--principal" href="#">%sNouvelle règle</a>' % I_PLUS)
    + '<div class="fi-stack"><div class="pile-m5">' + carte('Les règles de la société', I_DOC,
      '<p class="phrase-grise">Pour une opération qu’aucun document de PILIQI ne rapproche, la première règle active qui convient, '
      'dans l’ordre des rangs, propose son compte. Rien ne s’enregistre sans « Valider ». Une opération qui porte de la TVA passe par '
      'sa charge ou sa facture d’achat.</p>'
      + table('30px minmax(0,1fr) minmax(0,1fr) minmax(0,1fr) 104px 280px',
              [('Rang', False), ('Nom', False), ('Le libellé contient', False), ('Compte proposé', False), ('État', False), ('Gestes', False)], rg, ' regles-sc'))
    + '</div></div>')
ecrire('images-module-11-N11.24-regles-de-banque', 'Règles d’affectation', S_SAS, 'Banque', typo(m6))

# ================================================================ 7 · éditions et balance âgée
TRANCHES = ['À échoir', '1 à 30 jours', '31 à 60 jours', '61 à 90 jours', 'Plus de 90 jours']
def t(*v): return [c(x) if x else 0 for x in v]
clients = [('Ateliers du Quai', t('4 100,00', '772,82', '', '', '')),
           ('Delmas Services', t('645,30', '126,12', '', '', '')),
           ('Éco-organisme (bonus réparation)', t('', '', '', '66,89', '')),
           ('Lemoine et Fils', t('', '183,10', '', '', '')),
           ('SAS Nettoyage Pro Est', t('', '', '185,52', '', '')),
           ('Opérateur Mobile Exemple', t('4 353,20', '', '', '', '')),
           ('Place de marché en ligne', t('411,99', '', '', '', '')),
           ('Val-des-Roches Immobilier', t('', '718,25', '', '', '240,00'))]
fourn = [('Reconditionneur Atlantique', t('15 000,00', '3 240,00', '', '', '')),
         ('Accessoires Pro Distribution', t('12 610,42', '', '', '', '')),
         ('Grossiste Pièces Mobiles', t('5 120,00', '1 780,50', '', '', '')),
         ('Fournitures Bureau Express', t('', '640,00', '360,00', '', '')),
         ('Télécom Entreprises', t('432,00', '', '', '', ''))]
def agee(rangees, solde):
    totaux = [sum(r[1][i] for r in rangees) for i in range(5)]
    assert sum(totaux) == solde == sum(sum(r[1]) for r in rangees), (sum(totaux), solde)
    def m(v, gras=False):
        if not v: return '<span class="monnaie14 gris14">–</span>'
        return ('<b class="monnaie14">%s</b>' if gras else '<span class="monnaie14">%s</span>') % f(v)
    lg = [[nom(n)] + [m(v) for v in vals] + [m(sum(vals), True)] for n, vals in rangees]
    lg.append([nom('Total')] + [m(v, True) for v in totaux] + [m(sum(totaux), True)])
    return table('minmax(0,1.7fr) repeat(6,minmax(0,1fr))',
                 [('Tiers', False)] + [(x, True) for x in TRANCHES + ['Total']], lg, ' age-sc')
lst = S_EDIT[S_EDIT.index('<ul', S_EDIT.index('Éditions du dossier', S_EDIT.index('<main'))):]
lst = lst[:lst.index('</ul>') + 5]
debut = S_EDIT.index('Éditions du dossier', S_EDIT.index('<main'))
periode = S_EDIT[S_EDIT.index('</div>', debut) + 6:S_EDIT.index('<ul', debut)]
periode = periode.replace('01/11/2027', '01/01/2027').replace('30/11/2027', '03/12/2027')
m7 = page_(entete('Balance') + '<div class="filtres" style="margin-bottom:14px"><button class="filtre">Balance</button>'
    '<button class="filtre filtre--actif">Éditions</button></div><div class="fi-stack"><div class="pile-m5">'
    + carte('Éditions de la société', I_PRINT, periode + lst
            + '<p class="phrase-grise">La centralisation est une édition : elle ne crée jamais d’écriture. Chaque édition s’inscrit au journal d’audit de la société. Les montants sont en euros.</p>')
    + carte('Balance âgée au 03/12/2027', I_TITRE,
            '<h3 class="carte__titre sous-titre-sc">Clients (411)</h3>' + agee(clients, c('11 803,19'))
            + '<h3 class="carte__titre sous-titre-sc">Fournisseurs (401)</h3>' + agee(fourn, c('39 182,92'))
            + '<p class="phrase-grise">Jours de retard comptés depuis l’échéance. Les totaux sont les soldes des comptes 411 et 401 de la balance.</p>')
    + '</div></div>')
ecrire('images-module-11-N11.25-editions', 'Éditions', S_SAS, 'Balance', typo(m7))
print('7 pages écrites')
