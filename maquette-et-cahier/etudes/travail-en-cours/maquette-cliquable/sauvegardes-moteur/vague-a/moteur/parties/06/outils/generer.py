"""Génère parties/06/decisions.json à partir de inventaire.json (python3 -I generer.py, depuis parties/06/outils/).

Chaque élément « à décider » reçoit une décision par la fonction `decider` ; les décisions identiques d'une même clé
sont regroupées en règles (avec `pages` quand la clé se décide autrement selon la page), sinon une entrée par élément.
"""
import json
import os
import re
import collections

ICI = os.path.dirname(os.path.abspath(__file__))
PARTIE = os.path.dirname(ICI)

# ---- pages de la partie (même compte H. Perrin, établissement de Montreuil, sauf mention)
CAISSE = 'E6.1-caisse-retrouver-un-ticket'            # caisse vide (« Aucun article »)
CAISSE_PANIER = 'E6.1-caisse-remise-et-attente'       # caisse avec un panier et la pastille « En attente (2) »
CAISSE_PERDUE = 'E6.1-caisse-connexion-perdue'
LISTE_FACT = 'E6.2-factures-nature-et-recherche'
FICHE_TK = 'E6.3-fiche-ticket-transformer-et-reimprimer'   # TK-MTR-2027-008192
FICHE_FAC = 'E6.3-fiche-facture-acomptes-deduits'          # FAC-MTR-2027-000394
FICHE_FAC_F = 'F6.16-fiche-facture-numero-du-recu'         # FAC-MTR-2027-000394 (sans fenêtre)
FICHE_TK_SH = 'F6.10-fiche-ticket-sans-bouton-avoir'       # TK-MTR-2027-008192 vu par S. Haddad
FENETRE_ENCAISSER = 'E6.3-encaisser-titres-restaurant-et-date'
FENETRE_CONTRE = 'E6.3-contre-passer-motif'
LISTE_AV = 'E6.4-avoirs-nature'
FICHE_AV = 'E6.4-fiche-avoir-rembourser'                   # AV-MTR-2027-000033
AV_REMBOURSE = 'E6.4-avoirs-colonne-rembourse'
LISTE_PAI = 'E6.5-paiements-modes-et-cloture'
FICHE_PAI = 'E6.5-fiche-paiement-recu'
PAI_CONTRE = 'E6.5-paiements-motif-de-la-contre-passation'
RELEVES = 'E6.6-releves-especes-a-part'
RELEVES_COMPTER = 'E6.6-releves-compter-et-ecart'
CLOT = 'E6.7-clotures-onglets-et-archives'
FICHE_Z = 'E6.7-fiche-cloture-contenu'                      # Z-MTR-2027-000258
REGISTRE = 'E6.8-registre-attestation-et-archives'
REGISTRE_ROMPU = 'E6.8-registre-chaine-rompue'
NOUV_FAC = 'E6.9-facture-reference-et-adresses'
NOUV_AV = 'E6.10-avoir-motif-en-liste'
NOUV_PAI = 'E6.11-paiement-titres-restaurant-et-bulle'
CAISSES_SOC = 'E6.13-caisses-de-la-societe-derniere-cloture'
ARCHIVES = 'N6.6-archives-de-la-caisse'
ARCHIVES_ECHEC = 'N6.6-archives-echec'
ATTESTATION = 'N6.7-attestation-a-signer'
ATTESTATION_SIGNEE = 'N6.7-attestation-signee'
W_TRANSFORMER = 'N6.1-transformer-en-facture'
W_RETROUVER = 'N6.2-retrouver-un-ticket'
W_TICKET = 'N6.3-ticket'
W_TICKET_EMAIL = 'N6.3-ticket-envoi-par-e-mail'
W_REGLAGES = 'N6.4-reglages-de-la-caisse'
W_REMBOURSER = 'N6.9-rembourser'
W_ACOMPTE = 'N6.8-acompte-professionnel'
W_COMPTER = 'N6.10-compter-la-caisse'
W_ATTENTE = 'N6.11-ventes-en-attente'
W_80MM_DUPLICATA = 'N6.12-ticket-80-mm-duplicata-saint-martin'
F_CONFIRM_Z = 'F6.15-cloturer-la-journee-confirmation'
F_CLOT_JOURS = 'F6.1-clotures-chaque-jour'
F_PAIEMENT_TOUS = 'F6.6-paiement-tous-les-clients'
CLOT_MOIS = 'N6.5-clotures-du-mois'
CLOT_EXERCICE = 'N6.5-clotures-de-l-exercice'
FICHE_MOIS = 'N6.5-fiche-d-un-mois'

HORS_CLIENT = '04:E4.4-creation-rapide-d-un-client'
HORS_PDF = '12:F12.9-facture-pdf'
HORS_DEVIS = '07:E7.3-creer-devis-particulier-execution-et-validite'
HORS_EMAIL_FACTURE = '07:E7.6-facture-envoyer-par-e-mail-premier-envoi'
HORS_RELANCER = '23:E23.3-facture-relancer-lien'
HORS_RELANCES = '07:E7.5-relances-texte-des-paliers'
HORS_PRIX = '05:E5.9-prix-de-vente'


def page(cible, raison, proche=False):
    return {'decision': 'page', 'cible': cible, 'raison': raison, **({'au_plus_proche': True} if proche else {})}


def hors(cible, raison):
    return {'decision': 'hors', 'cible_hors': cible, 'raison': raison}


def dessiner(ecran, raison):
    return {'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison}


def affichage(raison):
    return {'decision': 'affichage', 'raison': raison}


def est(n, *motifs):
    return any(re.fullmatch(m.replace('*', '.*'), n) for m in motifs)


def sorte_fiche(n):
    """Document que montre une fiche (ou la fiche cachée sous une fenêtre)."""
    if est(n, 'N6.1-*', 'E6.3-fiche-ticket-*', 'E6.3-fiche-garantie-legale', 'F6.10-*'):
        return 'ticket'
    if est(n, 'E6.3-fiche-facture-*', 'E6.3-encaisser-*', 'F6.16-fiche-facture-*', 'E6.9-*', 'F6.7-*'):
        return 'facture'
    if est(n, 'E6.3-contre-passer-motif', 'E6.5-fiche-paiement-recu'):
        return 'paiement'
    if est(n, 'E6.4-fiche-avoir-*', 'N6.9-*'):
        return 'avoir'
    if est(n, 'E6.7-fiche-*', 'F6.9-*', 'F6.16-fiche-cloture-*'):
        return 'cloture'
    return ''


# Page de la partie que cache chaque fenêtre (« Fermer », « Annuler » : règle 4, l'état dessiné le plus proche)
def fond(n):
    if est(n, 'N6.1-*'):
        return FICHE_TK, 'la fiche du ticket sous la fenêtre « Transformer en facture »'
    if est(n, 'N6.2-*', 'N6.3-*', 'N6.12-*'):
        return CAISSE, 'la caisse sous la fenêtre'
    if est(n, 'N6.8-*'):
        return F_PAIEMENT_TOUS, 'le formulaire « Nouveau paiement » sous la fenêtre d’acompte (la page dessinée la plus proche)'
    if est(n, 'N6.9-*'):
        return FICHE_AV, 'la fiche de l’avoir sous la fenêtre « Rembourser »'
    if est(n, 'N6.10-*'):
        return RELEVES_COMPTER, 'le relevé des caisses sous la fenêtre « Compter la caisse »'
    if est(n, 'N6.11-*'):
        return CAISSE_PANIER, 'la caisse avec un panier et la pastille « En attente (2) » sous le panneau'
    if est(n, 'E6.3-encaisser-*'):
        return FICHE_FAC_F, 'la fiche de la facture sous la fenêtre « Encaisser » (page sans fenêtre la plus proche)'
    if est(n, 'E6.3-contre-passer-motif'):
        return FICHE_PAI, 'la fiche d’un paiement sous la fenêtre « Contre-passer » (page sans fenêtre la plus proche)'
    if est(n, 'F6.15-*'):
        return F_CLOT_JOURS, 'la liste des clôtures sous la fenêtre de confirmation (journées du 27/11 au 03/12/2027)'
    raise KeyError(n)


def lib_doc(label):
    m = re.search(r'(TK|FAC|AV|Z|CLM)-([A-Z]{3})-(\d{4})-(\d+)', label)
    return m.group(0) if m else ''


def decider(n, e, inv):
    """Décision d'un élément (page n, élément e). Retourne un dict de décision."""
    cle = e['cle']
    lab = e['libelle']
    zone, _, rest = cle.partition('|')
    rest_cle = cle.split('|', 1)[1] if '|' in cle else cle
    sh = inv[n]['compte'].startswith('SH ')
    tg = inv[n]['compte'].startswith('TG ')

    # ---------------- menu
    if zone == 'menu':
        item = cle.split('|')[2]
        if sh:
            if item == 'les caisses':
                if n.startswith('E6.12') or n.startswith('F6.3') or n.startswith('E6.13') or n.startswith('F6.13'):
                    return page(CAISSES_SOC, 'même compte (S. Haddad, espace de la société) : « Les caisses de la société », où chaque établissement montre sa dernière clôture')
                return dessiner('« Les caisses » de l’établissement de Montreuil vu par S. Haddad, propriétaire',
                                'règle 7 : la seule page « Les caisses » de l’établissement est dessinée pour H. Perrin (autre compte) ; le code la sait (même écran, autorisations du propriétaire) : manque pour la maquette seulement')
            if item == 'avoirs':
                return dessiner('« Avoirs » de l’établissement de Montreuil vu par S. Haddad, propriétaire',
                                'règle 7 : la liste des avoirs n’est dessinée que pour H. Perrin (autre compte) ; manque pour la maquette seulement')
            if item == 'paiements':
                return dessiner('« Paiements » de l’établissement de Montreuil vu par S. Haddad, propriétaire',
                                'règle 7 : la liste des paiements n’est dessinée que pour H. Perrin (autre compte) ; manque pour la maquette seulement')
            if item == 'clôtures de caisse':
                return dessiner('« Clôtures de caisse » de l’établissement de Montreuil vu par S. Haddad, propriétaire',
                                'règle 7 : les clôtures ne sont dessinées que pour H. Perrin (autre compte) ; manque pour la maquette seulement')
            if item == 'caisse sécurisée':
                return dessiner('« Caisse sécurisée » de l’établissement de Montreuil vu par S. Haddad, propriétaire',
                                'règle 7 : le registre n’est dessiné que pour H. Perrin (autre compte) ; manque pour la maquette seulement')
            if item == 'relances':
                return dessiner('« Relances » de l’établissement de Montreuil vu par S. Haddad, propriétaire',
                                'règle 7 : les relances (partie 07) ne sont dessinées que pour H. Perrin (autre compte) ; manque pour la maquette seulement')
            if item == 'prix de vente':
                return dessiner('« Prix de vente » de l’établissement de Montreuil vu par S. Haddad, propriétaire',
                                'règle 7 : le réglage (partie 05) n’est dessiné que pour H. Perrin (autre compte) ; manque pour la maquette seulement')
            if item == 'équipe de l’établissement':
                return hors('1:B-autorisations-vendeur-occasion', 'même compte (S. Haddad) : « Équipe de l’établissement » et les autorisations, dessinés en partie 1')
            if item == 'la société':
                return hors('11:E11.5-accueil-de-la-societe', 'même compte (S. Haddad) : « La société » change d’espace, l’accueil de la société, dessiné en partie 11')
            raise KeyError(cle)
        cibles = {
            'relances': ('hors', HORS_RELANCES, 'même compte : l’écran « Relances » (route « prel », partagée à tort avec « Réglages de la caisse » dans les pages N6.4) est dessiné en partie 07'),
            'les caisses': ('page', RELEVES, 'même compte : « Les caisses », le relevé de chaque caisse du jour (état de départ de l’écran)'),
            'caisse sécurisée': ('page', REGISTRE, 'même compte : « Caisse sécurisée », le registre signé (état de départ de l’écran)'),
            'avoirs': ('page', LISTE_AV, 'même compte : la liste des avoirs (état de départ de l’écran)'),
            'clôtures de caisse': ('page', CLOT, 'même compte : « Clôtures de caisse », liste des journées avec les onglets Mois et Exercices (état de départ)'),
            'paiements': ('page', LISTE_PAI, 'même compte : la liste des paiements (état de départ de l’écran)'),
            'factures': ('page', LISTE_FACT, 'même compte : la liste des factures (état de départ de l’écran)'),
            'caisse': ('page', CAISSE, 'même compte : la caisse vide (état de départ de l’écran)'),
        }
        t, c, r = cibles[item]
        return hors(c, r) if t == 'hors' else page(c, r)

    # ---------------- fenêtres : Fermer / Annuler
    if zone == 'fenetre' and rest_cle in ('fermer|', 'annuler|', 'fermer sans compter|'):
        c, qui = fond(n)
        return page(c, '%s : %s (règle 4, état dessiné le plus proche)' % (lab, qui), True)

    # ---------------- fenêtres : gestes
    if cle == 'fenetre|nouveau client|':
        return hors(HORS_CLIENT, 'création rapide d’un client depuis la fenêtre : écran de la partie 04 (même compte)')
    if cle == 'fenetre|transformer en facture|':
        if n.startswith('N6.2'):
            return page(W_TRANSFORMER, 'depuis le ticket trouvé : la fenêtre « Transformer en facture » (N6.1)')
        return page(FICHE_FAC, 'le geste crée la facture du ticket : la fiche d’une facture, la plus proche dessinée (aucune fiche de la facture née du geste n’est dessinée)', True)
    if cle == 'fenetre|retour d’articles|':
        return page(NOUV_AV, 'retour d’articles : le formulaire « Nouvel avoir », motif « Retour d’articles »')
    if cle == 'fenetre|réimprimer|':
        return page(W_80MM_DUPLICATA, 'réimpression : le ticket de 80 mm marqué « DUPLICATA » (celui dessiné est à Saint-Martin, même personne)', True)
    if cle == 'fenetre|envoyer par e-mail|':
        return page(W_TICKET_EMAIL, 'envoi du ticket par e-mail : la fenêtre « Envoyer par e-mail » du ticket (N6.3)', True)
    if cle == 'fenetre|valider|':
        return page(CAISSE, 'le ticket est remis ou envoyé, la fenêtre se ferme : la caisse vide pour la vente suivante')
    if cle == 'fenetre|encaisser l’acompte|':
        return page(FICHE_FAC, 'l’acompte est encaissé et donne une facture d’acompte : la fiche d’une facture, la plus proche dessinée', True)
    if cle == 'fenetre|créer le devis|':
        return hors(HORS_DEVIS, 'paiement sans devis : créer d’abord le devis, écran « Créer Devis » de la partie 07 (même compte)')
    if cle == 'fenetre|noter le remboursement|':
        return page(AV_REMBOURSE, 'remboursement noté : la liste des avoirs avec la colonne « Remboursé »', True)
    if cle == 'fenetre|enregistrer le comptage|':
        return page(RELEVES_COMPTER, 'comptage enregistré : le relevé des caisses avec la colonne « Écart »')
    if cle == 'fenetre|reprendre|':
        if 'repris-ailleurs' in n:
            return page(n, 'le panier est déjà repris sur un autre poste : le message dit pourquoi, la page reste la même')
        return page(CAISSE_PANIER, 'le panier repris revient dans la caisse : la caisse avec un panier', True)
    if cle == 'fenetre|abandonner un panier|':
        return page(n, 'le panier abandonné disparaît du panneau : le panneau reste ouvert')
    if cle == 'fenetre|imprimer|':
        return affichage('« Imprimer » ouvre la boîte d’impression du navigateur : aucun autre écran')
    if cle == 'fenetre|encaisser|':
        return page(FICHE_FAC_F, 'le paiement est enregistré : la fiche de la facture (sans fenêtre)', True)
    if cle == 'fenetre|contre-passer|':
        return page(PAI_CONTRE, 'la contre-passation porte son motif : la liste des paiements avec le motif dans la colonne « Correction »', True)
    if cle == 'fenetre|clôturer la journée|':
        return page(CLOT, 'la journée est clôturée : la liste des clôtures')

    # ---------------- contenu
    if cle == 'contenu|factures|go':
        return page(LISTE_FACT, 'fil d’Ariane : la liste des factures')
    if cle == 'contenu|télécharger le pdf|pdf':
        if sorte_fiche(n) == 'cloture':
            return dessiner('PDF du ticket Z d’une journée', 'le fichier du ticket Z n’est dessiné nulle part ; le code le sait par la fiche de la clôture : manque pour la maquette seulement')
        return hors(HORS_PDF, 'aperçu du PDF d’un document de vente : dessiné en partie 12 (même modèle de PDF)')
    if cle == 'contenu|télécharger le pdf|':
        return dessiner('PDF de la clôture du mois ou de l’exercice (CLM / CLE)', 'le fichier de la clôture n’est dessiné nulle part ; le code le sait par la fiche : manque pour la maquette seulement')
    if cle == 'contenu|envoyer par e-mail|fenv':
        if sorte_fiche(n) == 'ticket':
            return page(W_TICKET_EMAIL, 'envoi du ticket à la demande du client : la fenêtre « Envoyer par e-mail » du ticket (N6.3)', True)
        return hors(HORS_EMAIL_FACTURE, 'envoi d’une facture par e-mail : fenêtre dessinée en partie 07 (même compte)')
    if cle == 'contenu|avoir|go':
        if n in (FICHE_FAC, FENETRE_ENCAISSER, 'E6.3-encaisser-refus-especes', FICHE_FAC_F):
            return page('E6.10-avoir-apercu-de-l-imputation', 'avoir sur la facture FAC-MTR-2027-000394 : le formulaire dessiné pour ce document (aperçu de l’imputation)', not n in (FICHE_FAC, FENETRE_ENCAISSER, FICHE_FAC_F))
        if n in (FICHE_TK, 'E6.3-fiche-garantie-legale'):
            return page(NOUV_AV, 'avoir sur le ticket TK-MTR-2027-008192 : le formulaire « Nouvel avoir »')
        return page(NOUV_AV, 'avoir sur le ticket de la fiche : le formulaire « Nouvel avoir » (données d’un autre ticket)', True)
    if cle == 'contenu|contre-passer|pacp':
        if n in (FICHE_TK, 'E6.3-fiche-garantie-legale', FICHE_TK_SH):
            return page(FENETRE_CONTRE, 'contre-passer le paiement par carte du 03/12/2027 du ticket TK-MTR-2027-008192 : la fenêtre « Contre-passer »')
        return page(FENETRE_CONTRE, 'contre-passer un paiement : la fenêtre « Contre-passer », dessinée pour un autre paiement', True)
    if cle in ('contenu|retour d’un ticket|go', 'contenu|retrouver un ticket|'):
        return page(W_RETROUVER, '« Retrouver un ticket » prend la place de « Retour d’un ticket » : la fenêtre de recherche (N6.2)')
    if cle in ('contenu|client comptoir|pvclpick', 'contenu|chercher un client|pvclcherche', 'contenu|sélectionnez une option|pvclpick'):
        return affichage('liste de choix du client : s’ouvre sur place, sans écran de plus')
    if cle in ('contenu|nouveau client|clnew',):
        return hors(HORS_CLIENT, 'création rapide d’un client : écran de la partie 04 (même compte)')
    if cle in ('contenu|ajouter un produit|pvprod', 'contenu|ajouter un service|pvserv', 'contenu|ajouter un mode de paiement|capadd', 'contenu|supprimer|pvdel', 'contenu|déplacer|'):
        return affichage('ajoute, retire ou déplace une ligne du formulaire : affichage seul')
    if cle == 'contenu|abandonner la vente|caab':
        return page(CAISSE, 'la vente abandonnée vide la caisse : la caisse vide (« Aucun article »)')
    if cle == 'contenu|encaisser|caenc':
        if n == CAISSE_PERDUE:
            return page(CAISSE_PERDUE, 'la connexion est perdue : l’encaissement n’est pas enregistré, la page dessinée le dit')
        return page(W_TICKET, 'la vente est encaissée : la fenêtre du ticket (N6.3)', True)
    if cle == 'contenu|mettre en attente|':
        return page(CAISSE, 'le panier part en attente : la caisse vide (la pastille « En attente (3) » n’est pas dessinée)', True)
    if cle == 'contenu|enregistrer|':
        return page(W_REGLAGES, 'réglages enregistrés : la section reste affichée')
    if cle == 'contenu|annuler|' and n.startswith('N6.4'):
        return page(W_REGLAGES, 'abandon des modifications : la section avec ses réglages')
    if cle == 'contenu|archives|':
        return page(ARCHIVES, 'le lien « Archives » : la liste des exercices clos')
    if cle == 'contenu|clôtures de caisse|go' or (cle == 'contenu|clôtures de caisse|' and n.startswith('E6.7')):
        return page(CLOT, 'fil d’Ariane : la liste des clôtures')
    if cle == 'contenu|clôtures de caisse|':
        c = CLOT_EXERCICE if n in ('N6.5-fiche-d-un-exercice', 'N6.5-fin-anticipee') else CLOT_MOIS
        return page(c, 'fil d’Ariane : la liste des clôtures, onglet de la fiche que l’on quitte')
    if cle == 'contenu|vérifier la signature|':
        return dessiner('Résultat de la vérification de la signature d’une clôture du mois ou de l’exercice', 'aucune page ne montre le résultat de ce geste ; le message n’est défini par aucune règle : manque pour le code')
    if cle == 'contenu|z-mtr--|':
        if lab == 'Z-MTR-2027-000258':
            return page(FICHE_Z, 'ticket Z de la clôture du mois : sa fiche')
        return page(FICHE_Z, 'ticket Z de la clôture du mois : la fiche d’un ticket Z, dessinée pour un autre jour', True)
    if cle == 'contenu|clm-mtr--|':
        if lab == 'CLM-MTR-2027-000009':
            return page(FICHE_MOIS, 'clôture du mois de novembre : sa fiche')
        return page(FICHE_MOIS, 'clôture d’un mois de l’exercice : la fiche d’une clôture du mois, dessinée pour novembre', True)
    if cle == 'contenu|afficher les autres|':
        return affichage('déplie les lignes suivantes de la liste : affichage seul')
    if cle == 'contenu|caisse sécurisée|':
        return page(REGISTRE, 'fil d’Ariane : le registre signé de la caisse sécurisée')
    if cle == 'contenu|télécharger|':
        return dessiner('Fichier de l’archive signée d’un exercice clos', 'le fichier téléchargé n’est dessiné nulle part ; le code le sait par la page des archives : manque pour la maquette seulement')
    if cle == 'contenu|vérifier l’archive|':
        if n == ARCHIVES_ECHEC:
            return page(ARCHIVES_ECHEC, 'la vérification échoue : la page dessinée avec la puce « Vérification échouée »')
        return page(ARCHIVES, 'la vérification donne la puce « Intègre » : la page des archives la montre déjà')
    if cle == 'contenu|télécharger l’attestation (pdf)|':
        return dessiner('PDF de l’attestation de l’éditeur pour l’établissement', 'le fichier téléchargé n’est dessiné nulle part ; le code le sait par l’écran de l’attestation : manque pour la maquette seulement')
    if cle == 'contenu|afficher le mot de passe|':
        return affichage('montre ou cache le mot de passe saisi : affichage seul')
    if cle == 'contenu|signer le volet|':
        return page(ATTESTATION_SIGNEE, 'le volet 2 est signé avec le mot de passe : la page « volet 2 signé »')
    if cle == 'contenu|télécharger le volet signé|':
        return dessiner('PDF du volet 2 signé de l’attestation', 'le fichier téléchargé n’est dessiné nulle part ; le code le sait par l’écran du volet signé : manque pour la maquette seulement')
    if cle == 'contenu|choisir un fichier|':
        return affichage('ouvre le sélecteur de fichier du navigateur : aucun écran de PILIQI')
    if cle == 'contenu|paiements|go':
        return page(LISTE_PAI, 'fil d’Ariane : la liste des paiements')
    if cle == 'contenu|créer|':
        if n.startswith('E6.9') or n.startswith('F6.7'):
            return page(FICHE_FAC, 'la facture est créée : la fiche d’une facture, la plus proche dessinée', True)
        return page(FICHE_PAI, 'le paiement est créé : la fiche d’un paiement, la plus proche dessinée', True)
    if cle == 'contenu|annuler|go':
        if n.startswith('E6.9') or n.startswith('F6.7'):
            return page(LISTE_FACT, '« Annuler » abandonne la facture : la liste des factures')
        return page(LISTE_PAI, '« Annuler » abandonne le paiement : la liste des paiements')
    if cle == 'contenu|avoirs|go':
        return page(LISTE_AV, 'fil d’Ariane : la liste des avoirs')
    if cle == 'contenu|tk-mtr--|go':
        if lab == 'TK-MTR-2027-008192':
            return page(FICHE_TK, 'ticket du paiement : sa fiche')
        return page(FICHE_TK, 'ticket crédité par l’avoir : la fiche d’un ticket, dessinée pour TK-MTR-2027-008192', True)
    if cle == 'contenu|fermer ma caisse|relfermer' or cle == 'contenu|fermer la caisse d’un vendeur|relfermerv':
        return page(W_COMPTER, 'la fermeture d’une caisse ouvre le comptage : la fenêtre « Compter la caisse » (N6.10)')
    if cle == 'contenu|modèles répétés|':
        return dessiner('Liste des modèles de factures répétées', 'aucune page dessinée ne montre ce que fait ce bouton (pages de la partie retirées de la galerie) : manque pour le code')
    if cle == 'contenu|nouvelle facture n|go':
        return page(NOUV_FAC, '« Nouvelle facture » : le formulaire de création d’une facture')
    if cle in ('contenu|tout|lxf', 'contenu|factures|lxf', 'contenu|tickets|lxf'):
        return affichage('onglet de filtre de la liste : affichage seul')
    if cle == 'contenu|voir tk-mtr--|go':
        if lib_doc(lab) == 'TK-MTR-2027-008192':
            return page(FICHE_TK, 'ticket TK-MTR-2027-008192 : sa fiche')
        return page(FICHE_TK, 'autre ticket : la fiche d’un ticket, dessinée pour TK-MTR-2027-008192', True)
    if cle == 'contenu|voir le brouillon|go':
        return page(NOUV_FAC, 'brouillon de facture : le formulaire de facture modifiable jusqu’à l’émission, le plus proche dessiné', True)
    if cle == 'contenu|transformer en facture|':
        return page(W_TRANSFORMER, '« Transformer en facture » : la fenêtre N6.1 depuis la fiche du ticket')
    if cle == 'contenu|réimprimer|':
        return page(W_80MM_DUPLICATA, 'réimpression : le ticket de 80 mm marqué « DUPLICATA » (celui dessiné est à Saint-Martin, même personne)', True)
    if cle == 'contenu|encaisser|fenc':
        if n in (FENETRE_ENCAISSER, 'E6.3-encaisser-refus-especes'):
            return page(n, 'la fenêtre « Encaisser » est déjà ouverte dans cette page dessinée')
        return page(FENETRE_ENCAISSER, 'encaisser FAC-MTR-2027-000394 : la fenêtre « Encaisser » (modes et date de réception)')
    if cle == 'contenu|relancer|frel':
        return hors(HORS_RELANCER, 'relancer une facture en retard : fenêtre dessinée en partie 23 (même compte)')
    if cle == 'contenu|nouvel avoir n|go':
        return page(NOUV_AV, '« Nouvel avoir » : le formulaire de création d’un avoir')
    if cle == 'contenu|voir av-mtr--|go':
        if lib_doc(lab) == 'AV-MTR-2027-000033':
            return page(FICHE_AV, 'avoir AV-MTR-2027-000033 : sa fiche')
        return page(FICHE_AV, 'autre avoir : la fiche d’un avoir, dessinée pour AV-MTR-2027-000033', True)
    if cle in ('contenu|remboursé ↕|', 'contenu|clôture ↕|', 'contenu|écart ↕|'):
        return affichage('tri de la colonne : affichage seul')
    if cle == 'contenu|rembourser|':
        return page(W_REMBOURSER, '« Rembourser » : la fenêtre de remboursement du crédit (N6.9)')
    if cle == 'contenu|nouveau paiement n|go':
        return page(NOUV_PAI, '« Nouveau paiement » : le formulaire de création d’un paiement')
    if cle == 'contenu|voir le paiement du|go':
        return page(FICHE_PAI, 'autre paiement : la fiche d’un paiement, dessinée pour celui du 27/11/2027', True)
    if cle == 'contenu|télécharger le reçu (pdf)|':
        return dessiner('PDF du reçu de paiement (série RP)', 'le fichier du reçu n’est dessiné nulle part ; le code le sait par la fiche du paiement : manque pour la maquette seulement')
    if cle == 'contenu|fac-mtr--|go':
        return page(FICHE_FAC_F, 'facture réglée par le paiement : sa fiche')
    if cle == 'contenu|encaisser un acompte|':
        return page(W_ACOMPTE, '« Encaisser un acompte » : la fenêtre N6.8')
    if cle == 'contenu|compter|':
        return page(W_COMPTER, '« Compter » : la fenêtre « Compter la caisse » (N6.10)')
    if cle == 'contenu|clôturer la journée|zclot':
        return page(F_CONFIRM_Z, '« Clôturer la journée » : la fenêtre de confirmation')
    if cle == 'contenu|voir z-mtr--|go':
        if lib_doc(lab) == 'Z-MTR-2027-000258':
            return page(FICHE_Z, 'ticket Z du 02/12/2027 : sa fiche')
        return page(FICHE_Z, 'autre ticket Z : la fiche d’une clôture, dessinée pour le 02/12/2027', True)
    if cle == 'contenu|tk-mtr--|':
        if n.startswith('E6.12'):
            return page(FICHE_TK_SH, 'ticket TK-MTR-2027-008192 : sa fiche vue par S. Haddad (même compte)')
        return page(FICHE_TK, 'ticket de la journée : la fiche d’un ticket, dessinée pour TK-MTR-2027-008192', True)
    if cle == 'contenu|tk-vin--|':
        return page(FICHE_TK_SH, 'ticket d’un autre établissement (Vincennes) : la fiche d’un ticket, dessinée pour TK-MTR-2027-008192', True)
    if cle == 'contenu|fac-par--|':
        return page(FICHE_FAC_F, 'facture d’un autre établissement (Paris) : la fiche d’une facture, dessinée pour FAC-MTR-2027-000394', True)
    if cle == 'contenu|fac-mtr--|':
        return page(FICHE_FAC_F, 'facture FAC-MTR-2027-000394 : sa fiche')
    if cle == 'contenu|facture à un professionnel|newinv':
        return page(NOUV_FAC, '« Facture à un professionnel » : le formulaire de création d’une facture')
    if cle == 'contenu|attestation|':
        return page(ATTESTATION, 'le lien « Attestation » : l’attestation de l’éditeur et le volet 2 à signer')
    if cle == 'contenu|vérifier l’intégrité|regverif':
        if n == REGISTRE_ROMPU:
            return page(n, 'la vérification relancée donne le même résultat : la page dessinée avec la chaîne rompue')
        return page(REGISTRE_ROMPU, 'seul résultat dessiné de « Vérifier l’intégrité » : la chaîne rompue (une chaîne intacte garde son message actuel, non dessiné)', True)
    if cle == 'contenu|exporter le journal (csv)|regexp':
        return dessiner('Fichier CSV du journal de la caisse sécurisée', 'le fichier exporté n’est dessiné nulle part ; le code le sait par la page du registre : manque pour la maquette seulement')
    if cle == 'contenu|afficher|go':
        return dessiner('Détail d’une ligne du registre signé (« Afficher »)', 'aucune page ne montre le détail d’un enregistrement du registre et aucune règle ne dit ce qu’il affiche : manque pour le code')
    if cle == 'contenu|chercher|avch':
        return affichage('cherche le document à créditer dans la liste déjà chargée : affichage seul')
    if cle == 'contenu|émettre l’avoir|':
        if est(n, 'E6.10-avoir-refus-*'):
            return page(n, 'l’émission est refusée : la page dessinée avec l’alerte de la règle')
        return page(FICHE_AV, 'l’avoir est émis : la fiche d’un avoir, dessinée pour AV-MTR-2027-000033', True)
    if cle == 'contenu|annuler|avann':
        return page(LISTE_AV, '« Annuler » abandonne l’avoir : la liste des avoirs')
    if cle == 'contenu|créer|pvclnew':
        return page(NOUV_FAC, 'le client créé est choisi dans le formulaire de facture : la page du formulaire', True)
    if cle == 'contenu|créer & ajouter un autre|pvautre':
        return page(NOUV_FAC, 'la facture est créée et un formulaire vide s’ouvre : le formulaire de création', True)
    if cle == 'contenu|ouvrir dans l’établissement|go':
        if '"g":"MTR"' in (e['data_r'] or ''):
            return page(RELEVES, 'relevé des caisses de l’établissement de Montreuil (celui dessiné, pour H. Perrin)')
        return page(RELEVES, 'relevé des caisses d’un autre établissement : l’écran « Les caisses », dessiné pour Montreuil', True)
    raise KeyError(cle + ' / ' + n)


def main():
    inv = json.load(open(os.path.join(PARTIE, 'inventaire.json'), encoding='utf8'))
    pages = {p['page']: p for p in inv['pages']}
    par_cle = collections.OrderedDict()
    for p in inv['pages']:
        for e in p['elements']:
            if e['zone'] == 'note' or e['decision'].get('etat') != 'a_decider':
                continue
            d = decider(p['page'], e, pages)
            par_cle.setdefault(e['cle'], []).append((p['page'], e, d))
    regles, elements = [], []
    for cle, lst in par_cle.items():
        def sig(d):
            return json.dumps(d, sort_keys=True, ensure_ascii=False)
        groupes = collections.OrderedDict()
        for n, e, d in lst:
            groupes.setdefault(sig(d), (d, []))[1].append((n, e))
        # les groupes sont séparables par page si aucune page n'est dans deux groupes
        vus = collections.Counter()
        for s, (d, els) in groupes.items():
            for n in {n for n, _ in els}:
                vus[n] += 1
        if len(groupes) == 1:
            d, els = next(iter(groupes.values()))
            regles.append(dict(cle=cle, **d))
        elif all(c == 1 for c in vus.values()):
            for s, (d, els) in groupes.items():
                regles.append(dict(cle=cle, pages=sorted({n for n, _ in els}), **d))
        else:
            for n, e, d in lst:
                elements.append(dict(page=n, index=e['i'], libelle=e['libelle'], **d))
    sortie = {'partie': '06', 'commencer': CAISSE, 'regles': regles, 'elements': elements}
    with open(os.path.join(PARTIE, 'decisions.json'), 'w', encoding='utf8') as f:
        json.dump(sortie, f, ensure_ascii=False, indent=1)
    print('règles : %d ; éléments : %d ; clés : %d' % (len(regles), len(elements), len(par_cle)))


if __name__ == '__main__':
    main()
