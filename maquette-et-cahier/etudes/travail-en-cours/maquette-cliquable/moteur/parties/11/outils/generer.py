"""Génère parties/11/decisions.json (table de décisions de l'agent de la partie 11).

Lancer depuis moteur/ :  python3 -I parties/11/outils/generer.py
Écrit seulement parties/11/decisions.json et parties/11/outils/_non_decides.txt.
"""
import json
import os
import sys
import collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ctx import contexte, inv  # noqa: E402

RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/11'
PAGES = {p['page']: p for p in inv['pages']}
NOMS = set(PAGES)


def compte(page):
    c = PAGES[page]['compte'] or ''
    for pre in ('SH', 'LF', 'RL', 'AM A. Marchal', 'AM A. Morel', 'CM', 'HP', 'MJ', 'TG', 'MR', 'PC'):
        if c.startswith(pre + ' '):
            return pre
    return c[:2]


# ------------------------------------------------------------------ résultats
def PAGE(cible, raison, **kw):
    assert cible in NOMS, cible
    return dict(decision='page', cible=cible, raison=raison, **kw)


def HORS(cible_hors, raison):
    return dict(decision='hors', cible_hors=cible_hors, raison=raison)


def DESS(ecran, raison, classe='maquette'):
    return dict(decision='a_dessiner', ecran=ecran, raison=raison, classe=classe)


def AFF(raison):
    return dict(decision='affichage', raison=raison)


# ------------------------------------------------------------------ menus (règle 7 : même compte)
MENU = {
    'SH': {
        'mo mobile express siren': PAGE('E11.5-accueil-de-la-societe', "l'en-tête de société mène à l'accueil de la société de S. Haddad"),
        'établissements': PAGE('E11.1-tableau-de-bord-du-proprietaire', "« Établissements » : le tableau de bord d'un établissement vu par S. Haddad (propriétaire)"),
        'télécharger les documents': PAGE('E11.4-telecharger-les-documents-de-la-societe', "« Télécharger les documents » de la société de S. Haddad"),
        'tableau de bord': PAGE('E11.5-accueil-de-la-societe', "tableau de bord de la société de S. Haddad"),
        'balance': PAGE('N11.5-balance', "balance de la société de S. Haddad (toute la société)"),
        'grand livre': PAGE('N11.4-grand-livre', "grand livre de S. Haddad (compte de tiers, état d'ouverture de l'écran)"),
        'lettrage': PAGE('N11.6-lettrage', "lettrage de S. Haddad, lignes non lettrées"),
        'fichier des écritures': PAGE('N11.12-fec-exercice-en-cours', "fichier des écritures : l'exercice en cours, premier état de l'écran"),
        'immobilisations': PAGE('N11.8-immobilisations', "liste des immobilisations de S. Haddad"),
        'clôture de l’exercice': PAGE('N11.10-cloture-etapes', "clôture de l'exercice : les étapes, premier état de l'écran"),
        'écritures': PAGE('N11.2-ecritures', "liste des écritures du mois de S. Haddad"),
        'tenue de l’exercice': PAGE('N11.1-tenue-dans-piliqi', "tenue de l'exercice : « Tenue dans PILIQI », premier état de l'écran"),
        'comptabilité': PAGE('E11.6-comptabilite-tenue-dans-piliqi', "carte « Comptabilité » de la société de S. Haddad"),
        'la société': PAGE('E11.5-accueil-de-la-societe', "entrée « La société » du menu d'un établissement : l'accueil de la société, même compte"),
        'mt montreuil · croix-de-chavaux mobile express · mtr': PAGE('E11.1-tableau-de-bord-du-proprietaire', "tableau de bord de Montreuil vu par S. Haddad"),
        'clôtures de caisse': HORS('06:E6.13-caisses-de-la-societe-derniere-cloture', "clôtures de caisse : écran de la partie 06 (caisses de la société, vues de S. Haddad)"),
        'inventaire d’ouverture': HORS('19:E19.8-stock-et-occasions-societe', "inventaire d'ouverture : écran de la partie 19 vu de S. Haddad (stock et occasions de la société)"),
        'livre de police': HORS('12:E12.2-livre-societe', "livre de police : écran de la partie 12 vu de S. Haddad"),
        'prix de vente': HORS(None, "« Prix de vente » : dessiné en partie 05 pour le responsable de Montreuil ; aucune page sûre pour S. Haddad"),
    },
    'LF': {
        'grand livre': PAGE('N11.4-grand-livre-administrateur', "grand livre lu par L. Fontaine, administrateur"),
        'immobilisations': PAGE('N11.8-immobilisations-administrateur', "immobilisations lues par L. Fontaine, administrateur"),
        'lettrage': PAGE('N11.6-lettrage-lecture-seule', "lettrage lu par L. Fontaine, administrateur"),
        'tenue de l’exercice': PAGE('N11.1-lecture-seule', "tenue de l'exercice lue par L. Fontaine, administrateur"),
        'écritures': PAGE('N11.2-lecture-seule', "écritures lues par L. Fontaine, administrateur"),
        'clôture de l’exercice': PAGE('N11.10-lecture-seule', "clôture lue par L. Fontaine, administrateur"),
        'balance': DESS("Balance lue par un administrateur (L. Fontaine, SAS Mobile Express)", "aucune page de balance n'est dessinée pour L. Fontaine (règle 7 : même compte)"),
        'télécharger les documents': DESS("Télécharger les documents de la société lu par un administrateur (L. Fontaine, SAS Mobile Express)", "aucune page « Télécharger les documents » pour L. Fontaine (règle 7 : même compte)"),
        'tableau de bord': HORS('24:E24.6-a-faire-vue-de-l-administrateur', "accueil de la société vu par L. Fontaine, administrateur : dessiné en partie 24"),
        'mo mobile express siren': HORS('24:E24.6-a-faire-vue-de-l-administrateur', "accueil de la société vu par L. Fontaine, administrateur : dessiné en partie 24"),
    },
    'RL': {
        'tableau de bord': PAGE('N11.15-a-faire-plafond-du-micro', "tableau de bord (« À faire ») de R. Lemoine : l'alerte du plafond du micro"),
        'at atelier lemoine siren': PAGE('N11.15-a-faire-plafond-du-micro', "en-tête de société d'Atelier Lemoine : son tableau de bord (« À faire »)"),
        'livre des recettes': PAGE('N11.13-livre-des-recettes', "livre des recettes de R. Lemoine"),
        'registre des achats': PAGE('N11.13-registre-des-achats', "registre des achats de R. Lemoine"),
        'télécharger les documents': DESS("Télécharger les documents de la société d'un micro-entrepreneur (R. Lemoine, EI Atelier Lemoine)", "aucune page « Télécharger les documents » pour R. Lemoine (règle 7 : même compte)"),
    },
    'AM A. Marchal': {k: DESS("Page « %s » du menu d'un entrepreneur individuel au BNC (A. Marchal, EI Studio Marchal)" % v, "aucune page de ce menu pour A. Marchal : seuls le livre-journal et le registre des immobilisations sont dessinés (règle 7 : même compte)")
                      for k, v in {
        'st studio marchal siren': 'Tableau de bord', 'tableau de bord': 'Tableau de bord', 'télécharger les documents': 'Télécharger les documents',
        'balance': 'Balance', 'clôture de l’exercice': 'Clôture de l’exercice', 'fichier des écritures': 'Fichier des écritures',
        'grand livre': 'Grand livre', 'lettrage': 'Lettrage', 'tenue de l’exercice': 'Tenue de l’exercice', 'écritures': 'Écritures'}.items()},
    'AM A. Morel': {
        'mo mobile express siren': PAGE('F11.4-graphiques-et-tva-d-un-administrateur', "en-tête de société : l'accueil de la société vu par A. Morel (la page elle-même)"),
        'télécharger les documents': DESS("Télécharger les documents de la société lu par un administrateur d'une sélection (A. Morel)", "aucune page « Télécharger les documents » pour A. Morel (règle 7 : même compte)"),
    },
    'CM': {
        'comptabilité': PAGE('C11.1-fec-de-l-expert-comptable-declare', "carte « Comptabilité » de C. Martin : le fichier des écritures (première page de la comptabilité de l'expert-comptable déclaré)"),
        'banque': DESS("Banque de la société vue par l'expert-comptable déclaré (C. Martin)", "aucune page « Banque » pour C. Martin (règle 7 : même compte)"),
        'justificatifs': DESS("Justificatifs de la société vus par l'expert-comptable déclaré (C. Martin)", "aucune page « Justificatifs » pour C. Martin (règle 7 : même compte)"),
        'mo mobile express siren': DESS("Accueil de la société vu par l'expert-comptable déclaré (C. Martin)", "aucune page d'accueil pour C. Martin (règle 7 : même compte)"),
    },
    'HP': {
        'mt montreuil · croix-de-chavaux mobile express · mtr': PAGE('E11.1-tableau-de-bord-d-un-etablissement', "tableau de bord de Montreuil vu par H. Perrin"),
        'télécharger les documents': PAGE('E11.3-telecharger-les-documents-montreuil', "« Télécharger les documents » de Montreuil vu par H. Perrin"),
        'tableau de bord': PAGE('E11.1-tableau-de-bord-d-un-etablissement', "tableau de bord de Montreuil vu par H. Perrin"),
    },
    'TG': {
        'vi vincennes · château mobile express · vin': PAGE('E11.2-tableau-de-bord-d-un-vendeur', "tableau de bord de Vincennes vu par T. Girard, vendeur"),
    },
    'MJ': {
        'ly lyon · les halles maison ferrand · lyo': PAGE('E11.1-tableau-de-bord-de-lyon', "tableau de bord de Lyon vu par M. Joseph"),
        'tableau de bord': PAGE('E11.1-tableau-de-bord-de-lyon', "tableau de bord de Lyon vu par M. Joseph"),
    },
    'MR': {k: DESS("Page « %s » de la société d'un micro-entrepreneur en SARL (M. Rey, SARL Atelier Rey)" % v, "aucune autre page n'est dessinée pour M. Rey (règle 7 : même compte)")
           for k, v in {'at atelier rey siren': 'Tableau de bord', 'tableau de bord': 'Tableau de bord', 'télécharger les documents': 'Télécharger les documents'}.items()},
    'PC': {k: DESS("Page « %s » de la société d'un entrepreneur individuel (P. Colin, EI Atelier Colin)" % v, "aucune autre page n'est dessinée pour P. Colin (règle 7 : même compte)")
           for k, v in {'at atelier colin siren': 'Tableau de bord', 'tableau de bord': 'Tableau de bord', 'télécharger les documents': 'Télécharger les documents'}.items()},
}

# ------------------------------------------------------------------ menus : même état que la page de départ (S. Haddad)
ETAT = {}
for _p in ('N11.1-societe-suspendue', 'N11.2-societe-suspendue'):
    ETAT[_p] = 'suspendue'
for _p in ('N11.1-tenue-par-mon-cabinet', 'N11.2-autre-tenue', 'N11.12-fec-tenue-par-mon-cabinet'):
    ETAT[_p] = 'cabinet'
for _p in ('N11.1-tenue-hors-de-piliqi', 'N11.12-fec-tenue-hors-de-piliqi', 'E11.6-comptabilite-tenue-hors-de-piliqi'):
    ETAT[_p] = 'hors'
for _p in ('N11.1-exercice-clos', 'N11.10-exercice-clos', 'N11.12-fec-exercice-clos'):
    ETAT[_p] = 'clos'
VARIANTE = {
    ('suspendue', 'écritures'): ('N11.2-societe-suspendue', "même état : société suspendue, écritures en lecture seule"),
    ('suspendue', 'tenue de l’exercice'): ('N11.1-societe-suspendue', "même état : société suspendue, tenue en lecture seule"),
    ('cabinet', 'écritures'): ('N11.2-autre-tenue', "même état : exercice tenu par le cabinet"),
    ('cabinet', 'tenue de l’exercice'): ('N11.1-tenue-par-mon-cabinet', "même état : exercice suivant tenu par le cabinet"),
    ('cabinet', 'fichier des écritures'): ('N11.12-fec-tenue-par-mon-cabinet', "même état : FEC remis par le cabinet"),
    ('hors', 'tenue de l’exercice'): ('N11.1-tenue-hors-de-piliqi', "même état : tenue hors de PILIQI"),
    ('hors', 'fichier des écritures'): ('N11.12-fec-tenue-hors-de-piliqi', "même état : écritures de gestion, tenue hors de PILIQI"),
    ('hors', 'comptabilité'): ('E11.6-comptabilite-tenue-hors-de-piliqi', "même état : carte « Comptabilité » en tenue hors de PILIQI"),
    ('clos', 'tenue de l’exercice'): ('N11.1-exercice-clos', "même état : exercice clos"),
    ('clos', 'clôture de l’exercice'): ('N11.10-exercice-clos', "même état : exercice clos"),
    ('clos', 'fichier des écritures'): ('N11.12-fec-exercice-clos', "même état : FEC d'un exercice clos"),
}

# ------------------------------------------------------------------ fenêtres : page sous la fenêtre
SOUS = {
    'N11.4-grand-livre-telecharger': 'N11.4-grand-livre',
    'N11.1-reprendre-l-exercice': 'N11.1-lien-termine',
    'N11.1-changer-la-tenue': 'N11.1-tenue-dans-piliqi',
    'C11.5-exercice-en-cours-a-l-arrivee': 'N11.1-tenue-dans-piliqi',
    'N11.2-figer-un-mois': 'N11.2-ecritures',
    'N11.2-extourner': 'N11.2-ecritures',
    'N11.3-saisie-vide': 'N11.2-ecritures', 'N11.3-saisie-equilibree': 'N11.2-ecritures',
    'N11.3-saisie-non-equilibree': 'N11.2-ecritures', 'N11.3-saisie-compte-hors-plan': 'N11.2-ecritures',
    'N11.3-saisie-mois-fige': 'N11.2-ecritures', 'N11.3-saisie-validee': 'N11.2-ecritures',
    'N11.7-affecter-une-operation': 'N11.7-banque-operations-a-affecter',
    'N11.7-affecter-parts-differentes': 'N11.7-banque-operations-a-affecter',
    'N11.7-affecter-a-classer': 'N11.7-banque-operations-a-affecter',
    'N11.7-contre-passer-l-affectation': 'N11.7-banque-operations-a-affecter',
    'N11.10-cloturer-l-exercice': 'N11.10-cloture-etapes',
    'N11.11-arreter-les-comptes': 'N11.11-comptes-annuels',
    'N11.14-bilan-d-ouverture-valider': 'N11.14-bilan-d-ouverture-apercu',
    'N11.8-ajouter-une-immobilisation': 'N11.8-immobilisations',
    'N11.8-ajouter-sans-date': 'N11.8-immobilisations',
    'N11.8-sortir-ou-ceder': 'N11.8-immobilisation-fiche',
    'N11.9-valider-le-stock': 'N11.9-travaux-d-inventaire',
    'N11.9-valider-une-charge-constatee-d-avance': 'N11.9-travaux-d-inventaire',
    'N11.9-ajouter-un-travail': 'N11.9-travaux-d-inventaire',
}

TICKET = HORS('06:N6.3-ticket', "ticket : écran de la partie 06 (ticket de caisse d'une vente)")
FACTURE = HORS('07:E7.6-fiche-facture-envois', "fiche d'une facture : écran de la partie 07")
AVOIR = HORS('06:E6.4-fiche-avoir-rembourser', "fiche d'un avoir : écran de la partie 06")
ACHAT = HORS('05:E5.6-fiche-achat', "fiche d'une facture d'achat : écran de la partie 05")
PAIEMENT = HORS('06:E6.5-fiche-paiement-recu', "fiche d'un paiement : écran de la partie 06")
BANQUE = HORS('10:N10.5-banque-comptes-et-operations', "règlement ou relevé de banque : la banque de la société, partie 10")
CHARGE = HORS('10:E10.1-charges-entete-et-tva-du-mois', "charge de la société : écran des charges, partie 10")
PRODUIT = HORS('05:E5.2-fiche-produit-mouvements', "fiche d'un produit : écran de la partie 05")

DASH_T = {
    'factures': HORS('06:E6.2-factures-nature-et-recherche', "ligne « À faire » ou « À surveiller » des factures : la liste des factures, partie 06"),
    'devis': HORS('07:E7.1-devis-colonne-envoi', "ligne des devis : la liste des devis, partie 07"),
    'achats': HORS('05:E5.4-liste-achats', "ligne des achats : la liste des factures d'achat, partie 05"),
    'produits': HORS('05:E5.1-liste-produits', "ligne du stock : la liste des produits, partie 05"),
    'avoirs': HORS('06:E6.4-avoirs-nature', "ligne des avoirs : la liste des avoirs, partie 06"),
    'releves': HORS('06:E6.6-releves-especes-a-part', "ligne des caisses : « Les caisses », partie 06"),
}

PDF = {
    'N11.13-livre-des-recettes': "Aperçu du PDF du livre des recettes d'un micro-entrepreneur",
    'N11.13-registre-des-achats': "Aperçu du PDF du registre des achats d'un micro-entrepreneur",
    'N11.13-livre-sans-recette': "Aperçu du PDF du livre des recettes d'un micro-entrepreneur",
    'C11.6-micro-entrepreneur-livres-seulement': "Aperçu du PDF du livre des recettes d'un micro-entrepreneur",
    'N11.11-comptes-arretes': "Aperçu du PDF des comptes annuels arrêtés",
    'N11.11-liasse-preparee': "Aperçu du PDF de la liasse fiscale préparée",
    'N11.11-lecture-seule': "Aperçu du PDF des comptes annuels arrêtés",
    'N11.16-livre-journal-des-recettes-et-des-depenses': "Aperçu du PDF du livre-journal des recettes et des dépenses",
    'N11.17-registre-des-immobilisations-et-des-amortissements': "Aperçu du PDF du registre des immobilisations et des amortissements",
}

BALANCE_PAGES = ('N11.5-balance', 'N11.5-balance-un-etablissement', 'N11.5-balance-comptes-auxiliaires', 'N11.5-balance-ecart')


def ctx_texte(page, i):
    return contexte(page, [i], 400).get(i, ('', '', None, None))


def decider(page, e, ctxcache):
    cle = e['cle']
    zone = e['zone']
    lib = e['libelle']
    lc = lib.lower()
    c = compte(page)
    if zone == 'menu':
        cle_menu = cle.split('|', 2)[2]
        etat = ETAT.get(page)
        if c == 'SH' and etat and (etat, cle_menu) in VARIANTE:
            cible, raison = VARIANTE[(etat, cle_menu)]
            return PAGE(cible, raison)
        return MENU[c][cle_menu]
    # ---- fenêtres
    if zone == 'fenetre':
        if lc in ('fermer', 'annuler'):
            if page in SOUS:
                return PAGE(SOUS[page], "%s : la page sous la fenêtre (état dessiné le plus proche)" % lib, au_plus_proche=True)
        if lc == 'télécharger':
            return DESS("Aperçu du PDF du grand livre d'un compte (après « Télécharger »)", "aucune page ne montre le fichier produit par la fenêtre « Télécharger » du grand livre")
        if lc == 'affecter':
            if page == 'N11.7-affecter-parts-differentes':
                return PAGE(page, "les parts ne font pas l'opération : le refus s'affiche déjà sur cette page")
            return PAGE('N11.7-banque-operations-a-affecter', "opération affectée : retour à la banque de la société (l'opération passe à « Affectée », non dessiné)")
        if lc == 'ajouter une part':
            return PAGE('N11.7-affecter-parts-differentes', "une part de plus : le formulaire avec des parts qui ne font pas encore l'opération")
        if lc == 'contre-passer l’affectation':
            return PAGE('N11.7-banque-operations-a-affecter', "affectation contre-passée : retour à la banque de la société (état après, non dessiné)")
        if lc == 'enregistrer au brouillard':
            return PAGE('N11.2-brouillards-a-valider', "écriture enregistrée au brouillard : la liste des brouillards à valider")
        if lc == 'valider' and page.startswith('N11.3'):
            if page == 'N11.3-saisie-equilibree':
                return PAGE('N11.3-saisie-validee', "écriture équilibrée validée : la fenêtre « validée »")
            return PAGE(page, "le refus de la saisie (déséquilibre, compte hors plan, mois figé) s'affiche déjà sur cette page")
        if lc == 'ajouter le travail':
            return PAGE('N11.9-travaux-d-inventaire', "travail ajouté : liste guidée des travaux (la ligne ajoutée n'est pas dessinée)")
        if lc == 'arrêter les comptes':
            return PAGE('N11.11-comptes-arretes', "comptes arrêtés : l'écran des comptes arrêtés")
        if lc == 'clôturer l’exercice':
            return PAGE('N11.10-exercice-clos', "exercice clôturé : l'écran de l'exercice clos")
        if lc == 'enregistrer la cession':
            return PAGE('N11.8-immobilisations', "cession enregistrée : la liste des immobilisations (la ligne sortie n'est pas dessinée)")
        if lc == 'enregistrer':
            if page == 'N11.8-ajouter-sans-date':
                return PAGE(page, "la date de mise en service manquante : le refus s'affiche déjà sur cette page")
            return PAGE('N11.8-immobilisations', "immobilisation enregistrée : la liste des immobilisations (la ligne ajoutée n'est pas dessinée)")
        if lc == 'extourner':
            return PAGE('N11.2-ecritures', "écriture extournée : la liste des écritures (l'extourne n'est pas dessinée)")
        if lc == 'figer novembre':
            return PAGE('N11.2-mois-fige-de-lui-meme', "novembre figé : l'écran des écritures avec un mois figé")
        if lc == 'reprendre l’exercice dans piliqi':
            return PAGE('N11.1-tenue-dans-piliqi', "exercice repris dans PILIQI : « Tenue dans PILIQI »")
        if lc == 'valider le bilan d’ouverture':
            return PAGE('N11.14-bilan-d-ouverture-valide', "bilan d'ouverture validé : l'écran « validé »")
        if lc == 'choisir cette tenue':
            if page == 'N11.1-changer-la-tenue':
                return PAGE('N11.1-tenue-par-mon-cabinet', "tenue choisie pour l'exercice 2028 : « l'exercice suivant tenu par le cabinet »")
            return PAGE('N11.1-tenue-dans-piliqi', "tenue choisie à l'arrivée de la société : « Tenue dans PILIQI »")
        if lc == 'valider' and page.startswith('N11.9'):
            return PAGE('N11.9-tout-valide', "travail validé : liste des travaux (l'état « tous validés » est le plus proche)", au_plus_proche=True)
    # ---- contenu
    if lc == 'télécharger (pdf)' or lc == 'csv' or lc == 'xlsx':
        if page.startswith('N11.4-grand-livre'):
            if c == 'LF':
                return PAGE('N11.4-grand-livre-telecharger', "%s : la fenêtre « Télécharger » du grand livre, dessinée pour S. Haddad (même écran, autre compte d'exemple du même côté)" % lib)
            return PAGE('N11.4-grand-livre-telecharger', "%s : la fenêtre « Télécharger » du grand livre du même compte" % lib)
        if page.startswith('C11.1-grand-livre'):
            return DESS("Fenêtre « Télécharger » du grand livre vu par l'expert-comptable déclaré", "la fenêtre « Télécharger » n'est dessinée que pour S. Haddad (propriétaire)")
        if page in BALANCE_PAGES:
            return DESS("Fenêtre « Télécharger » de la balance (PDF, CSV, XLSX)", "aucune page ne montre le téléchargement de la balance")
        if lc == 'télécharger (pdf)' and page in PDF:
            return DESS(PDF[page], "aucune page ne montre cet aperçu de PDF")
    if lc == 'télécharger (tableur)':
        return DESS("Fichier tableur du livre des recettes ou du registre des achats d'un micro-entrepreneur", "aucune page ne montre ce fichier")
    if lc == 'télécharger le livre-journal':
        return DESS("Aperçu du PDF du livre-journal de la société", "aucune page ne montre cet aperçu de PDF")
    if lc == 'télécharger la description (pdf)' or lc == 'description de la comptabilité (pdf)':
        return DESS("Aperçu du PDF de la description de la comptabilité (description du FEC)", "aucune page ne montre cet aperçu de PDF")
    if lc in ('télécharger le fec', 'télécharger les écritures'):
        return DESS("Fichier du FEC ou des écritures téléchargé (aperçu de son début)", "aucune page ne montre ce fichier téléchargé")
    if lc == 'télécharger le tableau des immobilisations':
        return DESS("Aperçu du PDF du tableau des immobilisations et des amortissements", "aucune page ne montre cet aperçu de PDF")
    if lc == 'télécharger le plan':
        return DESS("Aperçu du PDF du plan d'amortissement d'une immobilisation", "aucune page ne montre cet aperçu de PDF")
    if lc == 'télécharger' and page == 'N11.10-exercice-clos':
        return PAGE('N11.12-fec-exercice-clos', "« Télécharger » le FEC de l'exercice clos : l'écran du FEC d'un exercice clos (même exercice 2027, clos le 15/04/2028)")
    if lc == 'passer à la clôture' and page == 'N11.9-tout-valide':
        return PAGE('N11.10-cloturer-l-exercice', "tous les travaux sont validés : la dernière étape de la clôture, avec la double authentification")
    if lc == 'télécharger':
        return DESS("Fichier de la liste des opérations de la banque de la société (téléchargement)", "aucune page ne montre ce fichier")
    if lc == 'importer un relevé':
        return HORS('10:N10.5-importer-un-releve', "importer un relevé : fenêtre de la banque, partie 10")
    # numéros de pièces
    if lc.startswith('vir-') or lc.startswith('rel-bq'):
        return BANQUE
    if lc.startswith(('fac-',)):
        return FACTURE
    if lc.startswith('av-'):
        return AVOIR
    if lc.startswith('ach-'):
        return ACHAT
    if lc.startswith('pai-'):
        return PAIEMENT
    if lc.startswith('tk-'):
        return TICKET
    if lc.startswith('z-'):
        return HORS('06:F6.1-clotures-chaque-jour', "ticket Z : les clôtures de caisse, partie 06")
    if lc.startswith('chg-'):
        return CHARGE
    # tableaux de bord (data-a go) : la route {t, f, x} dit le résultat
    if e['data_a'] == 'go' and page.startswith(('E11.1', 'E11.2', 'F11.')):
        r = json.loads(e['data_r'] or '{}')
        t, f, x = r.get('t'), r.get('f'), r.get('x')
        if x == 'new':
            if t == 'factures':
                return HORS('06:E6.9-facture-reference-et-adresses', "nouvelle facture : l'écran « Créer une facture », partie 06")
            if t == 'devis':
                return HORS('07:E7.3-creer-devis-particulier-execution-et-validite', "nouveau devis : l'écran « Créer un devis », partie 07")
            if t == 'achats':
                return HORS('04:E4.11-nouvelle-facture-d-achat-fournisseur', "nouvelle facture d'achat : partie 04")
        if x and x.startswith('f') and t == 'factures':
            return TICKET if lc.startswith('tk-') else FACTURE
        if x and x.startswith('p') and t == 'produits':
            return PRODUIT
        if t == 'factures' and f == 'brouillon':
            return HORS('06:E6.9-facture-reference-et-adresses', "brouillon de facture à émettre ou à reprendre : l'écran « Créer une facture », partie 06")
        if t == 'devis' and f == 'transformer':
            return HORS('06:E6.9-facture-reference-et-adresses', "devis à facturer : la facture créée depuis le devis, partie 06")
        if t == 'achats' and f == 'brouillon':
            return HORS('05:E5.6-fiche-achat', "brouillon d'achat à valider : la fiche d'une facture d'achat, partie 05")
        if t == 'devis' and lc == 'relancer':
            return HORS('07:E7.2-devis-rappeler-au-client', "relancer un devis qui expire : la fenêtre « Rappeler au client », partie 07")
        if t == 'caisse':
            return HORS('06:E6.1-caisse-retrouver-un-ticket', "la caisse : partie 06")
        if t == 'releves' and compte(page) == 'TG':
            return HORS('06:E6.6-ma-caisse-especes-a-part', "ma caisse du vendeur : partie 06 (même compte T. Girard)")
        if t in DASH_T:
            return DASH_T[t]
    if lc == 'voir les avoirs':
        return DASH_T['avoirs']
    if lc in ('ce mois', 'mois dernier', 'trimestre en cours', 'trimestre dernier', 'exercice en cours', 'exercice précédent', 'tout sélectionner', 'page suivante'):
        return AFF("raccourci de période, sélection ou pagination de la liste de documents : geste d'affichage")
    if lc == 'changer votre formule et vos options':
        return HORS('24:N24.1-abonnement-actif', "changer de formule et d'options : l'abonnement de la société, partie 24")
    if lc == 'affecter' and page.startswith('N11.7'):
        t = ctx_texte(page, e['i'])[1]
        if 'À classer' in t or 'Compte 4711' in t:
            return PAGE('N11.7-affecter-a-classer', "opération sans document : la fenêtre « Affecter » à classer en 4711")
        if 'jours' in t:
            return DESS("Fenêtre « Affecter » d'un remboursement à rapprocher (choix de l'opération de banque)", "aucune page ne montre l'affectation d'un remboursement à une opération de banque", 'code')
        return PAGE('N11.7-affecter-une-operation', "opération de 4 353,20 € avec deux factures proposées : la fenêtre « Affecter »")
    if e['data_a'] == 'go' and page.startswith(('E11.5', 'F11.4', 'F11.5', 'F11.6')):
        r = e['data_r'] or ''
        if '"t":"ventes"' in r:
            return HORS('10:N10.6-ventes-documents', "chiffre de ventes d'un établissement : les ventes de la société, partie 10")
        if '"t":"dash"' in r or 'brouillons' in lc:
            if '"g":"MTR"' in r:
                return PAGE('E11.1-tableau-de-bord-du-proprietaire', "carte de Montreuil : son tableau de bord, vu par S. Haddad")
            return PAGE('E11.1-tableau-de-bord-du-proprietaire', "carte de %s : le tableau de bord d'un établissement n'est dessiné que pour Montreuil ; même écran, autres chiffres" % ('Paris 11e' if '"g":"PAR"' in r else 'Vincennes'))
    if e['data_a'] == 'afgo':
        m = {
            ('E11.5', 'Valider'): PAGE('N11.2-brouillards-a-valider', "ligne « À faire » : valider les brouillards, la liste des brouillards à valider"),
            ('E11.5', 'Affecter'): PAGE('N11.7-banque-operations-a-affecter', "ligne « À faire » : opérations de banque à classer en 4711"),
            ('E11.5', 'Voir'): PAGE('N11.7-remboursements-a-rapprocher', "ligne « À faire » : remboursements à rapprocher de la banque"),
            ('E11.5', 'Clôturer'): PAGE('N11.9-travaux-d-inventaire', "ligne « À faire » : « travaux d'inventaire et clôture à faire » : la liste guidée des travaux d'inventaire, qui mène à la clôture"),
            ('E11.5', 'Importer'): PAGE('N11.14-bilan-d-ouverture-vide', "ligne « À faire » : bilan d'ouverture, rien encore importé"),
            ('E11.5', 'Reprendre'): PAGE('N11.1-reprendre-l-exercice', "ligne « À faire » : la fenêtre « Reprendre l'exercice dans PILIQI »"),
            ('E11.6', 'Voir les écritures'): PAGE('N11.2-ecritures', "carte « Tenue de l'exercice » : la liste des écritures"),
            ('E11.6', 'Télécharger les écritures de gestion'): PAGE('N11.12-fec-tenue-hors-de-piliqi', "tenue hors de PILIQI : le fichier des écritures de gestion"),
            ('E11.4', 'Fichier des écritures'): PAGE('N11.12-fec-exercice-en-cours', "carte « Comptabilité » : le fichier des écritures"),
        }
        return m[(page[:5], lib)]
    # reste, par libellé
    T = {
        'changer la tenue': PAGE('N11.1-changer-la-tenue', "la fenêtre « Changer la tenue » du même compte"),
        'sans objet': DESS("Travail d'inventaire marqué « sans objet »", "aucune page ne montre un travail d'inventaire marqué sans objet", 'code'),
        'contre-passer l’affectation': PAGE('N11.7-contre-passer-l-affectation', "la fenêtre « Contre-passer l'affectation » du même compte"),
        'déconnexion': HORS('2b:C1-connexion-v2', "déconnexion : la page de connexion, partie 02"),
        'saisir une écriture': PAGE('N11.3-saisie-vide', "la fenêtre « Saisir une écriture » vide"),
        'figer novembre': PAGE('N11.2-figer-un-mois', "la fenêtre « Figer novembre »"),
        'ajouter un travail': PAGE('N11.9-ajouter-un-travail', "la fenêtre « Ajouter un travail »"),
        'passer à la clôture': PAGE('N11.10-cloture-etapes', "la clôture de l'exercice, étapes"),
        'préparer la liasse': PAGE('N11.11-liasse-preparee', "la liasse préparée"),
        'recommencer': PAGE('N11.14-bilan-d-ouverture-vide', "bilan d'ouverture : rien encore importé"),
        'créer ma démonstration': DESS("Création de la démonstration de la société", "aucune page ne montre la démonstration créée (partie 26 : seulement la carte retirée)", 'code'),
        'ajouter une immobilisation': PAGE('N11.8-ajouter-une-immobilisation', "la fenêtre « Ajouter une immobilisation »"),
        'annuler la nomination': DESS("Annulation de la nomination d’un administrateur", "aucune page dessinée ne montre ce résultat (même décision qu'en partie 24)"),
        'garder': DESS("Nomination d’un administrateur gardée", "aucune page dessinée ne montre ce résultat (même décision qu'en partie 24)"),
        'arrêter les comptes': PAGE('N11.11-arreter-les-comptes', "la fenêtre « Arrêter les comptes »"),
        'modifier': None, 'supprimer': None,
        'indiquer ou voir le crédit de tva': HORS('10:E10.1-charges-entete-et-tva-du-mois', "crédit de TVA : l'écran des charges et de la TVA du mois, partie 10"),
        'proposer': None,
        'produire à nouveau le fec': DESS("Production à nouveau du FEC (confirmation avec double authentification)", "aucune page ne montre cette confirmation"),
        'retour à la liste': PAGE('N11.8-immobilisations', "la liste des immobilisations"),
        'valider le bilan d’ouverture': PAGE('N11.14-bilan-d-ouverture-valider', "la fenêtre « Valider le bilan d'ouverture »"),
        'choisir un fichier': PAGE('N11.14-bilan-d-ouverture-apercu', "fichier choisi : « FEC importé et équilibré »"),
        'clôturer l’exercice': PAGE('N11.10-cloturer-l-exercice', "la dernière étape, avec la double authentification"),
        'délettrer': PAGE('N11.6-lettrage-delettrer', "la fenêtre pour délettrer un groupe de lignes"),
        'j’ai compris': DESS("« À faire » de R. Lemoine sans le rappel des formules du passage au réel", "aucune page ne montre l'« À faire » sans ce rappel"),
        'retour aux comptes annuels': PAGE('N11.11-comptes-arretes', "les comptes annuels arrêtés"),
        'sortir ou céder': PAGE('N11.8-sortir-ou-ceder', "la fenêtre « Sortir ou céder »"),
        'voir la banque': PAGE('N11.7-banque-operations-a-affecter', "la banque de la société"),
        'voir les écritures': PAGE('N11.2-brouillards-a-valider', "écritures : le mois non figé avec ses brouillards à valider"),
        'voir les chiffres': AFF("« Voir les chiffres » ouvre ou ferme le tableau des chiffres d'un graphique : geste d'affichage, la page contient déjà ce qu'il montre (ecrans.md)"),
    }
    if lc in T and T[lc] is not None:
        return T[lc]
    if lc == 'valider':
        if page.startswith('N11.9'):
            if 'Dotations' in ctx_texte(page, e['i'])[1]:
                return DESS("Fenêtre « Valider » des dotations aux amortissements", "la fenêtre « Valider » n'est dessinée que pour le stock et pour une charge constatée d'avance", 'code')
            if 'Stock de marchandises' in ctx_texte(page, e['i'])[1]:
                return PAGE('N11.9-valider-le-stock', "la fenêtre « Valider » du stock d'un établissement")
            return PAGE('N11.9-valider-une-charge-constatee-d-avance', "la fenêtre « Valider » d'une charge constatée d'avance")
        return PAGE('N11.2-ecritures', "brouillard validé : il entre dans le livre des écritures")
    if lc == 'modifier':
        return PAGE('N11.3-saisie-equilibree', "modifier un brouillard : la fenêtre de saisie préremplie, équilibrée")
    if lc == 'supprimer':
        return DESS("Confirmation de la suppression d'un brouillard", "aucune page ne montre cette confirmation")
    if lc == 'proposer':
        return PAGE('N11.6-lettrage-tout-lettre', "lettrage proposé et accepté : « tout est lettré »")
    # immobilisations de la liste
    if page == 'N11.8-immobilisations' or page.startswith('N11.8-'):
        if lc == 'imprimante d’étiquettes':
            return PAGE('N11.8-immobilisation-imprimante', "fiche de l'imprimante d'étiquettes : la charge déclarée en immobilisation")
        return PAGE('N11.8-immobilisation-fiche', "fiche d'une immobilisation : seule la fiche du « Serveur et sauvegarde » est dessinée (même écran, autre immobilisation)")
    # comptes auxiliaires de la balance
    if page == 'N11.5-balance-comptes-auxiliaires':
        return PAGE('N11.4-grand-livre', "le grand livre du compte auxiliaire (411 Clients, état dessiné pour un client d'exemple)")
    return None


def main():
    res = {}
    non = []
    ctxcache = {}
    for p in inv['pages']:
        for e in p['elements']:
            if e['decision']['etat'] == 'decide':
                # faux positif du moteur : un numéro de compte de la balance pris pour une pagination
                if e['zone'] == 'contenu' and e['libelle'].isdigit() and e['decision']['motif'].startswith('libellé de geste d'):
                    tiers = e['libelle'][0] == '4' and not e['libelle'].startswith('44') and not e['libelle'].startswith('467')
                    cible = 'N11.4-grand-livre' if tiers else 'N11.4-grand-livre-un-etablissement'
                    res[(p['page'], e['i'])] = (e, PAGE(cible, "numéro de compte %s de la balance : son grand livre (%s ; même écran, autre compte)" % (e['libelle'], 'compte de tiers' if tiers else 'compte avec établissement'), remplace=True))
                continue
            d = decider(p['page'], e, ctxcache)
            if d is None:
                non.append((p['page'], e['i'], e['cle']))
                continue
            res[(p['page'], e['i'])] = (e, d)
    # regroupe par clé : une règle si toute la clé se décide pareil
    parcle = collections.defaultdict(list)
    for (pg, i), (e, d) in res.items():
        parcle[e['cle']].append((pg, i, e, d))
    regles, elements = [], []

    def sig(d):
        return json.dumps({k: v for k, v in d.items() if k != 'raison'}, sort_keys=True, ensure_ascii=False)

    for cle, lst in parcle.items():
        sigs = {sig(d) for _, _, _, d in lst}
        total = sum(1 for p in inv['pages'] for e in p['elements'] if e['cle'] == cle and e['decision']['etat'] != 'decide')
        if len(sigs) == 1 and len(lst) == total and total > 3:
            d = lst[0][3]
            r = {k: v for k, v in d.items() if k != 'classe'}
            r['cle'] = cle
            if d.get('classe'):
                r['classe'] = d['classe']
            regles.append(r)
        else:
            for pg, i, e, d in lst:
                r = {k: v for k, v in d.items()}
                r.update(page=pg, index=i, libelle=e['libelle'])
                # clés du moteur : « page » est la page source ; la cible reste dans « cible »
                elements.append(r)
    out = {'partie': '11', 'commencer': 'E11.5-accueil-de-la-societe-fin-d-annee', 'regles': regles, 'elements': elements}
    # le champ « classe » n'est pas connu du moteur : on le retire du fichier et on le garde à part
    classes = {}
    for r in regles:
        if 'classe' in r:
            classes['cle:' + r['cle']] = r.pop('classe')
    for r in elements:
        if 'classe' in r:
            classes['el:%s:%s' % (r['page'], r['index'])] = r.pop('classe')
    json.dump(out, open(RACINE + '/decisions.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(classes, open(RACINE + '/outils/_classes.json', 'w'), ensure_ascii=False, indent=1)
    open(RACINE + '/outils/_non_decides.txt', 'w').write('\n'.join('%s %s %s' % x for x in non))
    print('décidés', len(res), 'non décidés', len(non), 'règles', len(regles), 'éléments', len(elements))


main()
