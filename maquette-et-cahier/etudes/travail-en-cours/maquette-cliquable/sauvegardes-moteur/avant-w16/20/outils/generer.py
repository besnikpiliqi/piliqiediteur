"""Génère parties/20/decisions.json : table des décisions de l'agent pour la partie 20.

Lancer (depuis moteur/) :  python3 -I parties/20/outils/generer.py
Écrit parties/20/decisions.json et parties/20/outils/_non_decides.txt (éléments non couverts).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import Decisions, charge, global_cle, RACINE  # noqa: E402

inv = charge('20')
PAGES = {p['page']: p for p in inv['pages']}

# ------------------------------------------------------------------ pages de la partie
FORM_ACC = 'E20.1-073-nouvelle-facture-d-achat-fichiers-acceptes-et-documents-joints'
FORM_CTRL = 'E20.1-073-nouvelle-facture-d-achat-fichiers-en-controle'
FICHE_ACH = 'E20.2-fiche-achat-piece-et-documents-joints'
FICHE_SUSP = 'N20.2-fiche-achat-lecture-seule-societe-suspendue'
FICHE_BLOQ = 'N20.2-fiche-achat-piece-bloquee-et-question-du-comptable'
FICHE_MANQ = 'N20.2-fiche-achat-piece-manquante-et-documents-joints'
AVOIR = 'E20.3-fiche-avoir-fournisseur-piece-et-documents-joints'
NEWFOU_E = 'E20.4-072-nouveau-fournisseur-contact'
FOU_E = 'E20.4-fiche-fournisseur-de-l-etablissement-contact'
FOU_ARCH = 'E20.5-fiche-fournisseur-archivee-compte-et-documents'
FOU_SOC = 'E20.5-fiche-fournisseur-de-la-societe-contact-compte-et-documents'
NEWFOU_S = 'E20.5-nouveau-fournisseur-contact-et-fonction'
LIST_FILTRES = 'E20.7-fournisseurs-de-la-societe-filtres-compte'
LIST_AUCUN = 'E20.7-fournisseurs-de-la-societe-aucun-compte-a-confirmer'
FREC = 'E20.8-facture-recue-compte-de-paiement'
DL = 'E20.9-telecharger-les-documents-documents-joints-et-piece-bloquee'
AUDIT = 'E20.12-journal-d-audit-evenements-des-fichiers-et-des-comptes'
CH_E_LIRE = 'E20.6-charges-lecture-d-une-piece-en-plusieurs-fichiers'
CH_E_ILL = 'E20.6-charges-lecture-d-une-piece-illisible-corriger'
ADD_SOC_CARB = 'F20.2-E10.1-ajouter-une-charge-carburant-pieces'
ADD_ETAB = 'F20.2-E10.2-ajouter-une-charge-etablissement-pieces'
ADD_SOC_FOU = 'F20.2-E4.12-charges-fournisseur-de-la-societe-pieces'
J_VIDE = 'N20.1-joindre-des-fichiers-vide'
J_ACC = 'N20.1-joindre-des-fichiers-acceptes'
J_VALIDEE = 'N20.1-joindre-des-fichiers-piece-validee-ajouter-une-page'
J_DOC = 'N20.1-joindre-un-document-libelle'
J_DOC_FOU = 'N20.1-joindre-un-document-a-la-fiche-du-fournisseur'
C_COMPARE_OUI = 'N20.3-comparer-un-iban-c-est-le-compte'
C_COMPARE_NON = 'N20.3-comparer-un-iban-ce-n-est-pas-le-compte'
C_CHANGER = 'N20.3-changer-de-compte-case-a-cocher'
C_ENREG = 'N20.3-enregistrer-un-compte'
C_CONFIRMER = 'N20.3-confirmer-le-compte'
C_REFUSER = 'N20.3-refuser-le-compte-motif-obligatoire'
C_AFFICHE = 'N20.3-compte-bancaire-iban-affiche'
C_ACONF_PROP = 'N20.3-compte-bancaire-a-confirmer-proprietaire'
C_ACONF_ADM = 'N20.3-compte-bancaire-a-confirmer-administrateur'
C_AUCUN = 'N20.3-compte-bancaire-aucun-compte'
C_REFUSE = 'N20.3-compte-bancaire-refuse'
D_AUCUN = 'N20.4-aucun-compte-a-verifier'
D_PROP = 'N20.4-carte-comptes-bancaires-a-verifier-proprietaire'
DOC_OK = 'N20.5-documents-de-la-fiche-du-fournisseur'
DOC_RETIRE = 'N20.5-documents-de-la-fiche-document-retire'

for p in (FORM_ACC, FORM_CTRL, FICHE_ACH, FICHE_SUSP, FICHE_BLOQ, FICHE_MANQ, AVOIR, NEWFOU_E, FOU_E, FOU_ARCH,
          FOU_SOC, NEWFOU_S, LIST_FILTRES, LIST_AUCUN, FREC, DL, AUDIT, CH_E_LIRE, CH_E_ILL, ADD_SOC_CARB, ADD_ETAB,
          ADD_SOC_FOU, J_VIDE, J_ACC, J_VALIDEE, J_DOC, J_DOC_FOU, C_COMPARE_OUI, C_COMPARE_NON, C_CHANGER, C_ENREG,
          C_CONFIRMER, C_REFUSER, C_AFFICHE, C_ACONF_PROP, C_ACONF_ADM, C_AUCUN, C_REFUSE, D_AUCUN, D_PROP,
          DOC_OK, DOC_RETIRE):
    assert p in PAGES, p


def H(nom):
    """Clé globale d'une page d'une autre partie (erreur si elle n'existe pas)."""
    k = global_cle(nom)
    assert k, nom
    return k


D = Decisions('20', FORM_ACC)

# ------------------------------------------------------------------ comptes
def compte(pg):
    c = pg['compte'] or ''
    for pre, v in (('SH S. Haddad', 'SH'), ('HP H. Perrin', 'HP'), ('AM A. Morel', 'AM'), ('AB A. Bernard', 'AB'),
                   ('LF L. Fontaine', 'LF'), ('JM J. Morel', 'JM'), ('CD Claire', 'CD'), ('IB Inès', 'IB'),
                   ('JP Jean', 'JP'), ('NR N. Roux', 'NR')):
        if c.startswith(pre):
            return v
    return ''


# page sous la fenêtre (Fermer / Annuler d'une fenêtre) : (type, cible, raison)
SOUS_FENETRE = {
    NEWFOU_S: ('page', LIST_FILTRES, "la liste des fournisseurs de la société, sous la fenêtre « Nouveau fournisseur » (état fermé dessiné au plus proche)"),
    CH_E_LIRE: ('hors', H('E10.2-charges-etablissement-ligne-mixte'), "la page « Charges de l'établissement » sans la fenêtre de lecture : dessinée en partie 10"),
    CH_E_ILL: ('hors', H('E10.2-charges-etablissement-ligne-mixte'), "la page « Charges de l'établissement » sans la fenêtre de lecture : dessinée en partie 10"),
    ADD_SOC_CARB: ('hors', H('E10.1-charges-entete-et-tva-du-mois'), "la page « Charges de la société » sans la fenêtre : dessinée en partie 10"),
    ADD_SOC_FOU: ('hors', H('E10.1-charges-entete-et-tva-du-mois'), "la page « Charges de la société » sans la fenêtre : dessinée en partie 10"),
    ADD_ETAB: ('hors', H('E10.2-charges-etablissement-ligne-mixte'), "la page « Charges de l'établissement » sans la fenêtre : dessinée en partie 10"),
    J_VALIDEE: ('page', FICHE_ACH, "la fiche de l'achat sous la fenêtre « Joindre des fichiers » (même achat, pièce validée de quatre fichiers)"),
    J_DOC: ('page', FORM_ACC, "le brouillon d'achat sous la fenêtre (état dessiné au plus proche)"),
    J_DOC_FOU: ('page', FOU_SOC, "la fiche du fournisseur sous la fenêtre « Joindre un document » (même fiche)"),
    'N20.1-joindre-des-fichiers-en-controle': ('page', FORM_CTRL, "le brouillon d'achat dont des fichiers sont en contrôle, sous la fenêtre"),
    'F20.6-N10.4-piece-deja-deposee-message': ('hors', H('N10.4-mes-notes-de-frais'), "la liste « Mes notes de frais » sous la fenêtre : dessinée en partie 10"),
    'F20.6-N10.4-remplacer-la-piece-ancienne-gardee': ('hors', H('N10.4-mes-notes-de-frais'), "la liste « Mes notes de frais » sous la fenêtre : dessinée en partie 10"),
    'F20.1-N15.3-repondre-refus-fichiers-trop-lourd': ('hors', H('N15.3-repondre'), "la réponse du client à la demande du comptable, sans fichier : dessinée en partie 15"),
    'F20.1-R15.1-joindre-des-fichiers-trop-lourd': ('hors', H('R15.1-echanges-du-dossier'), "les échanges du dossier sous la fenêtre : dessinés en partie 15"),
    'E20.10-n14-1-piece-ouverte-fichiers-recus-et-documents-joints': ('hors', H('N14.1-ventes-et-achats-suivi-des-pieces'), "le suivi des pièces de l'expert-comptable déclaré, sous la pièce ouverte : partie 14"),
    'E20.10-r14-1-piece-ouverte-fichiers-recus-et-documents-joints': ('hors', H('R14.1-suivi-des-pieces'), "le suivi des pièces du cabinet, sous la pièce ouverte : partie 14"),
    'N20.3-changer-de-compte-case-a-cocher': ('page', FOU_SOC, "la fiche du fournisseur sous la fenêtre (même fiche, compte en cours)"),
    'N20.3-comparer-un-iban-c-est-le-compte': ('page', FOU_SOC, "la fiche du fournisseur sous la fenêtre (même fiche)"),
    'N20.3-comparer-un-iban-ce-n-est-pas-le-compte': ('page', FOU_SOC, "la fiche du fournisseur sous la fenêtre (même fiche)"),
    'N20.3-enregistrer-un-compte': ('page', C_AUCUN, "la fiche du fournisseur sans compte, sous la fenêtre « Enregistrer un compte »"),
    'N20.3-enregistrer-un-compte-deja-un-autre-fournisseur': ('page', C_AUCUN, "la fiche du fournisseur sans compte, sous la fenêtre"),
    'N20.3-enregistrer-un-compte-iban-invalide': ('page', C_AUCUN, "la fiche du fournisseur sans compte, sous la fenêtre"),
    'N20.3-enregistrer-un-compte-pays-sans-iban': ('page', C_AUCUN, "la fiche du fournisseur sans compte, sous la fenêtre"),
    'N20.3-confirmer-le-compte': ('page', C_ACONF_PROP, "la fiche avec le compte à confirmer, sous la fenêtre de confirmation (même fournisseur)"),
    'N20.3-refuser-le-compte-motif-obligatoire': ('page', C_ACONF_PROP, "la fiche avec le compte à confirmer, sous la fenêtre de refus (même fournisseur)"),
}
for k in ('N20.1-joindre-des-fichiers-acceptes', 'N20.1-joindre-des-fichiers-connexion-perdue', 'N20.1-joindre-des-fichiers-dix-fichiers-atteints',
          'N20.1-joindre-des-fichiers-fichier-trop-lourd', 'N20.1-joindre-des-fichiers-meme-fichier-deja-depose',
          'N20.1-joindre-des-fichiers-refuses', 'N20.1-joindre-des-fichiers-vide'):
    SOUS_FENETRE[k] = ('page', FORM_ACC, "le brouillon d'achat sous la fenêtre « Joindre des fichiers » (même saisie, état dessiné au plus proche)")
for k in list(SOUS_FENETRE):
    assert k in PAGES, k
    t, c, r = SOUS_FENETRE[k]
    if t == 'page':
        assert c in PAGES, c


def sous_fenetre(pg, e, verbe):
    t, c, r = SOUS_FENETRE[pg['page']]
    r = f'« {verbe} » : ' + r
    if t == 'page':
        D.page(pg, e, c, r, proche=True)
    else:
        D.hors(pg, e, c, r)


# ------------------------------------------------------------------ menu
HORS_MENU = {
    # (compte, libellé normalisé) -> (cible_hors, raison)
}


def menu(pg, e):
    c = compte(pg)
    cle = e['cle']
    lab = cle.split('|')[2]
    sp = pg['sp']
    p = pg['page']
    if c == 'SH':
        if sp == 'soc':
            if lab in ('tableau de bord', 'mo mobile express siren'):
                a_confirmer = p in (C_ACONF_PROP, C_CONFIRMER, C_REFUSER) or p == D_PROP
                cible = D_PROP if a_confirmer else D_AUCUN
                D.page(pg, e, cible, "tableau de bord de S. Haddad (même compte) : " + (
                    "la carte « Comptes bancaires à vérifier » est affichée, un compte attend sa confirmation"
                    if a_confirmer else "aucun compte ni facture à vérifier, la carte n'apparaît pas"))
            elif lab == 'comptes':
                D.hors(pg, e, H('E9.10-comptes-autorisations-facture-electronique'), "entrée « Comptes » de la société : écran dessiné en partie 09")
            elif lab == 'documents':
                D.hors(pg, e, H('N15.4-mon-expert-comptable-documents'), "entrée « Documents » de « Mon cabinet » : écran dessiné en partie 15")
            elif lab == 'télécharger les documents':
                D.hors(pg, e, H('E11.4-telecharger-les-documents-de-la-societe'), "« Télécharger les documents » de la société : écran dessiné en partie 11")
            else:
                return False
        else:  # SH dans un établissement (factures reçues)
            m = {
                'tableau de bord': (H('E11.1-tableau-de-bord-d-un-etablissement'), "tableau de bord d'un établissement : écran dessiné en partie 11"),
                'la société': (None, None),
                'télécharger les documents': (H('F11.8-piece-manquante-d-une-charge-validee'), "« Télécharger les documents » d'un établissement : écran dessiné en partie 11"),
                'fournisseurs': (H('E4.7-fournisseurs-colonne-siren-et-pays'), "liste des fournisseurs de l'établissement : écran dessiné en partie 04"),
                'avoirs fournisseur': (H('E5.7-liste-avoirs-fournisseur'), "liste des avoirs fournisseur : écran dessiné en partie 05"),
                'prix de vente': (H('E5.9-prix-de-vente'), "page « Prix de vente » : écran dessiné en partie 05"),
            }
            if lab == 'la société':
                D.page(pg, e, D_AUCUN, "« La société » : le tableau de bord de la société de S. Haddad (même compte, autre espace)")
            elif lab in m:
                D.hors(pg, e, m[lab][0], m[lab][1])
            else:
                return False
    elif c == 'HP':
        if lab == 'fournisseurs':
            D.page(pg, e, FOU_E, "entrée « Fournisseurs » de H. Perrin (même compte) : la fiche d'un fournisseur de l'établissement, seule page « Fournisseurs » de ce compte dans la partie (la liste est dessinée en partie 04)", proche=True)
        elif lab == 'factures d’achat':
            D.page(pg, e, FICHE_ACH, "entrée « Factures d'achat » de H. Perrin (même compte) : la fiche d'une facture d'achat, page de la partie la plus proche de la liste (dessinée en partie 05)", proche=True)
        else:
            return False
    elif c == 'AM':
        m = {'mo mobile express siren': H('F11.4-graphiques-et-tva-d-un-administrateur'), 'tableau de bord': H('F11.4-graphiques-et-tva-d-un-administrateur')}
        if lab in m:
            D.hors(pg, e, m[lab], "tableau de bord d'un administrateur : écran dessiné en partie 11 (autre administrateur)")
        elif lab == 'télécharger les documents':
            D.hors(pg, e, H('E11.4-telecharger-les-documents-de-la-societe'), "« Télécharger les documents » de la société : écran dessiné en partie 11")
        else:
            return False
    elif c in ('AB', 'LF'):
        if lab in ('mo mobile express siren', 'tableau de bord'):
            D.hors(pg, e, H('F11.4-graphiques-et-tva-d-un-administrateur'), "tableau de bord d'un administrateur : écran dessiné en partie 11 (autre administrateur)")
        elif lab == 'télécharger les documents':
            D.hors(pg, e, H('E11.4-telecharger-les-documents-de-la-societe'), "« Télécharger les documents » de la société : écran dessiné en partie 11")
        elif lab == 'fournisseurs':
            D.hors(pg, e, H('N4.1-fournisseurs-de-la-societe-administrateur'), "liste des fournisseurs vue par un administrateur : écran dessiné en partie 04")
        else:
            return False
    elif c == 'JM':
        m = {
            'at atelier morel siren': (H('E11.5-accueil-de-la-societe'), "tableau de bord d'une société : écran dessiné en partie 11 (autre société)"),
            'fournisseurs': (H('N4.1-fournisseurs-de-la-societe'), "liste des fournisseurs de la société : écran dessiné en partie 04 (autre société)"),
            'journal d’audit': (H('E9.11-journal-d-audit-facture-electronique'), "journal d'audit de la société : écran dessiné en partie 09 (autre société)"),
            'télécharger les documents': (H('E11.4-telecharger-les-documents-de-la-societe'), "« Télécharger les documents » de la société : écran dessiné en partie 11 (autre société)"),
        }
        if lab in m:
            D.hors(pg, e, *m[lab])
        else:
            return False
    elif c in ('CD', 'IB'):
        m = {
            'ca cabinet exemple siren': (H('R13.5-identite-du-cabinet'), "carte du cabinet (identité) : écran dessiné en partie 13"),
            'portefeuille': (H('R13.3-dossiers-proprietaire') if c == 'CD' else H('R13.3-dossiers-membre'), "« Portefeuille » du cabinet : les dossiers, écran dessiné en partie 13"),
            'nouveau dossier': (H('R13.3-nouveau-dossier'), "« Nouveau dossier » du cabinet : écran dessiné en partie 13"),
            'règles fiscales veille et mises à jour': (H('E3.4-veille-du-cabinet-versions'), "veille et mises à jour du cabinet : écran dessiné en partie 03"),
        }
        if lab in m:
            D.hors(pg, e, *m[lab])
        else:
            return False
    elif c == 'JP':
        m = {
            'tr troc multimédia siren': (None, "page d'accueil du dossier de Troc Multimédia vue par l'expert-comptable déclaré : dessinée dans une autre partie, page non retrouvée"),
            'justificatifs': (H('N16.1-pieces-expert-comptable-declare'), "pièces de l'expert-comptable déclaré : écran dessiné en partie 16"),
            'télécharger les documents': (H('C11.3-charges-de-toute-la-societe-expert-comptable-declare'), "« Télécharger les documents » vu par l'expert-comptable déclaré : écran dessiné en partie 11"),
        }
        if lab in m:
            D.hors(pg, e, *m[lab])
        else:
            return False
    else:
        return False
    return True


# ------------------------------------------------------------------ gestes de contenu et de fenêtre
def contenu(pg, e):
    cle = e['cle']
    zone, lab, da = cle.split('|')
    lab_o = e['libelle']
    p = pg['page']
    c = compte(pg)
    sp = pg['sp']
    a_fen = pg['a_fenetre']
    href_diese = e['href'] == '#'

    # ---- grilles des charges
    if da == 'chcase':
        D.affichage(pg, e, "une case du tableau des charges choisit le mois de la liste affichée sous le tableau : la page le montre déjà, aucun écran")
        return True
    if da == 'chadd':
        if p in (CH_E_LIRE, CH_E_ILL):
            D.page(pg, e, ADD_ETAB, "ajouter une charge à ce mois : la fenêtre « Ajouter une charge » de l'établissement, même compte (H. Perrin)")
        else:
            D.page(pg, e, p, "la fenêtre « Ajouter une charge » est déjà ouverte sur cette page, qui est le résultat du geste")
        return True
    if da == 'chetat':
        D.affichage(pg, e, "« Télécharger » l'état des charges (PDF ou Excel) : le navigateur enregistre un fichier, l'application n'affiche aucun écran")
        return True
    if da == 'chtypes':
        D.dessiner(pg, e, "Fenêtre « Types de charge » de la société (la liste des types de la société)", "aucune page de la maquette ne montre cette fenêtre (charges-et-tva.md l. 31)")
        return True
    if da == 'chtyadd':
        D.dessiner(pg, e, "Fenêtre « Ajouter un type de charge »", "aucune page de la maquette ne montre cette fenêtre (charges-et-tva.md l. 31)")
        return True
    if da == 'chtydel':
        D.dessiner(pg, e, "Suppression d'un type de charge (confirmation)", "aucune page de la maquette ne montre ce résultat (charges-et-tva.md l. 31)")
        return True
    if da == 'chview':
        if p in (CH_E_LIRE, CH_E_ILL):
            D.page(pg, e, p, "la pièce de la charge est lue dans la fenêtre déjà ouverte sur cette page")
        else:
            D.page_hors = None
            D.hors(pg, e, H(CH_E_LIRE), "lire la pièce d'une charge : la fenêtre de lecture est dessinée dans cette partie, mais pour le compte d'un autre établissement (H. Perrin) ; un lien vers lui est refusé hors de la partie")
        return True
    if da == 'chsc':
        D.dessiner(pg, e, "Fenêtre pour écrire les chiffres d'une charge déposée sans chiffres (saisie du client)", "aucune page ne montre cette saisie (charges-et-tva.md l. 44 et l. 56) ; la fenêtre « Ajouter une charge » en donne les champs")
        return True
    if da == 'chdel':
        D.dessiner(pg, e, "Confirmation de suppression d'une charge à valider", "aucune page ne montre ce résultat (une charge validée ne s'efface jamais : charges-et-tva.md l. 46)")
        return True
    if da == 'chgladd':
        D.affichage(pg, e, "« Ajouter un autre taux » ajoute une ligne de taux dans la fenêtre : geste d'affichage")
        return True
    if da == 'chgldel':
        D.affichage(pg, e, "« Retirer cette ligne » retire une ligne de taux de la fenêtre avant l'enregistrement : geste d'affichage")
        return True
    if da == 'mclose' and lab in ('fermer', 'annuler'):
        sous_fenetre(pg, e, lab_o)
        return True
    if zone == 'fenetre' and lab.startswith('enregistrer (à valider'):
        if sp == 'etab':
            D.hors(pg, e, H('E10.2-charges-etablissement-ligne-mixte'), "enregistrer la charge : retour à la liste « Charges de l'établissement » avec la charge à valider, écran dessiné en partie 10")
        else:
            D.hors(pg, e, H('E10.1-charges-entete-et-tva-du-mois'), "enregistrer la charge : retour à la liste « Charges de la société » avec la charge à valider, écran dessiné en partie 10")
        return True

    # ---- fermer / annuler d'une fenêtre
    if zone == 'fenetre' and lab in ('fermer', 'annuler'):
        sous_fenetre(pg, e, lab_o)
        return True

    # ---- pièces et documents : retirer, remplacer, télécharger...
    if lab == 'retirer':
        if not href_diese and zone == 'contenu' and pg['page'] in (FORM_ACC, FORM_CTRL) or (not href_diese and zone == 'contenu' and pg['page'].startswith('N20.1')):
            D.affichage(pg, e, "retirer une ligne de produit du brouillon : geste d'affichage de la saisie, avant « Créer »")
            return True
        if p in (FOU_ARCH, FOU_SOC, DOC_OK, DOC_RETIRE) or p in ('N20.3-compte-bancaire-lecture-seule-societe-suspendue',):
            D.page(pg, e, DOC_RETIRE, "retirer un document de la fiche : le document se marque « Retiré » et reste gardé (même fournisseur, même compte)")
            return True
        D.dessiner(pg, e, "Liste des fichiers d'une pièce de brouillon après le retrait d'un fichier (il reste gardé, marqué « Retiré »)",
                   "aucune page ne montre ce résultat : la page « acceptés » ne montre que le fichier remplacé (achats-et-stock.md l. 30)")
        return True
    if lab == 'remplacer' and zone == 'fenetre':
        D.affichage(pg, e, "« Remplacer » ouvre le sélecteur de fichiers du système ; le résultat (un fichier remplacé, gardé) est dessiné dans la même liste")
        return True
    if lab == 'remplacer' and zone == 'contenu':
        D.affichage(pg, e, "« Remplacer » ouvre le sélecteur de fichiers du système ; la page « acceptés » montre déjà un fichier remplacé et gardé")
        return True
    if lab in ('descendre', 'remonter'):
        D.affichage(pg, e, "change l'ordre des fichiers dans la liste avant l'envoi : geste d'affichage")
        return True
    if lab in ('télécharger', 'facture-pdf') or lab.startswith('télécharger'):
        if lab == 'télécharger' and zone == 'fenetre' and p.startswith('E20.10'):
            D.affichage(pg, e, "télécharge le fichier reçu : le navigateur enregistre un fichier, aucun écran de l'application")
        else:
            D.affichage(pg, e, "télécharge le fichier (pièce ou document joint) : le navigateur l'enregistre, aucun écran de l'application")
        return True
    if lab == 'numériser vos factures papier':
        D.affichage(pg, e, "ouvre l'appareil photo ou le scanner du téléphone : aucun écran de l'application")
        return True
    if lab in ('ajouter une page', 'ajouter une copie lisible'):
        if p in (FICHE_ACH, FICHE_BLOQ):
            D.page(pg, e, J_VALIDEE, "« " + lab_o + " » : la fenêtre « Joindre des fichiers » d'une pièce validée (même achat)", proche=(lab == 'ajouter une copie lisible'))
        else:
            return False
        return True
    if lab in ('joindre la pièce',):
        if p == FICHE_MANQ and e['data_a'] != 'achpiece' or p == FICHE_MANQ:
            D.page(pg, e, J_VIDE, "« Joindre la pièce » d'un achat sans pièce : la fenêtre « Joindre des fichiers » avant tout dépôt")
        elif p == AVOIR:
            D.page(pg, e, J_VIDE, "« Joindre la pièce » de l'avoir fournisseur : la même fenêtre « Joindre des fichiers » (même compte), état au plus proche", proche=True)
        elif p.startswith('F20.8-E5.6') or p in (FICHE_ACH, FICHE_BLOQ, FICHE_SUSP, J_VALIDEE):
            D.page(pg, e, J_VIDE, "« Joindre la pièce » : la fenêtre « Joindre des fichiers » avant tout dépôt (même compte)")
        else:
            return False
        return True
    if lab == 'ajouter un document':
        if p in (FOU_ARCH, FOU_SOC, DOC_OK, DOC_RETIRE):
            D.page(pg, e, J_DOC_FOU, "« Ajouter un document » à la fiche du fournisseur : la fenêtre d'ajout d'un RIB, d'une attestation ou d'un catalogue (même compte)")
        else:
            D.page(pg, e, J_DOC, "« Ajouter un document » à un achat : la fenêtre « Joindre un document à un achat » avec son libellé (même compte)")
        return True
    if lab == 'envoyer fichiers' or lab.startswith('envoyer fichier'):
        if p == 'N20.1-joindre-des-fichiers-en-controle':
            D.page(pg, e, p, "les fichiers sont déjà en envoi et en contrôle sur cette page")
        else:
            D.page(pg, e, 'N20.1-joindre-des-fichiers-en-controle', "envoyer les fichiers : l'envoi et le contrôle en cours (un accepté, un en contrôle, un en cours d'envoi), même fenêtre, même compte", proche=True)
        return True
    if lab in ('ajouter fichiers', 'ajouter fichier', 'joindre fichiers'):
        if p == J_VALIDEE:
            D.page(pg, e, FICHE_ACH, "« Ajouter 1 fichier » : la fiche de l'achat avec ses fichiers (même achat), pièce validée de quatre fichiers", proche=True)
        elif p == J_DOC_FOU:
            D.page(pg, e, 'N20.5-documents-de-la-fiche-du-fournisseur', "« Ajouter 3 fichiers » : la section « Documents » de la fiche du fournisseur (même compte)")
        elif p == J_DOC:
            D.page(pg, e, FICHE_ACH, "« Joindre 3 fichiers » : la fiche de l'achat avec ses documents joints (même compte)", proche=True)
        else:
            return False
        return True

    return False


# ------------------------------------------------------------------ travail principal
def traite(pg, e):
    zone = e['zone']
    cle = e['cle']
    lab = e['libelle']
    ll = cle.split('|')[1]
    da = e['data_a'] or ''
    p = pg['page']
    c = compte(pg)
    sp = pg['sp']

    if zone == 'menu':
        return menu(pg, e)
    if contenu(pg, e):
        return True
    return specifiques(pg, e, ll, da, c, sp, p)


def specifiques(pg, e, ll, da, c, sp, p):
    zone = e['zone']
    lab = e['libelle']
    # ---------- fournisseurs : listes, fiches
    if ll == 'fournisseurs' and zone == 'contenu':
        if c == 'SH' and sp == 'soc' or c in ('AM', 'LF'):
            D.page(pg, e, LIST_FILTRES, "lien « Fournisseurs » : la liste des fournisseurs de la société (S. Haddad)" + (" ; autre compte d'exemple du même côté" if c != 'SH' else ""))
            return True
        if p == FREC or p.startswith('F20.5'):
            D.hors(pg, e, H('E4.7-fournisseurs-colonne-siren-et-pays'), "liste des fournisseurs de l'établissement : écran dessiné en partie 04")
            return True
        return False
    if ll in ('actifs', 'archivés', 'tous'):
        D.hors(pg, e, H('N4.1-fournisseurs-de-la-societe-archives') if ll == 'archivés' else H('N4.1-fournisseurs-de-la-societe'),
               f"filtre « {lab} » de la liste des fournisseurs : état dessiné en partie 04 (la partie 20 ne dessine que le filtre « Compte à confirmer »)")
        return True
    if ll == 'sans compte bancaire':
        D.hors(pg, e, H('N4.1-fournisseurs-de-la-societe'), "filtre « Sans compte bancaire » : liste filtrée non dessinée ; liste des fournisseurs de la société en partie 04")
        return True
    if ll == 'compte à confirmer':
        D.page(pg, e, LIST_AUCUN, "filtre « Compte à confirmer » : la liste sans résultat dessinée dans cette partie (S. Haddad : aucun compte à confirmer)", proche=False)
        return True
    if ll == 'modifier' and da == '':
        if sp == 'soc':
            D.dessiner(pg, e, "Fenêtre « Modifier le fournisseur » de la société", "aucune page ne montre la modification d'une fiche fournisseur ; la fenêtre « Nouveau fournisseur » en donne les champs (catalogue.md)")
        else:
            D.dessiner(pg, e, "Page « Modifier le fournisseur » de l'établissement", "aucune page ne montre la modification d'une fiche fournisseur d'établissement (catalogue.md)")
        return True
    if ll == 'modifier' and da == 'go':
        D.dessiner(pg, e, "Page « Modifier le fournisseur » de l'établissement", "aucune page ne montre la modification d'une fiche fournisseur d'établissement (catalogue.md)")
        return True
    if ll == 'corriger' and zone == 'fenetre':
        D.dessiner(pg, e, "Fenêtre « Corriger » une charge validée (motif obligatoire, extourne et charge nouvelle)", "aucune page ne montre cette correction (charges-et-tva.md l. 46)")
        return True
    if ll == 'archiver':
        if p == FOU_E:
            D.hors(pg, e, H('N4.2-archiver-un-fournisseur'), "archiver le fournisseur : fenêtre dessinée en partie 04")
        elif p in (FOU_SOC, C_ACONF_PROP) or p.startswith('N20.3') or p.startswith('N20.5') or p.startswith('N20.1'):
            D.page(pg, e, FOU_ARCH, "archiver Distrimobile France : la fiche archivée du même fournisseur, même compte (S. Haddad)")
        elif p == NEWFOU_S or p.startswith('E20.7'):
            D.page(pg, e, FOU_ARCH, "archiver Distrimobile France (première ligne de la liste) : la fiche archivée du même fournisseur, même compte")
        else:
            return False
        return True
    if ll == 'archiver' and da == 'foarch':
        D.hors(pg, e, H('N4.2-archiver-un-fournisseur'), "archiver le fournisseur : fenêtre dessinée en partie 04")
        return True
    if ll == 'restaurer':
        D.page(pg, e, FOU_SOC, "restaurer Distrimobile France : sa fiche active, même fournisseur et même compte (S. Haddad)")
        return True
    ligne = LIGNE.get((p, e['i']))
    if ligne and ll in ('voir', 'modifier', 'archiver') and (p == NEWFOU_S or p.startswith('E20.7')):
        premiere = ligne == 'Distrimobile France'
        if ll == 'voir':
            if premiere:
                D.page(pg, e, FOU_SOC, "« Voir » la ligne de Distrimobile France : sa fiche dessinée dans cette partie (même compte)")
            else:
                D.hors(pg, e, H('N4.2-fiche-fournisseur-de-la-societe'), f"« Voir » la ligne de {ligne} : fiche d'un fournisseur de la société, dessinée en partie 04 (la partie 20 ne dessine que celle de Distrimobile France)")
        elif ll == 'modifier':
            D.dessiner(pg, e, "Fenêtre « Modifier le fournisseur » de la société", "aucune page ne montre la modification d'une fiche fournisseur ; la fenêtre « Nouveau fournisseur » en donne les champs (catalogue.md)")
        else:
            if premiere:
                D.page(pg, e, FOU_ARCH, "archiver Distrimobile France : sa fiche archivée, dessinée dans cette partie (même compte)")
            else:
                D.hors(pg, e, H('N4.2-archiver-un-fournisseur'), f"archiver {ligne} : fenêtre d'archivage dessinée en partie 04")
        return True
    if ll in ('appeler', 'écrire'):
        D.affichage(pg, e, "lien « tel: » ou « mailto: » : ouvre l'application de téléphone ou de messagerie du poste, aucun écran de PILIQI")
        return True
    if ll == 'exporter':
        D.hors(pg, e, H('E1.1-journal-d-audit-menu-d-export') if False else H('N21.3-export-en-preparation'),
               "« Exporter » la liste des fournisseurs : l'export se prépare, écran dessiné en partie 21")
        return True
    if ll == 'nouveau fournisseur':
        if p == NEWFOU_S:
            D.page(pg, e, p, "la fenêtre « Nouveau fournisseur » est déjà ouverte sur cette page")
        else:
            D.page(pg, e, NEWFOU_S, "« Nouveau fournisseur » de la société : la fenêtre de saisie avec son contact (même compte)")
        return True
    if ll in ('fournisseur ↕', 'siren ↕', 'n° de tva ↕', 'créée dans ↕', 'achats de l’année ↕'):
        D.affichage(pg, e, "tri d'une colonne de la liste : geste d'affichage")
        return True
    if ll == 'enregistrer' and zone == 'fenetre' and p == NEWFOU_S:
        D.page(pg, e, LIST_FILTRES, "enregistrer le fournisseur : la liste des fournisseurs de la société avec le nouveau fournisseur (état au plus proche)", proche=True)
        return True
    if ll == 'annuler' and zone == 'contenu' and p == NEWFOU_E:
        D.hors(pg, e, H('E4.7-fournisseurs-colonne-siren-et-pays'), "annuler la saisie : retour à la liste des fournisseurs de l'établissement, dessinée en partie 04")
        return True
    if ll == 'créer' and zone == 'contenu' and p == NEWFOU_E:
        D.page(pg, e, FOU_E, "créer le fournisseur : sa fiche dans l'établissement, même compte (H. Perrin)", proche=True)
        return True
    if ll == 'afficher' and da == 'go':
        D.page(pg, e, FICHE_ACH, "« Afficher » une facture d'achat du fournisseur : la fiche d'achat dessinée dans cette partie (même compte, autre achat d'exemple)", proche=True) if p == FOU_E else None
        if p == FOU_E:
            return True
        D.hors(pg, e, H('E5.6-fiche-achat'), "« Afficher » : fiche d'un événement du journal, écran dessiné en partie 05")
        return True
    # ---------- journal d'audit
    if p == AUDIT and ll == 'afficher':
        D.hors(pg, e, H('E1.1-journal-d-audit-periode-et-export'), "« Afficher » le détail d'un événement du journal : le journal d'audit, partie 1b")
        return True
    # ---------- achats : liens et gestes de la saisie / de la fiche
    if ll == 'factures d’achat' and da == 'go':
        D.hors(pg, e, H('E5.4-liste-achats'), "lien « Factures d'achat » : la liste des factures d'achat de l'établissement, écran dessiné en partie 05")
        return True
    if ll == 'factures d’achat' and zone == 'contenu':
        D.hors(pg, e, H('E9.6-factures-d-achat-origine'), "lien « Factures d'achat » : liste dessinée en partie 09")
        return True
    if ll in ('reçues', 'importer en brouillon d’achat', 'refuser', 'contester'):
        m = {
            'reçues': (H('X9.0-factures-recues-exemples'), "onglet « Reçues » des factures d'achat : écran dessiné en partie 09 (exemples)"),
            'importer en brouillon d’achat': (H('N9.4-facture-recue-importee'), "importer la facture reçue en brouillon d'achat : fiche « importée en brouillon d'achat », partie 09"),
            'refuser': (H('X9.7-refuser-doublon'), "refuser la facture reçue : fenêtre « Refuser », partie 09"),
            'contester': (H('X9.2-facture-recue-electricite-en-litige'), "contester la facture reçue : facture en litige, partie 09"),
        }
        D.hors(pg, e, *m[ll])
        return True
    if da == 'avfnew' and lab.lower() == 'créer un avoir fournisseur':
        D.hors(pg, e, H('N5.3-avoir-recherche'), "« Créer un avoir fournisseur » : la fenêtre « Nouvel avoir fournisseur », écran dessiné en partie 05")
        return True
    if da == 'avfnew':
        D.hors(pg, e, H('N5.3-avoir-avec-retour'), "« Retourner ce produit » : nouvel avoir fournisseur avec retour, écran dessiné en partie 05")
        return True
    if ll == 'rattacher des frais':
        D.hors(pg, e, H('N5.5-frais'), "« Rattacher des frais » : la fenêtre « Rattacher une facture de frais », écran dessiné en partie 05")
        return True
    if da == 'achpiece' and ll == 'joindre la pièce':
        return False
    if ll == 'noter le paiement':
        D.dessiner(pg, e, "Fenêtre « Noter le paiement » d'une facture d'achat", "aucune page de la galerie ne montre cette fenêtre (les pages N5.10 de la partie 05 ne sont plus listées par sa galerie)")
        return True
    if ll == 'noter la note d’avoir':
        D.hors(pg, e, H('N5.7-note-davoir'), "« Noter la note d'avoir » : la fenêtre dessinée en partie 05")
        return True
    if da == 'go' and ll.startswith('ach-mtr'):
        D.page(pg, e, FICHE_ACH, "lien vers l'achat rattaché à l'avoir : la fiche d'achat dessinée dans cette partie, même compte", proche=True)
        return True
    if da == 'achlot':
        D.affichage(pg, e, "« Ajouter le lot » ajoute la ligne du lot d'occasion dans la saisie : geste d'affichage avant « Créer »")
        return True
    if da == 'achann' or (ll == 'annuler' and da == 'go'):
        D.hors(pg, e, H('E5.4-liste-achats'), "annuler la saisie : retour à la liste des factures d'achat, écran dessiné en partie 05")
        return True
    if ll == 'créer' and zone == 'contenu':
        D.page(pg, e, FICHE_MANQ, "créer l'achat : la fiche de l'achat saisi, même compte ; la pièce y est jointe ou signalée manquante", proche=True)
        return True
    if da == 'dlracc' or da == 'dltout' or da == 'dlpage':
        D.affichage(pg, e, "choix de période, sélection ou page de la liste des documents : geste d'affichage de la page")
        return True
    # ---------- N20.3 comptes bancaires
    if ll == 'afficher l’iban':
        if p in (C_AFFICHE,):
            return False
        D.page(pg, e, C_AFFICHE, "afficher l'IBAN entier : la fiche avec l'IBAN affiché et copiable (S. Haddad)", proche=(c != 'SH'))
        return True
    if ll == 'masquer l’iban':
        D.page(pg, e, FOU_SOC, "masquer l'IBAN : la fiche avec l'IBAN caché (même fournisseur, même compte)")
        return True
    if ll == 'copier l’iban':
        D.affichage(pg, e, "copie l'IBAN dans le presse-papiers : aucun écran")
        return True
    if ll == 'comparer un iban':
        t = p if p in (C_COMPARE_OUI, C_COMPARE_NON) else C_COMPARE_OUI
        D.page(pg, e, t, "comparer un IBAN : la fenêtre de comparaison (état « c'est le compte enregistré » dessiné, même compte)" if t == C_COMPARE_OUI else "la fenêtre de comparaison est déjà ouverte sur cette page", proche=(t == C_COMPARE_OUI and c != 'SH'))
        return True
    if ll == 'changer de compte':
        t = p if p == C_CHANGER else C_CHANGER
        D.page(pg, e, t, "changer de compte : la fenêtre « Changer de compte » (état « la case de l'appel est obligatoire » dessiné, même compte)" if t != p else "la fenêtre est déjà ouverte sur cette page", proche=(t != p))
        return True
    if ll == 'enregistrer un compte':
        D.page(pg, e, C_ENREG, "enregistrer un compte : la fenêtre « Enregistrer un compte bancaire » (même compte)")
        return True
    if ll == 'confirmer le compte':
        D.page(pg, e, C_CONFIRMER, "confirmer le compte : la fenêtre de confirmation (S. Haddad, propriétaire)")
        return True
    if ll == 'refuser' and zone == 'contenu' and p == C_ACONF_PROP:
        D.page(pg, e, C_REFUSER, "refuser le compte : la fenêtre demandant un motif (S. Haddad, propriétaire)")
        return True
    if ll == 'enregistrer le compte' and zone == 'fenetre':
        if p in ('N20.3-enregistrer-un-compte-iban-invalide', 'N20.3-enregistrer-un-compte-pays-sans-iban', C_CHANGER):
            D.page(pg, e, p, "le compte saisi est encore refusé tant qu'il n'est pas corrigé : la fenêtre reste affichée avec son message")
        elif p == C_ENREG or p == 'N20.3-enregistrer-un-compte-deja-un-autre-fournisseur':
            D.page(pg, e, FOU_SOC, "compte enregistré par le propriétaire : la fiche avec le compte en cours (même compte)", proche=True)
        else:
            return False
        return True
    if ll == 'confirmer' and zone == 'fenetre':
        D.page(pg, e, FOU_SOC, "compte confirmé : la fiche avec le compte en cours (même fournisseur, même compte)")
        return True
    if ll == 'refuser' and zone == 'fenetre':
        D.page(pg, e, C_REFUSER, "refuser le compte : la fenêtre qui demande un motif obligatoire (même compte)")
        return True
    if ll == 'refuser le compte' and zone == 'fenetre':
        D.page(pg, e, C_REFUSE, "compte refusé : la fiche avec le compte refusé gardé dans l'historique, l'ancien restant en cours (même compte)")
        return True
    if ll == 'comparer' and zone == 'fenetre':
        D.page(pg, e, p, "la comparaison se rejoue : la réponse oui / non reste dessinée sur cette page")
        return True
    if ll == 'confirmer' and zone == 'contenu':  # carte « À faire » du propriétaire
        D.page(pg, e, C_CONFIRMER, "« Confirmer » sur la carte : la fenêtre « Confirmer le compte d'un fournisseur » (S. Haddad, propriétaire) ; elle ramène ensuite à la fiche, la carte disparaît du tableau de bord")
        return True
    if ll == 'vérifié après appel':
        D.dessiner(pg, e, "Confirmation « vérifié après appel » d’une alerte", "aucune page dessinée ne montre ce résultat (même décision qu'en parties 23 et 24)")
        return True
    # ---------- tableau de bord
    if ll == 'voir la liste':
        D.hors(pg, e, H('N5.9-achats-a-verifier-liste'), "carte « Achats à vérifier » : la liste des paires, écran dessiné en partie 05")
        return True
    if da == 'afgo' and ll == 'corriger':
        D.hors(pg, e, H('E10.1-charges-entete-et-tva-du-mois'), "carte « 1 charge renvoyée par votre comptable » : la page « Charges de la société », dessinée en partie 10")
        return True
    if da == 'm1nomannuler':
        D.dessiner(pg, e, "Annulation de la nomination d’un administrateur", "aucune page dessinée ne montre ce résultat (même décision qu'en parties 23 et 24)")
        return True
    if da == 'm1nomgarder':
        D.dessiner(pg, e, "Nomination d’un administrateur gardée", "aucune page dessinée ne montre ce résultat (même décision qu'en parties 23 et 24)")
        return True
    if da == 'demcree':
        D.dessiner(pg, e, "Création de la démonstration de la société", "aucune page dessinée ne montre ce résultat (même décision qu'en parties 23 et 24)")
        return True
    if da == 'chcredgo':
        D.hors(pg, e, None, "crédit de TVA de départ : écran de TVA d'une autre partie (10), page non retrouvée")
        return True
    if da == 'grvoir':
        D.dessiner(pg, e, "Chiffres détaillés d’un graphique du tableau de bord", "aucune page dessinée ne montre ce résultat (même décision qu'en parties 23 et 24)")
        return True
    if da == 'umout':
        D.hors(pg, e, H('C1-connexion'), "après la déconnexion, l'écran de connexion (partie 2)")
        return True
    if da == 'go' and zone == 'contenu' and p.startswith('N20.4'):
        if ll.startswith('brouillons'):
            D.hors(pg, e, H('E11.1-tableau-de-bord-du-proprietaire'), "carte d'un établissement : son tableau de bord, partie 11")
        else:
            D.hors(pg, e, H('E6.12-ventes-de-la-societe-par-etablissement'), "carte d'un établissement : ses ventes, partie 06 (candidat à relire)")
        return True
    # ---------- e-mails
    if ll == 'ouvrir piliqi':
        D.page(pg, e, {'N20.6-email-compte-bancaire-a-confirmer': D_PROP,
                       'N20.6-email-compte-bancaire-confirme': FOU_SOC,
                       'N20.6-email-compte-bancaire-enregistre': FOU_SOC,
                       'N20.6-email-compte-bancaire-refuse': C_REFUSE}[p],
               {'N20.6-email-compte-bancaire-a-confirmer': "l'e-mail prévient le propriétaire : « Ouvrir PILIQI » mène à son tableau de bord, où la carte « Comptes bancaires à vérifier » attend sa confirmation",
                'N20.6-email-compte-bancaire-confirme': "l'e-mail prévient que le compte est confirmé : « Ouvrir PILIQI » mène à la fiche du fournisseur",
                'N20.6-email-compte-bancaire-enregistre': "l'e-mail prévient qu'un compte vient d'être enregistré : « Ouvrir PILIQI » mène à la fiche du fournisseur",
                'N20.6-email-compte-bancaire-refuse': "l'e-mail prévient qu'un compte est refusé : « Ouvrir PILIQI » mène à la fiche avec le compte refusé"}[p])
        return True
    # ---------- cabinet : pièce ouverte
    if p.startswith('E20.10'):
        cab = p.startswith('E20.10-r14')
        if ll in ('remettre à traiter', 'marquer traitée'):
            D.hors(pg, e, H('R14.1-suivi-des-pieces') if cab else H('N14.1-ventes-et-achats-suivi-des-pieces'), f"« {lab} » : retour au suivi des pièces avec l'état changé, écran dessiné en partie 14")
            return True
        if ll == 'poser une question':
            D.hors(pg, e, H('R14.1-piece-et-questions') if cab else H('N14.1-ventes-et-achats-piece-ouverte'), "« Poser une question » : la pièce et ses questions, écran dessiné en partie 14")
            return True
        if ll == 'journaux':
            D.hors(pg, e, H('N14.1-ventes-et-achats-journaux'), "onglet « Journaux » de « Ventes et achats » : partie 14")
            return True
        if ll == 'mois par mois':
            D.hors(pg, e, H('N14.1-ventes-et-achats-mois-par-mois'), "onglet « Mois par mois » de « Ventes et achats » : partie 14")
            return True
        if ll == 'suivi des pièces':
            D.hors(pg, e, H('N14.1-ventes-et-achats-suivi-des-pieces'), "onglet « Suivi des pièces » de « Ventes et achats » : partie 14")
            return True
        if ll == 'dossiers':
            D.hors(pg, e, H('R13.3-dossiers-membre'), "lien « Dossiers » du cabinet (membre) : partie 13")
            return True
    # ---------- F20.1 échanges
    if p.startswith('F20.1'):
        m = {
            'envoyer la réponse': (H('N15.3-repondre-envoyee'), "réponse envoyée : écran dessiné en partie 15"),
            'je n’ai pas ce document': (H('N15.3-repondre-sans-document'), "« Je n'ai pas ce document » : écran dessiné en partie 15"),
            'lire et signer': (H('N17.7-lettre-de-mission-signature-du-client'), "« Lire et signer » : la signature de la lettre de mission par le client, partie 17"),
            'nouvelle demande': (H('N15.2-nouvelle-demande'), "« Nouvelle demande » : la fenêtre dessinée en partie 15"),
            'annuler la demande': (H('R15.1-annuler-une-demande'), "« Annuler la demande » : fenêtre dessinée en partie 15"),
            'redemander': (H('R15.1-redemander'), "« Redemander » : fenêtre dessinée en partie 15"),
            'nouveau fil': (H('R15.1-nouveau-fil'), "« Nouveau fil » : fenêtre dessinée en partie 15"),
            'créer le fil': (H('R15.1-echanges-du-dossier'), "fil créé : les échanges du dossier, partie 15"),
            'envoyer': (H('R15.1-echanges-du-dossier'), "message envoyé : les échanges du dossier, partie 15"),
            'joindre des fichiers': (H('R15.1-joindre-des-fichiers'), "« Joindre des fichiers » : fenêtre dessinée en partie 15"),
            'voir': (H('R14.1-piece-et-questions'), "« Voir » la pièce : la pièce et ses questions, partie 14"),
            'voir la pièce': (H('R14.1-piece-et-questions'), "« Voir la pièce » : la pièce et ses questions, partie 14"),
            'voir les pièces': (H('R14.1-suivi-des-pieces'), "« Voir les pièces » : le suivi des pièces, partie 14"),
            'revoir la pièce': (H('R14.1-piece-et-questions'), "« Revoir la pièce » : la pièce et ses questions, partie 14"),
            'comptabiliser la pièce jointe': (H('R16.3-pieces-tenue-par-mon-cabinet'), "« Comptabiliser la pièce jointe » : pièces tenues par le cabinet, partie 16"),
            'catégoriser l’opération': (None, "catégoriser l'opération bancaire : écran de la comptabilité du cabinet, page non retrouvée"),
            'rapprocher la banque': (None, "rapprocher la banque : écran de la comptabilité du cabinet, page non retrouvée"),
        }
        if ll in m:
            D.hors(pg, e, *m[ll])
            return True
        if ll in ('relancer',):
            D.dessiner(pg, e, "Relance envoyée d’une demande du comptable", "aucune page ne montre ce résultat")
            return True
        if ll in ('clore', 'clore le fil'):
            D.dessiner(pg, e, "Fil du comptable clos", "aucune page ne montre ce résultat")
            return True
        if ll == 'dossiers':
            D.hors(pg, e, H('R13.3-dossiers-proprietaire'), "lien « Dossiers » du cabinet (propriétaire) : partie 13")
            return True
    # ---------- F20.6 notes de frais
    if p.startswith('F20.6'):
        m = {
            'déposer une note de frais': (H('N10.4-deposer-une-note'), "« Déposer une note de frais » : la fenêtre dessinée en partie 10"),
            'ajouter un trajet': (H('N10.4-deposer-une-note'), "« Ajouter un trajet » : la fenêtre de dépôt, partie 10"),
            'remplacer la pièce': (H('N10.4-remplacer-la-piece'), "« Remplacer la pièce » : la fenêtre dessinée en partie 10"),
            'déposer la note': (H('N10.4-mes-notes-de-frais'), "note déposée : la liste « Mes notes de frais », partie 10"),
        }
        if ll in m:
            D.hors(pg, e, *m[ll])
            return True
    return False


# ------------------------------------------------------------------ lignes des listes de fournisseurs
LIGNE = {}
for _pg in inv['pages']:
    nom = None
    for _e in _pg['elements']:
        if _e['libelle'].startswith('Gestes de '):
            nom = _e['libelle'][len('Gestes de '):]
        LIGNE[(_pg['page'], _e['i'])] = nom

# ------------------------------------------------------------------ boucle
non = []
for pg in inv['pages']:
    for e in pg['elements']:
        if e['decision'].get('etat') == 'decide':
            continue
        if (pg['page'], e['i']) in D.vus:
            continue
        ok = False
        try:
            ok = traite(pg, e)
        except KeyError as x:
            ok = False
            non.append(f"KeyError {x} {pg['page']} #{e['i']} {e['libelle']}")
        if not ok:
            non.append(f"{pg['page']} #{e['i']} {e['zone']} « {e['libelle']} » {e['cle']}")

D.ecrire(RACINE + 'parties/20/decisions.json')
open(RACINE + 'parties/20/outils/_non_decides.txt', 'w').write('\n'.join(non))
print(len(D.elements), 'décisions ;', len(non), 'non décidés')
