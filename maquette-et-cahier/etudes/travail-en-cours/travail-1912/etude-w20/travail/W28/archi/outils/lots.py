"""Lot W28 : écrit lots/W28a.json à lots/W28d.json et vérifie chaque consigne sur les pages telles qu'elles sont
(texte « doit disparaître » présent, « doit apparaître » absent, menu cible différent du menu actuel, variantes figées)."""
import html, json, os, re, sys
from decimal import Decimal as D, ROUND_HALF_UP
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from menu import menu as menu_de

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)

def n(s):
    s = (s or '').replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ')
    return re.sub(r'\s+', ' ', s).strip()

def visible(s):
    t = BANDE.sub(' ', s)
    for tag in ('script', 'style', 'head'):
        t = re.sub(r'<%s\b.*?</%s>' % (tag, tag), ' ', t, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ' ' + n(html.unescape(t)) + ' '

def lire(c):
    return open(EC + c, encoding='utf-8', errors='replace').read()

def r2(x):
    return x.quantize(D('0.01'), rounding=ROUND_HALF_UP)

def e(x):
    s = '{:,.2f}'.format(x).replace(',', ' ').replace('.', ',')
    return s + ' €'

# ------------------------------------------------------------------ menus cibles
PANNEAU = ["Tableau de bord", "La société", "#Ventes", "Clients", "Factures", "Avoirs", "Paiements", "Clôtures", "E-reporting",
           "Registre sécurisé", "Télécharger les documents", "#Catalogue", "Services", "#Achats", "Factures d'achat", "#Paramètres",
           "Coordonnées", "Équipe de l'établissement", "Réglages des factures", "Relances", "Données personnelles"]
# Cabinet Exemple a l'Étendue (N24.1-abonnement-cabinet : « Formule Étendue », 86,00 € HT) : ni « Paiement en ligne » ni comptabilité générale (Complète seule, abonnements-formules.md l. 23 et l. 26).
ADMIN = ["Tableau de bord", "Comptes", "Établissements", "Paramètres fiscaux", "Ventes", "Recettes", "Charges", "TVA",
         "Facture électronique", "Télécharger les documents", "#Finances", "Banque", "Trésorerie", "Impôts et taxes",
         "Rémunérations", "Associés et dividendes", "#Comptabilité", "Tenue de l'exercice", "Fichier des écritures"]

def variantes(chemin):
    """Original et copies 1c/1d (dont « depart- ») d'une page."""
    dos, nom = chemin.split('/', 1)
    if dos in ('images-module-1d', 'images-module-1c') and nom.startswith('images-'):
        m = re.match(r'(images-[\w-]+?)-([A-Z].*)$', nom)
        orig = m.group(1) + '/' + m.group(2)
    else:
        orig = chemin
    o_dos, o_nom = orig.split('/', 1)
    vs = [orig]
    for c in ('images-module-1d', 'images-module-1c'):
        for pre in ('', 'depart-'):
            vs.append('%s/%s%s-%s' % (c, pre, o_dos, o_nom))
    return [v for v in vs if os.path.isfile(EC + v)]

CLAIRE = 'CD Claire D. Propriétaire · Cabinet Exemple'
PAUL = 'PR Paul R. Membre du cabinet · Cabinet Exemple'
REG = "W/travail/W28/archi/regles-apres-w28/"

def pac(ident, chemin, who, change, raison, modele='', dis=(), app=(), menu=None, corr=None):
    """Page à corriger. corr : variantes à corriger aussi (même texte visible), les autres sont figées."""
    return dict(id=ident, page=chemin.split('/')[-1][:-5], chemin=chemin, who=who, ce_qui_change=change, raison=raison,
                modele=modele, doit_disparaitre=[{'texte': x} for x in dis], doit_apparaitre=[{'texte': x} for x in app],
                **({'menu_cible': menu} if menu else {}))

def ecran(ident, nom, dossier, ecr, who, depart, raison, modeles, exige, interdit, liens=()):
    return dict(id=ident, ecran=ecr, page_nouvelle=nom, dossier=dossier, who=who, depart=depart, raison=raison,
                modeles_vus_par_un_autre_compte=list(modeles), autres_boutons=[],
                liens_attendus=[{'libelle': a, 'cible': b} for a, b in liens], contenu_exige=list(exige), contenu_interdit=list(interdit))

def dep(chemin, compte, libelle, menu='contenu', nouvelle=False):
    d = {'page': chemin.split('/')[-1][:-5], 'chemin': chemin, 'compte': compte, 'libelle': libelle, 'menu': menu}
    if nouvelle:
        d['nouvelle'] = True
    return d

COMMUN = {
    'copies_avant': 'travail/W28/avant/<lot>/',
    'regles': "Numéros de ligne : ceux de W/travail/W28/archi/regles-apres-w28/<fichier> (règles au commit e1a783f2, puis les quatre corrections W27 qui restent, puis W28) ; pour un fichier absent de ce dossier, W/travail/W27/archi/regles-apres/<fichier>, sinon /home/user/piliqiediteur/.claude/rules/<fichier>.",
    'regle_des_pages_vivantes': "Quand une page a une copie dans images-module-1d ou images-module-1c, la page vivante est la copie 1d, sinon la copie 1c ; une autre variante ne se corrige que si son texte visible est le même que celui de la page vivante (elle a alors sa propre entrée) ; sinon elle est figée et ne se touche pas (champ « figees »).",
}

LOTS = {}
# ================================================================== W28a · panneau des établissements du cabinet
pages = [
    pac('W28a-C1', 'images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html', CLAIRE,
        "Menu de référence du panneau de Cabinet Exemple · Lyon 2e : le menu devient exactement le menu cible (ni « Caisse », ni « Devis », ni « Les caisses », ni « Produits », ni « Postes reconnus », ni « Réglages de la caisse » ; « Clôtures de caisse » devient « Clôtures », « Caisse sécurisée » devient « Registre sécurisé », « Factures et devis » devient « Réglages des factures »). Le texte « À quoi sert cette page » dit que Claire D. a coché « Je facture moi-même ici », qu'un établissement d'un cabinet n'a ni caisse, ni devis, ni produit, ni poste reconnu, et que ces entrées ne s'y montrent jamais.",
        "cabinets.md l. 99 et l. 100 ; ecrans.md l. 101 ; comptes-et-equipe.md l. 33 ; caisse-et-clotures.md l. 84 (noms « Registre sécurisé » et « Clôtures »)", '',
        dis=["« Caisse » ouvre le groupe « Ventes »"], app=["Je facture moi-même ici"], menu=PANNEAU),
    pac('W28a-C2', 'images-module-1d/NC3-factures-d-achat-recues-cabinet.html', CLAIRE,
        "Factures d'achat reçues de Cabinet Exemple · Lyon 2e : seul le menu change, exactement le menu cible ; le contenu de la page reste tel quel.",
        "cabinets.md l. 100 ; ecrans.md l. 101", 'images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html (après W28a-C1)', menu=PANNEAU),
    pac('W28a-C3', 'images-module-1d/images-module-04-E4.3-fiche-client-reprendre-l-identite.html', CLAIRE,
        "Fiche du client SAS Nettoyage Pro Est dans Cabinet Exemple · Lyon 2e : le menu devient le menu cible ; le bouton « Nouveau devis » disparaît (« Nouvelle facture » reste). Rien d'autre ne change.",
        "cabinets.md l. 100 (pas de devis) ; documents-de-vente.md l. 109", 'images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html (après W28a-C1)',
        dis=["Nouveau devis"], menu=PANNEAU),
    pac('W28a-C4', 'images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html', CLAIRE,
        "Tableau de bord de Cabinet Exemple · Lyon 2e (vendredi 03/12/2027, avant toute facture du jour) : en-tête de l'établissement « CA » et « CABINET EXEMPLE · CAB » (au lieu de « CE » et « LY2 »), comme REF-13 ; menu cible ; « Nouveau devis » devient « Nouvelle facture » ; le bloc « Aujourd'hui » devient « Honoraires » : « Facturé aujourd'hui » 0,00 € TTC, 0,00 € HT · 0 facture ; « Encaissé aujourd'hui » 0,00 €, « Aucun encaissement » ; « En retard de paiement » : 1 facture d'honoraires, « Voir » ; les cartes « Panier moyen » et « Caisses » disparaissent. « Chiffre d'affaires » (2 400,00 / 6 200,00 / 58 400,00 € HT) et l'« À faire » restent tels quels.",
        "tableau-de-bord.md l. 27 ; cabinets.md l. 100 et l. 102", 'images-module-11/E11.1-tableau-de-bord-d-un-etablissement.html (cartes du tableau de bord)',
        dis=["Nouveau devis", "Panier moyen", "Ventes du jour", "Aucune caisse ouverte", "0 ticket", "CABINET EXEMPLE · LY2"],
        app=["Nouvelle facture", "Facturé aujourd'hui", "En retard de paiement", "CABINET EXEMPLE · CAB"], menu=PANNEAU),
]
ecr = [
    ecran('W28a-1', 'NC6-equipe-etablissement-du-cabinet', 'images-module-1d',
          "« Équipe de l'établissement » de Cabinet Exemple · Lyon 2e, vue par Claire D. : sa case « Je facture moi-même ici », cochée (mot de passe redemandé pour la changer, sans caisse personnelle) ; les membres du cabinet (Paul R., Inès B., Sarah V., Marc L., L. Garnier), chacun avec ses autorisations de l'établissement, aucune cochée, et « Autorisations » sur chaque ligne ; ni rôle d'établissement, ni identifiant de 8 chiffres, ni « Créer un compte » : une phrase dit que les membres se créent dans « Membres et équipes » de l'espace du cabinet.",
          CLAIRE, dep('images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html', 'Claire D. (propriétaire de Cabinet Exemple)', "Équipe de l'établissement", 'menu'),
          "cabinets.md l. 25 ; comptes-et-equipe.md l. 33 ; cabinets.md l. 100", ['1:B-equipe'],
          ["Je facture moi-même ici", "Paul R.", "Membres et équipes", "Autorisations"], ["Je vends moi-même ici", "Créer un compte", "Ouvrir ma caisse", "Vendeur", "caisse personnelle", "Caisse personnelle", "Les caisses", "Clôtures de caisse"],
          [("Autorisations", "NC7-autorisations-facturer-d-un-membre-fenetre")]),
    ecran('W28a-2', 'NC7-autorisations-facturer-d-un-membre-fenetre', 'images-module-1d',
          "Fenêtre « Autorisations de Paul R. · Cabinet Exemple · Lyon 2e » ouverte sur NC6 : seulement les autorisations qui ont un objet dans un établissement du cabinet, aucune précochée ; l'état dessiné est celui où Claire D. vient de cocher « Facturer » (créer et émettre une facture, enregistrer un encaissement) et « Clients » ; les autres (avoirs, relances, factures d'achat reçues, notes de frais, télécharger les documents) restent décochées ; ni autorisation de caisse, de ticket, de bon d'avoir, de vente sans stock, de devis, de produit, d'article fabriqué ni de poste reconnu ; « Annuler » et « Enregistrer ».",
          CLAIRE, dep('images-module-1d/NC6-equipe-etablissement-du-cabinet.html', 'Claire D. (propriétaire de Cabinet Exemple)', "Autorisations (ligne de Paul R.)", nouvelle=True),
          "cabinets.md l. 25 et l. 100 ; comptes-et-equipe.md l. 33", ['1:B-autorisations-vendeur'],
          ["Facturer", "Paul R.", "Enregistrer", "Clients"], ["Ouvrir ma caisse", "Fond de caisse", "Vendre sans stock", "Articles fabriqués", "Postes reconnus", "Devis"],
          [("Annuler", "depart"), ("Enregistrer", "NC22-menu-du-compte-paul-r-autorise-a-facturer")]),
    ecran('W28a-3', 'NC22-menu-du-compte-paul-r-autorise-a-facturer', 'images-module-1d',
          "Menu du compte ouvert de Paul R., dans l'espace du cabinet, une fois ses autorisations enregistrées dans NC7 : « Mes établissements » apparaît, avec le seul établissement où il en a une, « Cabinet Exemple · Lyon 2e » ; le reste du menu comme sur le modèle.",
          PAUL, dep('images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet.html', 'Paul R. (membre du cabinet, chef de mission)', "Bouton du compte de l'en-tête (état : autorisations enregistrées dans NC7)", 'menu'),
          "ecrans.md l. 103", ['26:N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet'],
          ["Mes établissements", "Cabinet Exemple · Lyon 2e"], ["Cabinet Exemple · Lyon 7e", "Administration de la société"],
          [("Cabinet Exemple · Lyon 2e", "NC5-menu-membre-autorise-a-facturer-panneau-du-cabinet")]),
    ecran('W28a-4', 'NC5-menu-membre-autorise-a-facturer-panneau-du-cabinet', 'images-module-1d',
          "Panneau de Cabinet Exemple · Lyon 2e vu par Paul R. (tableau de bord, menu ouvert) : son menu ne montre que les entrées de ses autorisations (« Tableau de bord », « Clients », « Factures », « Paiements ») ; rôle « Membre du cabinet · Cabinet Exemple » ; ni « Équipe de l'établissement », ni « Coordonnées », ni aucune entrée de caisse, de devis, de produit ou de poste reconnu ; le tableau de bord est celui de N26.1 corrigé, sans les chiffres que ses autorisations ne montrent pas.",
          PAUL, dep('images-module-1d/NC22-menu-du-compte-paul-r-autorise-a-facturer.html', 'Paul R. (membre du cabinet, chef de mission)', "Mes établissements › Cabinet Exemple · Lyon 2e", 'menu', nouvelle=True),
          "cabinets.md l. 25 et l. 100 ; ecrans.md l. 103", ['26:N26.1-panneau-etablissement-cabinet-ou-il-facture-ses (après W28a-C4)', '1d:REF-13-menu-proprietaire-panneau-du-cabinet'],
          ["Cabinet Exemple · Lyon 2e", "Factures", "Clients", "Paiements"],
          ["Les caisses", "Devis", "Produits", "Postes reconnus", "Réglages de la caisse", "Équipe de l'établissement"]),
    ecran('W28a-5', 'NC15-telecharger-les-documents-etablissement-du-cabinet', 'images-module-1d',
          "« Télécharger les documents » de Cabinet Exemple · Lyon 2e, vue par Claire D. : période, puis seulement les factures, les avoirs, le relevé des paiements, les clôtures et les factures d'achat reçues ; ni tickets, ni Z de caisse, ni état du stock, ni livre de police, ni dépôt-vente.",
          CLAIRE, dep('images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Télécharger les documents', 'menu'),
          "cabinets.md l. 101", ['11:E11.3-telecharger-les-documents-lyon'],
          ["Factures", "Avoirs", "Clôtures"], ["Tickets", "Livre de police", "État du stock", "Dépôt-vente"]),
    ecran('W28a-6', 'NC20-clotures-etablissement-du-cabinet', 'images-module-1d',
          "« Clôtures » de Cabinet Exemple · Lyon 2e, vue par Claire D. : clôtures du jour faites d'elles-mêmes à minuit, du mois et de l'exercice, chacune avec ses totaux de factures, d'avoirs et de paiements par mode, les espèces notées depuis une facture dans « Hors des caisses » ; ni bouton « Clôturer la journée », ni fond de caisse, ni comptage, ni caisse personnelle.",
          CLAIRE, dep('images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Clôtures', 'menu'),
          "caisse-et-clotures.md l. 17, l. 38 et l. 119 ; cabinets.md l. 101", ['06:E6.7-clotures-onglets-et-archives'],
          ["Clôtures", "minuit", "Hors des caisses"], ["Clôturer la journée", "Fond de caisse", "Ma caisse", "Comptage", "Les caisses", "Clôtures de caisse", "Caisse sécurisée"]),
    ecran('W28a-7', 'NC21-registre-securise-etablissement-du-cabinet', 'images-module-1d',
          "« Registre sécurisé » de Cabinet Exemple · Lyon 2e, vue par Claire D. : registre signé, intégrité, journal des événements des factures, avoirs, paiements et clôtures, attestation de l'éditeur et archives ; aucun événement de caisse (ouverture, fond, comptage, ticket).",
          CLAIRE, dep('images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Registre sécurisé', 'menu'),
          "caisse-et-clotures.md l. 17 ; cabinets.md l. 101", ['06:E6.8-registre-attestation-et-archives'],
          ["Registre sécurisé", "Attestation"], ["Ouverture de caisse", "Fond de caisse", "Ma caisse", "Les caisses", "Clôtures de caisse", "Caisse sécurisée", "Tickets", "TICKET_EMIS"]),
    ecran('W28a-8', 'NC23-nouveau-client-depuis-un-dossier', 'images-module-1d',
          "« Nouveau client » de Cabinet Exemple · Lyon 2e, vu par Claire D. : d'abord le choix « Depuis un dossier », ouvert : la liste des dossiers du cabinet dont la lettre de mission en vigueur n'a pas encore de fiche client dans cet établissement ; une seule ligne, le dossier 0748 SAS Fleurs de Saône (SIREN 010 482 107, 69002 Lyon, lettre de mission signée le 01/12/2027, en vigueur depuis ce jour ; donnée fixe nouvelle), avec son numéro, sa dénomination et son SIREN lus dans le dossier, et « Créer la fiche » ; dessous, « Saisir à la main », pour un client qui n'est pas sur PILIQI, qui ouvre le formulaire habituel ; ni « Client comptoir », ni devis.",
          CLAIRE, dep('images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Clients › Nouveau client', 'menu'),
          "cabinets.md l. 26 ; equipe-du-cabinet.md l. 65", ['04:E4.2-creer-client-particulier', '04:E4.4-creation-rapide-d-un-client'],
          ["Depuis un dossier", "Saisir à la main", "Lettre de mission", "Créer la fiche", "0748", "SAS Fleurs de Saône", "010 482 107"], ["Client comptoir", "Nouveau devis", "Les caisses", "Clôtures de caisse"]),
    ecran('W28a-9', 'NC24-fiche-d-un-service-du-cabinet', 'images-module-1d',
          "Fiche du service « Tenue de la comptabilité et TVA » de Cabinet Exemple · Lyon 2e, vue par Claire D. (sur le formulaire du modèle N4.7) : nom, lieu de taxation « Règle générale : le siège du client », « Prestation immatérielle » cochée d'office, prix de référence vide (« Vide : le prix est fixé à chaque vente » : chaque facture d'honoraires prend le prix de sa lettre de mission), TVA 20 %, unité « le mois » ; ni « Proposé à la caisse », ni frais de livraison ou accessoires, ni stock, variante, code-barres, fournisseur, éco-contribution ou prix d'achat ; « Enregistrer ». Le service est une donnée fixe nouvelle.",
          CLAIRE, dep('images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Services › le service « Tenue de la comptabilité et TVA »', 'menu'),
          "catalogue.md l. 57 ; cabinets.md l. 100", ['04:E4.6-nouveau-service-ou-taxe', '04:N4.7-modification-service-formulaire-nouveau-service'],
          ["Prestation immatérielle", "Tenue de la comptabilité et TVA", "Enregistrer", "le mois"], ["Code-barres", "Variantes", "Fournisseur", "Éco-contribution", "Proposé à la caisse", "Frais de livraison", "Les caisses", "Clôtures de caisse"]),
]
retirer = [{'chemin': c, 'raison': "Un établissement d'un cabinet n'a pas de postes reconnus (connexion-et-securite.md l. 76 ; QW28-3, option a) : la page se retire de la maquette à l'intégration, par le coordinateur, comme les pages retirées des lots passés (dossier etude-w20/retires/) ; le dessinateur ne la supprime pas."}
           for c in ['images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html',
                     'images-remises-p1-p2/PR6-postes-reconnus-etablissement-cabinet.html',
                     'images-module-1d/images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html',
                     'images-module-1d/images-remises-p1-p2-PR6-postes-reconnus-etablissement-cabinet.html',
                     'images-module-1d/depart-images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html',
                     'images-module-1d/depart-images-remises-p1-p2-PR6-postes-reconnus-etablissement-cabinet.html',
                     'images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet.html',
                     'images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet-apres.html',
                     'images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre.html',
                     'images-module-2c/N2c-retirer-poste-etablissement-cabinet-fenetre-apres.html']]
fixes = [{'fichier': 'donnees-fixes-des-images.md',
          'ce_qui_change': "La ligne de Claire D. (« Je vends moi-même ici » à Cabinet Exemple · Lyon 2e) dit « Je facture moi-même ici » ; la phrase « Claire D. voit « Caisse » dans le panneau de Cabinet Exemple · Lyon 2e » devient « Claire D. ne voit ni « Caisse », ni « Devis », ni « Produits », ni « Postes reconnus » dans le panneau de Cabinet Exemple · Lyon 2e » ; une ligne ajoutée dit que Paul R. a « Facturer » et « Clients » à Cabinet Exemple · Lyon 2e seulement sur NC5 et NC22 (état d'après NC7).",
          'doit_disparaitre': [{'texte': "Claire D. voit « Caisse » dans le panneau de Cabinet Exemple · Lyon 2e"}],
          'doit_apparaitre': [{'texte': "Je facture moi-même ici"}]}]
LOTS['W28a'] = dict(lot='W28a', objet="Panneau des établissements de Cabinet Exemple : menu sans caisse, devis, produits ni postes reconnus ; tableau de bord des honoraires ; équipe et autorisations « Facturer » ; un membre autorisé ; téléchargements, clôtures et registre sécurisé d'un établissement du cabinet ; « Nouveau client » depuis un dossier et fiche d'un service.",
                    apres_le_lot="aucun (W27 est annulé : l'option « Caisse » est retirée et aucune page sans caisse n'est dessinée ; les modèles sont des pages existantes)", ecrans=ecr, pages_a_corriger=pages,
                    pages_a_retirer=retirer, fichiers_a_corriger=fixes, **COMMUN)

# ================================================================== W28b · administration de la société du cabinet
R131 = ['images-module-13/R13.1-regime-de-tva-societe-du-cabinet.html', 'images-module-13/R13.1-regime-de-tva-societe-du-cabinet-apres.html',
        'images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet.html', 'images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet-apres.html']
pages = [
    pac('W28b-C1', 'images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html', CLAIRE,
        "Menu de référence de l'administration de la société du cabinet : le menu devient exactement le menu cible (ni « Les caisses », ni « Achats et dépenses », ni « Fournisseurs »), son pied « Règles fiscales 2027.4 · Veille et mises à jour » restant ; le texte « À quoi sert cette page » ajoute la phrase « Un cabinet n'a ni caisse, ni achat de marchandises, ni fiche de fournisseur : son menu n'a ni « Les caisses », ni « Achats et dépenses », ni « Fournisseurs ». ».",
        "ecrans.md l. 102 ; cabinets.md l. 102", '', app=["ni « Les caisses », ni « Achats et dépenses », ni « Fournisseurs »"], menu=ADMIN),
    pac('W28b-C2', 'images-module-26/N25.2-administration-societe-cabinet-vue-proprietaire.html', CLAIRE,
        "Tableau de bord de l'administration de la société du cabinet : menu cible (il gagne « Trésorerie », « Impôts et taxes », « Associés et dividendes », il perd « Les caisses » et « Fournisseurs ») ; dans l'« À faire », la ligne « Pour information · Équipe : 1 compte a encore son identifiant pour mot de passe… » disparaît avec son titre « Pour information » (aucun compte d'un cabinet n'a son identifiant pour mot de passe ; l'« À faire » n'a pas de compteur, et le « 1 » de la cloche de l'en-tête ne change pas) ; SIREN « 009 900 119 » ; SIRET « 009 900 119 00018 » (Lyon 2e) et « 009 900 119 26328 » (Lyon 7e), comme R13.5.",
        "connexion-et-securite.md l. 74 et l. 76 ; ecrans.md l. 102", 'images-module-13/R13.5-etablissements-societe-du-cabinet.html (SIRET)',
        dis=["1 compte a encore son identifiant pour mot de passe", "00990011900016", "00990011900024", "SIREN : 009900119"],
        app=["009 900 119 00018", "009 900 119 26328"], menu=ADMIN),
    pac('W28b-C3', 'images-module-1d/NC1-menu-du-compte-administration-du-cabinet.html', CLAIRE,
        "Menu du compte ouvert dans l'administration de la société du cabinet : seul le menu principal change, exactement le menu cible.",
        "ecrans.md l. 102", 'images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html (après W28b-C1)', menu=ADMIN),
    pac('W28b-C4', 'images-module-1d/NC2-comptes-administration-du-cabinet.html', CLAIRE,
        "Page « Comptes » de l'administration de la société du cabinet : seul le menu change, exactement le menu cible.",
        "ecrans.md l. 102", 'images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html (après W28b-C1)', menu=ADMIN),
    pac('W28b-C5', 'images-module-26b/N26.22-administration-societe-cabinet-page-comptes.html', CLAIRE,
        "Page « Comptes » de l'administration de la société du cabinet : seul le menu change, exactement le menu cible.",
        "ecrans.md l. 102", 'images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html (après W28b-C1)', menu=ADMIN),
    pac('W28b-C6', 'images-module-13/R13.5-etablissements-societe-du-cabinet.html', CLAIRE,
        "Établissements de la société du cabinet : menu cible ; « Créer un établissement » mène à NC8 (lien de la page corrigée).",
        "ecrans.md l. 102 ; activites-et-limites.md l. 18", 'images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html (après W28b-C1)', menu=ADMIN),
]
for i, c in enumerate(R131):
    dis, app = [], []
    if c.endswith('regime-de-tva-societe-du-cabinet.html'):
        dis, app = ["ne peut vendre"], ["ne peut facturer"]
    pages.append(pac('W28b-C%d' % (7 + i), c, CLAIRE,
        "Paramètres fiscaux de la société du cabinet : menu cible" + (" ; « … aucun de vos établissements d'un territoire de la TVA ne peut vendre. » dit « ne peut facturer »." if dis else " ; rien d'autre ne change."),
        "ecrans.md l. 102", 'images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html (après W28b-C1)', dis=dis, app=app, menu=ADMIN))
pages[0]['doit_apparaitre'] = []
NIC = '009 900 119 31005'
ecr = [
    ecran('W28b-1', 'NC8-creer-un-etablissement-du-cabinet-etablissement', 'images-module-1d',
          "Création d'un établissement du cabinet, étape 1 sur 3 « Établissement » : les établissements actifs du SIREN 009 900 119 lus au répertoire Sirene, dont « Cabinet Exemple · Villeurbanne », SIRET " + NIC + ", 69100 Villeurbanne, code d'activité 69.20Z, choisi ; code proposé « VIL » ; étapes « 1 Établissement · 2 Votre facturation · 3 Récapitulatif », sans étape « Activités » ni case d'activité, sans caisse.",
          CLAIRE, dep('images-module-13/R13.5-etablissements-societe-du-cabinet.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Créer un établissement'),
          "activites-et-limites.md l. 18 ; cabinets.md l. 99 et l. 100", ['1:A-creation-etape-1'],
          [NIC, "Votre facturation", "Récapitulatif", "VIL"], ["Revente d'articles", "Ouvrir ma caisse", "Caisse personnelle", "Activités"],
          [("Continuer", "NC9-creer-un-etablissement-du-cabinet-facturation"), ("Annuler", "depart")]),
    ecran('W28b-2', 'NC9-creer-un-etablissement-du-cabinet-facturation', 'images-module-1d',
          "Étape 2 sur 3 « Votre facturation » : la case « Je facture moi-même ici » pour Claire D., avec ce qu'elle donne (émettre les factures et les avoirs, enregistrer les paiements), le mot de passe redemandé pour la cocher ; ni caisse personnelle, ni ticket, ni vente sans stock.",
          CLAIRE, dep('images-module-1d/NC8-creer-un-etablissement-du-cabinet-etablissement.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Continuer', nouvelle=True),
          "comptes-et-equipe.md l. 33 ; cabinets.md l. 25", ['1:A-creation-etape-3'],
          ["Je facture moi-même ici", "Votre facturation"], ["Je vends moi-même ici", "Vendre sans stock", "Ouvrir ma caisse"],
          [("Continuer", "NC10-creer-un-etablissement-du-cabinet-recapitulatif"), ("Retour", "depart")]),
    ecran('W28b-3', 'NC10-creer-un-etablissement-du-cabinet-recapitulatif', 'images-module-1d',
          "Étape 3 sur 3 « Récapitulatif » : SIRET " + NIC + ", nom « Cabinet Exemple · Villeurbanne », code « VIL », adresse lue au répertoire Sirene, « Je facture moi-même ici » cochée ; une phrase dit que son prix suit l'abonnement du cabinet (« Abonnement » de l'espace du cabinet), sans montant ; ni activité, ni caisse ; « Créer l'établissement ».",
          CLAIRE, dep('images-module-1d/NC9-creer-un-etablissement-du-cabinet-facturation.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Continuer', nouvelle=True),
          "cabinets.md l. 99 et l. 102", ['1:A-creation-etape-4'],
          [NIC, "VIL", "Je facture moi-même ici", "Créer l'établissement"], ["Revente d'articles", "Caisse personnelle", "20,00 €"],
          [("Retour", "depart")]),
]
LOTS['W28b'] = dict(lot='W28b', objet="Administration de la société de Cabinet Exemple : menus sans « Les caisses », « Achats et dépenses » ni « Fournisseurs » ; « À faire » sans la ligne des identifiants ; SIRET justes ; création d'un établissement du cabinet en trois étapes, sans activité ni caisse.",
                    apres_le_lot="aucun (W27 est annulé)", ecrans=ecr, pages_a_corriger=pages, **COMMUN)

# ================================================================== W28c · inscription d'un cabinet
DEL1, DEL2 = '002 619 419 00019', '002 619 419 00027'
pages = [pac('W28c-C%d' % (i + 1), c, '', "Inscription d'un cabinet : l'étape 5 de la barre des étapes s'appelle « Votre facturation » au lieu de « Votre vente » ; rien d'autre ne change.",
             "inscription-et-verification.md l. 71", '', dis=["Votre vente"], app=["Votre facturation"])
         for i, c in enumerate(['images-module-2/A2-inscription-cabinet.html', 'images-module-2/A2-cabinet-code.html'])]
ecr = [
    ecran('W28c-1', 'NC11-inscription-cabinet-vos-etablissements', 'images-module-1d',
          "Page du lien d'inscription de Cabinet Delmas Expertise (SIREN 002 619 419), étape 4 « Établissements » : les établissements actifs lus au répertoire Sirene, le siège « Nantes · Notre-Dame », SIRET " + DEL1 + ", 21 rue Notre-Dame, 44000 Nantes, coché d'avance, et « Saint-Nazaire », SIRET " + DEL2 + ", non coché ; un code par établissement coché ; aucune case d'activité ; étape 5 « Votre facturation ».",
          '', dep('images-module-2/A2-inscription-cabinet.html', "futur propriétaire de Cabinet Delmas Expertise (avant son compte)", "« Continuer », puis l'étape du propriétaire et le lien de l'e-mail"),
          "inscription-et-verification.md l. 71 ; activites-et-limites.md l. 18", ['2:L1-lien-etablissements'],
          [DEL1, DEL2, "Votre facturation"], ["Revente d'articles", "Votre vente", "Caisse personnelle"],
          [("Continuer", "NC12-inscription-cabinet-votre-facturation")]),
    ecran('W28c-2', 'NC12-inscription-cabinet-votre-facturation', 'images-module-1d',
          "Étape 5 « Votre facturation » : pour l'établissement coché (Nantes · Notre-Dame), la case « Je facture moi-même ici », mot de passe redemandé ; ni caisse personnelle, ni ticket, ni vente sans stock ; une phrase dit qu'aucune facture réelle ne s'émet avant la validation de la société.",
          '', dep('images-module-1d/NC11-inscription-cabinet-vos-etablissements.html', "futur propriétaire de Cabinet Delmas Expertise (avant son compte)", 'Continuer', nouvelle=True),
          "inscription-et-verification.md l. 71 ; comptes-et-equipe.md l. 33", ['2:L2-lien-vente'],
          ["Je facture moi-même ici", "Votre facturation", "Nantes"], ["Je vends moi-même ici", "Vendre sans stock", "Votre vente"],
          [("Continuer", "NC13-inscription-cabinet-confirmation"), ("Retour", "depart")]),
    ecran('W28c-3', 'NC13-inscription-cabinet-confirmation', 'images-module-1d',
          "Étape 6 « Confirmation » : récapitulatif de Cabinet Delmas Expertise (SIREN 002 619 419, code d'activité 69.20Z), l'établissement Nantes · Notre-Dame (SIRET " + DEL1 + ") sans activité, « Votre facturation » : « Je facture moi-même ici » ; la case qui dit que le type « Cabinet d'expertise comptable » sera définitif ; le courrier recommandé au représentant légal.",
          '', dep('images-module-1d/NC12-inscription-cabinet-votre-facturation.html', "futur propriétaire de Cabinet Delmas Expertise (avant son compte)", 'Continuer', nouvelle=True),
          "inscription-et-verification.md l. 71", ['2:L3-lien-confirmation'],
          ["002 619 419", DEL1, "Votre facturation", "définitif"], ["Revente d'articles", "Votre vente", "Caisse personnelle"],
          [("Retour", "depart")]),
]
LOTS['W28c'] = dict(lot='W28c', objet="Inscription d'un cabinet d'expertise comptable : étape « Votre facturation », établissements sans activité ni caisse (Cabinet Delmas Expertise).",
                    apres_le_lot="aucun (W27 est annulé)", ecrans=ecr, pages_a_corriger=pages, **COMMUN)

# ================================================================== W28d · honoraires du cabinet (art. 24)
ANC = "Honoraires complémentaires · attestation de présentation"
NOUV = "Travail en plus · attestation de présentation"
pages = []
AJOUTS = ["Ajouter des honoraires", "Préciser et émettre", "Mises de côté", "Rentabilité"]
PHRASE = "La phrase sous le titre perd sa citation de règle ; « autorisé à y vendre » devient « autorisé à y facturer »."
AJ = (" Au-dessus de la liste : le bouton « Ajouter des honoraires » (il ouvre NC16) et les onglets « À émettre », « Mises de côté » (NC17)"
      " et « Rentabilité » (NC19) ; sur la ligne « À préciser » de 0641 Mobile Express, « Émettre » devient « Préciser et émettre » (il ouvre NC18).")
def honor(ident, c, who, extra_dis=(), extra_app=(), extra=''):
    pages.append(pac(ident, c, who,
        "La ligne du dossier 0427 Atelier Morel de novembre 2027 (450,00 € HT) se dit « " + NOUV + " » : un honoraire complémentaire, au sens de la loi, est lié à un résultat ; celui-ci est un travail en plus, convenu par écrit." + extra,
        "production-comptable-du-cabinet.md l. 28 ; equipe-du-cabinet.md l. 67", '', dis=[ANC] + list(extra_dis), app=[NOUV] + list(extra_app)))
for pre in ('images-module-17/', 'images-module-1d/images-module-17-'):
    k = 'L' if pre.startswith('images-module-17/') else 'L1d'
    honor('W28d-%s-liste' % k, pre + 'N17.5-honoraires-a-facturer-liste.html', CLAIRE,
          ["production-comptable-du-cabinet.md", "autorisé à y vendre"], ["autorisé à y facturer"] + AJOUTS, " " + PHRASE + AJ)
    honor('W28d-%s-emettre' % k, pre + 'N17.5-honoraires-emettre-une-facture.html', CLAIRE, (), AJOUTS, AJ + " (au fond de la fenêtre)")
    honor('W28d-%s-lecture' % k, pre + 'N17.5-honoraires-lecture-sans-droit-de-vendre.html', PAUL,
          ["Votre rôle ne permet pas d'émettre une facture dans l'établissement de facturation."],
          ["Vous n'êtes pas autorisé à facturer dans Cabinet Exemple · Lyon 2e", "Ajouter des honoraires", "Mises de côté", "Rentabilité"],
          " Le message du bas devient « Vous n'êtes pas autorisé à facturer dans Cabinet Exemple · Lyon 2e : le propriétaire du cabinet vous le coche dans « Équipe de l'établissement ». ». Paul R., chef de mission, saisit et lit les honoraires de ses dossiers : au-dessus de la liste, le bouton « Ajouter des honoraires » et les onglets « À émettre », « Mises de côté » et « Rentabilité » ; aucune ligne n'a « Émettre », « Préciser et émettre » ni « Mettre de côté ».")
honor('W28d-L-cote', 'images-module-17/N17.5-honoraires-mettre-de-cote.html', CLAIRE, (), AJOUTS, AJ + " (au fond de la fenêtre)")
honor('W28d-L-apres', 'images-module-17/N17.5-honoraires-facturer-apres-emission-cinq-factures.html', CLAIRE,
      ["production-comptable-du-cabinet.md", "autorisé à y vendre"], ["autorisé à y facturer"] + AJOUTS, " " + PHRASE + AJ)
for ident, c in (('W28d-X1', 'images-module-09-exemples/X9.4-facture-recue-honoraires.html'),
                 ('W28d-X1d', 'images-module-1d/images-module-09-exemples-X9.4-facture-recue-honoraires.html'),
                 ('W28d-X2', 'images-module-09-exemples/X9.4-charge-honoraires.html')):
    pages.append(pac(ident, c, 'Mobile Express (facture reçue de Cabinet Exemple)',
        "Sur la facture FAC-CAB-2027-000294 de Cabinet Exemple à SAS Mobile Express et ce qui la reprend, « Honoraires complémentaires » devient « Travail en plus » (« Travail en plus de novembre 2027 », « Travail en plus, novembre 2027 : tenue de la comptabilité de Montreuil · Croix-de-Chavaux ») : sur une mission de tenue, la loi interdit l'honoraire lié à un résultat ; montants inchangés (450,00 € HT, 90,00 € de TVA, 540,00 € TTC).",
        "production-comptable-du-cabinet.md l. 28", '', dis=["Honoraires complémentaires"], app=["Travail en plus"]))
# montants
TP = r2(D('6.5') * D('92.00')); TVA_TP = r2(TP * D('0.20'))
TEP = D('250.00'); TVA_TEP = r2(TEP * D('0.20'))
RENT_HT, RENT_H = D('9790.00'), D('118.4')
RENT_PH = r2(RENT_HT / RENT_H)
ecr = [
    ecran('W28d-1', 'NC16-honoraires-ajouter-des-honoraires-fenetre', 'images-module-1d',
          "Fenêtre « Ajouter des honoraires » ouverte sur la liste : dossier 0427 Atelier Morel, mission « Présentation des comptes » de la lettre en vigueur, période décembre 2027 ; nature « Travail en plus, convenu par écrit » choisie ; libellé « Attestation de chiffre d'affaires pour la banque », " + e(TEP) + " HT, TVA 20 % " + e(TVA_TEP) + ", " + e(TEP + TVA_TEP) + " TTC ; « Accord écrit du client » : date 02/12/2027 et pièce jointe ; l'autre nature, « Honoraire lié à un résultat », est grisée pour cette mission, avec sa raison : « Pas sur une mission de tenue, de révision ou d'attestation des comptes, ni sur ce qui sert à l'impôt ou aux cotisations du client (ordonnance n° 45-2138, art. 24). » ; « Annuler » et « Ajouter ».",
          CLAIRE, dep('images-module-17/N17.5-honoraires-a-facturer-liste.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Ajouter des honoraires'),
          "production-comptable-du-cabinet.md l. 28 ; equipe-du-cabinet.md l. 67", ['17:N17.5-honoraires-mettre-de-cote'],
          ["Travail en plus", "Honoraire lié à un résultat", "art. 24", "Accord écrit", e(TEP)], ["Honoraires complémentaires"],
          [("Annuler", "depart"), ("Ajouter", "affichage")]),
    ecran('W28d-2', 'NC17-honoraires-mises-de-cote', 'images-module-1d',
          "Onglet « Mises de côté » de « Honoraires à facturer » : la ligne 0641 Mobile Express, novembre 2027, temps passé 6,5 h à 92,00 € (" + e(TP) + " HT), mise de côté par Claire D. le 03/12/2027 avec son motif ; « Remettre à facturer » ; rien ne s'efface.",
          CLAIRE, dep('images-module-17/N17.5-honoraires-mettre-de-cote.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Mettre de côté, puis l’onglet « Mises de côté »'),
          "production-comptable-du-cabinet.md l. 28", ['17:N17.5-honoraires-a-facturer-liste'],
          ["Mises de côté", "Remettre à facturer", e(TP), "Mobile Express"], ["Honoraires complémentaires"]),
    ecran('W28d-3', 'NC18-honoraires-preciser-et-emettre-fenetre', 'images-module-1d',
          "Fenêtre « Préciser et émettre » sur la ligne « À préciser » 0641 Mobile Express, novembre 2027 : les saisies de temps de la période (personne, date, durée, tâche), 6,5 h au total, heures facturées confirmées 6,5 h au taux de la lettre de mission 92,00 € : " + e(TP) + " HT, TVA 20 % " + e(TVA_TP) + ", " + e(TP + TVA_TP) + " TTC ; libellé ; « Émettre la facture », par un compte autorisé à facturer dans Cabinet Exemple · Lyon 2e.",
          CLAIRE, dep('images-module-17/N17.5-honoraires-a-facturer-liste.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Préciser et émettre (ligne « À préciser » de Mobile Express)'),
          "production-comptable-du-cabinet.md l. 28", ['17:N17.5-honoraires-emettre-une-facture'],
          [e(TP), e(TVA_TP), e(TP + TVA_TP), "6,5 h"], ["Honoraires complémentaires"],
          [("Annuler", "depart")]),
    ecran('W28d-4', 'NC19-honoraires-rentabilite-du-cabinet', 'images-module-1d',
          "Onglet « Rentabilité » de « Honoraires à facturer », vu par Claire D. : un choix « Dossier » (« Tous les dossiers » ou un dossier), ici « 0427 Atelier Morel », et « Exercice 2027 » ; une ligne par mission ou forfait de la lettre de mission : « Forfait commun · Présentation des comptes annuels, Paie et DSN, Juridique annuel », " + e(RENT_HT) + " HT facturés (11 factures de 890,00 € HT, avoirs déduits : aucun), 118,4 h saisies (81,5 h + 25,9 h + 11 h, comme R17.4), rentabilité " + e(RENT_PH) + " HT par heure, calculée à la lecture ; sans taux horaire, salaire ni détail par membre ; une phrase dit que le propriétaire lit tout le cabinet, le signataire et le chef de mission leurs dossiers.",
          CLAIRE, dep('images-module-17/N17.5-honoraires-a-facturer-liste.html', 'Claire D. (propriétaire de Cabinet Exemple)', 'Onglet « Rentabilité »'),
          "equipe-du-cabinet.md l. 43 et l. 46 ; production-comptable-du-cabinet.md l. 28", ['17:R17.4-mission-chef-de-mission'],
          ["Rentabilité", e(RENT_HT), "118,4 h", e(RENT_PH) + " HT par heure", "Atelier Morel"], ["Honoraires complémentaires", "taux horaire", "Salaire", "Inès B."]),
]
LOTS['W28d'] = dict(lot='W28d', objet="Honoraires du cabinet selon l'art. 24 de l'ordonnance n° 45-2138 : travail en plus distinct de l'honoraire lié à un résultat ; « Ajouter des honoraires », mises de côté, préciser et émettre, rentabilité ; « autorisé à facturer ».",
                    apres_le_lot="W26 (aucune page commune)", ecrans=ecr, pages_a_corriger=pages, **COMMUN)

MENUS_NOUVELLES = {'W28a-1': PANNEAU, 'W28a-2': PANNEAU, 'W28a-5': PANNEAU, 'W28a-6': PANNEAU, 'W28a-7': PANNEAU, 'W28a-8': PANNEAU, 'W28a-9': PANNEAU,
                   'W28b-1': ADMIN, 'W28b-2': ADMIN, 'W28b-3': ADMIN}
for d_ in LOTS.values():
    for e_ in d_['ecrans']:
        if e_['id'] in MENUS_NOUVELLES:
            e_['menu_cible'] = MENUS_NOUVELLES[e_['id']]
EN_ATTENTE = ["images-module-24/N24.1-abonnement-cabinet.html", "images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html",
              "images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple.html", "images-module-24/N24.1-fenetre-passer-annee-cabinet-exemple-apres.html",
              "images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple.html", "images-module-24/N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres.html",
              "images-module-24/N24.1-onglet-factures-piliqi-cabinet-exemple.html", "images-module-1d/images-module-24-N24.1-abonnement-cabinet.html",
              "images-module-1d/images-module-24-N24.1-abonnement-cabinet-espace-du-cabinet.html", "images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html", "images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html",
              "site-public/SP6-cabinets.html (bloc de l'abonnement)",
              "NC14 (accueil du cabinet avant la validation, carte « Votre formule ») : non dessiné"]
LOTS['W28a']['en_attente'] = {'raison': "Abonnement d'un cabinet : page à part et carte des fonctions décidées par l'éditeur, à leur propre lot ; ces pages ne se touchent pas dans W28 et la porte ne les compte pas. Le lot de l'abonnement des cabinets tranche l'Essentielle, qui n'ajoute pour un cabinet que des devis qu'il n'a pas : ne pas la proposer à un cabinet (Simple, Étendue, Complète), ou, avec la carte, ne pas lui montrer la case des devis en ligne. La fenêtre « Changer votre formule et vos options » d'un cabinet (N24.1-fenetre-changer-votre-formule-vos-options-cabine et sa page « après ») montre encore des fonctions qui ne servent pas à un cabinet et « 30 à 490 » factures en plus (480 aujourd'hui) : elle attend ce même lot.", 'pages': EN_ATTENTE}

# ------------------------------------------------------------------ vérification et écriture
err = []
for lot, d in LOTS.items():
    for p in d['pages_a_corriger']:
        c = p['chemin']
        if not os.path.isfile(EC + c):
            err.append('%s absent %s' % (p['id'], c)); continue
        v = visible(lire(c))
        for x in p['doit_disparaitre']:
            if x['texte'] not in v:
                err.append('%s : « %s » absent de %s' % (p['id'], x['texte'], c))
        for x in p['doit_apparaitre']:
            if x['texte'] in v:
                err.append('%s : « %s » déjà sur %s' % (p['id'], x['texte'], c))
        if p.get('menu_cible'):
            m = [n(x) for x in (menu_de(c) or [])]
            cible = [n(x) for x in p['menu_cible']]
            if m[:len(cible)] == cible:
                err.append('%s : le menu est déjà le menu cible' % p['id'])
        # variantes : celles de même texte visible ont leur entrée, les autres sont figées
        corr = {q['chemin'] for dd in LOTS.values() for q in dd['pages_a_corriger']}
        p['figees'] = [x for x in variantes(c) if x not in corr]
        for x in variantes(c):
            if x in corr or x == c:
                continue
            if visible(lire(x)) == v:
                err.append('%s : la variante %s a le même texte et n’est pas corrigée' % (p['id'], x))
    for e_ in d['ecrans']:
        if os.path.isfile(EC + e_['dossier'] + '/' + e_['page_nouvelle'] + '.html'):
            err.append('%s : la page nouvelle existe déjà' % e_['id'])
        dp = e_['depart']
        if not dp.get('nouvelle') and not os.path.isfile(EC + dp['chemin']):
            err.append('%s : départ absent %s' % (e_['id'], dp['chemin']))
    for r in d.get('pages_a_retirer', []):
        if not os.path.isfile(EC + r['chemin']):
            err.append('à retirer absent %s' % r['chemin'])
    json.dump(d, open(W + 'lots/%s.json' % lot, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n'.join(err) if err else 'consignes vérifiées : 0 écart')
for lot, d in LOTS.items():
    print(lot, len(d['ecrans']), 'nouvelles,', len(d['pages_a_corriger']), 'à corriger,', len(d.get('pages_a_retirer', [])), 'à retirer')
