"""Génère ../decisions.json de la partie 03 à partir de l'inventaire (python3 -I generer.py)."""
import json, re, sys, os
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import commun
from bs4 import BeautifulSoup

ICI = os.path.dirname(os.path.abspath(__file__))
INV = json.load(open(os.path.join(ICI, '..', 'inventaire.json')))
GLOBAL = json.load(open(os.path.join(ICI, '..', '..', '_global.json')))
PAGES = {p['page']: p for p in INV['pages']}

AJ = 'E3.1-parametres-fiscaux-ajouts'
F35 = 'F3.5-parametres-fiscaux-enregistrer-ouvre-la-fenetre-datee'
CONN = '2b:C1-connexion-v2'


def contexte_lignes(page):
    """index -> texte de la ligne qui précède le marqueur de l'élément (pour les listes du cabinet)."""
    src, _ = commun.sources('03', [{'page': page}])
    soup = BeautifulSoup(commun.lire_fichier(src[page][1]), 'html.parser')
    els = commun.extraire(soup)
    for t in soup(['script', 'style']):
        t.decompose()
    for e in els:
        if e['zone'] in ('entete', 'menu'):
            continue
        e['el'].insert_before('⟦%d⟧' % e['index'])
    for n in soup.select('nav.side, header.top'):
        n.decompose()
    txt = commun.norm(soup.body.get_text(' '))
    morceaux = re.split(r'⟦(\d+)⟧', txt)
    res = {}
    prev = ''
    for k in range(1, len(morceaux), 2):
        i = int(morceaux[k])
        res[i] = morceaux[k - 1].lower()
    return res


def P(cible, raison, plus_proche=False):
    d = {'decision': 'page', 'cible': cible, 'raison': raison}
    if plus_proche:
        d['au_plus_proche'] = True
    return d


def H(cible_hors, raison):
    return {'decision': 'hors', 'cible_hors': cible_hors, 'raison': raison}


def D(ecran, raison, classe):
    return {'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison + ' [' + classe + ']'}


def AFF(raison):
    return {'decision': 'affichage', 'raison': raison}


def SE(raison):
    return {'decision': 'sans_effet', 'raison': raison}


# ---------------------------------------------------------------- fenêtres
REFUS = {  # pages qui montrent le refus de l'« Enregistrer » : on reste sur la page
    'N3.1-regime-de-tva-refus-date', 'N3.1-regime-de-tva-refus-date-documents', 'N3.1-regime-de-tva-retour-franchise-refuse',
    'N3.1-regime-de-tva-concurrence', 'N3.2-rythme-de-la-ca3-refus-date', 'N3.3-option-pour-les-debits-refus',
    'N3.4-motifs-d-exoneration-retrait-refuse', 'N3.4-motifs-d-exoneration-dernier-motif', 'N3.7-historique-des-reglages-fiscaux-refus'}


def sous(page):
    """Page dessinée sous la fenêtre de `page` (écran des réglages fiscaux sans fenêtre, ou page de la partie la plus proche)."""
    if page in ('N3.1-regime-de-tva',):
        return 'E3.1-parametres-fiscaux-regime-non-choisi', "Paramètres fiscaux au régime pas encore choisi, sous la fenêtre du premier choix"
    if page.startswith('N3.1-regime-de-tva-activite-exoneree'):
        return 'E3.1-parametres-fiscaux-activite-exoneree', "Paramètres fiscaux au régime « Activité exonérée », sous la fenêtre"
    if page.startswith('N3.4-motifs-d-exoneration-vide'):
        return 'E3.1-parametres-fiscaux-activite-exoneree', "Paramètres fiscaux au régime « Activité exonérée » : l'écran sous la fenêtre des motifs"
    if page.startswith('N3.5-'):
        return 'N3.5-franchise-en-base', "la page « Franchise en base » sous la fenêtre"
    if page == 'N3.6-tgca-de-saint-martin-changer':
        return 'N3.6-tgca-de-saint-martin', "la fenêtre « TGCA » avec ses trois réglages, sous le changement d'une ligne"
    if page.startswith('N3.6-'):
        return 'E3.1-parametres-fiscaux-saint-martin-et-societe-mixte', "Paramètres fiscaux d'une société avec un établissement à Saint-Martin, sous la fenêtre (autre société d'exemple)"
    if page.startswith('N3.7-'):
        return 'N3.7-historique-des-reglages-fiscaux', "la page « Historique » sous la fenêtre"
    if page.startswith('N3.12-'):
        return 'E3.1-parametres-fiscaux-micro-entrepreneur', "Paramètres fiscaux de la société sous la fenêtre"
    if page.startswith('N3.1-'):
        return AJ, "Paramètres fiscaux au régime en vigueur, sous la fenêtre (l'état exact sous cette fenêtre n'est pas dessiné)"
    return F35, "Paramètres fiscaux sans fenêtre (page proche)"


def confirmer(page, lib):
    """Résultat du bouton de confirmation d'une fenêtre : (decision) ou None."""
    if page in REFUS:
        return P(page, "le refus reste affiché sur la même fenêtre")
    if page.startswith('N3.1-regime-de-tva-activite-exoneree'):
        return P('E3.1-parametres-fiscaux-activite-exoneree', "régime « Activité exonérée » enregistré : les réglages fiscaux avec le motif et sans rythme", True)
    if page.startswith('N3.1-') or page.startswith('N3.2-') or page.startswith('N3.3-') or page.startswith('N3.10-'):
        return P(AJ, "réglage enregistré : « Paramètres fiscaux » avec « Depuis le … » et « À venir : … »", True)
    if page.startswith('N3.8-fin-de-l-exercice-en-cours-quatre-dates'):
        return P('E3.1-parametres-fiscaux-exercice-2026-simplifie', "fin d'exercice enregistrée : le message des quatre dates, comme le dit la page", True)
    if page.startswith('N3.8-'):
        return P(AJ, "fin de l'exercice confirmée : « Paramètres fiscaux » avec la fin d'exercice en cours", True)
    if page == 'N3.4-motifs-d-exoneration-vide' or page.startswith('N3.4-'):
        return P('N3.4-motifs-d-exoneration', "motif déclaré : la liste des motifs de la société", True)
    if page == 'N3.5-franchise-en-base-certifier':
        return P('N3.5-franchise-en-base', "certification inscrite : la page « Franchise en base »", True)
    if page.startswith('N3.5-franchise-en-base-signaler'):
        return P('N3.5-franchise-en-base-finie', "dépassement signalé : la franchise a pris fin, page « franchise finie »", True)
    if page == 'N3.5-franchise-en-base-ma-profession':
        return P('N3.5-franchise-en-base-profession', "profession enregistrée : les plafonds de L. 233-10", True)
    if page == 'N3.6-tgca-de-saint-martin-changer':
        return P('N3.6-tgca-de-saint-martin', "ligne enregistrée : les trois réglages de la TGCA", True)
    if page.startswith('N3.7-'):
        return P('N3.7-historique-des-reglages-fiscaux', "saisie annulée : la frise avec la marque « Annulée »", True)
    if page.startswith('N3.11-'):
        return P('E3.8-a-faire-regimes-et-exercice', "documents vérifiés : le tableau de bord sans la carte « documents à vérifier »", True)
    if page.startswith('N3.12-'):
        return P('E3.1-parametres-fiscaux-micro-entrepreneur', "régime ajouté : Paramètres fiscaux de la société", True)
    return None


def contenu_changer(page, lib):
    """Boutons de l'écran « Paramètres fiscaux » (sans ou sous une fenêtre)."""
    expo = page == 'E3.1-parametres-fiscaux-activite-exoneree'
    mixte = page == 'E3.1-parametres-fiscaux-saint-martin-et-societe-mixte'
    rl = PAGES[page]['compte'].startswith('RL')
    pp = rl  # autre société d'exemple : « au plus proche » sert aussi à le dire
    l = lib.lower()
    if l == 'changer':
        if expo:
            return P('N3.1-regime-de-tva-activite-exoneree', "changer le régime : la fenêtre « Régime de TVA » à l'activité exonérée", True)
        if page == AJ:
            return P('N3.1-regime-de-tva-deja-prevu', "changer le régime alors que « À venir : réel normal mensuel le 01/01/2028 » est affiché sous le régime : la fenêtre qui dit qu'un changement est déjà prévu (même société, même état)")
        return P('N3.1-regime-de-tva', "changer le régime : la fenêtre « Régime de TVA »" + (" (même écran pour une autre société d'exemple)" if rl else ''), True)
    if l == 'changer le rythme':
        if mixte:
            return P('N3.2-rythme-de-la-ca3-retour-trimestriel', "changer le rythme de la CA3 d'un rythme mensuel déjà en vigueur : la fenêtre du retour au trimestriel", True)
        return P('N3.2-rythme-de-la-ca3-option-mensuel', "changer le rythme de la CA3 : la fenêtre « Rythme de la CA3 »" + (" (autre société d'exemple)" if rl else ''), True)
    if l == 'confirmer la date':
        return P('N3.8-fin-de-l-exercice-en-cours', "confirmer la fin d'exercice : la fenêtre dédiée" + (" (autre société d'exemple)" if rl else ''), True)
    if l == 'motifs d’exonération':
        if expo:
            return P('N3.4-motifs-d-exoneration-dernier-motif', "régime « Activité exonérée » avec un motif : la liste dont le dernier motif ne se retire pas", True)
        if mixte:
            return P('N3.4-motifs-d-exoneration-societe-mixte', "société mixte : la page des motifs avec la puce « Société mixte » (même compte)")
        return P('N3.4-motifs-d-exoneration', "la page des motifs d'exonération" + (" (autre société d'exemple)" if rl else ''), True)
    if l == 'franchise en base':
        return P('N3.5-franchise-en-base', "la page « Franchise en base »" + (" (autre société d'exemple)" if rl else ''), True)
    if l == 'historique des réglages':
        return P('N3.7-historique-des-reglages-fiscaux', "la page « Historique des réglages fiscaux »" + (" (autre société d'exemple)" if rl else ''), True)
    if l == 'ajouter un régime':
        return P('N3.12-fenetre-regime-d-imposition-des-benefices', "ajouter un régime d'imposition des bénéfices : sa fenêtre (même compte)")
    if l == 'tgca de saint-martin':
        return P('N3.6-tgca-de-saint-martin', "TGCA de Saint-Martin : sa fenêtre, dessinée pour une autre société d'exemple (Maison Ferrand)", True)
    if l == 'prorata de déduction':
        return H('10:N10.3-prorata-en-cours', "prorata de déduction : la page de la partie 10 (société mixte), autre société d'exemple")
    if l == 'enregistrer':
        if page == 'E3.1-parametres-fiscaux-lecture-seule':
            return SE("lecture seule : aucun réglage ne s'enregistre ; le geste n'existe pas pour ce compte")
        if rl:
            return P('N3.12-fenetre-regime-d-imposition-des-benefices', "« Enregistrer » ouvre la fenêtre datée du réglage (régime d'imposition des bénéfices)", True)
        if expo:
            return P('N3.1-regime-de-tva-activite-exoneree', "« Enregistrer » ouvre la fenêtre datée du réglage changé", True)
        ROUTE = {AJ: ('N3.3-option-pour-les-debits-renoncer', "option pour les débits active depuis le 01/07/2027 : « Enregistrer » ouvre la fenêtre datée de la renonciation"),
                 'E3.1-parametres-fiscaux-saint-martin-et-societe-mixte': ('N3.3-option-pour-les-debits-opter', "« Enregistrer » ouvre la fenêtre datée de l'option pour les débits (interrupteur)"),
                 'E3.1-parametres-fiscaux-exercice-2026-simplifie': ('N3.10-assujetti-unique-entree', "« Enregistrer » ouvre la fenêtre datée de l'entrée dans un assujetti unique (case cochée)"),
                 'F3.1-parametres-fiscaux-cinq-regimes-et-rythme': ('N3.2-rythme-de-la-ca3-option-mensuel', "« Enregistrer » ouvre la fenêtre datée du rythme de la CA3, réglage à part (F3.1)"),
                 'F3.2-parametres-fiscaux-mentions-du-cibs': ('N3.10-assujetti-unique-sortie', "« Enregistrer » ouvre la fenêtre datée de l'assujetti unique (F3.2)"),
                 F35: ('N3.3-option-pour-les-debits-opter', "« Enregistrer » et les interrupteurs ouvrent la fenêtre datée de chaque réglage changé (F3.5) : ici l'option pour les débits")}
        if page in ROUTE:
            return P(ROUTE[page][0], ROUTE[page][1], True)
        return P('N3.1-regime-de-tva', "« Enregistrer » ouvre la fenêtre datée du réglage changé (F3.5)", True)
    return None


# ---------------------------------------------------------------- lignes « À traiter » du cabinet
def ligne_cabinet(page, i, lib, txt):
    f315 = page.startswith('F3.15')
    l = lib.lower()
    t = txt
    if l == 'échéancier':
        return P('F3.15-echeancier-vers-le' if f315 else 'E3.13-echeancier-sans-jour-de-depot', "« Échéances à venir » : l'échéancier du cabinet (même compte)")
    if l in ('accepter', 'refuser'):
        return H('13:R13.3-dossier-equipe-proposee', "demande de lien du Dr A. K. : le dossier avec l'équipe proposée, partie 13")
    if 'demande de lien' in t:
        return H('13:R13.3-dossier-equipe-proposee', "demande de lien reçue : le dossier du Dr A. K. avec l'équipe proposée, partie 13")
    if 'invitation' in t:
        return H('24:R24.1-dossiers-invitations-envoyees-qui-paie', "invitations envoyées par le cabinet : écran « Dossiers · invitations envoyées », partie 24")
    if l == 'voir la fiche' or 'qualité déclarée' in t:
        return H('13:N13.1-fiche-d-un-membre', "fiche d'un membre dont la qualité attend la vérification de l'éditeur, partie 13")
    if 'dsn' in t:
        return H('18:R18.2-paie-et-dsn-dsn-a-deposer', "DSN de novembre à déposer : « Paie et DSN », partie 18")
    if 'inviter le dr' in t:
        return H('15:R15.1-echanges-dossier-non-relie', "dossier du Dr A. K. non relié : ses échanges, partie 15")
    if 'crédit de tva de départ' in t:
        return H('14:E14.2-tva-credit-a-verifier', "crédit de TVA de départ à vérifier : écran « TVA · crédit de départ à vérifier », partie 14")
    if l == 'composer l’équipe' or 'pas de signataire' in t:
        return H('13:R13.3-dossier-equipe-proposee', "composer l'équipe du dossier : partie 13")
    if 'pièces à traiter' in t:
        return H('16:R16.3-pieces-tenue-dans-piliqi' if '0655' in t else '16:R16.3-pieces-tenue-par-mon-cabinet', "pièces à traiter d'un dossier : « Pièces », partie 16")
    if 'opérations bancaires' in t:
        return H('16:R16.4-banque-tenue-dans-piliqi' if '0655' in t else '16:R16.4-banque-tenue-par-mon-cabinet', "opérations bancaires à affecter : « Banque » du dossier, partie 16")
    if 'charges à valider' in t:
        return H('14:R14.2-charges-sans-signataire' if '0702' in t else '14:R14.2-charges-collaboratrice', "charges à valider d'un dossier : « Charges », partie 14")
    if 'préparer la tva' in t:
        return H('17:R17.1-tva-a-preparer', "TVA de novembre à préparer : « TVA » du dossier, partie 17")
    if 'régime de tva' in t and 'pour information' in t:
        return H('15:R15.1-echanges-du-dossier', "message de PILIQI dans le fil du dossier Lebrun Mobile : l'onglet « Échanges » d'un dossier, partie 15 (la page R15.1-echanges-sans-echange dit qu'il n'y a aucun échange pour 0633 : contradiction avec cette ligne)")
    if 'partage de la banque' in t:
        return H('16:R16.4-banque-non-partagee', "banque non partagée : « Banque » du dossier 0512, partie 16")
    if 'approbation des comptes' in t:
        return H('18:R18.3-juridique-fenetre-programmer', "programmer l'approbation des comptes : fenêtre « Juridique », partie 18")
    if 'lien avec' in t or l == 'noter la date':
        return H('13:R13.3-dossier-lien-termine', "lien terminé avec Café Rivoli : « Dossier · lien terminé », partie 13")
    if 'inventaire de fin' in t:
        return H('17:N17.1-cloture-etape-3-inventaire-et-extournes', "inventaire de fin d'exercice : « Clôture · étape 3 », partie 17")
    if 'lettres de mission' in t:
        return H('17:N17.6-lettre-de-mission-signer-pour-le-cabinet', "lettres de mission à signer : partie 17")
    if 'clôture définitive' in t:
        return H('17:N17.1-cloture-etape-6-cloture-definitive', "clôture définitive à faire : « Clôture · étape 6 », partie 17")
    if 'vigilance' in t:
        return H(None, "vigilance à revoir d'un dossier : écran dessiné ailleurs (partie 13 ou 18), page non retrouvée")
    if any(k in t for k in ('réponse reçue', 'demande en retard', 'demandes en retard', 'dépôt nouveau', 'fils non lus', 'fil non lu', 'ouvrir les échanges')) or l == 'ouvrir les échanges':
        return H('15:R15.1-echanges-proprietaire-en-lecture' if '0702' in t else '15:R15.1-echanges-du-dossier', "ligne d'échange : l'onglet « Échanges » du dossier, partie 15")
    return H(None, "ligne de l'accueil du cabinet : écran d'une autre partie, page non retrouvée")


# ---------------------------------------------------------------- cabinet : menu de l'espace
SYN = {'0633': '16:R16.1-synthese-societe-suspendue', '0702': '16:R16.1-synthese-sans-signataire',
       '0641': '16:R16.1-synthese-tenue-hors-de-piliqi', '0512': '16:R16.1-synthese-lien-insuffisant',
       '0427': '16:R16.1-synthese-tenue-par-mon-cabinet', '0655': '16:R16.1-synthese-tenue-dans-piliqi'}


def decider(p, e):
    page, lib, cle, zone = p['page'], e['libelle'], e['cle'], e['zone']
    l = lib.lower()
    compte = p['compte']
    # --- menu
    if zone == 'menu':
        k = cle.split('|')[-1]
        if compte.startswith('NL'):
            if k in ('le lebrun mobile siren', 'tableau de bord'):
                return P('E3.8-a-faire-regimes-et-exercice', "tableau de bord de la société (même compte)")
            if k == 'tva':
                return P('E3.10-tva-societe-jour-de-depot-non-saisi', "page « TVA » de la société (même compte, état courant)")
            if k == 'paramètres fiscaux':
                return P(AJ, "page « Paramètres fiscaux » de la société (même compte, écran complet)")
            if k.startswith('règles fiscales'):
                return P('N3.9-veille-et-mises-a-jour', "veille et mises à jour de la société (même compte)")
        if compte.startswith('CD'):
            f315 = page.startswith('F3.15')
            if k == 'accueil':
                return P('F3.15-a-traiter-echeance-vers-le' if f315 else 'E3.13-a-traiter-changement-de-reglage-fiscal', "accueil du cabinet : la liste « À traiter » (même compte)")
            if k == 'échéancier':
                return P('F3.15-echeancier-vers-le' if f315 else 'E3.13-echeancier-sans-jour-de-depot', "échéancier du cabinet (même compte)")
            if k == 'maison ferrand':
                return P('F3.15-dossier-fiche-echeance-vers-le' if f315 else 'E3.11-dossier-fiche-fiscalite-reglages-de-la-societe', "dossier 0702 Maison Ferrand : sa fiche avec le cadre « Fiscalité » (même compte)")
            if k.startswith('règles fiscales') or k == 'veille et mises à jour':
                return P('E3.4-veille-du-cabinet-versions', "veille et mises à jour du cabinet (même compte)")
            if k == 'assistance de piliqi':
                return H('25:R25.2-menu-du-cabinet-assistance-de-piliqi', "menu du cabinet « Assistance de PILIQI », partie 25")
            if k.startswith('ca cabinet exemple'):
                return H('13:R13.5-identite-du-cabinet', "nom du cabinet : identité du cabinet, partie 13")
            if k == 'nouveau dossier':
                return H('13:R13.3-nouveau-dossier', "fenêtre « Nouveau dossier », partie 13")
            if k == 'portefeuille':
                return H('16:R16.7-journal-des-dossiers-proprietaire', "portefeuille du cabinet, partie 16")
        if compte.startswith('CF'):
            if k == 'déclarations':
                return H('17:E17.1-declarations-en-attente-de-votre-accord', "« Déclarations » d'une société liée à un cabinet : écran de la partie 17 (autre société d'exemple)")
            if k in ('ma maison ferrand siren', 'tableau de bord'):
                return H('11:E11.5-accueil-de-la-societe', "tableau de bord d'une société : écran dessiné en partie 11 (autre société)")
            if k == 'tva':
                return H('10:E10.3-tva-sans-cabinet', "page « TVA » de la société : écran de la partie 10 (autre société)")
            if k == 'établissements':
                return H('09:E9.12-etablissements-adresse-de-reception', "liste des établissements d'une société : partie 09 (autre société)")
        if compte.startswith('RL'):
            if k in ('at atelier lemoine siren', 'tableau de bord'):
                return H('11:E11.5-accueil-de-la-societe', "tableau de bord d'une société : écran dessiné en partie 11 (autre société)")
            if k == 'tva':
                return H('10:E10.3-tva-sans-cabinet', "page « TVA » de la société : écran de la partie 10 (autre société)")
        if compte.startswith('HP'):
            if k == 'produits':
                return H('05:E5.1-liste-produits', "liste des produits de l'établissement, partie 05 (même compte pour Montreuil)")
            if k == 'la société':
                if 'Montreuil' in compte:
                    return P('E3.3-la-societe-depuis-debits-type-et-activite', "« La société » de Montreuil (même compte)")
                if 'Marigot' in compte:
                    return P('E3.3-la-societe-saint-martin-tgca', "« La société » de l'établissement de Marigot (même compte)")
                if 'Cayenne' in compte:
                    return P('E3.3-la-societe-guyane-sans-regime', "« La société » de l'établissement de Cayenne (même compte)")
                return D("« La société » d'un établissement de Corse (Ajaccio)", "aucune page ne montre « La société » pour ce compte d'établissement de Corse (les autres établissements ont la leur : E3.3)", 'manque pour la maquette seulement')
        return None
    # --- fenêtre : fermer / annuler
    if l in ('fermer', 'annuler') and zone in ('fenetre', 'contenu') and not (zone == 'contenu' and e['data_a'] == 'go'):
        if page == 'N3.6-tgca-de-saint-martin-changer' and l == 'annuler':
            return P('N3.6-tgca-de-saint-martin', "abandon du changement d'une ligne : les trois réglages de la TGCA", True)
        cible, why = sous(page)
        return P(cible, ('fermer la fenêtre : ' if l == 'fermer' else 'annuler : ') + why, True)
    # --- « Choisir un fichier »
    if l == 'choisir un fichier':
        return AFF("ouvre le sélecteur de fichier du navigateur : ne change que l'affichage (le justificatif choisi est dessiné en partie 20b)")
    # --- « Voir les chiffres »
    if e['data_a'] == 'grvoir':
        return AFF("« Voir les chiffres » ouvre ou ferme le tableau des chiffres d'un graphique : geste d'affichage (ecrans.md)")
    # --- déconnexion
    if e['data_a'] == 'umout':
        return H(CONN, "déconnexion : l'écran de connexion, partie 2b")
    # --- démonstration
    if e['data_a'] == 'demcree':
        if compte.startswith('CD'):
            return D("Création de la démonstration du cabinet", "aucune page ne montre la démonstration créée par un cabinet", 'manque pour la maquette seulement')
        return H('26:F26.17-tableau-de-bord-societe-ma-demonstration', "démonstration créée : la carte « Ma démonstration » se retire du tableau de bord (partie 26)")
    if e['data_a'] == 'cabdemo':
        return D("Démonstration du cabinet ouverte", "aucune page ne montre la démonstration ouverte d'un cabinet", 'manque pour la maquette seulement')
    # --- crédit de TVA de départ (société)
    if e['data_a'] in ('chcredgo', 'crdecl'):
        return D("Saisie ou modification du crédit de TVA de départ de la société par son propriétaire",
                 "aucune page ne montre la saisie du crédit de TVA côté société (même décision qu'en partie 17)", 'manque pour la maquette seulement')
    if e['data_a'] == 'cabtva':
        return H('14:E14.2-tva-credit-a-verifier', "crédit de TVA de départ à vérifier : partie 14")
    if e['data_a'] == 'cabcharges':
        return H('14:R14.2-charges-collaboratrice', "charges à valider d'un dossier : « Charges », partie 14")
    if e['data_a'] == 'cabconfier':
        return H('13:N13.2-equipe-du-dossier', "gérer l'équipe du dossier : partie 13")
    if e['data_a'] == 'cabfinlien':
        return H('13:R13.3-mettre-fin-au-lien', "mettre fin au lien : partie 13")
    # --- cabinet : E3.5 menu du cabinet, cartes
    if page == 'E3.5-menu-du-cabinet-version-des-regles':
        if l == 'saisir le code du courrier recommandé':
            return H('2c:VC3-courrier-attente', "code du courrier recommandé : « Vérification du cabinet · courrier en attente », partie 2c")
        if l.startswith('faire contrôler votre code'):
            return H('2c:VC1-verification-cabinet-v2', "contrôle du code d'activité : « Vérification du cabinet », partie 2c")
        if l.startswith('faire vérifier votre inscription'):
            return H('2c:VC4-ordre-a-declarer', "inscription à l'Ordre : « Vérification du cabinet · inscription à déclarer », partie 2c")
        if l.startswith('créer vos membres'):
            return H('13:R13.4-nouveau-membre', "créer un membre du cabinet : fenêtre « Nouveau membre », partie 13")
        if l == 'inviter vos clients':
            return H('24:R24.1-dossiers-invitations-envoyees-qui-paie', "inviter des clients : « Dossiers · invitations envoyées », partie 24")
        if l == 'ouvrir':
            m = re.search(r'"d":"(\d+)"', e['data_r'] or '')
            return H(SYN[m.group(1)], "synthèse du dossier %s, partie 16" % m.group(1))
    # --- listes « À traiter » du cabinet
    if page in ('E3.13-a-traiter-changement-de-reglage-fiscal', 'F3.15-a-traiter-echeance-vers-le'):
        return ligne_cabinet(page, e['i'], lib, LIGNES[page].get(e['i'], ''))
    # --- cabinet : veille
    if l == 'voir les documents à vérifier' and compte.startswith('CD'):
        return D("Documents à vérifier d'un dossier, vue du cabinet", "la liste des documents à vérifier n'est dessinée que côté société (N3.11) ; lien de cabinet vers société refusé", 'manque pour la maquette seulement')
    # --- fiche dossier
    if page.startswith(('E3.11-dossier', 'F3.15-dossier')) and l == 'dossiers':
        return H('13:R13.3-dossiers-proprietaire', "liste des dossiers du cabinet, partie 13")
    # --- tableau de bord d'un établissement (Montreuil)
    if page == 'E3.8-tableau-de-bord-etablissement-regime-non-choisi':
        return tdb_etab(p, e)
    # --- E3.6 : nouveau produit
    if page.startswith(('E3.6-taux', 'F3.14')):
        if l == 'produits' or l == 'annuler':
            return H('05:E5.1-liste-produits', "liste des produits de l'établissement, partie 05 (" + ("annuler la création" if l == 'annuler' else "fil d'Ariane") + ")")
        if l == 'créer':
            return H('05:E5.2-fiche-produit-sans-valeur', "produit créé : sa fiche, partie 05 (autres données)")
    # --- tableau de bord de la société (NL) : boutons « go »
    if page.startswith(('E3.5-menu-de-la-societe', 'E3.8-a-faire')):
        r = tdb_societe(p, e)
        if r:
            return r
    # --- E3.8 cartes « À faire »
    if page.startswith('E3.8-a-faire'):
        if l == 'choisir' or l == 'choisir le régime':
            return P('N3.1-regime-de-tva', "carte « Choisir le régime de TVA » : la fenêtre « Régime de TVA » (premier choix)")
        if l == 'saisir' and not e['data_a']:
            return P('N3.6-tgca-de-saint-martin', "carte « Saisir le numéro TGCA » : la fenêtre « TGCA de Saint-Martin », dessinée pour une autre société d'exemple (Maison Ferrand)", True)
        if l == 'confirmer':
            return P('N3.8-fin-de-l-exercice-en-cours', "carte « Confirmer la date de fin de l'exercice » : sa fenêtre")
        if l == 'passer au mensuel':
            return P('N3.2-rythme-de-la-ca3-passage-d-office', "carte du seuil franchi : la fenêtre « Rythme de la CA3 » du passage d'office")
        if l == 'voir la liste':
            return P('N3.11-documents-a-verifier-franchise', "carte « documents à vérifier » : la liste des documents émis en franchise")
        if l == 'c’est vérifié':
            return P('E3.8-a-faire-regimes-et-exercice', "documents vérifiés : le tableau de bord sans cette carte (état dessiné le plus proche)", True)
        if l == 'voir ce qui change':
            return P('N3.9-veille-et-mises-a-jour', "version annoncée : la page « Veille et mises à jour » de la société")
    # --- gestes des pages N3.x
    if l == 'voir la liste' and page.startswith('N3.9'):
        return P('N3.11-documents-a-verifier-loi-retroactive', "loi publiée après sa date d'effet : la liste des documents à vérifier (N3.11)")
    if l == 'choisir le régime de tva' and page.startswith('N3.5-franchise-en-base-finie'):
        return P('N3.1-regime-de-tva', "franchise finie : la fenêtre « Régime de TVA » (N3.1)")
    if l == 'certifier mes ventes faites ailleurs':
        return P('N3.5-franchise-en-base-certifier', "la fenêtre de certification des ventes faites ailleurs")
    if l == 'signaler un dépassement':
        return P('N3.5-franchise-en-base-signaler-annee-en-cours', "la fenêtre « Signaler un dépassement » (premier choix : l'année en cours)")
    if l == 'ma profession':
        return P('N3.5-franchise-en-base-ma-profession', "la fenêtre « Ma profession »")
    if l == 'voir l’historique des réglages':
        return P('N3.7-historique-des-reglages-fiscaux', "la page « Historique des réglages fiscaux »")
    if l == 'corriger' and page == 'N3.7-historique-des-reglages-fiscaux':
        return P('N3.7-historique-des-reglages-fiscaux-corriger', "la fenêtre « Corriger une saisie »")
    if l == 'ouvrir l’historique':
        return P('N3.7-historique-des-reglages-fiscaux', "un changement est déjà prévu : la page « Historique » pour le corriger")
    if l == 'motifs d’exonération' and zone == 'fenetre':
        return P('N3.4-motifs-d-exoneration-vide', "régime sans motif déclaré : la page des motifs, ici sans motif", False)
    if l == 'avocat, auteur ou artiste-interprète ?':
        return P('N3.5-franchise-en-base-ma-profession', "lien vers la profession de L. 233-10 : la fenêtre « Ma profession »")
    if l == 'voir la page tva':
        return P('E3.10-tva-societe-jour-de-depot-non-saisi', "lien vers la page « TVA » de la société (même compte)")
    if l == 'ouvrir ma page tva':
        return P('E3.10-tva-societe-simplifie-jusqu-a-la-cloture', "page « TVA » de la société restée au simplifié jusqu'à la clôture (même compte, même état)")
    if l == 'changer' and zone == 'fenetre' and page.startswith('N3.6'):
        n = [x for x in p['elements'] if x['zone'] == 'fenetre' and x['libelle'] == 'Changer']
        rang = [x['i'] for x in n].index(e['i'])
        if page == 'N3.6-tgca-de-saint-martin':
            if rang == 1:
                return P('N3.6-tgca-de-saint-martin-changer', "changer l'exigibilité : sa ligne en édition")
            return D("Changement du numéro TGCA ou de l'état (mensuel / trimestriel) de la TGCA d'une société", "seule l'exigibilité a sa ligne en édition dessinée", 'manque pour la maquette seulement')
        # page « changer » : 2 boutons Changer restants (numéro, état)
        return D("Changement du numéro TGCA ou de l'état (mensuel / trimestriel) de la TGCA d'une société", "seule l'exigibilité a sa ligne en édition dessinée", 'manque pour la maquette seulement')
    if l == 'retirer':
        return P('N3.4-motifs-d-exoneration-retrait-refuse' if page in ('N3.4-motifs-d-exoneration', 'N3.4-motifs-d-exoneration-societe-mixte') else page,
                 "retirer un motif tant qu'un document émis le porte : le refus dessiné" if page.startswith('N3.4-motifs-d-exoneration') and page not in REFUS else "le refus reste affiché", True)
    if l == 'déclarer':
        return confirmer(page, lib)
    if zone == 'fenetre' and l in ('enregistrer', 'passer au mensuel', 'opter', 'renoncer à l’option', 'certifier', 'signaler', 'enregistrer l’entrée',
                                   'enregistrer la sortie', 'confirmer', 'c’est vérifié', 'annuler cette saisie'):
        return confirmer(page, lib)
    if zone == 'contenu' and l == 'enregistrer' and page.startswith('N3.'):
        return P(page, "bouton sous la fenêtre déjà ouverte : la même page") if page not in ('N3.12-fenetre-regime-d-imposition-des-benefices',) else P(page, "bouton sous la fenêtre déjà ouverte : la même page")
    if zone == 'contenu':
        return contenu_changer(page, lib)
    return None


def tdb_etab(p, e):
    l = e['libelle'].lower()
    i = e['i']
    if l == 'nouvelle facture':
        return H('06:E6.9-facture-reference-et-adresses', "nouvelle facture : l'écran « Créer une facture », partie 06")
    if l == 'nouveau devis':
        return H('07:E7.3-creer-devis-particulier-execution-et-validite', "nouveau devis : l'écran « Créer un devis », partie 07")
    if l == 'facture d’achat':
        return H('04:E4.11-nouvelle-facture-d-achat-fournisseur', "nouvelle facture d'achat : partie 04")
    if l == 'voir':
        r = e['data_r'] or ''
        if '"t":"factures"' in r:
            return H('06:E6.2-factures-nature-et-recherche', "liste des factures de l'établissement, partie 06")
        if '"t":"devis"' in r:
            return H('07:E7.1-devis-colonne-envoi', "liste des devis de l'établissement, partie 07")
        if '"t":"achats"' in r:
            return H('05:E5.4-liste-achats', "liste des factures d'achat de l'établissement, partie 05")
        if '"t":"produits"' in r:
            return H('05:E5.1-liste-produits', "liste des produits de l'établissement, partie 05")
    if l.startswith('tk-mtr'):
        return H('06:E6.3-fiche-ticket-transformer-et-reimprimer', "fiche d'un ticket, partie 06")
    if l.startswith('fac-mtr'):
        return H('07:E7.6-fiche-facture-envois', "fiche d'une facture, partie 07")
    if l == 'voir les factures à encaisser':
        return H('06:E6.2-factures-nature-et-recherche', "liste des factures à encaisser, partie 06")
    if l == 'produits en stock bas':
        return H('05:E5.1-liste-produits', "liste des produits en stock bas, partie 05")
    if l.startswith('carte microsd'):
        return H('05:E5.2-fiche-produit-mouvements', "fiche d'un produit, partie 05")
    return None


def tdb_societe(p, e):
    l = e['libelle'].lower()
    if l == 'choisir le régime de tva' and e['data_a'] == 'go':
        return P(AJ, "étape « Choisir le régime de TVA » : « Paramètres fiscaux » avec le régime choisi (même compte)", True)
    if l == 'ajouter un établissement':
        return H('08:E8.8-creation-code-68-20-logements', "ajouter un établissement : le formulaire de création, partie 08")
    if l == '2' and e['data_a'] == 'go':
        return H('06:E6.2-factures-nature-et-recherche', "pastille « 2 » de la ligne de l'établissement : ses factures, partie 06")
    if l.startswith(('2 brouillons', 'brouillons')):
        return H('11:E11.1-tableau-de-bord-du-proprietaire', "carte de l'établissement : son tableau de bord, partie 11")
    return None


# ---------------------------------------------------------------- construction
LIGNES = {}
for pg in ('E3.13-a-traiter-changement-de-reglage-fiscal', 'F3.15-a-traiter-echeance-vers-le'):
    LIGNES[pg] = contexte_lignes(pg)

resultats = {}
for p in INV['pages']:
    for e in p['elements']:
        if e['decision']['etat'] == 'decide':
            continue
        r = decider(p, e)
        resultats[(p['page'], e['i'])] = (p, e, r)

# regroupement : une règle par clé quand tous les éléments de la clé reçoivent la même décision, sinon des entrées par élément
par_cle = {}
for (pg, i), (p, e, r) in resultats.items():
    par_cle.setdefault(e['cle'], []).append((p, e, r))
regles, elements, sans = [], [], []


def signature(r):
    return json.dumps({k: v for k, v in r.items() if k != 'raison'}, sort_keys=True, ensure_ascii=False)


for cle, lst in par_cle.items():
    if any(r is None for _, _, r in lst):
        for p, e, r in lst:
            if r is None:
                sans.append((p['page'], e['i'], e['libelle']))
        lst = [x for x in lst if x[2] is not None]
        if not lst:
            continue
    sigs = {signature(r) for _, _, r in lst}
    complet = len(lst) == len([1 for (pg, i), (p, e, r) in resultats.items() if e['cle'] == cle])
    if len(sigs) == 1 and complet and len(lst) > 1:
        r = dict(lst[0][2])
        r['cle'] = cle
        regles.append(r)
    else:
        for p, e, r in lst:
            x = dict(r)
            x.update({'page': p['page'], 'index': e['i'], 'libelle': e['libelle']})
            elements.append(x)

# surcharges d'éléments décidés mécaniquement à tort en « à dessiner »
for pg in ('E3.1-parametres-fiscaux-page-fermee', 'F3.14-nouveau-produit-taux-des-dom'):
    for e in PAGES[pg]['elements']:
        if e['zone'] == 'menu' and e['decision'].get('action') == 'a_dessiner':
            elements.append({'page': pg, 'index': e['i'], 'libelle': e['libelle'], 'decision': 'hors',
                             'cible_hors': '04:E4.1-a-faire-fiches-a-anonymiser',
                             'raison': "carte de l'établissement : son tableau de bord (même route que l'entrée « Tableau de bord » de ce menu), partie 04"})

# vérification des cibles
erreurs = []
for r in regles + elements:
    if r['decision'] == 'page' and r['cible'] not in PAGES:
        erreurs.append(('page inconnue', r.get('cle') or (r['page'], r['index']), r['cible']))
    if r['decision'] == 'hors' and r.get('cible_hors') and r['cible_hors'] not in GLOBAL:
        erreurs.append(('hors inconnu', r.get('cle') or (r['page'], r['index']), r['cible_hors']))
if erreurs or sans:
    print('ERREURS', erreurs)
    print('SANS DECISION', len(sans), sans[:60])

out = {'partie': '03', 'commencer': AJ, 'regles': regles, 'elements': elements}
if not erreurs:
    json.dump(out, open(os.path.join(ICI, '..', 'decisions.json'), 'w'), ensure_ascii=False, indent=1)
print('regles', len(regles), 'elements', len(elements), 'sans', len(sans))
