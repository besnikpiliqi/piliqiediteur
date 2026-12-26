"""Génère parties/04/decisions.json à partir de inventaire.json (partie 04).
Usage : python3 -I outils/generer.py   (depuis moteur/)
Les décisions sont calculées par élément, puis regroupées en règles (par clé)
quand tous les éléments « à décider » d'une clé reçoivent la même décision."""
import json, re, sys, collections

RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/04/'
inv = json.load(open(RACINE + 'inventaire.json'))
PAGES = {p['page']: p for p in inv['pages']}

CLI_LIST = 'E4.1-clients-exporter-importer-et-statut'
CLI_PRO = 'E4.3-fiche-client-professionnel'
CLI_PART = 'E4.3-fiche-client-particulier-menu'
CLI_UE = 'E4.3-fiche-client-verifications-vies'
CLI_ARCH = 'E4.3-fiche-client-archivee'
CLI_ANON = 'E4.3-fiche-client-anonymisee'
NEW_CLI = 'E4.2-creer-client-particulier'
SERV_LIST = 'E4.5-services-exporter-importer-et-categories'
NEW_SERV = 'E4.6-nouveau-service-ou-taxe'
FOURN_LIST = 'E4.7-fournisseurs-colonne-siren-et-pays'
NEW_FOURN = 'E4.8-nouveau-fournisseur-siren-et-pays'
FICHE_FOURN = 'E4.8-fiche-fournisseur-de-l-etablissement'
FACT = 'E4.10-creer-facture-adresse-et-reference'
ACH = 'E4.11-nouvelle-facture-d-achat-fournisseur'
DASH = 'E4.1-a-faire-fiches-a-anonymiser'
SOC_LIST = 'N4.1-fournisseurs-de-la-societe'
SOC_ARCH = 'N4.1-fournisseurs-de-la-societe-archives'
SOC_NEW = 'N4.1-nouveau-fournisseur'
SOC_FICHE = 'N4.2-fiche-fournisseur-de-la-societe'
SOC_FICHE_ARCH = 'N4.2-fiche-fournisseur-de-la-societe-archive'
SOC_ARCHIVER = 'N4.2-archiver-un-fournisseur'
ADM_FICHE = 'N4.2-fiche-fournisseur-administrateur'

H_FACT_LISTE = '06:E6.2-factures-nature-et-recherche'
H_FACT_FICHE = '06:E6.3-fiche-facture-acomptes-deduits'
H_TICKET = '06:E6.3-fiche-ticket-transformer-et-reimprimer'
H_PAIEMENT = '06:E6.5-fiche-paiement-recu'
H_DEVIS_LISTE = '07:E7.1-devis-colonne-envoi'
H_DEVIS_FICHE = '07:E7.2-fiche-devis-envoye-envois'
H_DEVIS_NEW = '07:F7.1-creer-devis-natures-et-mentions'
H_DEVIS_ARELANCER = '07:F7.8-devis-tuile-a-relancer'
H_ACH_LISTE = '05:E5.4-liste-achats'
H_ACH_FICHE = '05:E5.6-fiche-achat'
H_ACH_BROUILLON = '05:F5.18-brouillon-chez-un-grossiste'
H_PROD_LISTE = '05:E5.1-liste-produits'
H_PROD_FICHE = '05:E5.2-fiche-produit-mouvements'
H_CHARGES = '10:E10.1-charges-entete-et-tva-du-mois'
H_CONNEXION = '2:C1-connexion'
H_MODIF_PRO = '07:E7.3-fiche-client-cinq-salaries'
H_MODIF_CLI = '07:E7.9-fiche-client-prefere-le-papier'

MENU_HP = {'Factures': FACT, 'Services': SERV_LIST, 'Fournisseurs': FOURN_LIST,
           'Factures d’achat': ACH, 'Clients': CLI_LIST, 'Tableau de bord': DASH}

# page sous la fenêtre (« Fermer », « Annuler », croix)
SOUS_FENETRE = {}
for n in PAGES:
    if n.startswith('N4.1-nouveau-fournisseur'): SOUS_FENETRE[n] = SOC_LIST
    if n.startswith('N4.3-vies-'): SOUS_FENETRE[n] = CLI_UE
    if n.startswith('N4.6-'): SOUS_FENETRE[n] = DASH
SOUS_FENETRE.update({
    SOC_ARCHIVER: SOC_FICHE,
    'N4.4-tgca-et-engagement-stock': 'N4.4-tgca-et-engagement-stock',
    'N4.4-tgca-sans-numero': 'N4.4-tgca-sans-numero',
    'N4.4-tgca-annuler-un-engagement': 'N4.4-tgca-et-engagement-stock',
    'N4.5-donnees-personnelles-du-client': CLI_PART,
    'N4.5-anonymiser-la-fiche': CLI_PART,
    'N4.7-importer-des-clients-fichier': CLI_LIST,
    'N4.7-importer-des-clients-fichier-refuse': CLI_LIST,
    'N4.7-importer-des-clients-apercu': CLI_LIST,
    'N4.7-importer-des-clients-resultat': CLI_LIST,
    'N4.7-importer-des-services-apercu': SERV_LIST,
    'N4.7-importer-des-fournisseurs-apercu': SOC_LIST,
    'E4.3-fiche-client-reprendre-l-identite': 'E4.3-fiche-client-reprendre-l-identite',
    'E4.4-creation-rapide-d-un-client': FACT,
})


def R(e):
    return json.loads(e['data_r']) if e.get('data_r') else {}


def P(cible, raison, plus_proche=False):
    d = {'decision': 'page', 'cible': cible, 'raison': raison}
    if plus_proche: d['au_plus_proche'] = True
    return d


def H(cible_hors, raison):
    return {'decision': 'hors', 'cible_hors': cible_hors, 'raison': raison}


def A(raison):
    return {'decision': 'affichage', 'raison': raison}


def D(ecran, raison):
    return {'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison}


def S(raison):
    return {'decision': 'sans_effet', 'raison': raison}


def fiche_client(x):
    """Fiche dessinée pour le client de la route x (cl1 SAS Nettoyage ; cp0 Camille Roux ; clue Atelier Bruxelles)."""
    if x == 'cl1': return CLI_PRO, 'la fiche dessinée de ce client'
    if x == 'cp0': return CLI_PART, 'la fiche dessinée de ce client'
    if x == 'clue': return CLI_UE, 'la fiche dessinée de ce client'
    if x and x.startswith('cp'):
        return CLI_PART, 'la fiche d’un particulier (Camille Roux), même écran avec les données d’un autre client : aucune fiche dessinée pour celui-ci'
    return CLI_PRO, 'la fiche d’un professionnel (SAS Nettoyage Pro Est), même écran avec les données d’un autre client : aucune fiche dessinée pour celui-ci'


def decide(p, e):
    page = p['page']; zone = e['zone']; lib = e['libelle']; da = e.get('data_a') or ''
    r = R(e); t = r.get('t'); x = r.get('x'); f = r.get('f'); ed = r.get('e')
    compte = p['compte']
    soc = compte.startswith(('SH', 'AM'))
    l = lib.lower()

    # ---------- menu ----------
    if zone == 'menu':
        if compte.startswith('HP') and lib == 'Factures':
            return H(H_FACT_LISTE, 'entrée « Factures » : la liste des factures du même compte (Montreuil), dessinée en partie 06 ; la partie 04 ne montre que des formulaires de création sous cette entrée')
        if compte.startswith('HP') and lib == 'Factures d’achat':
            return H(H_ACH_LISTE, 'entrée « Factures d’achat » : la liste du même compte (Montreuil), dessinée en partie 05 ; la partie 04 ne montre que des formulaires de création sous cette entrée')
        if compte.startswith('HP') and lib in MENU_HP:
            return P(MENU_HP[lib], 'entrée « %s » : la page de la partie du même compte qui la montre (menu actif), hors fenêtre' % lib)
        if compte.startswith('RD'):
            return H(None, 'compte vendeur (R. Diallo, Montreuil) : aucune page de ce compte pour « %s » dans aucune partie vue ; règle 7 : jamais la page d’un autre compte' % lib)
        if compte.startswith('CD'):
            return H(None, 'compte de la société Cabinet Exemple : aucune page de ce compte pour cette entrée dans la partie (règle 7 : jamais la page d’un autre compte)')
        return None

    if zone not in ('contenu', 'fenetre'):
        return None

    # ---------- fenêtres : fermer / annuler / croix ----------
    if zone == 'fenetre' and da in ('', 'mclose') and l in ('fermer', 'annuler'):
        if page.startswith(('E4.12', 'F4.12')):
            return H(H_CHARGES, 'la page des charges sous la fenêtre « Ajouter une charge », dessinée en partie 10 pour le même compte')
        cible = SOUS_FENETRE.get(page)
        if cible is None: return None
        if page == 'N4.5-anonymiser-la-fiche' and l == 'annuler':
            return P('N4.5-donnees-personnelles-du-client', 'refuser l’anonymisation : retour à la fenêtre « Données personnelles » ouverte juste avant')
        if cible == page:
            return P(CLI_PRO, 'fermer : la fiche sous la fenêtre n’est pas dessinée ; l’état le plus proche est la fiche d’un professionnel (même disposition, mêmes montants)', True)
        if page.startswith('N4.4-') and cible != page:
            return P(cible, 'annuler l’annulation : retour à la fenêtre TGCA et engagement stock, état le plus proche', True)
        if page == 'E4.4-creation-rapide-d-un-client':
            return P(cible, 'fermer la création rapide : le formulaire « Créer Facture » dessiné dessous (même client choisi)')
        return P(cible, 'fermer : la page sous la fenêtre (même fond que la fenêtre)')

    # ---------- fenêtre : autres boutons ----------
    if zone == 'fenetre':
        # charges
        if page.startswith(('E4.12', 'F4.12')):
            if da in ('chgladd', 'chgldel'): return A('ajoute ou retire une ligne de taux de TVA dans la fenêtre : affichage seul')
            if l.startswith('enregistrer'): return H(H_CHARGES, 'enregistrer la charge : la grille des charges avec la nouvelle charge « à valider », dessinée en partie 10')
            return None
        if page == SOC_ARCHIVER and l == 'archiver':
            return P(SOC_FICHE_ARCH, 'confirmer l’archivage : la fiche du fournisseur archivée')
        if page.startswith('N4.1-nouveau-fournisseur') and l == 'enregistrer':
            if page == SOC_NEW:
                return P(SOC_LIST, 'enregistrer le fournisseur : la liste des fournisseurs de la société (les trois refus sont des états de cette même fenêtre)')
            return P(page, 'enregistrer de nouveau avec la même saisie : le même refus reste affiché (cette page)')
        if page.startswith('N4.3-vies-'):
            if l == 'vérifier':
                return P('N4.3-vies-valide', 'lancer la vérification VIES : la réponse « valide » (parcours principal ; les autres réponses sont des états dessinés de la même fenêtre)')
            if l == 'vérifier de nouveau':
                if page == 'N4.3-vies-indisponible':
                    return P('N4.3-vies-valide', 'relancer la vérification quand VIES est indisponible : la réponse « valide » au nouvel essai')
                return P(page, 'revérifier le même numéro : la même réponse, cette page')
        if page.startswith('N4.4-'):
            if l == 'enregistrer le n°': return P('N4.4-tgca-et-engagement-stock', 'enregistrer le n° TGCA : la fenêtre avec le numéro enregistré')
            if l == 'noter un engagement': return P('N4.4-tgca-et-engagement-stock', 'noter un engagement : la fenêtre avec les engagements du client')
            if l == 'annuler l’engagement': return P('N4.4-tgca-et-engagement-stock', 'engagement annulé : la fenêtre TGCA et engagement stock (état le plus proche)', True)
            if l == 'garder l’engagement': return P('N4.4-tgca-et-engagement-stock', 'garder l’engagement : retour à la fenêtre TGCA et engagement stock')
        if page == 'N4.5-donnees-personnelles-du-client':
            if l == 'anonymiser la fiche': return P('N4.5-anonymiser-la-fiche', 'anonymiser la fiche : la fenêtre de confirmation')
            if l == 'exporter ses données': return A('télécharge l’export des données de la personne : un fichier, aucun autre écran dessiné')
        if page == 'N4.5-anonymiser-la-fiche' and l == 'anonymiser la fiche':
            return P(CLI_ANON, 'confirmer : la fiche du client anonymisée')
        if page.startswith('N4.6-'):
            if l == 'tout cocher': return A('« Tout cocher » ne change que l’affichage (cases) et n’appelle pas le serveur (note de la page)')
            if l == 'garder': return P('N4.6-fiches-a-anonymiser', 'garder la fiche : elle sort de la liste pour un an ; la liste, mêmes écrans (état dessiné le plus proche)', True)
            if l == 'anonymiser les fiches cochées': return P('N4.6-fiches-a-anonymiser-vide', 'anonymiser les fiches cochées : plus aucune fiche à anonymiser')
        if page.startswith('N4.7-importer-des-clients'):
            if l.startswith('télécharger le modèle'): return A('télécharge le modèle CSV : un fichier, aucun autre écran')
            if l == 'choisir un fichier': return P('N4.7-importer-des-clients-apercu', 'fichier choisi : l’aperçu de l’étape 2 (le fichier refusé est un autre état de l’étape 1)')
            if l == 'annuler': return P(CLI_LIST, 'annuler l’import : la liste des clients sous la fenêtre')
            if l.startswith('importer 3 fiches'): return P('N4.7-importer-des-clients-resultat', 'importer : le résultat, étape 3')
            if l == 'télécharger le rapport': return A('télécharge le rapport d’import : un fichier, aucun autre écran')
        if page == 'N4.7-importer-des-services-apercu' and l.startswith('importer 2 services'):
            return P(SERV_LIST, 'importer les services : la liste des services')
        if page == 'N4.7-importer-des-fournisseurs-apercu' and l.startswith('importer 2 fiches'):
            return P(SOC_LIST, 'importer les fournisseurs : la liste des fournisseurs de la société')
        if page == 'E4.3-fiche-client-reprendre-l-identite' and l.startswith('reprendre l’identité'):
            return P(CLI_PRO, 'reprendre l’identité du dossier : la fiche du client sans fenêtre n’est pas dessinée pour ce compte ; l’état le plus proche est la fiche d’un professionnel (même client, SAS Nettoyage Pro Est)', True)
        if page == 'E4.4-creation-rapide-d-un-client' and l == 'créer':
            return P(FACT, 'créer le client : retour au formulaire « Créer Facture » avec ce client choisi')
        return None

    # ---------- contenu ----------
    # affichage pur (data-a)
    if da in ('clf', 'cltri', 'clcols', 'clmenu', 'clmenu2', 'pvclpick', 'pvclcherche', 'clsom', 'pvprod', 'pvserv', 'chsc', 'chdel', 'achlot'):
        motifs = {'clf': 'filtre de la liste', 'cltri': 'tri de la liste', 'clcols': 'choix des colonnes',
                  'clmenu': 'menu « ⋯ » de la ligne', 'clmenu2': 'menu « ⋯ » de la fiche',
                  'pvclpick': 'liste de choix du client', 'pvclcherche': 'recherche d’un client',
                  'clsom': 'étape du formulaire', 'pvprod': 'ligne produit ajoutée au document',
                  'pvserv': 'ligne service ajoutée au document', 'chsc': 'saisie des chiffres de la pièce',
                  'chdel': 'retire la pièce de la liste de saisie', 'achlot': 'ligne de lot ajoutée'}
        return A(motifs[da] + ' : ne change que l’affichage, n’appelle pas le serveur')
    if da == 'pvautre':
        return P(page, '« Créer & Ajouter un autre » : le même formulaire vide (cette page)')
    if da == 'clencore':
        return P(page, '« Créer & Ajouter un autre » : le même formulaire vide (cette page)')
    if da == 'clann':
        return P(CLI_LIST, 'annuler la création : la liste des clients')
    if da == 'clnew':
        return P(NEW_CLI, 'nouveau client : le formulaire « Créer Client »')
    if da == 'clvies':
        return P('N4.3-vies-avant', 'vérifier sur VIES : la fenêtre, avant la réponse')
    if da == 'clvente':
        if l == 'nouvelle facture':
            return P(FACT, 'nouvelle facture depuis la fiche : le formulaire « Créer Facture » (client déjà choisi)')
        return H(H_DEVIS_NEW, 'nouveau devis depuis la fiche : le formulaire « Créer Devis », dessiné en partie 07')
    if da == 'pvclnew':
        if page == 'E4.4-creation-rapide-d-un-client':
            return P(page, '« Créer » le client : la fenêtre « Création rapide d’un client » (cette page)')
        return P('E4.4-creation-rapide-d-un-client', 'créer un client depuis le document : la fenêtre « Création rapide d’un client »')
    if da == 'umout':
        return H(H_CONNEXION, 'déconnexion : l’écran de connexion, dessiné en partie 2')
    if da == 'achann':
        return H(H_ACH_LISTE, 'annuler la facture d’achat : la liste des factures d’achat, dessinée en partie 05')
    if da == 'foarch':
        return S('« Archiver » est retiré de l’établissement par la correction F4.2 ; seul la société archive un fournisseur')
    if da == 'chadd':
        return P('E4.12-charges-fournisseur-de-la-societe', 'ajouter une charge : la fenêtre « Ajouter une charge » (cette page, ouverte sur le champ « Fournisseur »)')
    if da == 'chcase':
        return H(None, 'case d’une charge de la grille : le détail de la charge, dessiné en partie 10 / 09 sans page sûre pour cette case')
    if da == 'chtypes' or da == 'chtyadd' or da == 'chtydel':
        return H(None, 'gestion des types de charge : écran dessiné en partie 10 (types de charge) sans page sûre')
    if da == 'chetat':
        return A('télécharge l’état des charges : un fichier, aucun autre écran')
    if da == 'chview':
        return H(None, 'aperçu de la pièce d’une charge : dessiné en partie 10 / 20 sans page sûre')

    # libellés sans data-a
    if l in ('exporter', 'importer des services'.replace('importer des services', 'exporter')):
        return A('télécharge un export : un fichier, aucun autre écran dessiné')
    if l == 'importer des clients' or l == 'importer des clients : le modèle':
        return P('N4.7-importer-des-clients-fichier', 'importer des clients : la fenêtre de l’étape 1, le fichier (le modèle s’y télécharge)')
    if l == 'importer des services':
        return P('N4.7-importer-des-services-apercu', 'importer des services : la fenêtre d’import des services (seul état dessiné : l’aperçu)', True)
    if l == 'le modèle à télécharger':
        return A('télécharge le modèle CSV : un fichier, aucun autre écran')
    if l in ('siren ↕', 'fournisseur ↕', 'n° de tva ↕', 'créée dans ↕', 'achats de l’année ↕'):
        return A('tri de la liste : ne change que l’affichage, n’appelle pas le serveur')
    if l == 'actifs' and page == SOC_ARCH:
        return P(SOC_LIST, 'filtre « Actifs » : la liste des fournisseurs actifs')
    if l.startswith('fournisseurs') and 'non archivés' in l:
        return P(SOC_LIST, 'tuile « Fournisseurs non archivés » : la liste des fournisseurs actifs')
    if l.startswith('sas nettoyage pro est (ancienne fiche)'):
        return P(CLI_ARCH, 'lien vers l’ancienne fiche archivée du doublon')
    if l == 'reprendre l’identité du dossier' and zone == 'contenu':
        return P(page, 'reprendre l’identité du dossier : la fenêtre ouverte sur cette fiche (cette page)')
    if l == 'données personnelles':
        return P('N4.5-donnees-personnelles-du-client', 'menu « ⋯ » : la fenêtre des données personnelles de ce client (Camille Roux)')
    if l == 'restaurer':
        if page == CLI_ARCH:
            return P(CLI_PRO, 'restaurer ce client : sa fiche active, mêmes chiffres')
        return P(SOC_LIST, 'restaurer le fournisseur : la liste des fournisseurs actifs (même écran, un fournisseur de plus)')
    if l == 'archiver' and page == CLI_PART:
        return P(CLI_ARCH, 'archiver le client : une fiche archivée (celle d’un autre client dessiné, même écran)')
    if l == 'créer' and page.startswith('E4.2-creer-client'):
        if page in ('E4.2-creer-client-refus', 'E4.2-creer-client-siren-inexistant'):
            return P(page, 'créer avec cette saisie : le même refus reste affiché (cette page)')
        if page == 'E4.2-creer-client-union-europeenne':
            return P(CLI_UE, 'créer le client de l’Union : sa fiche (Atelier Mobile Bruxelles SRL)')
        if page == NEW_CLI:
            return P(CLI_PART, 'créer le particulier : sa fiche de particulier')
        return P(CLI_PRO, 'créer le professionnel : sa fiche de professionnel')
    if l == 'créer' and page == 'F4.11-client-numero-xi-et-grece':
        return P(CLI_PRO, 'créer le professionnel : sa fiche de professionnel')
    if l == 'créer' and page.startswith(('E4.10-creer-facture', 'E4.4-creation-rapide')):
        return H(H_FACT_FICHE, 'créer la facture (brouillon) : sa fiche, dessinée en partie 06')
    if l == 'créer' and page.startswith('E4.6-nouveau-service'):
        return P(SERV_LIST, 'créer le service : la liste des services')
    if l == 'créer' and page.startswith('E4.8-nouveau-fournisseur'):
        if page == 'E4.8-nouveau-fournisseur-siren-et-pays':
            return P(FICHE_FOURN, 'créer le fournisseur : sa fiche dans l’établissement')
        return P(page, 'créer avec cette saisie : le même refus reste affiché (cette page)')
    if l == 'créer' and page.startswith('E4.11-'):
        return H(H_ACH_FICHE, 'créer la facture d’achat (brouillon) : sa fiche, dessinée en partie 05')
    if l == 'annuler' and page.startswith(('E4.6-', 'E4.8-nouveau')) and not t:
        return None
    if l == 'créer un fournisseur':
        return P(NEW_FOURN, 'créer un fournisseur depuis la facture d’achat : le formulaire « Nouveau fournisseur »')
    if l == 'chercher un fournisseur':
        return A('recherche d’un fournisseur dans la liste de choix : ne change que l’affichage')
    if l == 'reconditionneur atlantique' and page.startswith('E4.11-'):
        return A('fournisseur choisi dans la liste de choix : ne change que l’affichage')
    if l == 'sas nettoyage pro est' and da == 'pvclpick':
        return A('liste de choix du client : ne change que l’affichage')
    if l.startswith('afficher') and t == 'achats':
        return H(H_ACH_FICHE, 'afficher la facture d’achat du fournisseur : sa fiche, dessinée en partie 05')

    if page == DASH and l == 'voir' and not t:
        return P('N4.6-fiches-a-anonymiser', 'carte « Fiches à anonymiser » : la fenêtre de l’« À faire » qui liste les fiches')
    # routes d'écran
    if t == 'clients':
        if ed:
            if x and x.startswith('cp'):
                return H(H_MODIF_CLI, 'modifier ce client : le formulaire « Modifier un client » dessiné en partie 07 (autre client, même écran)')
            return H(H_MODIF_PRO, 'modifier ce client professionnel : le formulaire « Modifier un client professionnel » dessiné en partie 07 (même compte)')
        if x:
            cible, mot = fiche_client(x)
            return P(cible, '%s : %s' % (lib, mot))
        return P(CLI_LIST, 'retour à la liste des clients (écran « Clients »)')
    if t == 'services':
        if x == 'new': return P(NEW_SERV, 'nouveau service : le formulaire « Nouveau service »')
        if x:
            return D('Modification d’un service (le formulaire « Nouveau service » rempli)', 'aucune page ne montre le formulaire de modification d’un service')
        return P(SERV_LIST, 'retour à la liste des services')
    if t == 'fournisseurs':
        if x == 'new':
            return P(NEW_FOURN, 'nouveau fournisseur : le formulaire « Nouveau fournisseur » de l’établissement')
        if x:
            if ed:
                return D('Modification d’un fournisseur de l’établissement (formulaire rempli)', 'aucune page ne montre le formulaire de modification d’un fournisseur')
            return P(FICHE_FOURN, '%s : la fiche d’un fournisseur de l’établissement (Mobilteile Großhandel GmbH), même écran avec les données d’un autre fournisseur' % lib
                     if x != 'fo2' else '%s : la fiche dessinée de ce fournisseur' % lib)
        return P(FOURN_LIST, 'retour à la liste des fournisseurs')
    if t == 'factures':
        if x == 'new': return P(FACT, 'nouvelle facture : le formulaire « Créer Facture »')
        if x:
            if lib.startswith('TK-'):
                return H(H_TICKET, 'ticket de caisse : sa fiche, dessinée en partie 06')
            return H(H_FACT_FICHE, 'fiche d’une facture : dessinée en partie 06')
        return H(H_FACT_LISTE, 'liste des factures (écran « Factures »), dessinée en partie 06')
    if t == 'devis':
        if x == 'new': return H(H_DEVIS_NEW, 'nouveau devis : le formulaire « Créer Devis », dessiné en partie 07')
        if x: return H(H_DEVIS_FICHE, 'fiche d’un devis : dessinée en partie 07')
        if f == 'expirent': return H(H_DEVIS_ARELANCER, 'devis qui expirent : la liste des devis filtrée, dessinée en partie 07')
        return H(H_DEVIS_LISTE, 'liste des devis : dessinée en partie 07')
    if t == 'paiements':
        return H(H_PAIEMENT, 'fiche d’un paiement : dessinée en partie 06')
    if t == 'achats':
        if x == 'new': return P(ACH, 'nouvelle facture d’achat : le formulaire « Nouvelle facture d’achat »')
        if f == 'brouillon': return H(H_ACH_BROUILLON, 'brouillons de facture d’achat : la liste filtrée, dessinée en partie 05')
        return H(H_ACH_LISTE, 'liste des factures d’achat : dessinée en partie 05')
    if t == 'produits':
        if x: return H(H_PROD_FICHE, 'fiche d’un produit : dessinée en partie 05')
        return H(H_PROD_LISTE, 'liste des produits (stock bas) : dessinée en partie 05')

    # liste des fournisseurs de la société (N4.x) : lignes sans route
    if page.startswith(('N4.1-', 'N4.7-importer-des-fournisseurs')) and not t:
        adm = compte.startswith('AM')
        if l == 'voir':
            return P(ADM_FICHE if adm else SOC_FICHE, 'fiche d’un fournisseur de la société : la fiche dessinée (Distrimobile France), même écran avec les données d’un autre fournisseur')
        if l == 'modifier':
            return D('Modification d’un fournisseur de la société (formulaire rempli)', 'aucune page ne montre le formulaire de modification d’un fournisseur de la société')
        if l == 'archiver':
            return P(SOC_ARCHIVER, 'archiver : la fenêtre « Archiver un fournisseur »')
        if l == 'nouveau fournisseur':
            return P(SOC_NEW, 'nouveau fournisseur : la fenêtre « Nouveau fournisseur » de la page de la société')
    if page in (SOC_FICHE, SOC_FICHE_ARCH, SOC_ARCHIVER, ADM_FICHE):
        if l == 'fournisseurs':
            return P(SOC_LIST if page != ADM_FICHE else 'N4.1-fournisseurs-de-la-societe-administrateur', 'retour à la liste des fournisseurs de la société')
        if l == 'modifier':
            return D('Modification d’un fournisseur de la société (formulaire rempli)', 'aucune page ne montre le formulaire de modification d’un fournisseur de la société')
        if l == 'archiver':
            return P(SOC_ARCHIVER, 'archiver : la fenêtre « Archiver un fournisseur »')
    if page in (CLI_ARCH,) :
        pass
    if l == 'modifier':
        if page in (CLI_PART, CLI_ANON) or page.startswith('N4.5-'):
            return H(H_MODIF_CLI, 'modifier ce client : le formulaire « Modifier un client » dessiné en partie 07 (même compte)')
        return H(H_MODIF_PRO, 'modifier ce client professionnel : le formulaire « Modifier un client professionnel » dessiné en partie 07 (même compte)')
    if l == 'annuler' and not da:
        if page.startswith('E4.6-'): return P(SERV_LIST, 'annuler : retour à la liste des services')
        if page.startswith('E4.8-'): return P(FOURN_LIST, 'annuler : retour à la liste des fournisseurs')
    return None


def regle_de(dec):
    return {k: v for k, v in dec.items() if k != 'raison'}


res = {}      # (page, i) -> decision
cles = collections.defaultdict(list)
for p in inv['pages']:
    for e in p['elements']:
        if e['decision']['etat'] == 'decide' or e['zone'] == 'note':
            continue
        d = decide(p, e)
        cles[e['cle']].append((p['page'], e, d))

regles, elements, restes = [], [], []
for cle, lst in cles.items():
    if all(d is not None for _, _, d in lst):
        sig = {json.dumps(regle_de(d), sort_keys=True) for _, _, d in lst}
        if len(sig) == 1:
            d = lst[0][2]
            regles.append(dict(d, cle=cle))
            continue
    for page, e, d in lst:
        if d is None:
            restes.append((page, e['i'], e['libelle'], cle))
        else:
            elements.append(dict(d, page=page, index=e['i'], libelle=e['libelle']))

sortie = {'partie': '04', 'commencer': 'E4.1-clients-exporter-importer-et-statut', 'regles': regles, 'elements': elements}
if len(sys.argv) > 1 and sys.argv[1] == 'ecrire':
    json.dump(sortie, open(RACINE + 'decisions.json', 'w'), ensure_ascii=False, indent=1)
print('règles', len(regles), 'éléments', len(elements), 'restes', len(restes))
for r in restes[:80]:
    print('RESTE', r)
