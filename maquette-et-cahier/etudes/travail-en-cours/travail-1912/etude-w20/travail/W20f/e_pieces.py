# Pièces d'un dossier : côté cabinet (Inès B.) et côté expert-comptable déclaré (Jean P.).
import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20f')
from lib import *
D16 = 'images-module-16'
F12 = D16 + '/F16.12-affecter-mettre-en-attente.html'
MCT = 'comptabilite.md'
SVG = r'<svg(?:(?!</svg>).)*</svg>'

def compteurs_cab(m, a, c, t=None):
    for lib, old, new in (('À traiter', 4, a), ('Classées', 6, c)):
        o = '%s<span class="filtre__nombre">%d</span>' % (lib, old)
        assert m.count(o) == 1, o
        m = m.replace(o, '%s<span class="filtre__nombre">%d</span>' % (lib, new))
    return m

def piece_traitee_cab(p, texte):
    """Page « Pièces » du dossier 0655 (Inès B.) une fois la pièce Lambert Avocats traitée : elle quitte « À traiter »."""
    m = p.main_html()
    m = compteurs_cab(m, 3, 7)
    n = len(re.findall(r'<li class="piece16 on">.*?</li>', m, re.S))
    assert n == 1
    m = re.sub(r'<li class="piece16 on">.*?</li>', '', m, count=1, flags=re.S)
    m, k = re.subn(r'<section class="carte"><div class="carte__tete"><h2 class="carte__titre">' + SVG + r'Pièce sélectionnée</h2>.*</section>(</div></div></div>)$',
                   r'\1', m, flags=re.S)
    assert k == 1
    a = alerte_ok(p, texte)
    m, k = re.subn(r'(<section class="carte"><div class="carte__tete"><h2 class="carte__titre">' + SVG + r'Pièces du mois)', lambda mm: a + mm.group(1), m, count=1, flags=re.S)
    assert k == 1
    m = m.replace('Pièces à traiter</h2>', 'Pièces à traiter</h2>', 1)
    p.main(m)
    return m

def piece_traitee_soc(p, texte):
    """Page « Pièces » de l'expert-comptable déclaré (Troc Multimédia) une fois la pièce Lambert Avocats traitée."""
    p.sans_voile() if '<div class="voile' in p.s else None
    m = p.main_html()
    for old, new in (('À traiter · 4', 'À traiter · 3'), ('Classées · 6', 'Classées · 7')):
        assert m.count(old) == 1, old
        m = m.replace(old, new)
    m, k = re.subn(r'<tr><td class="" data-l="Pièce"><b>Lambert Avocats FA-2027-088</b>.*?</tr>', '', m, count=1, flags=re.S)
    assert k == 1
    m, k = re.subn(r'<section class="card"><div class="ch"><h3>Pièce sélectionnée</h3></div>.*</section>(</div></div>)$', r'\1', m, flags=re.S)
    assert k == 1
    a = alerte_ok(p, texte)
    m, k = re.subn(r'(<section class="card"><div class="ch"><h3>Pièces du mois)', lambda mm: a + mm.group(1), m, count=1)
    assert k == 1
    p.main(m)

def finir(p, nom, titre, bande, source_css=F12):
    p.titre(titre)
    p.nettoie()
    r = completer_css(p, source_css)
    assert r == [], (nom, r)
    p.bande(bande)
    p.ecrire(D16, nom)

# ---------- côté cabinet : Inès B., dossier 0655 Troc Multimédia, « Tenue dans PILIQI »
DEP_DANS = D16 + '/R16.3-pieces-tenue-dans-piliqi.html'
JT = 'Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne joint jamais deux fois la même pièce.'
SOUS = 'Lambert Avocats · FA-2027-088 · ' + fr('1 200,00 €')
ICO_LIEN = 'M13.19 8.688a4.5 4.5 0 0 1 1.242 7.244l-4.5 4.5a4.5 4.5 0 0 1-6.364-6.364l1.757-1.757m13.35-.622 1.757-1.757a4.5 4.5 0 0 0-6.364-6.364l-4.5 4.5a4.5 4.5 0 0 0 1.242 7.244'

def _table(entetes, lignes, num=None):
    th = ''.join('<th%s>%s</th>' % (' class="num"' if i == num else '', e) for i, e in enumerate(entetes))
    return '<div class="apercu apercu--defile apercu--let"><table class="apercu__table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, ''.join(lignes))

def _radio(nom, libelle, coche=False):
    return '<input type="radio" name="%s"%s aria-label="%s"/>' % (nom, ' checked' if coche else '', libelle)

def fenetre_ecriture():
    pastille = '<span class="pastille pastille--attention"><span class="pastille__point"></span>Pièce à indiquer</span>'
    lg = [
        '<tr><td>%s</td><td>29/11/2027</td><td>CH</td><td>Honoraires juridiques : contrat de dépôt-vente</td><td class="num">%s</td><td>%s</td></tr>' % (_radio('ecriture', 'Écriture du 29/11/2027 · Honoraires juridiques : contrat de dépôt-vente', True), fr('1 200,00 €'), pastille),
        '<tr><td>%s</td><td>26/11/2027</td><td>OD</td><td>Régularisation du loyer de novembre</td><td class="num">%s</td><td>%s</td></tr>' % (_radio('ecriture', 'Écriture du 26/11/2027 · Régularisation du loyer de novembre'), fr('950,00 €'), pastille),
    ]
    corps = ('<p class="phrase-grise">Écritures enregistrées au brouillard sans pièce, marquées Pièce à indiquer : choisissez celle que cette facture justifie.</p>'
             + _table(['', 'Date', 'Journal', 'Libellé', 'Montant', 'État'], lg, 4)
             + '<p class="phrase-grise">Jointe, la facture devient la pièce de l’écriture : sa référence, FA-2027-088, et sa date, le 29/11/2027, passent dans l’écriture, qui peut alors se valider.</p>'
             + '<p class="phrase-grise">%s</p>' % JT)
    return fenetre('Joindre à une écriture', SOUS, corps, pied('Joindre la pièce', icone=True), ICO_LIEN)

def fenetre_operation():
    cpt = 'Compte courant · •••• 7305'
    def ligne(d, l, mt, coche=False):
        return '<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td class="num">%s</td></tr>' % (_radio('operation', 'Opération du %s · %s' % (d, l), coche), d, cpt, l, fr(mt))
    lg = ['<tr><td colspan="5"><b>Du même montant</b></td></tr>', ligne('01/12/2027', 'PRLV SEPA LAMBERT AVOCATS', '− 1 200,00 €', True),
          '<tr><td colspan="5"><b>De novembre 2027</b></td></tr>', ligne('26/11/2027', 'CB FOURNITURES BUREAU NANTES', '− 86,40 €'), ligne('18/11/2027', 'VIR SEPA LOYER NOVEMBRE', '− 950,00 €')]
    corps = ('<p class="phrase-grise">Opérations sans pièce des comptes que vous voyez : celles de %s d’abord, puis celles de novembre 2027.</p>' % fr('1 200,00 €')
             + _table(['', 'Date', 'Compte', 'Libellé', 'Montant'], lg, 4)
             + '<p class="phrase-grise">Le choix joint la facture à l’opération et à l’écriture de son affectation, sans rien créer d’autre.</p>'
             + '<p class="phrase-grise">%s</p>' % JT)
    return fenetre('Joindre à une opération bancaire', SOUS, corps, pied('Joindre la pièce'), ICO_LIEN)

MOTIF = 'Facture reçue en double : la même facture est déjà comptabilisée le 29/11/2027.'
def fenetre_classer():
    corps = ('<div class="champ"><label class="champ__libelle" for="motif">Motif *</label><textarea class="champ__saisie" id="motif" name="motif" rows="3">%s</textarea>'
             '<p class="champ__aide">Obligatoire pour classer une pièce sans écriture.</p></div>'
             '<p class="phrase-grise">Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne classe jamais deux fois la même pièce.</p>') % MOTIF
    return fenetre('Classer sans écriture', SOUS, corps, pied('Classer sans écriture'), 'M3.75 9.776c.112-.017.227-.026.344-.026h15.812c.117 0 .232.009.344.026m-16.5 0a2.25 2.25 0 0 0-1.883 2.542l.857 6a2.25 2.25 0 0 0 2.227 1.932H19.05a2.25 2.25 0 0 0 2.227-1.932l.857-6a2.25 2.25 0 0 0-1.883-2.542m-16.5 0V6A2.25 2.25 0 0 1 6 3.75h3.879a1.5 1.5 0 0 1 1.06.44l2.122 2.12a1.5 1.5 0 0 0 1.06.44H18A2.25 2.25 0 0 1 20.25 9v.776')

BANDE_FEN = {
 'ecriture': ('fenêtre « Joindre à une écriture », ouverte depuis la pièce Lambert Avocats FA-2027-088 du dossier 0655 Troc Multimédia, vue par Inès B., collaboratrice comptable : la pièce devient celle d’une écriture enregistrée au brouillard sans pièce ; sa référence et sa date passent dans l’écriture, qui peut alors se valider (%s l. 23 ; %s l. 29 ; %s l. 30).' % (MCT, MCT, MCT)),
 'operation': ('fenêtre « Joindre à une opération bancaire », ouverte depuis la pièce Lambert Avocats FA-2027-088 du dossier 0655 Troc Multimédia, vue par Inès B. : PILIQI propose les opérations sans pièce des comptes de banque que la personne voit, celles du montant de la pièce d’abord, puis celles de son mois (comptabilite-cloture-banque-et-tresorerie.md l. 36 ; %s l. 23).' % MCT),
 'classer': ('fenêtre « Classer sans écriture », ouverte depuis la pièce Lambert Avocats FA-2027-088 du dossier 0655 Troc Multimédia, vue par Inès B. : une pièce se classe avec un motif écrit, obligatoire (%s l. 23).' % MCT),
}
def bande_cote_cabinet(cle, plus):
    return [li(None, BANDE_FEN[cle], True),
            '<b>Ajout</b> · le geste est celui de la collaboratrice comptable, qui traite les pièces du dossier (equipe-du-cabinet.md l. 45).',
            plus,
            '<b>Données fixes</b> · la facture de Lambert Avocats de la pièce sélectionnée ; les écritures, le compte, les opérations et le motif sont ceux de la fenêtre dessinée côté société (N16.1), reprise telle quelle.']

def E287():
    nom = 'N16.3-choix-ecriture-laquelle-joindre-piece-cote-cabin'
    p = Page(DEP_DANS); p.voile(fenetre_ecriture())
    finir(p, nom, 'Joindre à une écriture · Inès B. · PILIQI', bande_cote_cabinet('ecriture', '<b>Ajout</b> · la pièce jointe à une écriture porte son jeton et s’inscrit au journal d’audit du cabinet (demandes-repetees.md l. 20).'))
    lien(nom, 'Fermer', 'depart'); lien(nom, 'Annuler', 'depart'); lien(nom, 'Joindre la pièce', '16:' + nom + '-apres')

def E287_apres():
    nom = 'N16.3-choix-ecriture-laquelle-joindre-piece-cote-cabin-apres'
    p = Page(DEP_DANS)
    piece_traitee_cab(p, 'Pièce jointe : la facture FA-2027-088 de Lambert Avocats est la pièce de l’écriture du 29/11/2027 · Honoraires juridiques (CH, %s) ; l’écriture peut se valider.' % fr('1 200,00 €'))
    finir(p, nom, 'Pièces après la jointure à une écriture · Inès B. · PILIQI', [
        li(None, 'pièces du dossier 0655 Troc Multimédia, vues par Inès B., une fois la pièce Lambert Avocats jointe à l’écriture du 29/11/2027 : la pièce quitte « À traiter » (4 devient 3) et rejoint « Classées » (6 devient 7) ; l’écriture a sa pièce et peut se valider (%s l. 23 ; %s l. 30).' % (MCT, MCT), True),
        '<b>Ajout</b> · bandeau de réussite : la référence FA-2027-088 et la date du 29/11/2027 passent dans l’écriture (%s l. 30).' % MCT,
        '<b>Retiré</b> · « Pièce sélectionnée » et sa proposition d’écriture : la pièce n’est plus à traiter.'])

def E288():
    nom = 'N16.3-choix-operation-bancaire-laquelle-joindre-piece'
    p = Page(DEP_DANS); p.voile(fenetre_operation())
    finir(p, nom, 'Joindre à une opération bancaire · Inès B. · PILIQI', bande_cote_cabinet('operation', '<b>Ajout</b> · le choix joint la pièce à l’opération et à l’écriture de son affectation, sans rien créer d’autre ; le geste porte son jeton et s’inscrit au journal d’audit du cabinet (comptabilite-cloture-banque-et-tresorerie.md l. 36 ; demandes-repetees.md l. 20).'))
    lien(nom, 'Fermer', 'depart'); lien(nom, 'Annuler', 'depart'); lien(nom, 'Joindre la pièce', '16:' + nom + '-apres')

def E288_apres():
    nom = 'N16.3-choix-operation-bancaire-laquelle-joindre-piece-apres'
    p = Page(DEP_DANS)
    piece_traitee_cab(p, 'Pièce jointe : la facture FA-2027-088 de Lambert Avocats est la pièce de l’opération du 01/12/2027 · PRLV SEPA LAMBERT AVOCATS (%s) et de l’écriture de son affectation.' % fr('− 1 200,00 €'))
    finir(p, nom, 'Pièces après la jointure à une opération · Inès B. · PILIQI', [
        li(None, 'pièces du dossier 0655 Troc Multimédia, vues par Inès B., une fois la pièce Lambert Avocats jointe à l’opération bancaire du 01/12/2027 : elle quitte « À traiter » (4 devient 3) et rejoint « Classées » (6 devient 7) (comptabilite-cloture-banque-et-tresorerie.md l. 36 ; %s l. 23).' % MCT, True),
        '<b>Ajout</b> · bandeau de réussite : la pièce est jointe à l’opération et à l’écriture de son affectation, sans rien créer d’autre (comptabilite-cloture-banque-et-tresorerie.md l. 36).',
        '<b>Retiré</b> · « Pièce sélectionnée » et sa proposition d’écriture : la pièce n’est plus à traiter.'])

def E289():
    nom = 'N16.3-piece-classee-sans-ecriture-motif-demande-cote-c'
    p = Page(DEP_DANS); p.voile(fenetre_classer())
    finir(p, nom, 'Classer sans écriture · Inès B. · PILIQI', bande_cote_cabinet('classer', '<b>Ajout</b> · le classement d’une pièce porte son jeton et s’inscrit au journal d’audit du cabinet (demandes-repetees.md l. 20).'))
    lien(nom, 'Fermer', 'depart'); lien(nom, 'Annuler', 'depart'); lien(nom, 'Classer sans écriture', '16:' + nom + '-apres')

def E289_apres():
    nom = 'N16.3-piece-classee-sans-ecriture-motif-demande-cote-c-apres'
    p = Page(DEP_DANS)
    piece_traitee_cab(p, 'Pièce classée sans écriture : la facture FA-2027-088 de Lambert Avocats ne donne aucune écriture. Motif enregistré : %s' % MOTIF)
    finir(p, nom, 'Pièces après le classement sans écriture · Inès B. · PILIQI', [
        li(None, 'pièces du dossier 0655 Troc Multimédia, vues par Inès B., une fois la pièce Lambert Avocats classée sans écriture : elle quitte « À traiter » (4 devient 3) et rejoint « Classées » (6 devient 7) ; le motif écrit est enregistré (%s l. 23).' % MCT, True),
        '<b>Ajout</b> · bandeau de réussite avec le motif enregistré, obligatoire pour classer une pièce sans écriture (%s l. 23).' % MCT,
        '<b>Retiré</b> · « Pièce sélectionnée » et sa proposition d’écriture : la pièce n’est plus à traiter.'])

def E100():
    nom = 'N16.3-frais-importes-charge-depuis-piece-cote-cabinet'
    p = Page(DEP_DANS)
    piece_traitee_cab(p, 'Frais importés en charge : la charge « Honoraires » de %s, facture FA-2027-088 de Lambert Avocats jointe comme pièce, attend sa validation dans « Charges » ; le mois de TVA proposé est celui de la pièce.' % fr('1 200,00 €'))
    finir(p, nom, 'Frais importés en charge · Inès B. · PILIQI', [
        li(None, 'pièces du dossier 0655 Troc Multimédia, vues par Inès B., une fois « Importer en charge » fait sur la facture Lambert Avocats FA-2027-088 : une charge « à valider » naît dans « Charges » avec ses lignes, la TVA déductible proposée et la facture jointe comme pièce ; la facture quitte « À traiter » (4 devient 3) et rejoint « Classées » (6 devient 7) (facture-electronique.md l. 45).', True),
        '<b>Ajout</b> · le geste porte son jeton et s’inscrit au journal d’audit du cabinet ; le comptable confirme ou corrige la charge comme toute charge (facture-electronique.md l. 45 ; demandes-repetees.md l. 20).',
        '<b>Données fixes</b> · le type « Honoraires » est celui que la personne a choisi dans la fenêtre du type de charge, que la règle prévoit sans que le lot la dessine ; aucun type n’est jamais proposé sans règle (facture-electronique.md l. 45).'])

def E136():
    nom = 'N16.3-liste-apres-validation-lot-propositions-pretes'
    p = Page(D16 + '/R16.3-pieces-tenue-par-mon-cabinet.html')
    m = p.main_html()
    m, k = re.subn(r'<div class="pret16">.*?</div>', alerte_ok(p, '12 propositions validées : les 12 écritures du journal des ventes de novembre 2027 sont enregistrées d’un seul geste, chacune avec sa pièce ; le lot porte un jeton unique, lié à son contenu.'), m, count=1, flags=re.S)
    assert k == 1
    p.main(m)
    finir(p, nom, 'Liste après la validation du lot · Inès B. · PILIQI', [
        li(None, 'pièces du dossier 0427 Atelier Morel, vues par Inès B., une fois « Valider les 12 propositions prêtes » faite : la barre des 12 propositions du journal des ventes de novembre 2027 laisse place au bandeau de réussite ; les 7 pièces à traiter ne changent pas (production-comptable-du-cabinet.md l. 24).', True),
        '<b>Ajout</b> · la validation d’un lot porte son jeton unique, lié à son contenu, et s’inscrit au journal d’audit du cabinet (demandes-repetees.md l. 20 ; production-comptable-du-cabinet.md l. 24).'])

def E170():
    nom = 'N16.3-piece-rejetee-avec-son-motif-onglet-rejetees'
    p = Page(D16 + '/R16.3-pieces-tenue-par-mon-cabinet.html')
    m = p.main_html()
    rep = (('<button class="filtre filtre--actif">À traiter<span class="filtre__nombre">7</span>', '<button class="filtre">À traiter<span class="filtre__nombre">6</span>'),
           ('<button class="filtre">Rejetées<span class="filtre__nombre">0</span>', '<button class="filtre filtre--actif">Rejetées<span class="filtre__nombre">1</span>'))
    for a, b in rep:
        assert m.count(a) == 1, a
        m = m.replace(a, b)
    # liste : seule la pièce rejetée
    m, k = re.subn(r'(<ul class="pieces16">)(<li class="piece16 on">.*?</li>)(.*?)(</ul>)',
                   lambda mm: mm.group(1) + mm.group(2).replace('<span class="piece16__puces"><span class="pastille pastille--neutre"><span class="pastille__point"></span>Avoir</span></span>',
                                                            '<span class="piece16__puces"><span class="pastille pastille--neutre"><span class="pastille__point"></span>Avoir</span><span class="pastille pastille--attention"><span class="pastille__point"></span>Rejetée</span></span>') + mm.group(4),
                   m, count=1, flags=re.S)
    assert k == 1 and 'Rejetée</span>' in m
    # carte « Pièce sélectionnée » : l'écriture proposée et les gestes laissent place au motif du rejet
    i = m.index('<h3 class="carte__titre" style="font-size:15px">Écriture proposée')
    j = m.index('</section></div></div></div>', i)
    motif = ('<h3 class="carte__titre" style="font-size:15px">Rejetée</h3><div class="apercu16"><div class="apercu16__ligne"><span>Rejetée par</span><span>Inès B. · 03/12/2027</span></div>'
             '<div class="apercu16__ligne"><span>Motif</span><span>Avoir non reconnu : le fournisseur doit confirmer le défaut de séchage avant toute écriture.</span></div></div>'
             '<p class="petit13">Aucune écriture n’est proposée pour une pièce rejetée.</p>')
    m = m[:i] + motif + m[j:]
    p.main(m)
    finir(p, nom, 'Pièce rejetée · Inès B. · PILIQI', [
        li(None, 'pièces du dossier 0427 Atelier Morel, vues par Inès B., une fois la pièce « Scierie Durand AV-27-0091 » rejetée : l’onglet « Rejetées » s’allume avec 1 pièce, « À traiter » passe de 7 à 6, la pièce porte la pastille « Rejetée » et son motif. Aucune règle n’écrit ce qu’affiche un rejet : écran dessiné au plus simple (production-comptable-du-cabinet.md l. 24).', True),
        '<b>Ajout</b> · « Rejetée par Inès B. · 03/12/2027 » et « Motif » : l’auteur du rejet et sa date ; le motif de la pièce est inventé pour l’image (equipe-du-cabinet.md l. 45).',
        '<b>Retiré</b> · l’écriture proposée et les gestes « Valider l’écriture », « Rejeter », « Poser une question » et « Rapprocher aussi l’opération bancaire » : une pièce rejetée n’a plus d’écriture à valider.'])

# ---------- côté expert-comptable déclaré : Jean P., Troc Multimédia
def apres_jp(depart, nom, titre, texte, resume):
    p = Page(D16 + '/' + depart + '.html')
    p.sans_voile()
    piece_traitee_soc(p, texte)
    finir(p, nom, titre, [
        li(None, resume, True),
        '<b>Ajout</b> · bandeau de réussite ; la pièce quitte « À traiter » (4 devient 3) et rejoint « Classées » (6 devient 7) ; le geste s’inscrit au journal d’audit de la société (demandes-repetees.md l. 20).',
        '<b>Retiré</b> · « Pièce sélectionnée » et sa proposition d’écriture : la pièce n’est plus à traiter.'])
    lien(nom, 'Pièces', '16:' + nom)

def E290():
    apres_jp('N16.1-joindre-a-une-ecriture', 'N16.1-pieces-expert-comptable-declare-apres-jointure-p', 'Pièces après la jointure à une écriture · Jean P. · PILIQI',
             'Pièce jointe : la facture FA-2027-088 de Lambert Avocats est la pièce de l’écriture du 29/11/2027 · Honoraires juridiques (CH, %s) ; l’écriture peut se valider.' % fr('1 200,00 €'),
             'pièces de l’espace de la société Troc Multimédia, vues par Jean P., expert-comptable déclaré, une fois la pièce Lambert Avocats jointe à l’écriture du 29/11/2027 : sa référence FA-2027-088 et sa date passent dans l’écriture, qui peut se valider (%s l. 23 ; %s l. 30).' % (MCT, MCT))
def E291():
    apres_jp('N16.1-joindre-a-une-operation-bancaire', 'N16.1-pieces-expert-comptable-declare-apres-jointure-p-2', 'Pièces après la jointure à une opération · Jean P. · PILIQI',
             'Pièce jointe : la facture FA-2027-088 de Lambert Avocats est la pièce de l’opération du 01/12/2027 · PRLV SEPA LAMBERT AVOCATS (%s) et de l’écriture de son affectation.' % fr('− 1 200,00 €'),
             'pièces de l’espace de la société Troc Multimédia, vues par Jean P., expert-comptable déclaré, une fois la pièce Lambert Avocats jointe à l’opération bancaire du 01/12/2027 : elle est jointe à l’opération et à l’écriture de son affectation, sans rien créer d’autre (comptabilite-cloture-banque-et-tresorerie.md l. 36 ; %s l. 23).' % MCT)
def E292():
    apres_jp('N16.1-classer-sans-ecriture', 'N16.1-pieces-expert-comptable-declare-apres-classement', 'Pièces après le classement sans écriture · Jean P. · PILIQI',
             'Pièce classée sans écriture : la facture FA-2027-088 de Lambert Avocats ne donne aucune écriture. Motif enregistré : %s' % MOTIF,
             'pièces de l’espace de la société Troc Multimédia, vues par Jean P., expert-comptable déclaré, une fois la pièce Lambert Avocats classée sans écriture : le motif écrit est enregistré (%s l. 23).' % MCT)

def E137():
    nom = 'N16.1-fichier-depot-societe-telecharge-piece-jointe-ju'
    p = Page(D16 + '/N16.1-justificatifs-expert-comptable-declare.html')
    m = p.main_html()
    a = alerte_ok(p, 'Le fichier se télécharge en pièce jointe, dans votre navigateur : PILIQI ne l’affiche jamais dans une page.')
    m, k = re.subn(r'(<section class="card"><div class="ch"><h3>Dépôts de novembre 2027)', lambda mm: a + mm.group(1), m, count=1)
    assert k == 1, 'Dépôts'
    p.main(m)
    finir(p, nom, 'Fichier téléchargé · Jean P. · PILIQI', [
        li(None, 'justificatifs de Troc Multimédia, vus par Jean P., expert-comptable déclaré, une fois « Télécharger » cliqué sur un dépôt : le fichier part en pièce jointe, jamais affiché dans une page de PILIQI ; aucune règle n’écrit d’autre état, écran dessiné au plus simple (emails-audit-fichiers.md l. 104 ; cabinet-hors-des-etablissements.md l. 38).', True),
        '<b>Ajout</b> · bandeau de réussite : la liste, ses états « Nouveau » et « Utilisé » et ses gestes ne changent pas (emails-audit-fichiers.md l. 104).'])

REG = [E287, E287_apres, E288, E288_apres, E289, E289_apres, E100, E136, E170, E290, E291, E292, E137]
if __name__ == '__main__':
    for f in REG:
        f(); print('ok', f.__name__)
    print(len(liens))
