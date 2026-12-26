"""Lot W25 : décisions à la main, règle par règle, pour des groupes d'éléments.
Chaque règle vise des éléments de l'inventaire (partie, page, libellé, zone, cible proposée) et leur donne une décision :
- "page" (lien dans la partie, gardé seulement si garde.page_permise l'accepte, comme verifier.py) ;
- "hors" (lien vers une page d'une autre partie, que relier.py relie s'il le permet) ;
- "affichage" ou "sans_effet".
Une règle dont la page cible n'existe pas encore (lot de dessin en cours) est sautée et dite.
Écrit dans parties/NN/w20.json (marquées "w20": "W25-manuel"), en remplaçant seulement les entrées de même (page, index).
Usage : python3 -I manuel.py [ecrire]"""
import collections
import json
import os
import re
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I  # noqa: E402
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25')
from garde import page_permise  # noqa: E402

LOT = 'W25-manuel'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
CHARGES_14 = r'R14\.2-(charges-collaboratrice|charges-assistante|charges-sans-signataire|charges-sans-report-du-credit|renvoyer-une-charge|fenetre-charges-d-une-case)'
CHARGES_17_IB = r'(F17\.12-R14\.2-charges-collaboratrice|F17\.12-R14\.2-renvoyer-une-charge|N17\.12-modification-charge-formulaire-edition(-apres)?)'
FENETRE_AJOUT = {
    'R14.2-charges-assistante': 'R14.2-fenetre-ajouter-une-charge-assistante',
    'R14.2-charges-sans-signataire': 'R14.2-fenetre-ajouter-une-charge-sans-signataire',
    'R14.2-charges-sans-report-du-credit': 'R14.2-fenetre-ajouter-une-charge-signataire',
}
VEILLE_EC = 'Règles fiscales 2027\\.4 Veille et mises à jour'

# (parties, motif de page, motif de libellé, zone ou None, motif de cible proposée ou None, décision, cible, raison)
REGLES = [
    (('14', '17'), r'.*', r'Déc\.', 'contenu', r'10:N10\.11-trajet-dans-les-charges', 'affichage', None,
     'choisit le mois montré dans la liste des charges, comme les autres mois : affichage seulement'),
    (('14',), CHARGES_14, r'Modifier', 'contenu', None, 'hors', '17:N17.12-modification-charge-formulaire-edition',
     'fenêtre « Modifier » une charge à valider du dossier : dessinée pour Inès B. (partie 17)'),
    (('17',), r'F17\.12-R14\.2-(charges-collaboratrice|renvoyer-une-charge)', r'Modifier', 'contenu', None, 'page', 'N17.12-modification-charge-formulaire-edition',
     'fenêtre « Modifier » une charge à valider du dossier, même compte'),
    (('14',), r'R14\.2-(charges-collaboratrice|renvoyer-une-charge|charges-sans-report-du-credit)', r'Corriger', 'contenu', None, 'page', 'R14.2-fenetre-corriger-une-charge',
     'fenêtre « Corriger » une charge validée du dossier (charges-et-tva.md l. 46)'),
    (('17',), CHARGES_17_IB, r'Corriger', 'contenu', None, 'hors', '14:R14.2-fenetre-corriger-une-charge',
     'fenêtre « Corriger » une charge validée du dossier, même compte (partie 14)'),
    (('14',), r'R14\.2-(charges-collaboratrice|renvoyer-une-charge|charges-sans-report-du-credit|charges-sans-signataire|charges-assistante)', r'Voir la pièce : .*', 'contenu', None, 'page', 'R14.2-apercu-piece-charge',
     'lecture de la pièce d’une charge du dossier'),
    (('17',), CHARGES_17_IB, r'Voir la pièce : .*', 'contenu', None, 'hors', '14:R14.2-apercu-piece-charge',
     'lecture de la pièce d’une charge du dossier, même compte (partie 14)'),
    (('14',), CHARGES_14, r'Supprimer', 'contenu', None, 'page', 'R14.2-fenetre-supprimer-une-charge',
     'confirmation « Supprimer » une charge à valider du dossier (charges-et-tva.md l. 46)'),
    (('17',), CHARGES_17_IB, r'Supprimer', 'contenu', None, 'hors', '14:R14.2-fenetre-supprimer-une-charge',
     'confirmation « Supprimer » une charge à valider du dossier, même compte (partie 14)'),
    (('14',), CHARGES_14, r'·|Ajouter une charge', 'contenu', None, 'page', 'AJOUT',
     'case vide ou « Ajouter une charge » : la fenêtre « Ajouter une charge » du dossier (charges-et-tva.md l. 25)'),
    (('17',), CHARGES_17_IB, r'·|Ajouter une charge', 'contenu', None, 'hors', '14:R14.2-fenetre-ajouter-une-charge',
     'case vide ou « Ajouter une charge » : la fenêtre « Ajouter une charge » du dossier, même compte (partie 14)'),
    (None, r'.*', VEILLE_EC, 'menu', r'03:N3\.9-veille-et-mises-a-jour', 'hors', '03:N3.9-veille-et-mises-a-jour-vue-expert-comptable-declare',
     'pied du menu « Veille et mises à jour » de l’expert-comptable déclaré (ecrans.md l. 90)'),
    (('26',), r'N25\.2-administration-societe-cabinet-vue-proprietaire', r'1', 'entete', None, 'page', 'N26.5-carte-de-notification-societe-une-carte',
     'cloche du propriétaire d’une société : la cloche ouverte dessinée pour un autre propriétaire (autre exemple)'),
    (('18', '!'), r'N18\.[349]-juridique-espace-.*', r'Ouvrir', 'contenu', None, 'page', 'E18.2-apercu-document-juridique-depose-societe',
     'lecture d’un document juridique déposé (comptes annuels, décision, récépissé) : la fenêtre de lecture dessinée pour la société (au plus proche)'),
    (('21',), r'N21\.8-apres-votre-depart-donnees-activite-effacees-il', r'.*', None, None, 'sans_effet', None,
     'société effacée : son compte est vidé (« Compte effacé ») et personne ne s’y connecte plus (donnees-personnelles.md l. 49 à 51) ; la page montre ce qui reste, ses gestes sont sans effet'),
    (('14',), r'E14\.1-(menu-du-compte-expert-comptable-declare|fenetre-ajouter-une-charge-expert-comptable-declare(-apres)?)', r'Factures reçues', 'menu', None, 'sans_effet', None,
     'entrée que l’expert-comptable déclaré n’a pas (ecrans.md l. 99), restée sur cette page d’origine gardée telle quelle : sans effet'),
    (None, r'.*', r'Tout sélectionner|Tout désélectionner|Page suivante|Page précédente', 'contenu', None, 'affichage', None,
     'coche ou page de la liste : affichage seulement'),
    (('2b',), r'N10-politique-de-confidentialite', r'La politique de confidentialité de Strip.*|Les réglages des témoins de Strip.*', 'contenu', None, 'sans_effet', None,
     'page du site de Stripe, hors de PILIQI : aucun écran de la maquette'),
    (('21',), r'F21\.1-(198|202|206)-livre-de-police-completer-la-piece-d-identite', r'Bon signé|Fiche du rachat n° .*|PAR-0\d\d|2027-8\d\d', 'contenu', None, 'hors', '14:R14.1-fenetre-rachat',
     'le cabinet lit le rachat dans « Ventes et achats », avec son bon signé (cabinet-hors-des-etablissements.md l. 19) : la fenêtre du rachat dessinée pour le cabinet'),
    (('21',), r'F21\.1-(198|202|206)-livre-de-police-completer-la-piece-d-identite', r'Clients', 'contenu', None, 'hors', '13:R13.3-dossiers-proprietaire',
     'fil d’Ariane du cabinet : la liste des dossiers'),
    (('21',), r'F21\.1-(198|202|206)-livre-de-police-completer-la-piece-d-identite', r'Présenter le livre|Voir le récépissé|Marquer contrôlé|Registre des objets.*|TVA sur marge|Dépôt-vente.*', 'contenu', None, 'sans_effet', None,
     'le cabinet ne voit ni la page du livre ni le registre des objets (cabinet-hors-des-etablissements.md l. 19) : geste sans effet pour lui'),
    # écrans dessinés par les lots W25c à W25f (le 9e élément, facultatif, filtre par index ou par compte)
    (('13',), r'R13\.1-accueil-(proprietaire-etapes-depliees|cabinet-non-actif|sans-dossier)', r'Choisir le régime de TVA', 'contenu', None, 'page', 'R13.1-regime-de-tva-societe-du-cabinet',
     'page « Régime de TVA » de la société du cabinet, dans son administration (lot W25c)'),
    (('13',), r'R13\.1-accueil-(proprietaire-etapes-depliees|cabinet-non-actif|sans-dossier)', r'Votre TVA avant PILIQI : avez-vous un crédit de TVA \?', 'contenu', None, 'page', 'R13.1-credit-de-tva-de-depart-societe-du-cabinet',
     'crédit de TVA de départ de la société du cabinet (declaration-de-tva.md l. 19, lot W25c)'),
    (('13',), r'R13\.1-accueil-cabinet-non-actif', r'Répondre', 'contenu', None, 'page', 'R13.1-credit-de-tva-de-depart-societe-du-cabinet',
     'réponse à « avez-vous un crédit de TVA ? » (lot W25c)', {'index': (38,)}),
    (('13',), r'R13\.5-identite-du-cabinet', r'Gérer dans l’administration', 'contenu', None, 'page', 'R13.5-etablissements-societe-du-cabinet',
     'page « Établissements » de l’administration de la société du cabinet (lot W25c)'),
    (None, r'.*', r'Mon temps', 'menu', None, 'hors', '17:R17.1-mon-temps-proprietaire-du-cabinet',
     '« Mon temps » de la propriétaire du cabinet (lot W25c)', {'compte': r'^CD Claire D\. Propriétaire du cabinet$'}),
    (('09', '!'), r'F9\.4-dossier-du-cabinet-date-de-l-obligation', r'Vérifier l’identité', 'contenu', None, 'page', 'R9.4-identification-du-client-vigilance',
     'identification du client, étape 1 de la mise en place (equipe-du-cabinet.md l. 30, lot W25c)'),
    (('09', '!'), r'F9\.4-dossier-du-cabinet-date-de-l-obligation', r'Passer les écritures de création|Préparer le bilan d.ouverture', 'contenu', None, 'page', 'R9.4-bilan-d-ouverture-du-dossier',
     'bilan d’ouverture du dossier (comptabilite-cloture-banque-et-tresorerie.md l. 24 à 28, lot W25c)'),
    (('14',), r'R14\.1-(suivi-des-pieces|fenetre-poser-une-question(-plusieurs|-texte-manquant)?)', r'RB-NTE-2027-0412', 'contenu', None, 'page', 'R14.1-fenetre-paiement-du-rachat',
     'paiement du rachat lu sur sa pièce d’achat (cabinet-hors-des-etablissements.md l. 20, lot W25d)', {'index': (73,)}),
    (('14',), r'R14\.1-fenetre-poser-une-question-apres', r'RB-NTE-2027-0412', 'contenu', None, 'page', 'R14.1-fenetre-paiement-du-rachat',
     'paiement du rachat lu sur sa pièce d’achat (cabinet-hors-des-etablissements.md l. 20, lot W25d)', {'index': (72,)}),
    (('14',), r'N14\.1-ventes-et-achats-suivi-des-pieces', r'RB-NTE-2027-0412', 'contenu', None, 'page', 'R14.1-fenetre-paiement-du-rachat',
     'paiement du rachat lu sur sa pièce d’achat, fenêtre dessinée pour le cabinet (autre exemple, lot W25d)', {'index': (48,)}),
    (('14',), r'E14\.2-noter-une-ca3', r'Noter la CA3', None, None, 'page', 'N14.2-tva-ca3-notee-vue-expert-comptable-declare',
     'la TVA après la CA3 notée, vue par l’expert-comptable déclaré (lot W25d)', {'index': (24,)}),
    (('17',), r'F17\.4-E14\.2-noter-une-ca3', r'Noter la CA3', None, None, 'hors', '14:N14.2-tva-ca3-notee-vue-expert-comptable-declare',
     'la TVA après la CA3 notée, vue par l’expert-comptable déclaré (lot W25d)', {'index': (24,)}),
    (('11',), r'N11\.1-banque-societe-vue-expert-comptable-declare-c-ma', r'Contre-passer l’affectation', 'contenu', None, 'page', 'N11.1-fenetre-contre-passer-l-affectation-expert-comptable',
     'contre-passer une affectation, vu par l’expert-comptable déclaré (lot W25d)'),
    (('11',), r'N11\.1-banque-societe-vue-expert-comptable-declare-c-ma', r'Affecter', 'contenu', None, 'page', 'N11.1-fenetre-affecter-un-remboursement-expert-comptable',
     'affecter un remboursement à une opération de la banque (lot W25d)', {'index': (33, 34, 35)}),
    (('10',), r'N10\.9-mes-vehicules(-refus-format|-vide)?', r'Enregistrer', 'contenu', None, 'page', 'N10.9-fenetre-changer-le-nom',
     'changer son nom en donnant son mot de passe actuel (connexion-et-securite.md l. 53, lot W25e)', {'index': (12,)}),
    (('10',), r'N10\.9-mes-vehicules(-refus-format|-vide)?', r'Enregistrer', 'contenu', None, 'page', 'N10.9-fenetre-changer-l-adresse-de-contact',
     'changer son adresse de contact en donnant son mot de passe actuel (connexion-et-securite.md l. 53, lot W25e)', {'index': (13,)}),
    (('19',), r'N19\.12-fiche-modele-detacher', r'Détacher', None, None, 'page', 'N19.12-fiche-modele-detacher-apres',
     'la déclinaison détachée du modèle (lot W25e)', {'index': (40,)}),
    (('2',), r'X1-inscription-close', r'JL J\. Lambert.*', 'entete', None, 'page', 'X1-inscription-close-menu-du-compte',
     'menu du compte d’une inscription close (inscription-et-verification.md l. 50, lot W25e)'),
    (('06',), r'N6\.14-modele-repete', r'Suspendre', 'contenu', None, 'page', 'N6.14-modele-repete-suspendu',
     'le modèle répété suspendu (documents-de-vente.md l. 118, lot W25e)'),
    (('06',), r'N6\.14-modele-repete', r'Arrêter', 'contenu', None, 'page', 'N6.14-modele-repete-arreter',
     'confirmation de l’arrêt du modèle répété (documents-de-vente.md l. 118, lot W25e)'),
    (('06',), r'N6\.16-remise-de-fidelite-proposee', r'Appliquer 5 %', 'contenu', None, 'page', 'N6.16-remise-de-fidelite-appliquee',
     'la remise de fidélité inscrite sur le total (catalogue.md l. 83, lot W25e)'),
    (('2',), r'N2-fenetre-mettre-service-double-authentification-e-apres', r'Terminer', None, None, 'page', 'N2-profil-expert-comptable-2fa-en-service',
     'le profil, double authentification en service (connexion-et-securite.md l. 37, lot W25e)'),
    (('25',), r'N25\.11-(ouverte-cadre-rouge|page-interdite)', r'Charges', 'menu', None, 'page', 'N25.11-cadre-rouge-charges',
     'page « Charges » de la société lue dans le cadre rouge (administration-de-l-editeur.md l. 42, lot W25f)'),
    (('25',), r'N25\.11-(ouverte-cadre-rouge|page-interdite)', r'TVA', 'menu', None, 'page', 'N25.11-cadre-rouge-tva',
     'page « TVA » de la société lue dans le cadre rouge (lot W25f)'),
    (('25',), r'N25\.11-(ouverte-cadre-rouge|page-interdite)', r'Paramètres fiscaux', 'menu', None, 'page', 'N25.11-cadre-rouge-parametres-fiscaux',
     'page « Paramètres fiscaux » de la société lue dans le cadre rouge (lot W25f)'),
    (('25',), r'N25\.11-(ouverte-cadre-rouge|page-interdite)', r'Identité', 'menu', None, 'page', 'N25.11-cadre-rouge-identite',
     'page « Identité » de la société lue dans le cadre rouge (lot W25f)'),
    (('26',), r'N26\.21-menu-compte-ouvert-vu-operateur-editeur', r'Votre profil', None, None, 'page', 'N26.21-profil-operateur-editeur',
     'profil d’un compte de l’éditeur (ecrans.md l. 75, lot W25f)'),
    (('2', '!'), r'N2-(profil-expert-comptable-2fa-en-service|fenetre-(desactiver-double-authentification|changer-d-application|nouveaux-codes-de-secours)-expert-comptable(-apres)?)', r'Changer le mot de passe', None, None, 'page', 'N2-fenetre-changer-mot-passe-expert-comptable-decla',
     'changer le mot de passe du profil de S. Marchetti : sa propre fenêtre (connexion-et-securite.md l. 53)', {'index': (22,)}),
    (('2', '!'), r'N2-(profil-expert-comptable-2fa-en-service|fenetre-(desactiver-double-authentification|changer-d-application|nouveaux-codes-de-secours)-expert-comptable(-apres)?)', r'Générer de nouveaux codes', None, None, 'page', 'N2-fenetre-nouveaux-codes-de-secours-expert-comptable',
     'nouveaux codes de secours du profil de S. Marchetti (connexion-et-securite.md l. 36)', {'index': (23,)}),
    (('2', '!'), r'N2-(profil-expert-comptable-2fa-en-service|fenetre-(desactiver-double-authentification|changer-d-application|nouveaux-codes-de-secours)-expert-comptable(-apres)?)', r'Changer d’application', None, None, 'page', 'N2-fenetre-changer-d-application-expert-comptable',
     'changer d’application d’authentification, profil de S. Marchetti (connexion-et-securite.md l. 33)', {'index': (24,)}),
    (('2', '!'), r'N2-(profil-expert-comptable-2fa-en-service|fenetre-(desactiver-double-authentification|changer-d-application|nouveaux-codes-de-secours)-expert-comptable(-apres)?)', r'Désactiver', None, None, 'page', 'N2-fenetre-desactiver-double-authentification-expert-comptable',
     'désactiver la double authentification, profil de S. Marchetti (connexion-et-securite.md l. 33)', {'index': (25,)}),
    (('11', '!'), r'N11\.1-fenetre-(affecter-un-remboursement-expert-comptable(-apres)?|contre-passer-l-affectation-expert-comptable-apres)', r'Contre-passer l’affectation', None, None, 'page', 'N11.1-fenetre-contre-passer-l-affectation-expert-comptable',
     'contre-passer une affectation, banque vue par C. Martin, expert-comptable déclaré : sa propre fenêtre (comptabilite-cloture-banque-et-tresorerie.md)'),
    (('26', '!'), r'N26\.2-palette-ctrl-k-ouverte-vue-claire-proprietaire-c|N26\.1-revue-annuelle-vigilance-dossier-cabinet', r'Identité du cabinet', None, None, 'hors', '13:R13.5-identite-du-cabinet',
     'l’identité du cabinet de Claire D., dans l’espace du cabinet (le panneau de l’établissement où il facture est celui de sa société)'),
    (('26', '!'), r'N26\.1-panneau-etablissement-cabinet-ou-il-facture-ses', r'1', 'entete', None, 'affichage', None,
     'la cloche du panneau de la société du cabinet ouvre la liste de ses avis, sans changer de page', {'index': (2,)}),
    (('26', '!'), r'N26\.1-panneau-etablissement-cabinet-ou-il-facture-ses', r'CE Cabinet Exemple · Lyon 2e .*', 'menu', None, 'affichage', None,
     'la carte de l’établissement ouvre le choix de l’établissement de la société du cabinet, sans changer de page', {'index': (4,)}),
    (('26', '!'), r'N26\.1-panneau-etablissement-cabinet-ou-il-facture-ses', r'La société', 'menu', None, 'page', 'N25.2-administration-societe-cabinet-vue-proprietaire',
     '« La société » de la société du cabinet : son administration, vue par sa propriétaire'),
    (('26', '!'), r'N25\.2-administration-societe-cabinet-vue-proprietaire', r'Établissements', None, None, 'hors', '13:R13.5-etablissements-societe-du-cabinet',
     'les établissements de la société du cabinet, dans son administration (lot W25c)', {'index': (7,)}),
    (('25', '!'), r'N25\.11-cadre-rouge-(charges|tva|parametres-fiscaux|identite)', r'MO MOBILE EXPRESS SIREN .*', None, None, 'sans_effet', None,
     'la carte de la société lue, en tête du menu du cadre rouge, ne mène à aucune page : l’espace lu ne montre jamais un accueil (administration-de-l-editeur.md l. 42)'),
    (('25',), r'N25\.16-facture-de-piliqi', r'Télécharger le PDF', None, None, 'affichage', None,
     'téléchargement du PDF de la facture de PILIQI : un geste d’affichage, l’opérateur reste dans l’espace de l’éditeur'),
]


def existe(nn, page):
    try:
        return page in I.P(nn).pages
    except FileNotFoundError:
        return False


def main():
    ecrire = len(sys.argv) > 1 and sys.argv[1] == 'ecrire'
    neuves, sautees, refusees = collections.defaultdict(dict), collections.Counter(), []
    parties = open(os.path.join(I.MOTEUR, '..', 'parties-finies.txt'), encoding='utf8').read().split() + ['roles']
    proposee = {}
    for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'releve-2.json'), encoding='utf8')):
        proposee[(x['partie'], x['page'], x['i'])] = x['cible_hors'] or ''
    for nn in parties:
        P = I.P(nn)
        for pg, p in P.pages.items():
            for i, e in enumerate(p.get('elements', [])):
                lib = (e.get('libelle') or '').strip()
                for regle in REGLES:
                    (pp, mp, ml, z, mc, dec, cible, raison) = regle[:8]
                    opt = regle[8] if len(regle) > 8 else {}
                    if pp and nn not in pp:
                        continue
                    if 'index' in opt and i not in opt['index']:
                        continue
                    if 'compte' in opt and not re.search(opt['compte'], p.get('compte') or ''):
                        continue
                    if not re.fullmatch(mp, pg) or not re.fullmatch(ml, lib) or (z and e.get('zone') != z):
                        continue
                    if mc and not re.fullmatch(mc, proposee.get((nn, pg, i), '')):
                        continue
                    # seules les règles des gestes des charges du dossier remplacent un lien déjà fait ; les autres ne visent que les restants
                    if not ((pp in (('14',), ('17',)) and mc is None) or (pp and '!' in pp)) and (nn, pg, i) not in proposee:
                        continue
                    c = FENETRE_AJOUT.get(pg, 'R14.2-fenetre-ajouter-une-charge') if cible == 'AJOUT' else cible
                    x = {'decision': dec, 'raison': 'W25 : ' + raison, 'w20': LOT, 'page': pg, 'index': i, 'libelle': lib, 'w16': 'nouveau'}
                    if dec == 'page':
                        if not existe(nn, c) and not os.path.isfile(EC + 'images-module-%s/%s.html' % (nn, c)):
                            sautees[c] += 1
                            break
                        if c in P.pages and not page_permise(nn, pg, e.get('zone'), c):
                            refusees.append('%s:%s #%d « %s » -> %s' % (nn, pg, i, lib, c))
                            break
                        x['cible'] = c
                    elif dec == 'hors' and c.split(':', 1)[0] == nn:
                        # cible dans la même partie : un lien « page », gardé seulement si la garde l'accepte
                        cp = c.split(':', 1)[1]
                        if not existe(nn, cp) and not os.path.isfile(EC + 'images-module-%s/%s.html' % (nn, cp)):
                            sautees[c] += 1
                            break
                        if cp in P.pages and not page_permise(nn, pg, e.get('zone'), cp):
                            refusees.append('%s:%s #%d « %s » -> %s' % (nn, pg, i, lib, cp))
                            break
                        x['decision'] = 'page'
                        x['cible'] = cp
                    elif dec == 'hors':
                        mm, cp = c.split(':', 1)
                        if not existe(mm, cp) and not os.path.isfile(EC + 'images-module-%s/%s.html' % (mm, cp)):
                            sautees[c] += 1
                            break
                        x['cible_hors'] = c
                    neuves[nn][(pg, i)] = x
                    break
    print('décisions : %d' % sum(len(v) for v in neuves.values()), sorted((k, len(v)) for k, v in neuves.items()))
    print('par décision :', collections.Counter((x['decision'], x.get('cible') or x.get('cible_hors')) for v in neuves.values() for x in v.values()).most_common(40))
    if sautees:
        print('sautées (page pas encore dessinée) :', dict(sautees))
    for r in refusees:
        print('  refusée par la garde :', r)
    if ecrire:
        for nn, d in neuves.items():
            fw = os.path.join(I.MOTEUR, 'parties', nn, 'w20.json')
            old = I.lire_json(fw)['entrees'] if os.path.isfile(fw) else []
            garde = [x for x in old if (x['page'], x['index']) not in d]
            I.ecrire_json(fw, {'partie': nn, 'entrees': garde + list(d.values())})


if __name__ == '__main__':
    main()
