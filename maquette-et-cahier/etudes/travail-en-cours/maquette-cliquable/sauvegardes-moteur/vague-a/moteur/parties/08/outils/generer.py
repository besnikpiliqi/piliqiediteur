"""Génère parties/08/decisions.json à partir de inventaire.json (partie 08).

Chaque élément « à décider » reçoit une décision par `resoudre()` ; les éléments d'une même clé qui reçoivent
exactement la même décision deviennent une règle (`regles`), les autres des entrées par élément (`elements`).
Lancer : python3 -I outils/generer.py   (depuis parties/08/)
"""
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
PART = os.path.dirname(ICI)
inv = json.load(open(os.path.join(PART, 'inventaire.json'), encoding='utf8'))
glob = json.load(open(os.path.join(PART, '..', '_global.json'), encoding='utf8'))
PAGES = {p['page']: p for p in inv['pages']}


def est(page):
    c = PAGES[page]['compte']
    for k, v in (('Lorient', 'LO'), ('Vannes', 'VG'), ('Rennes', 'RR'), ('Lyon', 'LY'), ('SAS Mobile Express', 'SH')):
        if k in c:
            return v
    return '?'


# ---------------------------------------------------------------- menu
# entrée de menu (libellé en minuscules) -> page par établissement ; l'établissement sans page propre prend la page du voisin
MENU = {
    'tableau de bord': {'VG': 'E8.10-tableau-de-bord-hebergement', 'RR': 'E8.10-tableau-de-bord-chantiers',
                        'LO': 'E8.10-tableau-de-bord-location', 'LY': 'E8.10-tableau-de-bord-hebergement'},
    'caisse': {'VG': 'E8.1-caisse-hebergement-nuitee', 'LO': 'E8.1-caisse-location-depots',
               'LY': 'E8.1-caisse-restauration-sur-place', 'RR': 'E8.1-caisse-restauration-sur-place'},
    'devis': {'RR': 'E8.2-devis-chantier', 'VG': 'E8.2-devis-chantier', 'LO': 'E8.2-devis-chantier', 'LY': 'E8.2-devis-chantier'},
    'factures': {'VG': 'E8.3-facture-sejour', 'RR': 'E8.3-facture-chantier-situation', 'LY': 'E8.3-facture-restauration',
                 'LO': 'E8.3-facture-restauration'},
    'services': {'VG': 'E8.6-service-nuitee', 'RR': 'E8.6-service-travaux-decennale',
                 'LO': 'E8.6-service-location-moyen-de-transport', 'LY': 'E8.6-service-nuitee'},
    'clôtures de caisse': {'VG': 'E8.9-clotures-hebergement', 'LO': 'E8.9-clotures-location', 'LY': 'E8.9-clotures-restauration',
                           'RR': 'E8.9-clotures-hebergement'},
    'télécharger les documents': {'VG': 'E8.11-telecharger-hebergement', 'RR': 'E8.11-telecharger-chantiers',
                                  'LO': 'E8.11-telecharger-location', 'LY': 'E8.11-telecharger-hebergement'},
    'taxe de séjour': {'*': 'N8.1-taxe-de-sejour-hebergements'},
    'séjours en cours': {'*': 'N8.11-sejours-en-cours'},
    'chantiers': {'*': 'N8.3-chantiers'},
    'retenues à encaisser': {'*': 'N8.6-retenues-a-encaisser'},
    'attestations d’assurance': {'*': 'N8.10-attestation-de-l-etablissement'},
    'contrats de location': {'*': 'N8.7-contrats-de-location'},
    'identité': {'*': 'E8.7-identite-attestations'},
    'établissements': {'*': 'E8.8-creation-limites-connues'},
}
MARQUE = {'VG': 'VG Vannes', 'RR': 'RR Rennes', 'LO': 'LO Lorient', 'LY': 'LY Lyon'}


def menu(page, e):
    lib = re.sub(r'\s+', ' ', e['libelle']).strip().lower()
    if lib.startswith(('vg vannes', 'rr rennes', 'lo lorient', 'ly lyon')):
        lib = 'tableau de bord'
    m = MENU.get(lib)
    if not m:
        return None
    x = est(page)
    cible = m.get(x) or m.get('*')
    if not cible:
        return None
    propre = est(cible) == x or m.get('*') is not None
    raison = ('entrée « %s » : la page de l’établissement (même compte), %s' % (e['libelle'][:40], cible)
              if propre else
              'entrée « %s » : aucune page de cet établissement ne la montre ; la page de l’établissement voisin du même compte (%s) est la plus proche' % (e['libelle'][:40], cible))
    return ('page', {'cible': cible}, raison)


# ---------------------------------------------------------------- fermer / annuler d'une fenêtre : la page sous la fenêtre
FOND = {}
for n in ('N8.9-recevoir-un-depot', 'N8.9-recevoir-un-depot-au-dela-du-prix', 'N8.9-recevoir-un-depot-caisse-fermee'):
    FOND[n] = 'N8.8-contrat-de-location'
for n in ('N8.9-rendre-le-depot', 'N8.9-rendre-le-depot-au-dela-du-reste', 'N8.9-garder-une-part-facture-due', 'N8.9-garder-une-part-dommage',
          'N8.9-garder-une-part-au-dela-du-reste', 'C8.1-garder-une-part-remise-en-etat', 'C8.1-garder-une-part-perte-ou-destruction'):
    FOND[n] = 'N8.8-contrat-de-location-depot-a-rendre'
FOND['N8.9-rendre-le-depot-lecture-seule'] = 'N8.8-contrat-de-location-lecture-seule'
for n in ('N8.1-taxe-de-sejour-ajouter-un-hebergement', 'N8.1-taxe-de-sejour-ajouter-un-meuble-sans-numero', 'C8.7-hebergements-prestations'):
    FOND[n] = 'N8.1-taxe-de-sejour-hebergements'
for n in ('N8.1-taxe-de-sejour-ajouter-un-tarif-au-dessus-du-plafond', 'N8.1-taxe-de-sejour-ajouter-un-tarif-sous-le-plancher',
          'N8.1-taxe-de-sejour-ajouter-un-tarif-refuse', 'N8.1-taxe-de-sejour-ajouter-un-taux-refuse',
          'N8.1-taxe-de-sejour-proposer-les-tarifs-du-catalogue'):
    FOND[n] = 'N8.1-taxe-de-sejour-tarifs'
for n in ('N8.1-taxe-de-sejour-noter-le-reversement', 'N8.1-taxe-de-sejour-noter-le-reversement-en-retard'):
    FOND[n] = 'N8.1-taxe-de-sejour-etat-etabli'
for n, p in PAGES.items():
    if n.startswith(('N8.2-sejour', 'C8.7-sejour')):
        FOND[n] = 'E8.1-caisse-hebergement-nuitee'
FOND['E8.1-caisse-hebergement-mettre-sur-la-chambre'] = 'E8.1-caisse-hebergement-nuitee'
for n in ('N8.4-chantier-ajouter-un-avenant', 'N8.4-chantier-noter-la-reception', 'N8.4-chantier-noter-la-reception-avec-reserves'):
    FOND[n] = 'N8.4-chantier'
for n in ('N8.4-chantier-noter-une-opposition', 'N8.4-chantier-noter-une-opposition-apres-l-echeance'):
    FOND[n] = 'N8.4-chantier-retenue-echue'
for n in ('N8.6-encaisser-la-retenue', 'N8.6-encaisser-la-retenue-consignataire'):
    FOND[n] = 'N8.6-retenues-a-encaisser'
for n in ('N8.10-deposer-une-attestation', 'N8.10-deposer-une-attestation-fichier-refuse', 'N8.10-etablissements-couverts'):
    FOND[n] = 'N8.10-attestations-d-assurance'
FOND['N8.11-ouvrir-un-sejour'] = 'N8.11-sejours-en-cours'
for n in ('N8.11-ajouter-a-la-note', 'N8.11-annuler-une-ligne', 'N8.11-annuler-une-ligne-sans-motif', 'N8.11-facturer-le-sejour',
          'N8.11-facturer-le-sejour-en-facture'):
    FOND[n] = 'N8.11-sejour-en-cours'
for n in ('N8.12-tables', 'N8.12-tables-aucune', 'N8.12-table-modifiee'):
    FOND[n] = 'E8.1-caisse-restauration-tables'
for n in ('N8.12-nouvelle-table', 'N8.12-nouvelle-table-numero-deja-ouvert', 'N8.12-addition-provisoire'):
    FOND[n] = 'N8.12-tables'


def fermer(page, e):
    f = FOND.get(page)
    if not f:
        return None
    return ('page', {'cible': f, 'au_plus_proche': True},
            '« %s » : la page sous la fenêtre (état fermé le plus proche : %s)' % (e['libelle'], f))


# ---------------------------------------------------------------- aides
def H(cible, raison):
    return ('hors', {'cible_hors': cible}, raison)


def P(cible, raison, plus_proche=False):
    d = {'cible': cible}
    if plus_proche:
        d['au_plus_proche'] = True
    return ('page', d, raison)


def D(ecran, raison):
    return ('a_dessiner', {'ecran': ecran}, raison)


def A(raison):
    return ('affichage', {}, raison)


PROUTE = lambda e: json.loads(e['data_r']) if e.get('data_r') else {}

F_LIST = '06:E6.2-factures-nature-et-recherche'
DEVIS_LIST = '07:E7.1-devis-colonne-envoi'
PROD_LIST = '05:E5.1-liste-produits'
SERV_LIST = '04:E4.5-services-exporter-importer-et-categories'
ACHAT_LIST = '05:E5.4-liste-achats'
ACHAT_NEW = '04:E4.11-nouvelle-facture-d-achat-fournisseur'

CAISSE = MENU['caisse']
FACT = MENU['factures']


def fiche_facture(x):
    return {'RR': 'E8.4-fiche-facture-chantier', 'VG': 'E8.4-fiche-facture-sejour'}.get(x, 'E8.4-fiche-facture-sejour')


# ---------------------------------------------------------------- résolution
def resoudre(page, e):
    z, lib, da = e['zone'], re.sub(r'\s+', ' ', e['libelle']).strip(), e.get('data_a')
    cle = e['cle']
    low = lib.lower()
    x = est(page)
    r = PROUTE(e)
    t = r.get('t')
    ls = page.endswith('lecture-seule')

    if z == 'menu':
        return menu(page, e)

    # ----- fenêtres
    if z == 'fenetre':
        if low in ('fermer', 'annuler'):
            return fermer(page, e)
        if low == 'valider le séjour':
            return P('E8.1-caisse-hebergement-nuitee', 'valider le séjour : la caisse montre la nuitée et la ligne « Taxe de séjour » ajoutées', True)
        if low == 'mettre sur la chambre':
            return P('N8.11-sejour-en-cours', 'mettre sur la chambre : le total s’ajoute à la note du séjour (fiche du séjour en cours)', True)
        if low == 'ajouter' and page.startswith(('N8.1-', 'C8.7')):
            return P('N8.1-taxe-de-sejour-hebergements', 'ajouter l’hébergement : la liste des hébergements de la taxe de séjour', True)
        if low == 'ajouter le tarif':
            return P('N8.1-taxe-de-sejour-tarif-hors-bareme-confirme', 'ajouter le tarif hors barème après confirmation : l’état « tarif hors barème, confirmé »')
        if low == 'confirmer':
            return P('N8.1-taxe-de-sejour-tarifs', 'tarifs du catalogue confirmés : la page des tarifs', True)
        if low == 'noter le reversement':
            return P('N8.1-taxe-de-sejour-etats-et-reversements', 'reversement noté : la liste des états et reversements', True)
        if low == 'noter la réception':
            return P('N8.4-chantier-receptionne', 'réception notée : la fiche du chantier réceptionné')
        if low == 'noter l’opposition':
            return P('N8.4-chantier-sous-opposition', 'opposition notée : la fiche du chantier sous opposition')
        if low == 'créer le devis d’avenant':
            return P('E8.2-devis-avenant', 'créer le devis d’avenant : le formulaire « Créer un devis » de l’avenant')
        if low == 'enregistrer l’encaissement':
            return P('N8.6-retenues-a-encaisser', 'retenue encaissée : la liste des retenues', True)
        if low in ('recevoir',):
            return P('N8.8-contrat-de-location', 'dépôt reçu : la fiche du contrat avec son dépôt', True)
        if low == 'rendre':
            return P('N8.8-contrat-de-location', 'dépôt rendu : la fiche du contrat', True)
        if low == 'garder':
            return P('N8.8-contrat-de-location-depot-a-rendre', 'part du dépôt gardée : la fiche du contrat, le reste à rendre', True)
        if low == 'déposer l’attestation' or (low == 'enregistrer' and page == 'N8.10-etablissements-couverts'):
            return P('N8.10-attestations-d-assurance', 'attestation déposée / établissements enregistrés : la liste des attestations', True)
        if low == 'ouvrir le séjour' or low == 'ajouter à la note' or low == 'annuler la ligne':
            return P('N8.11-sejour-en-cours', '« %s » : la fiche du séjour en cours' % lib, True)
        if low == 'facturer le séjour':
            return P('N8.11-sejour-facture', 'séjour facturé : la fiche du séjour facturé')
        if low == 'imprimer l’addition':
            return P('N8.12-addition-provisoire', 'imprimer l’addition : la fenêtre de l’addition provisoire')
        if low == 'nouvelle table':
            return P('N8.12-nouvelle-table', 'nouvelle table : la fenêtre « Nouvelle table »')
        if low == 'ouvrir la table':
            return P('E8.1-caisse-restauration-sur-place', 'table ouverte : elle se remplit comme une vente de la caisse', True)
        if low == 'reprendre':
            return P('E8.1-caisse-restauration-sur-place', 'reprendre la table : son panier s’ouvre dans la caisse', True)
        if low == 'encaisser':
            return H('06:N6.3-ticket', 'encaisser la table : le ticket remis, partie 06')
        return None

    # ----- zone contenu
    if da == 'go' and low.startswith('voir z-'):
        return H('06:E6.7-fiche-cloture-contenu', 'voir la clôture (ticket Z) : la fiche de la clôture, dessinée en partie 06')
    # gestes de saisie de la vente (panneau de vente) : affichage
    if da in ('pvclcherche', 'pvprod', 'pvserv', 'pvclpick', 'capadd', 'clmenu2'):
        return A('geste de la saisie (recherche, choix d’un client, ligne ajoutée, menu « ⋯ ») : ne change que l’affichage, n’appelle pas le serveur')
    if da in ('dlracc', 'dltout', 'dlpage'):
        return A('raccourci de période, sélection ou pagination de la liste de documents : geste d’affichage')
    if da in ('clnew', 'pvclnew', 'pvautre'):
        return H('04:E4.4-creation-rapide-d-un-client', 'création rapide d’un client : la fenêtre dessinée en partie 04')
    if da == 'umout':
        return H('2:C1-connexion', 'déconnexion : la page de connexion, partie 02')
    if da == 'caab':
        return D('Caisse après l’abandon d’une vente', 'aucune page ne montre la caisse après l’abandon (écran voisin : la caisse vide d’une vente neuve) ; le code le sait par la règle de la caisse')
    if da == 'caenc':
        return H('06:N6.3-ticket', 'encaisser la vente : le ticket remis, partie 06')
    if da == 'fenc':
        return H('06:E6.3-encaisser-titres-restaurant-et-date', 'fenêtre « Encaisser » d’une facture, partie 06')
    if da == 'fenv':
        return H('07:E7.6-facture-envoyer-par-e-mail-premier-envoi', 'fenêtre « Envoyer par e-mail » d’une facture, partie 07')
    if da == 'pacp':
        return H('06:E6.3-contre-passer-motif', 'fenêtre « Contre-passer » un paiement, partie 06')
    if da == 'pdf':
        return H('12:F12.9-facture-pdf', 'aperçu du PDF d’un document de vente, dessiné en partie 12')
    if da == 'zclot':
        return H('06:E6.7-fiche-cloture-contenu', 'clôturer la journée : la fiche de la clôture, partie 06')
    if da == 'relfermer' or da == 'relfermerv':
        return H('06:E6.6-releves-compter-et-ecart', 'fermer une caisse : le comptage et l’écart, partie 06')
    if da == 'clvente':
        if low == 'nouvelle facture':
            return P('E8.3-facture-chantier-situation', 'nouvelle facture depuis la fiche du client : « Créer une facture » de l’établissement « Chantiers »')
        if low == 'nouveau devis':
            return P('E8.2-devis-chantier', 'nouveau devis depuis la fiche du client : « Créer un devis » de l’établissement « Chantiers »')

    # routes d'écran
    if da == 'go':
        if low == 'retour d’un ticket' or low == 'avoir':
            return H('06:E6.10-avoir-motif-en-liste', 'nouvel avoir depuis un ticket ou une facture : l’écran « Nouvel avoir », partie 06')
        if low in ('factures', 'toutes les factures', 'voir les factures à encaisser') or (low == 'voir' and t == 'factures'):
            return H(F_LIST, 'la liste des factures de l’établissement, dessinée en partie 06')
        if low in ('devis',) or (low == 'voir' and t == 'devis'):
            return H(DEVIS_LIST, 'la liste des devis de l’établissement, dessinée en partie 07')
        if low == 'services':
            return H(SERV_LIST, 'la liste des services, dessinée en partie 04')
        if low == 'annuler':
            if t == 'devis':
                return H(DEVIS_LIST, 'annuler : retour à la liste des devis, dessinée en partie 07')
            if t == 'factures':
                return H(F_LIST, 'annuler : retour à la liste des factures, dessinée en partie 06')
            if t == 'produits':
                return H(PROD_LIST, 'annuler : retour à la liste des produits, dessinée en partie 05')
            if t == 'services':
                return H(SERV_LIST, 'annuler : retour à la liste des services, dessinée en partie 04')
        if low == 'voir' and t == 'achats':
            return H(ACHAT_LIST, 'la liste des factures d’achat, dessinée en partie 05')
        if low == 'voir' and t == 'produits':
            return H(PROD_LIST, 'la liste des produits, dessinée en partie 05')
        if low == 'produits en stock bas':
            return H(PROD_LIST, 'liste des produits (stock bas), partie 05')
        if low.startswith('carte microsd'):
            return H('05:E5.2-fiche-produit-prix', 'fiche d’un produit, partie 05')
        if low == 'facture d’achat':
            return H(ACHAT_NEW, 'nouvelle facture d’achat : le formulaire dessiné en partie 04')
        if low == 'nouvelle facture':
            c = FACT[x if x in FACT else 'VG']
            return P(c, 'nouvelle facture : « Créer une facture » ' + ('de l’établissement' if est(c) == x else 'de l’établissement voisin du même compte (aucune pour celui-ci)'),
                     est(c) != x)
        if low == 'nouveau devis':
            return P('E8.2-devis-chantier', 'nouveau devis : « Créer un devis »' + ('' if x == 'RR' else ' d’un établissement « Chantiers » (même compte, autre établissement)'), x != 'RR')
        if low == 'caisse':
            c = CAISSE[x]
            return P(c, 'bouton « Caisse » : la caisse de l’établissement' + ('' if est(c) == x else ' voisin du même compte'), est(c) != x)
        if low.startswith('tk-'):
            return P('E8.4-fiche-ticket-sejour', 'fiche d’un ticket : la fiche du ticket d’hôtel, dessinée pour cet exemple' + ('' if x == 'VG' else ' (même écran, autre établissement)'), x != 'VG')
        if low.startswith('fac-') or low.startswith('facture fac-'):
            c = fiche_facture(x)
            return P(c, 'fiche d’une facture de l’établissement' + ('' if est(c) == x else ' voisin (même compte)') + ', autres données d’exemple', True)
        if low.startswith('devis dev-'):
            return H('07:E7.2-fiche-devis-accepte-envois', 'fiche d’un devis, dessinée en partie 07')
        if low.startswith('paiement'):
            return H('06:E6.5-fiche-paiement-recu', 'fiche d’un paiement, dessinée en partie 06')
        if low == 'modifier':
            return H('07:E7.9-fiche-client-prefere-le-papier', 'modifier la fiche du client : le formulaire « Modifier un client », partie 07')
        if low == 'voir':
            return None  # traité plus bas, par carte

    # cartes « À faire » du tableau de bord sans route
    if page.startswith('E8.10') and low == 'voir':
        i = e['i']
        cartes = {
            ('E8.10-tableau-de-bord-hebergement', 46): ('N8.1-taxe-de-sejour-etats-et-reversements', 'carte « Reversement en retard » : l’onglet des états et reversements'),
            ('E8.10-tableau-de-bord-hebergement', 47): ('N8.1-taxe-de-sejour-etat-a-etablir', 'carte « État de la taxe à établir » : l’état de novembre 2027, à établir'),
            ('E8.10-tableau-de-bord-hebergement', 48): ('N8.1-taxe-de-sejour-tarifs-2028-a-saisir', 'carte « Aucun tarif pour 2028 » : la page des tarifs de 2028 à saisir'),
            ('E8.10-tableau-de-bord-chantiers', 47): ('N8.10-attestation-de-l-etablissement', 'carte « L’attestation de l’établissement finit le 31/12 » : l’attestation de l’établissement'),
            ('E8.10-tableau-de-bord-location', 45): ('N8.7-contrats-de-location-depot-a-rendre', 'carte « Dépôt de garantie à rendre » : les contrats, dépôt à rendre'),
        }
        c = cartes.get((page, i))
        if c:
            return P(c[0], c[1])
    if page.startswith('E8.10') and low == 'voir les retenues':
        return P('N8.6-retenues-a-encaisser', 'les retenues à encaisser de l’établissement « Chantiers »')

    # ----- gestes propres à chaque écran
    plus = None
    if low == 'nouveau contrat':
        return P('N8.8-nouveau-contrat', 'nouveau contrat : le formulaire « Nouveau contrat de location »')
    if re.sub(r'\d+', '', low) in ('à émettre ()', 'ouvrir la liste « à émettre »'):
        return D('Liste « À émettre » des brouillons de factures de l’établissement (loyers préparés)',
                 'aucune page ne montre la liste « À émettre » ; le code la connaît par la règle de documents-de-vente.md (liste de l’établissement)')
    if low == 'contrat (pdf)':
        return D('Aperçu du PDF du contrat de location', 'aucune page ne montre l’aperçu du PDF d’un contrat de location (fichier)')
    if low == 'clore le contrat':
        return P('N8.8-contrat-de-location-depot-a-rendre', 'contrat clos : la fiche du contrat clos, dépôt à rendre')
    if low == 'recevoir le dépôt':
        return P('N8.9-recevoir-un-depot', 'recevoir le dépôt : la fenêtre « Recevoir un dépôt »')
    if low == 'rendre':
        return P('N8.9-rendre-le-depot-lecture-seule' if ls else 'N8.9-rendre-le-depot', 'rendre le dépôt : la fenêtre « Rendre le dépôt »')
    if low == 'garder une part':
        return P('N8.9-garder-une-part-facture-due', 'garder une part du dépôt : la fenêtre « Garder une part », motif « Régler une facture restée due » (premier motif dessiné)')
    if low == 'contrats de location':
        return P('N8.7-contrats-de-location-lecture-seule' if ls else 'N8.7-contrats-de-location', 'fil d’Ariane : la liste des contrats de location')
    if low == 'recevoir un dépôt':
        return P('N8.9-recevoir-un-depot', 'recevoir un dépôt depuis la caisse : la fenêtre « Recevoir un dépôt »')
    if low == 'rendre un dépôt':
        return P('N8.9-rendre-le-depot', 'rendre un dépôt depuis la caisse : la fenêtre « Rendre le dépôt »')
    if low == 'enregistrer le brouillon':
        if page.endswith('refus'):
            return P(page, 'enregistrer le brouillon d’un moyen de transport hors de France : le même refus')
        return P('N8.8-contrat-de-location', 'brouillon du contrat enregistré : la fiche du contrat', True)
    if low == 'annuler' and da is None:
        if page.startswith('N8.8-nouveau-contrat'):
            return P('N8.7-contrats-de-location', 'annuler : retour à la liste des contrats')
        if page.startswith('N8.1-'):
            return P('N8.1-taxe-de-sejour-hebergements', 'annuler : retour à la page « Taxe de séjour »', True)
        if page.startswith('N8.5-'):
            return P('N8.4-chantier', 'annuler : retour à la fiche du chantier')
    if low == 'aperçu' and page.startswith('N8.5'):
        return D('Aperçu avant émission d’une situation de travaux ou d’une facture de solde', 'aucune page ne montre l’aperçu avant émission d’une situation ; le code le sait par l’écran d’aperçu des factures')
    if low == 'chantiers':
        return P('N8.3-chantiers-lecture-seule' if ls else 'N8.3-chantiers', 'fil d’Ariane : la liste des chantiers')
    if low == 'émettre la situation':
        return P('E8.4-fiche-facture-chantier', 'situation émise : la fiche de la facture de situation', True)
    if low == 'émettre la facture de solde':
        return P('N8.4-chantier-solde', 'facture de solde émise : la fiche du chantier soldé')
    if low == 'nouvelle situation':
        return P('N8.5-nouvelle-situation', 'nouvelle situation : le formulaire de la situation')
    if low == 'facture de solde':
        return P('N8.5-facture-de-solde', 'facture de solde : le formulaire de la facture de solde')
    if low == 'ajouter un avenant':
        return P('N8.4-chantier-ajouter-un-avenant', 'ajouter un avenant : la fenêtre « Ajouter un avenant »')
    if low == 'noter la réception':
        return P('N8.4-chantier-noter-la-reception', 'noter la réception : la fenêtre « Noter la réception »')
    if low == 'réserves levées':
        return P('N8.4-chantier-receptionne', 'réserves levées : la fiche du chantier réceptionné (même page)', True)
    if low == 'noter une opposition':
        return P('N8.4-chantier-noter-une-opposition', 'noter une opposition : la fenêtre « Noter une opposition »')
    if low == 'lever l’opposition':
        return P('N8.4-chantier-retenue-echue', 'opposition levée : la retenue devient due le jour même, fiche du chantier à retenue échue')
    if low == 'encaisser la retenue' or (low == 'encaisser' and page.startswith('N8.6')):
        c = 'N8.6-encaisser-la-retenue-consignataire' if page.endswith('consignataire') else 'N8.6-encaisser-la-retenue'
        return P(c, 'encaisser la retenue : la fenêtre « Encaisser une retenue »')
    if low == 'voir le devis':
        return H('07:E7.2-fiche-devis-accepte-envois', 'fiche du devis du chantier, dessinée en partie 07')
    if low == 'ouvrir un chantier':
        return P('N8.4-chantier', 'chantier ouvert depuis un devis accepté : la fiche du chantier', True)
    if low == 'exporter la liste' or low == 'exporter':
        n = ('contrats de location' if page.startswith('N8.7') else 'séjours en cours' if page.startswith('N8.11') else
             'chantiers' if page.startswith('N8.3') else 'retenues à encaisser' if page.startswith('N8.6') else
             'hébergements de la taxe de séjour' if page.startswith(('N8.1-', 'C8.7')) else 'la liste')
        return D('Fichier exporté : ' + n, 'fichier téléchargé : aucun écran n’en montre le contenu ; le code le sait (export de la liste)')
    if low == 'télécharger' and page.startswith('N8.1'):
        return D('Aperçu du PDF de l’état de la taxe de séjour', 'état de la taxe de séjour à télécharger : aucun aperçu de ce PDF n’est dessiné')
    if low == 'télécharger (pdf)':
        return D('Aperçu du PDF de l’état de la taxe de séjour', 'état de la taxe de séjour à télécharger : aucun aperçu de ce PDF n’est dessiné')
    if low == 'télécharger (tableur)':
        return D('Fichier tableur de l’état de la taxe de séjour', 'fichier tableur : aucun écran n’en montre le contenu')
    if low == 'établir l’état':
        return P('N8.1-taxe-de-sejour-etat-etabli', 'état établi : l’état d’octobre 2027, établi (même écran)', True)
    if low == 'noter le reversement':
        if page.endswith('en-retard'):
            return P(page, 'noter un reversement en retard : cette fenêtre')
        return P('N8.1-taxe-de-sejour-noter-le-reversement', 'noter le reversement : la fenêtre « Noter le reversement »')
    if low == 'taxe de séjour':
        return P('N8.1-taxe-de-sejour-etats-et-reversements', 'fil d’Ariane : l’onglet des états de la taxe de séjour')
    if low == 'ajouter un hébergement':
        return P('N8.1-taxe-de-sejour-ajouter-un-hebergement', 'ajouter un hébergement : la fenêtre « Ajouter un hébergement »')
    if low == 'ajouter un tarif':
        return P('N8.1-taxe-de-sejour-ajouter-un-tarif-au-dessus-du-plafond', 'ajouter un tarif : la fenêtre « Ajouter un tarif » (premier cas dessiné : au-dessus du plafond)')
    if low == 'proposer les tarifs du catalogue':
        if page.endswith('2028-a-saisir'):
            return P('N8.1-taxe-de-sejour-catalogue-non-publie', 'au 1er décembre le catalogue de 2028 n’est pas publié : le message de la règle')
        return P('N8.1-taxe-de-sejour-proposer-les-tarifs-du-catalogue', 'proposer les tarifs du catalogue : la fenêtre')
    if low == 'confirmer':
        return P('N8.1-taxe-de-sejour-taxes-additionnelles', 'taxe additionnelle confirmée : la page des taxes additionnelles', True)
    if low == 'enregistrer':
        return P(page, 'enregistré : la même page')
    if low == 'ajouter une nuitée':
        return P('N8.2-sejour', 'ajouter une nuitée : la fenêtre « Séjour »')
    if low == 'mettre sur la chambre':
        return P('E8.1-caisse-hebergement-mettre-sur-la-chambre', 'mettre sur la chambre : la fenêtre « Mettre sur la chambre »')
    if re.sub(r'\d+', '', low) == 'tables ()':
        return P('N8.12-tables', 'tables ouvertes : la fenêtre « Tables »')
    if low == 'ouvrir un séjour':
        return P('N8.11-ouvrir-un-sejour', 'ouvrir un séjour : la fenêtre « Ouvrir un séjour »')
    if low == 'séjours en cours':
        return P('N8.11-sejours-en-cours', 'fil d’Ariane : la liste des séjours en cours')
    if low == 'facturer le séjour':
        return P('N8.11-facturer-le-sejour', 'facturer le séjour : la fenêtre « Facturer le séjour »')
    if low == 'ajouter' and page.startswith('N8.11'):
        return P('N8.11-ajouter-a-la-note', 'ajouter une consommation : la fenêtre « Ajouter à la note »')
    if low == 'annuler une ligne':
        return P('N8.11-annuler-une-ligne', 'annuler une ligne : la fenêtre « Annuler une ligne »')
    if low in ('imprimer la note provisoire', 'imprimer la note'):
        return D('Aperçu du PDF de la note provisoire d’un séjour', 'aucune page ne montre l’aperçu de la note imprimée ; le code le sait par la note de la fiche du séjour')
    if low == 'voir le ticket':
        return P('E8.4-fiche-ticket-sejour', 'voir le ticket du séjour facturé : la fiche du ticket d’hôtel')
    if low == 'signaler un départ sans paiement':
        return P('E8.4-fiche-facture-sejour-signale', 'départ signalé : la fiche de la facture, départ signalé')
    if low == 'déposer une attestation':
        return P('N8.10-deposer-une-attestation', 'déposer une attestation : la fenêtre « Déposer une attestation »')
    if low == 'établissements couverts':
        return P('N8.10-etablissements-couverts', 'établissements couverts : la fenêtre « Établissements couverts »')
    if low == 'voir' and page.startswith('N8.10'):
        return D('Aperçu du PDF d’une attestation d’assurance déposée', 'aucune page ne montre l’aperçu du fichier d’une attestation (PDF)')
    if low == 'identité':
        return P('E8.7-identite-attestations', 'fil d’Ariane : l’identité de la société, section « Attestations d’assurance »')
    if low == 'ouvrir la page des attestations':
        return P('N8.10-attestations-d-assurance', 'ouvrir la page complète des attestations')
    # création d'un établissement (assistant)
    if page.startswith(('E8.8-creation', 'F8.2')):
        if low == 'établissements':
            return H('09:E9.12-etablissements-adresse-de-reception', 'fil d’Ariane : la liste « Établissements » du même compte, dessinée en partie 09')
        if low == 'modifier':
            return H('1:A-creation', 'modifier : l’étape « Activités » de la création, dessinée en partie 01')
        if low == 'retour':
            return H('1:A-creation-etape-1', 'retour : l’étape précédente de la création, dessinée en partie 01')
        if low == 'continuer':
            return H('1:A-creation-etape-3', 'continuer : l’étape suivante « Votre vente » de la création, dessinée en partie 01')
    if low == 'créer':
        if page.startswith('E8.2'):
            return H('07:E7.2-fiche-devis-brouillon', 'devis créé : la fiche du devis, dessinée en partie 07')
        if page.startswith(('E8.3', 'C8.2-facture')):
            c = {'RR': 'E8.4-fiche-facture-chantier'}.get(x, 'E8.4-fiche-facture-sejour')
            return P(c, 'facture créée : la fiche de la facture' + ('' if est(c) == x else ' (autre établissement du même compte)') + ', autres données d’exemple', True)
        if page.startswith('E8.5'):
            return H(PROD_LIST, 'produit créé : la liste des produits, dessinée en partie 05')
        if page.startswith(('E8.6', 'C8.2-service')):
            return H(SERV_LIST, 'service créé : la liste des services, dessinée en partie 04')
    return None


# ---------------------------------------------------------------- assemblage
def cle_decision(res):
    a, d, raison = res
    return json.dumps([a, sorted(d.items()), raison], ensure_ascii=False)


par_cle = {}
non_resolus = []
for p in inv['pages']:
    for e in p['elements']:
        if e['decision']['etat'] == 'decide':
            continue
        res = resoudre(p['page'], e)
        if res is None:
            non_resolus.append((p['page'], e['i'], e['libelle'], e['cle']))
            continue
        par_cle.setdefault(e['cle'], []).append((p['page'], e, res))

regles, elements = [], []


def entree(res):
    a, d, raison = res
    o = {'decision': a, 'raison': raison}
    o.update(d)
    return o


for cle, lst in par_cle.items():
    if len({cle_decision(x[2]) for x in lst}) == 1:
        o = entree(lst[0][2])
        o['cle'] = cle
        regles.append(o)
    else:
        for pg, e, res in lst:
            o = entree(res)
            o.update({'page': pg, 'index': e['i'], 'libelle': e['libelle']})
            elements.append(o)

# entrées de menu déjà décidées mécaniquement (« hors » ou « à dessiner » faute de route sur les anciennes pages) alors que la partie
# dessine l'écran pour ce compte : même cible que sur les autres pages de la partie, pour que la navigation reste dans la partie
surcharges = 0
for p in inv['pages']:
    for e in p['elements']:
        d0 = e['decision']
        if e['zone'] != 'menu' or d0['etat'] != 'decide' or d0.get('action') not in ('hors', 'a_dessiner'):
            continue
        res = menu(p['page'], e)
        if res is None:
            continue
        o = entree(res)
        o['raison'] = o['raison'] + ' (même cible que sur les autres pages de la partie, au lieu de l’écran d’une autre partie)'
        o.update({'page': p['page'], 'index': e['i'], 'libelle': e['libelle']})
        elements.append(o)
        surcharges += 1
print('surcharges de menu :', surcharges)

# vérifie que les cibles hors existent dans l'index global
for o in regles + elements:
    if o['decision'] == 'hors' and o.get('cible_hors') and o['cible_hors'] not in glob:
        print('CIBLE HORS INCONNUE :', o['cible_hors'], file=sys.stderr)

COMMENCER = os.environ.get('COMMENCER', 'E8.10-tableau-de-bord-hebergement')
out = {'partie': '08', 'commencer': COMMENCER, 'regles': regles, 'elements': elements}
json.dump(out, open(os.path.join(PART, 'decisions.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('règles :', len(regles), '· éléments :', len(elements), '· non résolus :', len(non_resolus))
for x in non_resolus[:80]:
    print('  NR', x)
