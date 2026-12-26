# Plan standard, figer un mois, demande de lien refusée, éditions du dossier et leurs fichiers PDF.
import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20f')
from lib import *
D16 = 'images-module-16'
F12 = D16 + '/F16.12-affecter-mettre-en-attente.html'
PROD = 'production-comptable-du-cabinet.md'
SVG = r'<svg(?:(?!</svg>).)*</svg>'

def finir(p, nom, titre, bande, source_css=F12, extra=()):
    p.titre(titre)
    p.nettoie()
    r = completer_css(p, source_css, extra)
    assert r == [], (nom, r)
    p.bande(bande)
    p.ecrire(D16, nom)

# ---------------- plan standard (Claire D., propriétaire)
PLAN = D16 + '/N16.7-plan-standard-du-cabinet.html'
ICO_PLAN = 'M3.375 19.5h17.25m-17.25 0a1.125 1.125 0 0 1-1.125-1.125M3.375 19.5h7.5c.621 0 1.125-.504 1.125-1.125m-9.75 0V5.625m0 12.75v-1.5c0-.621.504-1.125 1.125-1.125m18.375 2.625V5.625m0 12.75c0 .621-.504 1.125-1.125 1.125m1.125-1.125v-1.5c0-.621-.504-1.125-1.125-1.125m0 3.75h-7.5A1.125 1.125 0 0 1 12 18.375m9.75-12.75c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125m19.5 0v1.5c0 .621-.504 1.125-1.125 1.125M2.25 5.625v1.5c0 .621.504 1.125 1.125 1.125m0 0h17.25m-17.25 0h7.5c.621 0 1.125.504 1.125 1.125M3.375 8.25c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125m17.25-3.75h-7.5c-.621 0-1.125.504-1.125 1.125m8.625-1.125c.621 0 1.125.504 1.125 1.125v1.5c0 .621-.504 1.125-1.125 1.125m-17.25 0h7.5m-7.5 0c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125M12 10.875v-1.5m0 1.5c0 .621-.504 1.125-1.125 1.125M12 10.875c0 .621.504 1.125 1.125 1.125m-2.25 0c.621 0 1.125.504 1.125 1.125M13.125 12h7.5m-7.5 0c-.621 0-1.125.504-1.125 1.125M20.625 12c.621 0 1.125.504 1.125 1.125v1.5c0 .621-.504 1.125-1.125 1.125m-17.25 0h7.5M12 14.625v-1.5m0 1.5c0 .621-.504 1.125-1.125 1.125M12 14.625c0 .621.504 1.125 1.125 1.125m-2.25 0c.621 0 1.125.504 1.125 1.125m0 1.5v-1.5m0 0c0-.621.504-1.125 1.125-1.125m0 0h7.5'

def champ_select(idf, libelle, options, choisi, aide=None):
    o = ''.join('<option%s>%s</option>' % (' selected' if x == choisi else '', x) for x in options)
    a = '<p class="champ__aide">%s</p>' % aide if aide else ''
    return '<div class="champ"><label class="champ__libelle" for="%s">%s</label><select class="champ__saisie" id="%s" name="%s">%s</select>%s</div>' % (idf, libelle, idf, idf, o, a)
def champ_texte(idf, libelle, valeur, aide=None):
    a = '<p class="champ__aide">%s</p>' % aide if aide else ''
    return '<div class="champ"><label class="champ__libelle" for="%s">%s</label><input class="champ__saisie" id="%s" name="%s" value="%s" autocomplete="off"/>%s</div>' % (idf, libelle, idf, idf, valeur, a)

def ligne_plan(m, compte, subs=None, prop=None, depuis=None):
    """Remplace, dans la ligne du plan d'un compte de PILIQI, ses subdivisions, son compte des propositions ou sa date."""
    i = m.index('<span class="mono13" style="font-weight:600">%s</span>' % compte)
    d = m.rfind('<div class="tab13__ligne"', 0, i)
    f = m.index('<div class="tab13__ligne"', i) if '<div class="tab13__ligne"' in m[i:] else len(m)
    seg = m[d:f]
    cells = re.findall(r'(<div data-l="([^"]+)" role="cell">)(.*?)(</div>)(?=<div data-l=|</div>|$)', seg, re.S)
    new = seg
    def rep(lib, valeur):
        nonlocal new
        pat = r'(<div data-l="%s" role="cell"><span class="mono13">)[^<]*(</span>)' % re.escape(lib)
        new, k = re.subn(pat, lambda mm: mm.group(1) + valeur + mm.group(2), new, count=1)
        assert k == 1, lib
    if subs: rep('Vos subdivisions', subs)
    if prop: rep('Compte des propositions', prop)
    if depuis:
        new, k = re.subn(r'(<div data-l="Depuis le" role="cell"><span>)[^<]*(</span>)', lambda mm: mm.group(1) + depuis + mm.group(2), new, count=1)
        assert k == 1
    return m[:d] + new + m[f:]

def alerte_plan(p, m, texte):
    a = alerte_ok(p, texte)
    m, k = re.subn(r'(<div class="barre-outils"><label class="champ-recherche">)', lambda mm: a + mm.group(1), m, count=1)
    assert k == 1
    return m

def E084():
    nom = 'N16.7-fenetre-designer-compte-plan-standard'
    p = Page(PLAN)
    corps = (lectures([('Compte de PILIQI', '401 · Fournisseurs'), ('Compte des propositions', '401000 · depuis le 01/01/2027')])
             + champ_select('compte', 'Nouveau compte des propositions', ['401000', '401100'], '401100', 'Une des subdivisions que votre cabinet a ajoutées sous le compte 401.')
             + '<p class="phrase-grise">La désignation s’ajoute, datée du 03/12/2027 ; elle ne change aucune écriture enregistrée. Une proposition prend ensuite ce compte, sinon celui de PILIQI.</p>')
    p.voile(fenetre('Désigner un autre compte', 'Plan standard · Cabinet Exemple', corps, pied('Désigner ce compte'), ICO_PLAN))
    finir(p, nom, 'Désigner un autre compte · Claire D. · PILIQI', [
        li(None, 'fenêtre « Désigner un autre compte », ouverte depuis la ligne 401 Fournisseurs du plan standard du cabinet, vue par Claire D., propriétaire : elle choisit, parmi les subdivisions de son cabinet, le compte des propositions de ce compte de PILIQI (%s l. 19 ; equipe-du-cabinet.md l. 52).' % PROD, True),
        '<b>Ajout</b> · la désignation s’ajoute à une table datée, sans rien retirer ni changer aucune écriture enregistrée (%s l. 19 ; comptabilite.md l. 65).' % PROD,
        '<b>Données fixes</b> · les deux subdivisions 401000 et 401100 sont celles de la ligne du plan standard ; la date du jour, le 03/12/2027, est celle de la désignation.'])
    lien(nom, 'Fermer', 'depart'); lien(nom, 'Annuler', 'depart'); lien(nom, 'Désigner ce compte', '16:' + nom + '-apres')

def E084_apres():
    nom = 'N16.7-fenetre-designer-compte-plan-standard-apres'
    p = Page(PLAN)
    m = p.main_html()
    m = ligne_plan(m, '401', prop='401100', depuis='03/12/2027')
    m = alerte_plan(p, m, 'Compte désigné : les propositions du compte 401 Fournisseurs prennent le compte 401100 depuis le 03/12/2027. Aucune écriture enregistrée ne change.')
    p.main(m)
    finir(p, nom, 'Plan standard après la désignation · Claire D. · PILIQI', [
        li(None, 'plan standard du cabinet, vu par Claire D., une fois 401100 désigné comme compte des propositions du compte 401 : la ligne lit « 401100 » depuis le 03/12/2027 ; la désignation précédente reste dans la table datée (%s l. 19).' % PROD, True),
        '<b>Ajout</b> · bandeau de réussite : aucune écriture enregistrée ne change (comptabilite.md l. 65).'])

def E295():
    nom = 'N16.7-fenetre-ajouter-subdivision-plan-standard'
    p = Page(PLAN)
    corps = (champ_select('parent', 'Compte de PILIQI', ['6226 · Honoraires', '401 · Fournisseurs', '411 · Clients', '512 · Banques', '5118 · Paiements en ligne, à encaisser', '6037 · Variation des stocks de marchandises', '44566 · TVA sur autres biens et services'], '6226 · Honoraires')
             + champ_texte('numero', 'Numéro de la subdivision', '622610', 'Le numéro commence par celui du compte de PILIQI : 6226.')
             + champ_texte('intitule', 'Intitulé', 'Honoraires d’avocats')
             + '<p class="phrase-grise">La subdivision s’ajoute au plan standard, sous son compte de PILIQI, qui reste entier ; elle ne change aucune écriture enregistrée.</p>')
    p.voile(fenetre('Ajouter une subdivision', 'Plan standard · Cabinet Exemple', corps, pied('Ajouter la subdivision'), ICO_PLAN))
    finir(p, nom, 'Ajouter une subdivision · Claire D. · PILIQI', [
        li(None, 'fenêtre « Ajouter une subdivision », ouverte depuis le plan standard du cabinet, vue par Claire D., propriétaire : une subdivision a son compte parent de PILIQI et son intitulé ; le compte de PILIQI se garde entier (%s l. 19 ; comptabilite.md l. 65).' % PROD, True),
        '<b>Ajout</b> · aucun geste de retrait : un compte de PILIQI ne se retire jamais du plan (%s l. 19).' % PROD,
        '<b>Données fixes</b> · le compte 6226, le numéro 622610 et l’intitulé sont inventés ; les autres comptes de la liste sont ceux de l’extrait du plan.'])
    lien(nom, 'Fermer', 'depart'); lien(nom, 'Annuler', 'depart'); lien(nom, 'Ajouter la subdivision', '16:' + nom + '-apres')

def E295_apres():
    nom = 'N16.7-fenetre-ajouter-subdivision-plan-standard-apres'
    p = Page(PLAN)
    m = p.main_html()
    m = ligne_plan(m, '6226', subs='622600, 622610')
    m = alerte_plan(p, m, 'Subdivision ajoutée : 622610 · Honoraires d’avocats, sous le compte 6226 Honoraires. Elle devient compte des propositions seulement si vous la désignez.')
    p.main(m)
    finir(p, nom, 'Plan standard après l’ajout · Claire D. · PILIQI', [
        li(None, 'plan standard du cabinet, vu par Claire D., une fois la subdivision 622610 ajoutée sous 6226 : la ligne lit « 622600, 622610 » ; le compte des propositions ne change pas tant qu’elle ne désigne rien (%s l. 19).' % PROD, True),
        '<b>Ajout</b> · bandeau de réussite : la subdivision s’ajoute sans changer aucune écriture enregistrée (comptabilite.md l. 65).'])

# ---------------- figer novembre (Paul R., chef de mission, dossier 0427)
BROU = D16 + '/R16.5-ecritures-brouillards.html'
def E101():
    nom = 'N16.5-fenetre-figer-novembre-dossier-cote-cabinet'
    p = Page(BROU)
    corps = (alerte('Novembre se fige : aucune écriture n’y entrera plus. Une opération de novembre arrivée plus tard prendra le 1er décembre.', 'attention')
             + '<p class="phrase-grise">Le brouillard du 30/11 « Loyer de novembre », s’il se valide après coup, s’enregistrera au 01/12/2027 ; sa date de survenance reste dans son libellé.</p>'
             + '<p class="phrase-grise">Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne crée jamais deux fois la même écriture.</p>')
    p.voile(fenetre('Figer novembre', 'Exercice 2027 · dossier 0427 Atelier Morel', corps, pied('Figer novembre'), 'M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z', large=False))
    finir(p, nom, 'Figer novembre · Paul R. · PILIQI', [
        li(None, 'fenêtre « Figer novembre » du dossier 0427 Atelier Morel, ouverte depuis les écritures, vue par Paul R., chef de mission : un mois figé ne reçoit plus aucune écriture et une opération de ce mois prend le premier jour du mois ouvert (comptabilite.md l. 33 ; comptabilite.md l. 34 ; comptabilite.md l. 21).', True),
        '<b>Ajout</b> · le geste est celui du chef de mission, qui fige les mois (comptabilite.md l. 21 ; equipe-du-cabinet.md l. 45) ; il porte son jeton unique et s’inscrit au journal d’audit du cabinet (demandes-repetees.md l. 20).',
        '<b>Ajout</b> · la phrase sur le brouillard du 30/11 : une écriture validée après coup dans un mois figé prend le premier jour du mois ouvert, sa date de survenance gardée (comptabilite.md l. 34).'])
    lien(nom, 'Fermer', 'depart'); lien(nom, 'Annuler', 'depart'); lien(nom, 'Figer novembre', '16:' + nom + '-apres')

def E101_apres():
    nom = 'N16.5-fenetre-figer-novembre-dossier-cote-cabinet-apres'
    p = Page(BROU)
    m = p.main_html()
    a = alerte_ok(p, 'Novembre est figé : aucune écriture n’y entrera plus. Une opération de novembre arrivée plus tard prendra le 1er décembre.')
    assert m.count('<span class="mois13--courant">Nov.<small>Ouvert</small></span><span>Déc.<small>Ouvert</small></span>') == 1
    m = m.replace('<span class="mois13--courant">Nov.<small>Ouvert</small></span><span>Déc.<small>Ouvert</small></span>', '<span class="mois13--fige">Nov.<small>Figé</small></span><span class="mois13--courant">Déc.<small>Ouvert</small></span>')
    m, k = re.subn(r'<div class="gestes13"><a class="bouton bouton--secondaire" href="#">' + SVG + r'Figer novembre</a></div>', a, m, count=1, flags=re.S)
    assert k == 1
    p.main(m)
    finir(p, nom, 'Écritures après avoir figé novembre · Paul R. · PILIQI', [
        li(None, 'écritures du dossier 0427, vues par Paul R., chef de mission, une fois novembre figé : la bande des mois lit « Nov. Figé » et le mois courant devient décembre ; le geste « Figer novembre » disparaît (comptabilite.md l. 33).', True),
        '<b>Ajout</b> · bandeau de réussite : un mois figé ne reçoit plus aucune écriture (comptabilite.md l. 33).'])

# ---------------- demande de lien refusée (Claire D., dossier 0388)
def E135():
    nom = 'N16.1-demande-lien-dr-k-refusee'
    p = Page(D16 + '/R16.1-synthese-client-non-lie.html')
    m = p.main_html()
    assert m.count('Demande reçue</span>') == 1
    m = m.replace('<span class="pastille pastille--attention"><span class="pastille__point"></span>Demande reçue</span>', '<span class="pastille pastille--neutre"><span class="pastille__point"></span>Demande refusée</span>')
    m, k = re.subn(r'<h2>Le Dr A\. K\. demande à relier son espace PILIQI</h2>', '<h2>Demande de lien refusée</h2>', m)
    assert k == 1
    m, k = re.subn(r'<p>Demande de lien reçue le 01/12/2027 · expire le 08/12/2027\..*?</p>',
                   '<p>Demande de lien du 01/12/2027 refusée le 03/12/2027 par Claire D. Le Dr A. K. pourra faire une nouvelle demande à partir du 10/12/2027. Le dossier 2027 reste ouvert : la comptabilité est celle de votre dossier.</p>', m, count=1, flags=re.S)
    assert k == 1
    m, k = re.subn(r'<ul class="liste13">.*?</ul><div class="gestes13"><a class="bouton bouton--principal" href="#">' + SVG + r'Accepter</a><a class="bouton bouton--secondaire" href="#">Refuser</a></div>', '', m, count=1, flags=re.S)
    assert k == 1
    p.main(m)
    p.titre('Demande de lien refusée · Claire D. · PILIQI')
    p.nettoie()
    assert completer_css(p, F12) == []
    p.bande([
        li(None, 'synthèse du dossier 0388 Dr A. K., vue par Claire D., propriétaire, une fois la demande de lien refusée : la pastille lit « Demande refusée », la carte dit la date du refus et celle à partir de laquelle une nouvelle demande est possible, 7 × 24 heures après (cabinets.md l. 43 ; cabinets.md l. 96).', True),
        '<b>Ajout</b> · seul le propriétaire du cabinet accepte ou refuse une demande de lien : le geste est le sien (cabinets.md l. 43).',
        '<b>Retiré</b> · « Accepter » et « Refuser » et les trois promesses de la demande : la demande n’est plus en attente.'])
    p.ecrire(D16, nom)
    liens_dossier(nom, tout_voir=True, controles=False)
    liens_onglets(nom, p.s)

# ---------------- éditions du dossier (Inès B., dossier 0427)
EDS = D16 + '/N16.5-editions-du-dossier.html'
LJ = D16 + '/N16.5-edition-livre-journal.html'
JRN = [('VT', 'Ventes', '184 200,00 €'), ('AC', 'Achats', '62 300,00 €'), ('BQ', 'Banque', '147 900,00 €'), ('OD', 'Opérations diverses', '3 120,00 €')]

def tab(cols, tete, lignes, grise=None, droite=()):
    """Tableau tab13 : cols = valeur de --cols ; lignes = listes de cellules déjà en HTML."""
    h = ''.join('<span role="columnheader"%s>%s</span>' % (' class="r"' if i in droite else '', t) for i, t in enumerate(tete))
    out = '<div class="tab13 tab14" style="--cols:%s" role="table"><div class="tab13__tete" role="row">%s</div>' % (cols, h)
    for k, l in enumerate(lignes):
        gr = ' tab13__ligne--grise' if grise is not None and k == len(lignes) - 1 else ''
        out += '<div class="tab13__ligne%s" role="row">%s</div>' % (gr, ''.join('<div data-l="%s" role="cell">%s</div>' % (tete[i], c) for i, c in enumerate(l)))
    return out + '</div>'
def mo(s, b=False):
    t = '<span class="monnaie14">%s</span>' % fr(s)
    return '<b>%s</b>' % t if b else t

def table_centralisateur():
    lg = [['<span class="tab13__nom"><span class="code13" style="min-width:64px">%s</span><b>%s</b></span>' % (c, n), 'Novembre 2027', mo(v), mo(v)] for c, n, v in JRN]
    lg.append(['<b>Total des journaux</b>', '', mo('397 520,00 €', True), mo('397 520,00 €', True)])
    return tab('minmax(0,1.4fr) 140px 130px 130px', ['Journal', 'Mois', 'Débit', 'Crédit'], lg, True, (2, 3))

def table_grand_livre():
    lg = [['Solde d’ouverture au 01/11/2027', '', '', '', '', mo('214 900,00 €')],
          ['05/11/2027', 'BQ01', 'Échéance de l’emprunt · capital prélèvement SEPA', mo('1 847,20 €'), '<span class="monnaie14 gris14">–</span>', mo('213 052,80 €')],
          ['<b>Totaux</b>', '', '', mo('1 847,20 €', True), '<span class="monnaie14 gris14">–</span>', mo('213 052,80 €', True)]]
    return tab('minmax(0,1fr) 64px minmax(0,2fr) 110px 90px 120px', ['Date', 'Journal', 'Libellé', 'Débit', 'Crédit', 'Solde créditeur'], lg, True, (3, 4, 5))

def table_balance():
    t = '<span class="monnaie14 gris14">–</span>'
    def l(c, n, md, mc, sd, sc):
        return ['<span class="mono13" style="font-weight:600">%s</span>' % c, n, t, t, mo(md) if md else t, mo(mc) if mc else t, mo(sd) if sd else t, mo(sc) if sc else t]
    lg = [l('601000', 'Achats de matières premières', '203 840,01 €', '2 150,00 €', '201 690,01 €', None),
          l('701000', 'Ventes de produits finis', None, '208 595,00 €', None, '208 595,00 €'),
          l('704000', 'Travaux (agencement, pose)', None, '489 785,00 €', None, '489 785,00 €'),
          ['', '<b>Totaux de la balance</b> (tous les comptes)', mo('588 736,48 €', True), mo('588 736,48 €', True), mo('3 759 694,93 €', True), mo('3 759 694,93 €', True), mo('1 260 676,05 €', True), mo('1 260 676,05 €', True)]]
    tete = ['Compte', 'Intitulé', 'Ouverture débit', 'Ouverture crédit', 'Mouvements débit', 'Mouvements crédit', 'Solde débiteur', 'Solde créditeur']
    return tab('64px minmax(0,1.4fr) repeat(6,minmax(0,1fr))', tete, lg, True, (2, 3, 4, 5, 6, 7))

def table_agee():
    t = '<span class="monnaie14 gris14">–</span>'
    def l(n, ref, a, b, c, d, tot):
        return ['<span><b style="font-weight:600">%s</b><span class="petit13">%s</span></span>' % (n, ref)] + [mo(x) if x else t for x in (a, b, c, d)] + [mo(tot)]
    lg = [l('Crèche Les Lutins', 'FAC-ATM-2027-000214 · 02/12', '4 980,00 €', None, None, None, '4 980,00 €'),
          l('Pharmacie des Halles', 'FAC-ATM-2027-000206 · 12/11', None, '3 560,00 €', None, None, '3 560,00 €'),
          l('Cabinet Dubois', 'FAC-ATM-2027-000199 · 29/10', None, '15 600,00 €', None, None, '15 600,00 €'),
          l('Menuisier associé Roux', 'FAC-ATM-2027-000188 · 14/10', None, None, '21 600,00 €', None, '21 600,00 €'),
          l('Mairie de Villeneuve', 'FAC-ATM-2027-000162 · 02/09', None, None, None, '31 200,00 €', '31 200,00 €'),
          ['<b>Total</b>', mo('4 980,00 €', True), mo('19 160,00 €', True), mo('21 600,00 €', True), mo('31 200,00 €', True), mo('76 940,00 €', True)]]
    return tab('minmax(0,1.6fr) repeat(5,minmax(0,1fr))', ['Tiers', '0 à 30 jours', '31 à 60 jours', '61 à 90 jours', 'Plus de 90 jours', 'Total'], lg, True, (1, 2, 3, 4, 5))

EDITIONS = {
 'E138': dict(nom='N16.5-fenetre-edition-centralisateur-mensuel-meme-mode', titre='Édition du centralisateur mensuel', sous='Atelier Morel · novembre 2027',
              barre=['Du 01/11/2027 au 30/11/2027', 'Journal : tous'], texte='Aperçu du centralisateur mensuel de novembre 2027 : les totaux de chaque journal par mois. Ce document est une édition : aucune écriture n’est créée ni modifiée.',
              table=table_centralisateur, largeur='min(680px,100%)', doc='Centralisateur mensuel', fichier='centralisateur-mensuel-novembre-2027.pdf', periode='Du 01/11/2027 au 30/11/2027', ligne_editions='Centralisateur mensuel'),
 'E139': dict(nom='N16.5-fenetre-edition-grand-livre-meme-modele-que-cell', titre='Édition du grand livre', sous='Atelier Morel · novembre 2027',
              barre=['Du 01/11/2027 au 30/11/2027', 'Compte : 164000 Emprunts auprès des établissements de crédit'], texte='Aperçu du grand livre de novembre 2027 : chaque compte avec son solde d’ouverture, ses lignes et ses totaux. Ce document est une édition : aucune écriture n’est créée ni modifiée.',
              table=table_grand_livre, largeur='min(760px,100%)', doc='Grand livre · 164000 Emprunts auprès des établissements de crédit', fichier='grand-livre-novembre-2027.pdf', periode='Du 01/11/2027 au 30/11/2027', ligne_editions='Grand livre'),
 'E140': dict(nom='N16.5-fenetre-edition-balance-meme-modele-que-celle-li', titre='Édition de la balance', sous='Atelier Morel · exercice 2027',
              barre=['Du 01/01/2027 au 03/12/2027', 'Comptes : 60 et 70 (achats et ventes)'], texte='Aperçu de la balance du 01/01/2027 au 03/12/2027 : ouverture, mouvements et soldes de chaque compte. Ce document est une édition : aucune écriture n’est créée ni modifiée.',
              table=table_balance, largeur='min(980px,100%)', doc='Balance générale', fichier='balance-2027.pdf', periode='Du 01/01/2027 au 03/12/2027', ligne_editions='Balance'),
 'E141': dict(nom='N16.5-fenetre-edition-balance-agee-meme-modele-que-cel', titre='Édition de la balance âgée', sous='Atelier Morel · compte 411000 Clients',
              barre=['Au 03/12/2027', 'Compte : 411000 Clients'], texte='Aperçu de la balance âgée du compte 411000 Clients au 03/12/2027 : les clients par tranches de retard. Ce document est une édition : aucune écriture n’est créée ni modifiée.',
              table=table_agee, largeur='min(860px,100%)', doc='Balance âgée · 411000 Clients', fichier='balance-agee-clients-2027.pdf', periode='Au 03/12/2027', ligne_editions='Balance âgée'),
}

def voile_edition(e):
    tpl = Page(LJ).voile_html()
    sel = lambda t: '<span class="select13"><span>%s</span>%s</span>' % (t, ICO_CHEV)
    i = tpl.index('<div class="fenetre__corps">'); j = tpl.index('<div class="fenetre__pied">')
    corps = ('<div class="fenetre__corps"><div class="barre-outils">%s</div><p class="petit13">%s</p>%s</div>' % (''.join(sel(b) for b in e['barre']), e['texte'], e['table']()))
    v = tpl[:i] + corps + tpl[j:]
    v, k = re.subn(r'(<h2 class="fenetre__titre" id="titre-fenetre">)[^<]*(</h2>)', lambda mm: mm.group(1) + e['titre'] + mm.group(2), v); assert k == 1
    v, k = re.subn(r'(<p class="fenetre__sous-titre">)[^<]*(</p>)', lambda mm: mm.group(1) + e['sous'] + mm.group(2), v); assert k == 1
    v, k = re.subn(r'style="width:min\(680px,100%\)"', 'style="width:%s"' % e['largeur'], v); assert k == 1
    return v
ICO_CHEV = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'

def bande_edition(e, ident):
    return [li(None, 'fenêtre « %s » du dossier 0427 Atelier Morel, ouverte par « PDF » sur la ligne « %s » des éditions, vue par Inès B., collaboratrice comptable : même fenêtre que celle du livre-journal, avec l’aperçu de son document, « Tableur » et « Télécharger le PDF » (comptabilite.md l. 34 ; emails-audit-fichiers.md l. 77).' % (e['titre'], e['ligne_editions']), True),
            '<b>Ajout</b> · l’édition est un document : aucune écriture n’est créée ni modifiée, et elle s’inscrit au journal des dossiers avec le nom de qui l’a faite (comptabilite.md l. 34 ; emails-audit-fichiers.md l. 77).',
            '<b>Données fixes</b> · les montants sont ceux des pages « Comptes » et « Lettrage » du dossier 0427 ; la période et le compte sont ceux de l’aperçu.']

def edition(ident):
    e = EDITIONS[ident]; nom = e['nom']
    p = Page(EDS)
    p.voile(voile_edition(e))
    finir(p, nom, e['titre'] + ' · Inès B. · PILIQI', bande_edition(e, ident), LJ)
    lien(nom, 'Fermer', 'depart'); lien(nom, 'Annuler', 'depart'); lien(nom, 'Tableur', 'affichage'); lien(nom, 'Télécharger le PDF', '16:' + nom + '-apres')

def voile_pdf(e):
    """Aperçu du fichier PDF téléchargé : la fenêtre de l'édition laisse place au document, tel que le tableur et le PDF le portent."""
    doc = ('<div style="background:#fff;color:#1b2430;border-radius:10px;padding:18px 20px;box-shadow:inset 0 0 0 1px #d6dbe3">'
           '<div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap"><b>Cabinet Exemple</b><span style="color:#4a5565">Atelier Morel · dossier 0427</span></div>'
           '<h3 style="margin:10px 0 2px;font-size:17px;color:#1b2430">%s</h3>'
           '<div style="color:#4a5565;margin-bottom:10px">%s · exercice 2027</div>' % (e['doc'], e['periode']))
    doc += '<div>%s</div>' % e['table']()
    doc += '<div style="color:#4a5565;margin-top:12px;border-top:1px solid #d6dbe3;padding-top:8px">Édité le 03/12/2027 par Inès B. · Page 1 sur 1</div></div>'
    corps = (alerte_ok_html(e) + doc)
    return corps

def alerte_ok_html(e):
    return '<div class="alerte alerte--ok" role="status">%s<div class="alerte__texte"><p>Le fichier « %s » se télécharge en pièce jointe. Voici le document qu’il contient.</p></div></div>' % (CHECK, e['fichier'])

def pdf(ident, nom, depart_page, tpl_voile):
    e = EDITIONS.get(ident) or LJ_E
    p = Page(depart_page)
    p.sans_voile() if '<div class="voile' in p.s else None
    if '.alerte--ok{' not in p.s: p.css(ALERTE_OK_CSS)
    v = tpl_voile(e)
    p.voile(v)
    return p, e

LJ_E = dict(nom='N16.5-fichier-pdf-livre-journal-novembre-telechargemen', titre="Édition du livre-journal", sous='Atelier Morel · novembre 2027', barre=['Du 01/11/2027 au 30/11/2027', 'Journal : tous'],
            texte='', table=table_centralisateur, largeur='min(680px,100%)', doc='Livre-journal · centralisateur par journal', fichier='livre-journal-novembre-2027.pdf', periode='Du 01/11/2027 au 30/11/2027', ligne_editions='Livre-journal')

def voile_fichier(e):
    tpl = Page(LJ).voile_html()
    i = tpl.index('<div class="fenetre__corps">'); j = tpl.index('<div class="fenetre__pied">')
    v = tpl[:i] + '<div class="fenetre__corps">' + voile_pdf(e) + '</div><div class="fenetre__pied"><a class="bouton bouton--principal" href="#">Fermer</a></div></section></div>'
    v, k = re.subn(r'(<h2 class="fenetre__titre" id="titre-fenetre">)[^<]*(</h2>)', lambda mm: mm.group(1) + e['fichier'] + mm.group(2), v); assert k == 1
    v, k = re.subn(r'(<p class="fenetre__sous-titre">)[^<]*(</p>)', lambda mm: mm.group(1) + 'Fichier PDF · Atelier Morel · édité le 03/12/2027' + mm.group(2), v); assert k == 1
    v, k = re.subn(r'style="width:min\(680px,100%\)"', 'style="width:min(%s,100%%)"' % ('980px' if e is EDITIONS.get('E140') else '860px'), v); assert k == 1
    return v

def bande_pdf(e):
    return [li(None, 'aperçu du fichier « %s », téléchargé en pièce jointe depuis la fenêtre « %s » du dossier 0427, vu par Inès B. : le document porte la période et la date d’édition, le nom de qui l’a faite, et aucune écriture n’est créée ni modifiée (comptabilite.md l. 34 ; emails-audit-fichiers.md l. 77). Aucune règle ne dessine le fichier lui-même : aperçu dessiné au plus simple, de la table de l’aperçu de l’édition.' % (e['fichier'], e['titre']), True),
            '<b>Ajout</b> · « Édité le 03/12/2027 par Inès B. » : l’édition s’inscrit au journal des dossiers avec le nom de qui l’a faite (emails-audit-fichiers.md l. 77).']

def pdf_page(ident, nom, depart, e, source_css):
    p = Page(depart)
    p.sans_voile() if '<div class="voile' in p.s else None
    if '.alerte--ok{' not in p.s: p.css(ALERTE_OK_CSS)
    p.voile(voile_fichier(e))
    finir(p, nom, e['fichier'] + ' · Inès B. · PILIQI', bande_pdf(e), source_css)
    lien(nom, 'Fermer', 'depart')

def pdf_apres(ident):
    e = EDITIONS[ident]
    pdf_page(ident, e['nom'] + '-apres', EDS, e, LJ)

def E294():
    pdf_page('E294', LJ_E['nom'], LJ, LJ_E, LJ)

def E294_prep():
    pass

REG = [E084, E084_apres, E295, E295_apres, E101, E101_apres, E135] + [lambda i=i: edition(i) for i in EDITIONS] + [lambda i=i: pdf_apres(i) for i in EDITIONS] + [E294]
if __name__ == '__main__':
    for f in REG:
        f(); print('ok')
    print(len(liens))
