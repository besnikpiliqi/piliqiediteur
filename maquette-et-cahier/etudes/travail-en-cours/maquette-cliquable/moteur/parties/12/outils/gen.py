"""Génère parties/12/decisions.json depuis inventaire.json (lancer depuis parties/12/ : python3 -I outils/gen.py)."""
import json
import re
from collections import OrderedDict, defaultdict

inv = json.load(open('inventaire.json', encoding='utf-8'))
PAGES = {p['page']: p for p in inv['pages']}

NUM = re.compile(r'^(MTR|VIN|PAR)-\d+$|^\d{4}-\d+$', re.I)


def P(cible, raison, app=False):
    return {'decision': 'page', 'cible': cible, 'raison': raison, **({'au_plus_proche': True} if app else {})}


def H(cible_hors, raison):
    return {'decision': 'hors', 'cible_hors': cible_hors, 'raison': raison}


def D(ecran, raison):
    return {'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison}


def A(raison):
    return {'decision': 'affichage', 'raison': raison}


def S(raison):
    return {'decision': 'sans_effet', 'raison': raison}


FACTURES = '06:E6.2-factures-nature-et-recherche'
DEVIS = '07:E7.1-devis-colonne-envoi'
ACHATS = '05:E5.4-liste-achats'
PRODUITS = '05:E5.1-liste-produits'
AVOIRS = '06:E6.4-avoirs-nature'
CAISSES = '06:E6.6-releves-especes-a-part'

# fenêtre : page sous la fenêtre (Fermer / Annuler)
SOUS = {}
for n, p in PAGES.items():
    if not p['a_fenetre']:
        continue
    SOUS[n] = ('E12.1-livre', True)
for n in ('E12.2-ouvrir-un-livre', 'E12.2-avant-recepisse'):
    SOUS[n] = ('E12.2-livre-societe', False)
SOUS['E12.5-reglage-globalisation-fenetre'] = ('E12.5-reglage-globalisation', False)
SOUS['C12.7-releve-decembre'] = ('E12.5-globalisation', True)
SOUS['C12.7-releve-janvier'] = ('E12.5-globalisation', True)
SOUS['F12.9-facture-pdf'] = ('E12.6-facture-dix-mille', True)

# fenêtres d'inscription : refus affiché dans la page même
REFUS = {'E12.1-nouveau-rachat-don', 'E12.1-nouveau-rachat-mineur', 'E12.1-nouveau-rachat-matiere',
         'E12.1-nouveau-depot-estimation', 'F12.4-imei', 'F12.5-plafond-du-lot'}


def decider(page, e, ctx):
    """Retourne une décision (dict) ou None."""
    z, lib, da = e['zone'], e['libelle'], e['data_a'] or ''
    k = e['cle']
    n = norm(lib)
    compte = PAGES[page]['compte']
    hp = compte.startswith('HP')
    jm = compte.startswith('JM')

    # ------------------------------------------------------------------ menus
    if z == 'menu':
        m = k.split('|', 2)[2]
        if hp:
            if m == 'livre de police':
                return P('E12.1-livre', 'entrée « Livre de police » de H. Perrin : le livre de Montreuil, page d\'entrée de la partie')
            if m == 'produits':
                return P('F12.9-liste-des-produits', 'entrée « Produits » de H. Perrin : la liste des produits de Montreuil (plusieurs états de fiche ; la liste est l\'écran d\'entrée)')
            if m == 'factures d’achat':
                return P('E12.6-facture-achat-lot', 'entrée « Factures d\'achat » de H. Perrin : l\'écran d\'achat de la partie (état sans refus ; l\'autre état est le refus)')
            if m == 'caisse':
                return P('E12.6-caisse-reprise', 'entrée « Caisse » de H. Perrin : la caisse de la partie à l\'état de base du mode « Reprise » (les autres caisses sont ses variantes)')
        if jm:
            if m.startswith('tr troc') or m == 'tableau de bord':
                return H('15:E15.7-075-mon-expert-comptable', 'tableau de bord de la société vu par J. Masson (même compte), dessiné en partie 15')
            if m == 'établissements':
                return H(None, 'liste des établissements de Troc Multimédia pour J. Masson : dessinée ailleurs (hors cette partie) sans page sûre ; seul S. Haddad a l\'écran dans la partie 12')
            if m == 'paramètres fiscaux':
                return H('17:N17.8-reglages-fiscaux-comptes-de-paiement-des-impots', 'paramètres fiscaux de la société vus par J. Masson (même compte), partie 17')
            if m == 'prix de vente':
                return H('05:E5.9-prix-de-vente', 'réglage « Prix de vente » de l\'établissement, dessiné en partie 05 (autre compte)')
            if m == 'équipe de l’établissement':
                return H('1:B-equipe', 'écran « Équipe de l\'établissement », dessiné en partie 1 (autre compte)')
        return None

    # ------------------------------------------------------------------ fenêtres : Fermer / Annuler
    if z == 'fenetre' and n in ('fermer', 'annuler'):
        if page == 'E12.6-facture-reprise' or page == 'E12.6-facture-reprise-deja-utilisee':
            return H('06:E6.3-fiche-facture-acomptes-deduits', 'fermer la fenêtre « Encaisser » : la fiche de la facture dessinée en partie 06 (aucune page de la partie ne montre la fiche sans fenêtre)')
        t, app = SOUS[page]
        return P(t, 'fermer / annuler : la page sous la fenêtre' + (' (livre de Montreuil ; le fond de la fenêtre n\'est pas identique à une page seule)' if app else ''), app)

    if z == 'fenetre':
        if n in ('imprimer', 'télécharger en pdf', 'télécharger en csv', 'télécharger le pdf', 'imprimer la fiche'):
            return A('imprime ou télécharge ce que la fenêtre montre : un fichier ou l\'impression, aucun autre écran')
        if n == 'imprimer l’étiquette':
            return P('E12.1-etiquette', 'la fenêtre « Étiquette de l\'objet » (ligne MTR-085)')
        if n == 'imprimer les étiquettes':
            return P('E12.1-etiquette', 'l\'aperçu d\'une étiquette ; ici le lot MTR-086 et MTR-087, l\'aperçu montre MTR-085', True)
        if n in ('imprimer le bon de rachat',):
            return P('E12.1-bon-de-rachat', 'le bon de rachat imprimé depuis la fiche')
        if n == 'imprimer le bon':
            return P('E12.1-bon-de-rachat', 'le bon de rachat imprimé (bon de rachat dessiné sur la ligne MTR-086)', True)
        if n == 'voir et imprimer le bon':
            if page == 'E12.1-nouveau-rachat-mineur':
                return P('E12.1-bon-de-rachat-mineur', 'le bon de rachat d\'une personne mineure avec le parent qui consent')
            return P('E12.1-bon-de-rachat', 'le bon de rachat imprimé (ligne MTR-086)')
        if n == 'ajouter une mention':
            return P('E12.1-mention-correction', 'la fenêtre « Ajouter une mention » de la ligne MTR-085')
        if n == 'ajouter la mention':
            return P('E12.1-fiche-rachat', 'la mention ajoutée s\'ajoute à la liste des mentions de la fiche', True)
        if n == 'inscrire la suite du lot':
            return P('E12.1-nouveau-rachat-achat', 'la fenêtre « Nouveau rachat » qui reprend la personne qui vend, sa pièce et le mode de règlement', True)
        if n == 'noter la déclaration':
            return P('E12.1-livre', 'la ligne « Déclaration faite le … » s\'affiche dans l\'en-tête du livre', True)
        if n == 'recopier la description sur toutes les lignes':
            return A('recopie un champ dans les lignes du formulaire : geste d\'affichage de la fenêtre')
        if n == 'ajouter un objet au lot':
            if page == 'F12.6-partage-du-prix':
                return P('F12.6-partage-du-prix', 'la fenêtre avec un lot de plusieurs objets (la page même)')
            return P('F12.6-partage-du-prix', 'la fenêtre « Nouveau rachat » avec un lot de plusieurs objets', True)
        if n == 'inscrire le rachat':
            if page in REFUS:
                return P(page, 'inscription refusée : le message de la règle reste affiché (la page même)')
            if page == 'C12.1-nouveau-rachat-personne-morale':
                return P('C12.1-ligne-du-livre', 'rachat à une société inscrit : la ligne MTR-086 du livre avec son représentant')
            return P('E12.1-fin-inscription', 'rachat inscrit : la fenêtre « Après l\'inscription d\'un lot » (MTR-086 et MTR-087)', True)
        if n == 'ouvrir le livre':
            return P('E12.2-livre-societe', 'livre ouvert : le livre de la société vu par le propriétaire', True)
        if n == 'enregistrer le récépissé':
            return P('E12.2-ouvrir-un-livre', 'récépissé saisi : la fenêtre « Ouvrir un livre » continue avec la suite', True)
        if n == 'enregistrer':
            return P('E12.5-reglage-globalisation', 'réglage daté enregistré : l\'historique des réglages avec la nouvelle ligne', True)
        if n == 'noter le règlement':
            if page == 'E12.4-regler-le-deposant-trop':
                return P(page, 'montant trop élevé refusé : le message de la règle reste affiché (la page même)')
            return P('E12.4-depot-vente', 'règlement noté : la liste des dépôts (dépôt réglé)', True)
        if n == 'prolonger le dépôt':
            return P('E12.4-depot-vente', 'dépôt prolongé : la liste des dépôts', True)
        if n == 'rendre l’objet':
            return P('E12.4-restitution', 'objet rendu : le document de restitution', True)
        if n == 'encaisser':
            if page == 'E12.6-facture-reprise-deja-utilisee':
                return P(page, 'reprise déjà utilisée : le message de la règle reste affiché (la page même)')
            return H('06:F6.16-fiche-facture-numero-du-recu', 'facture encaissée avec la reprise : la fiche de la facture avec le reçu de paiement, partie 06')
        return None

    # ------------------------------------------------------------------ contenu
    if da == 'lpfilt':
        if n.startswith('à contrôler'):
            return S('filtre « À contrôler » retiré par F12.1 (le contrôle du cabinet n\'existe pas dans les règles) ; le dessin ancien le garde')
        return A('filtre de la liste : change l\'affichage seulement ; aucune page ne dessine l\'état filtré')
    if n.startswith('voir le récépissé'):
        return D('Aperçu du fichier du récépissé de la déclaration préalable', 'aucune page ne montre le fichier du récépissé joint (le texte de la règle le dit : manque pour la maquette seulement)')
    if da in ('lpfiche',):
        if page == 'E12.2-livre-societe' or page.startswith('E12.3'):
            pass
        exact = '085' in lib and lib.upper().startswith(('MTR-085', 'FICHE DU RACHAT N° MTR-085'))
        return P('E12.1-fiche-rachat', 'la fiche d\'un rachat : dessinée pour la ligne MTR-085' + ('' if exact else ' ; autre ligne, même écran'), not exact)
    if da == 'lpbon':
        return P('E12.1-bon-de-rachat', 'le bon de rachat signé : le bon dessiné pour la ligne MTR-086 (autre ligne, même écran)', True)
    if da == 'lpbonadd':
        return P('E12.1-mention-correction', 'joindre le bon signé = ajouter une mention datée à la ligne (règle du livre) : la fenêtre « Ajouter une mention » (nature différente)', True)
    if da == 'lpnew':
        if jm:
            return P('E12.1-nouveau-depot', 'nouveau rachat de Nantes : la fenêtre en nature « Dépôt » (Troc Multimédia)')
        if page.startswith('E12.1-nouveau-rachat-achat'):
            return P(page, 'la fenêtre « Nouveau rachat » (la page même)')
        return P('E12.1-nouveau-rachat-achat', 'la fenêtre « Nouveau rachat » à sa nature par défaut « Achat »')
    if da == 'lppres':
        return P('E12.1-presenter-le-livre', 'la fenêtre « Présenter le livre »')
    if n == 'consultations du livre':
        return P('E12.1-consultations', 'la fenêtre « Consultations du livre »')
    if n == 'achats de métaux de l’année':
        return P('E12.1-metaux', 'la fenêtre « Achats de métaux de l\'année »')
    if n == 'déclarer un déménagement':
        return P('E12.1-demenagement', 'la fenêtre « Déclarer un déménagement »')
    if n == 'imprimer l’étiquette':
        exact = ctx.get('row', '').upper() == 'MTR-085' or page == 'E12.6-fiche-objet-renove' and False
        return P('E12.1-etiquette', 'l\'étiquette du numéro d\'ordre : dessinée pour MTR-085' + ('' if exact else ' ; autre objet, même écran'), not exact)
    if n.startswith('déclaration faite'):
        return P('E12.1-demenagement', 'ligne « À faire » du déménagement de Montreuil : la fenêtre qui note la déclaration et son récépissé (même établissement, autre compte)')
    if da == 'lpdeclpj' or da == 'lpdecl' or (n == 'changer' and page == 'E12.2-livre-societe'):
        return P('E12.2-avant-recepisse', 'saisir ou changer le récépissé : la fenêtre qui saisit son numéro, sa date, sa préfecture et son fichier', True)
    if da == 'lppap':
        return P('E12.2-ouvrir-un-livre', 'ancien livre papier (date de clôture et lieu de rangement) : la fenêtre « Ouvrir un livre »', True)
    if da == 'lpclore':
        return D('Clôture du livre de police d\'un établissement', 'aucune page ne montre la clôture d\'un livre (un livre clos ne reçoit plus de rachat) : manque pour la maquette seulement')
    if n == 'voir l’historique':
        return D('Historique des récépissés de la déclaration préalable', 'aucune page ne montre l\'historique (date et auteur de chaque changement) : manque pour la maquette seulement')
    if n == 'ouvrir dans l’établissement':
        return P('E12.1-livre', 'ouvrir le livre dans l\'établissement : le livre de Montreuil (propriétaire, établissement d\'une même société)', True)

    # registre des objets
    if da == 'go' and n.startswith('registre des objets'):
        return P('E12.3-registre-des-objets', 'l\'onglet « Registre des objets » de la société')
    if da == 'go' and n == 'tva sur marge':
        return P('E12.5-tva-sur-marge', 'l\'onglet « TVA sur marge » de la société')
    if da == 'go' and n == 'livre de police':
        return P('E12.2-livre-societe', 'l\'onglet « Livre de police » de la société')
    if n in ('prix à fixer', 'en dépôt', 'en atelier') or n.startswith(('prix à fixer', 'en dépôt', 'en atelier')):
        return A('filtre de la liste du registre : change l\'affichage seulement')
    if n == 'gestes':
        return A('ouvre le menu des gestes d\'une ligne : affichage')
    if n == 'mettre en atelier':
        return D('Registre des objets : un objet mis en atelier', 'aucune page ne montre l\'état « En atelier » (le registre ne montre que « En atelier 0 ») : manque pour la maquette seulement')
    if n == 'réserver':
        return D('Registre des objets : un objet réservé', 'aucune page ne montre un objet réservé : manque pour la maquette seulement')
    if n == 'remettre en vente':
        return D('Registre des objets : un objet remis en vente', 'aucune page ne montre la remise en vente d\'un objet : manque pour la maquette seulement')
    if NUM.match(lib):
        if lib.upper().startswith('PAR-'):
            return P('E12.2-livre-societe', 'le numéro d\'ordre mène à la ligne du livre de la société : PAR-046 y est dessinée')
        return P('E12.2-livre-societe', 'le numéro d\'ordre mène à la ligne du livre : le livre de la société (même compte) montre le livre de Paris', True)

    # réglage fiscal / globalisation
    if n == 'régler la globalisation dans les réglages fiscaux':
        return P('E12.5-reglage-globalisation', 'le bloc « Globalisation de la marge » des paramètres fiscaux')
    if n == 'ajouter un réglage daté':
        return P('E12.5-reglage-globalisation-fenetre', 'la fenêtre « Ajouter un réglage daté »')
    if n == 'enregistrer':
        return P('E12.5-reglage-globalisation', 'réglage enregistré : la même page', True)

    # dépôt-vente
    if page.startswith('E12.4') or page.startswith('F12.12'):
        if n.startswith('tous'):
            return P('E12.4-depot-vente', 'filtre « Tous » : la liste de tous les dépôts')
        if n.startswith('arrivés à échéance'):
            return P('E12.4-depot-vente-echeance', 'filtre « Arrivés à échéance » : l\'état dessiné')
        if n.startswith('vendus, à régler'):
            return A('filtre de la liste : change l\'affichage seulement ; aucune page ne dessine l\'état filtré')
        ex = page == 'E12.4-depot-vente-echeance'
        if n == 'prolonger':
            return P('E12.4-prolonger', 'la fenêtre « Prolonger » (dépôt n° 2027-829)', not ex)
        if n == 'rendre l’objet':
            return P('E12.4-rendre-lobjet', 'la fenêtre « Rendre l\'objet » (dépôt n° 2027-829)', not ex)
        if n == 'régler le déposant':
            return P('E12.4-regler-le-deposant', 'la fenêtre « Régler le déposant » (dépôt n° 2027-830)', True)
        if n == 'imprimer le contrat':
            return P('E12.4-contrat-de-depot', 'le contrat de dépôt imprimé (ligne n° 2027-828)', True)
        if n == 'imprimer la restitution':
            return P('E12.4-restitution', 'le document de restitution (dépôt n° 2027-831)', True)

    # fiche d'un objet / produits
    if page.startswith(('E12.6-fiche-objet', 'F12.9-fiche-produit')):
        if n == 'produits':
            return P('F12.9-liste-des-produits', 'fil d\'Ariane : la liste des produits de Montreuil')
        if da == 'occprix':
            return H('05:E5.3-modification-produit', 'fixer le prix de vente d\'un objet : l\'écran « Modifier un produit », partie 05')
        if da == 'go' and n.startswith('ach-mtr'):
            return H('05:E5.6-fiche-achat', 'facture d\'achat « Créée par le livre de police » : la fiche d\'un achat, partie 05')
        if n.startswith('voir la ligne du livre'):
            return P('C12.1-ligne-du-livre', 'la ligne MTR-086 du livre, dessinée avec sa société et son représentant')
    if page == 'F12.9-liste-des-produits':
        if n == 'nouveau produit n':
            return H('03:E3.6-taux-a-une-date', 'création d\'un produit : l\'écran « Nouveau produit », partie 03')
        if n.startswith('voir '):
            gal = 'galaxy s' in n
            return P('F12.9-fiche-produit', 'la fiche d\'un produit : dessinée pour le Galaxy S23' + ('' if gal else ' ; autre produit, même écran'), not gal)
        if n.startswith('modifier '):
            return H('05:E5.3-modification-produit', 'modifier un produit : l\'écran « Modifier un produit », partie 05')

    # facture d'achat d'un lot
    if da == 'achlot':
        if page == 'E12.6-facture-achat-lot-refus':
            return P(page, 'lot refusé : le message de la règle reste affiché (la page même)')
        return A('ligne de lot ajoutée : ne change que l\'affichage, n\'appelle pas le serveur')
    if da == 'achann':
        return H(ACHATS, 'annuler la facture d\'achat : la liste des factures d\'achat, partie 05')
    if n == 'créer' and page.startswith('E12.6-facture-achat'):
        return H('05:E5.6-fiche-achat', 'facture d\'achat créée : la fiche d\'un achat, partie 05')
    if n == 'créer' and not da:
        return H('06:E6.3-fiche-facture-acomptes-deduits', 'facture créée : la fiche d\'une facture, partie 06')
    if da == 'pvclnew':
        return H('04:E4.4-creation-rapide-d-un-client', 'création rapide d\'un client : la fenêtre dessinée en partie 04')
    if da == 'pvautre':
        return H('06:E6.9-facture-reference-et-adresses', 'créer et ajouter une autre facture : le formulaire de création vide, partie 06')
    if n == 'annuler' and da == 'go':
        return H(FACTURES, 'annuler la création de la facture : la liste des factures, partie 06')
    if n == 'factures' and da == 'go':
        return H(FACTURES, 'fil d\'Ariane « Factures » : la liste des factures, partie 06')
    if n == 'avoir' and da == 'go':
        return H('06:E6.10-avoir-apercu-de-l-imputation', 'créer l\'avoir de la facture : l\'écran « Nouvel avoir », partie 06')
    if da == 'fenc':
        return P('E12.6-facture-reprise', 'la fenêtre « Encaisser » de la facture avec le mode « Reprise »')
    if da == 'pdf':
        return P('F12.9-facture-pdf', 'l\'aperçu du PDF d\'une facture (dessiné pour une facture qui mêle régime général et marge)', True)
    if da == 'fenv':
        return H('07:E7.6-facture-envoyer-par-e-mail-premier-envoi', 'fenêtre « Envoyer par e-mail » d\'une facture, partie 07')

    # caisse
    if da in ('pvprod', 'pvserv', 'capadd', 'pvdel', 'pvclcherche', 'pvclpick') or n == 'déplacer':
        return A('geste du formulaire de vente (ligne, mode de paiement, recherche ou liste de client) : ne change que l\'affichage, n\'appelle pas le serveur')
    if da == 'clnew':
        return H('04:E4.2-creer-client-particulier', 'création d\'un client : l\'écran « Créer Client », partie 04')
    if da == 'caab':
        return D('Caisse après l\'abandon d\'une vente', 'aucune page ne montre la caisse après l\'abandon d\'une vente (même décision qu\'en partie 26) : manque pour la maquette seulement')
    if da == 'caenc':
        if page == 'E12.6-caisse-reprise-deja-utilisee':
            return P(page, 'reprise déjà utilisée : l\'encaissement attend un autre mode, le message reste affiché (la page même)')
        if page == 'E12.6-caisse-detaxe':
            return P(page, 'détaxe sans « TVA sur le prix total » : le message de la règle reste affiché (la page même)')
        return H('06:N6.3-ticket', 'encaisser : le ticket remis, partie 06')
    if n == 'proposer la détaxe':
        return P('E12.6-caisse-detaxe', 'la caisse avec le message de la règle sur la détaxe (la page même)')
    if n == 'retour d’un ticket':
        return H('06:N6.2-retrouver-un-ticket', 'la caisse remplace « Retour d\'un ticket » par « Retrouver un ticket » (partie 06, N6.2)')

    # tableaux de bord
    if da == 'umout':
        return H('2b:C1-connexion-v2', 'déconnexion : l\'écran de connexion, partie 2b')
    if da in ('grvoir', 'grmvoir'):
        return A('« Voir les chiffres » d\'un graphique : ouvre le tableau des chiffres, ne change que l\'affichage')
    if n == 'nouveau devis':
        return H('07:E7.3-creer-devis-particulier-execution-et-validite', 'nouveau devis : le formulaire de création d\'un devis, partie 07')
    if n == 'nouvelle facture':
        return H('06:E6.9-facture-reference-et-adresses', 'nouvelle facture : le formulaire de création d\'une facture, partie 06')
    if n == 'facture d’achat':
        return H('04:E4.11-nouvelle-facture-d-achat-fournisseur', 'nouvelle facture d\'achat : le formulaire de création, partie 04')
    if n == 'caisse' and da == 'go':
        return H('06:E6.1-caisse-retrouver-un-ticket', 'caisse : l\'écran de la caisse, partie 06 (même choix qu\'en partie 11)')
    if n == 'les caisses':
        return H(CAISSES, 'ligne des caisses : « Les caisses », partie 06')
    if n in ('toutes les factures', 'voir les factures à encaisser'):
        return H(FACTURES, 'liste des factures, partie 06')
    if n == 'produits en stock bas':
        return H(PRODUITS, 'liste des produits, partie 05')
    if n.startswith(('tk-lyo', 'tk-nte')):
        return H('06:N6.3-ticket', 'ticket de caisse : écran d\'un ticket, partie 06')
    if n.startswith(('fac-lyo', 'fac-nte')):
        return H('07:E7.6-fiche-facture-envois', 'fiche d\'une facture, partie 07')
    if n in ('fleur de sel 125 g', 'huile d’olive vierge extra 50 cl', 'thé vert 100 g', 'tablette de chocolat noir 70 %'):
        return H('05:E5.2-fiche-produit-mouvements', 'fiche d\'un produit : écran de la partie 05')
    if n == 'jeu ps5 (occasion)':
        return P('E12.6-fiche-objet', 'fiche d\'un objet d\'occasion : dessinée pour le produit MTR-086 de Montreuil (même écran, autre compte et autres données)')
    if n == 'voir' and page == 'E12.6-a-faire-depots':
        i = e['i']
        if i == 42:
            return P('E12.4-depot-vente-echeance', 'ligne « Dépôt n° 2027-829 arrivé à échéance » : les dépôts arrivés à échéance (même compte, état dessiné)')
        if i == 43:
            return P('E12.4-depot-vente', 'ligne « Dépôt n° 2027-830 vendu » : la liste des dépôts, où le dépôt vendu est à régler (même compte)')
        t = {41: FACTURES, 44: FACTURES, 45: DEVIS, 46: DEVIS, 47: ACHATS, 48: ACHATS, 49: PRODUITS, 50: AVOIRS, 51: CAISSES}[i]
        return H(t, 'ligne « À faire » : la liste correspondante, partie ' + t.split(':')[0])
    if n == 'voir' and page == 'F12.14-menu-etablissement':
        i = e['i']
        t = {44: FACTURES, 45: FACTURES, 46: DEVIS, 47: DEVIS, 48: ACHATS, 49: ACHATS, 50: PRODUITS, 51: AVOIRS, 52: CAISSES}[i]
        return H(t, 'ligne « À faire » : la liste correspondante, partie ' + t.split(':')[0])
    if page == 'E12.6-a-faire-demenagement':
        i = e['i']
        if da == 'm1nomannuler':
            return D('Annulation de la nomination d’un administrateur', 'aucune page ne montre ce résultat (même décision qu\'en partie 11) : manque pour la maquette seulement')
        if da == 'm1nomgarder':
            return D('Nomination d’un administrateur gardée', 'aucune page ne montre ce résultat (même décision qu\'en partie 11) : manque pour la maquette seulement')
        if da == 'demcree':
            return D('Création de la démonstration de la société', 'aucune page ne montre ce résultat (même décision qu\'en partie 11) : manque pour la maquette seulement')
        if da == 'chcredgo':
            return H('10:E10.1-charges-entete-et-tva-du-mois', 'crédit de TVA : l\'écran des charges et de la TVA du mois, partie 10')
        if i in (47, 49, 51):
            return H(FACTURES, 'chiffre « À encaisser » d\'un établissement : la liste de ses factures à encaisser, partie 06')
        if i == 48:
            return H('11:E11.1-tableau-de-bord-du-proprietaire', 'carte de Montreuil : son tableau de bord, partie 11')
    if page == 'E12.6-limites-occasion' and da == 'm1etape':
        return H(None, 'étape de la création d\'un établissement : dessinée dans une autre partie sans page sûre pour cette étape')
    return None


def norm(s):
    s = s.lower()
    s = re.sub(r'\s+', ' ', s).strip()
    return s


regles = []
elements = []
non_decide = []
par_cle = defaultdict(list)  # cle -> [(page, el, decision)]
for p in inv['pages']:
    ctx = {}
    for e in p['elements']:
        if NUM.match(e['libelle'] or ''):
            ctx['row'] = e['libelle']
        if e['decision'].get('etat') != 'a_decider':
            continue
        d = decider(p['page'], e, ctx)
        if d is None:
            non_decide.append((p['page'], e['i'], e['cle'], e['libelle']))
            continue
        par_cle[e['cle']].append((p['page'], e, d))

# compacter : clé uniforme -> règle ; sinon éléments
for cle, lst in par_cle.items():
    sig = {json.dumps(d, sort_keys=True, ensure_ascii=False) for _, _, d in lst}
    if len(sig) == 1:
        d = dict(lst[0][2])
        d['cle'] = cle
        regles.append(d)
    else:
        for page, e, d in lst:
            x = dict(d)
            x.update({'page': page, 'index': e['i'], 'libelle': e['libelle']})
            elements.append(x)

# corrections d'une décision mécanique (élément précis)
for p in inv['pages']:
    for e in p['elements']:
        if p['page'] == 'E12.6-a-faire-depots' and e['i'] == 4:
            elements.append({'page': p['page'], 'index': 4, 'libelle': e['libelle'], 'decision': 'page', 'cible': 'E12.6-a-faire-depots',
                             'raison': 'marque de l\'établissement : son tableau de bord, la page même (la route active est « tableau de bord »)'})

out = OrderedDict()
out['partie'] = '12'
out['commencer'] = 'E12.1-livre'
out['regles'] = regles
out['elements'] = elements
json.dump(out, open('decisions.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('règles', len(regles), 'éléments', len(elements), 'non décidés', len(non_decide))
for x in non_decide:
    print(' ?', x)
